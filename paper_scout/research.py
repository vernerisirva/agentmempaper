"""CPU-only topical screening. The inputs intentionally exclude all popularity metadata."""
from __future__ import annotations

import os
from pathlib import Path
import re
import tomllib

from paper_scout.models import ClassificationResult, PaperCandidate

SETTINGS = Path(__file__).resolve().parents[1] / "config/research.toml"
MODEL = "minishlab/potion-base-8M"
REVISION = "bf8b056651a2c21b8d2565580b8569da283cab23"


def settings():
    with SETTINGS.open("rb") as stream:
        return tomllib.load(stream)


class SemanticScreen:
    def __init__(self, encoder=None):
        import numpy as np
        if encoder is None:
            from huggingface_hub import snapshot_download
            from model2vec import StaticModel
            path = os.environ.get("PAPER_SCOUT_SCREEN_MODEL")
            if not path:
                path = snapshot_download(MODEL, revision=REVISION, token=False,
                                         allow_patterns=["config.json", "model.safetensors", "tokenizer.json"])
            encoder = StaticModel.from_pretrained(path, normalize=True)
        self.encoder = encoder
        config = settings()
        self.thresholds = config["screen"]
        self.labels = list(config["topics"])
        descriptions = [*config["topics"].values(), config["background"]["descriptions"]]
        self.ends = np.cumsum([len(group) for group in descriptions])[:-1]
        self.broad_references = encoder.encode(config["broad_ai"]["descriptions"])
        self.references = encoder.encode([text for group in descriptions for text in group])

    def classify(self, paper: PaperCandidate) -> ClassificationResult:
        import numpy as np
        # Title carries more information about the primary contribution than a
        # passing mention in the background. Bound unusually long provider text.
        texts = [paper.title[:600], (paper.title + ". " + paper.abstract[:3500])]
        vectors = self.encoder.encode(texts)
        similarities = (vectors[0] * 0.35 + vectors[1] * 0.65) @ self.references.T
        groups = [float(values.max()) for values in np.split(similarities, self.ends)]
        best = max(groups[:-1])
        threshold = max(self.thresholds["minimum"], groups[-1] + self.thresholds["margin"],
                        best - self.thresholds["secondary_gap"])
        labels = [label for label, score in zip(self.labels, groups) if score >= threshold]
        # An explicit claim of self-directed parameter modification is strong
        # mechanism evidence even for a short record without an abstract.
        if re.search(r"\b(?:rewrite|edit|update|modify|alter|adjust)(?:s|d|ing)? "
                     r"(?:its|their) own (?:weights|parameters)\b", paper.title, re.I):
            if "Self-improving AI" not in labels:
                labels.append("Self-improving AI")
            best = max(best, 0.9)
        decision = "relevant" if labels else "maybe" if best >= self.thresholds["minimum"] and best > groups[-1] else "irrelevant"
        reason = "Semantic topic match: " + ", ".join(labels) if labels else "No clear in-scope primary contribution."
        return ClassificationResult(round(100 * best), decision, reason, labels, classifier="research")

    def broad_ai(self, paper: PaperCandidate) -> bool:
        """A separate semantic comparison for popular AI research outside the taxonomy."""
        vector = self.encoder.encode([paper.title[:600] + ". " + paper.abstract[:3500]])[0]
        broad = float((vector @ self.broad_references.T).max())
        background = float((vector @ self.references[self.ends[-1]:].T).max())
        return broad >= self.thresholds["minimum"] and broad >= background + self.thresholds["margin"]
