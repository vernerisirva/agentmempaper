"""CPU-only topical screening. The inputs intentionally exclude all popularity metadata."""
from __future__ import annotations

from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import tomllib

from paper_scout.models import ClassificationResult, PaperCandidate

SETTINGS = Path(__file__).resolve().parents[1] / "config/research.toml"
#: Per-category logistic heads trained on labelled arXiv abstracts; see
#: experiments/topic_screen/README.md for the data, labels and held-out evaluation.
HEAD = Path(__file__).resolve().parents[1] / "config/topic_head.json"
MODEL = "minishlab/potion-base-8M"
REVISION = "bf8b056651a2c21b8d2565580b8569da283cab23"


def settings():
    with SETTINGS.open("rb") as stream:
        return tomllib.load(stream)


def screen_version():
    """Bind cached topic decisions to the screen, weights, thresholds and model revision."""
    return sha256(Path(__file__).read_bytes() + SETTINGS.read_bytes() + HEAD.read_bytes()).digest()


def load_encoder(*, local_only=False):
    from huggingface_hub import snapshot_download
    from model2vec import StaticModel
    path = os.environ.get("PAPER_SCOUT_SCREEN_MODEL")
    if not path:
        path = snapshot_download(MODEL, revision=REVISION, token=False, local_files_only=local_only,
                                 allow_patterns=["config.json", "model.safetensors", "tokenizer.json"])
    if local_only and not Path(path).is_dir():
        raise FileNotFoundError("missing local topic model")
    return StaticModel.from_pretrained(path, normalize=True)


def features(encoder, papers):
    """Title and title-plus-abstract embeddings side by side, as the heads were trained.

    The title carries more information about the primary contribution than a passing
    mention in the background. Unusually long provider text is bounded.
    """
    import numpy as np
    titles = encoder.encode([title[:600] for title, _ in papers])
    full = encoder.encode([title + ". " + abstract[:3500] for title, abstract in papers])
    return np.hstack([titles, full])


class SemanticScreen:
    """Assigns research categories from per-category probabilities.

    ``relevant`` means at least one category reaches its admission threshold;
    ``maybe`` means the best category reaches only the lower attention floor, where a
    paper is admitted when public attention supplies independent evidence of interest.
    """

    def __init__(self, encoder=None):
        import numpy as np
        self.encoder = encoder or load_encoder()
        config = settings()
        head = json.loads(HEAD.read_text(encoding="utf-8"))
        if (head["encoder"]["model"], head["encoder"]["revision"]) != (MODEL, REVISION):
            raise ValueError("topic head was trained on a different encoder")
        self.labels = list(head["categories"])
        if self.labels != list(config["topics"]):
            raise ValueError("topic head categories differ from config/research.toml")
        self.weights = np.asarray(head["weights"], dtype=np.float64)
        self.bias = np.asarray(head["bias"], dtype=np.float64)
        screen = config["screen"]
        self.admit = np.asarray([screen["admission"][label] for label in self.labels])
        self.floor = float(screen["attention_floor"])
        self.broad = config["broad_ai"]
        self.broad_references = self.encoder.encode(self.broad["descriptions"])
        self.background = self.encoder.encode(config["background"]["descriptions"])

    def probabilities(self, paper: PaperCandidate):
        import numpy as np
        x = features(self.encoder, [(paper.title, paper.abstract)])[0]
        return 1 / (1 + np.exp(-(self.weights @ x + self.bias)))

    @property
    def name(self):
        """Which classifier decided. A new head or new thresholds give another name."""
        return f"topic-{sha256(HEAD.read_bytes() + repr(self.admit.tolist()).encode()).hexdigest()[:8]}"

    def classify(self, paper: PaperCandidate) -> ClassificationResult:
        return self._decide(paper.title, self.probabilities(paper))

    def classify_all(self, papers, size=2000):
        """The same decisions for many (title, abstract) pairs, which is about five times faster than one by one."""
        import numpy as np
        for start in range(0, len(papers), size):
            part = papers[start:start + size]
            values = 1 / (1 + np.exp(-(features(self.encoder, part) @ self.weights.T + self.bias)))
            for (title, _), p in zip(part, values):
                yield self._decide(title, p)

    def _decide(self, title, p) -> ClassificationResult:
        labels = [label for label, value, bar in zip(self.labels, p, self.admit) if value >= bar]
        best = float(p.max())
        # An explicit claim of self-directed parameter modification is strong
        # mechanism evidence even for a short record without an abstract.
        if re.search(r"\b(?:rewrite|edit|update|modify|alter|adjust)(?:s|d|ing)? "
                     r"(?:its|their) own (?:weights|parameters)\b", title, re.I):
            if "Self-improving AI" not in labels:
                labels.append("Self-improving AI")
            best = max(best, 0.9)
        if labels:
            decision = "relevant"
            reason = "Topic classifier: " + ", ".join(labels)
        elif best >= self.floor:
            decision = "maybe"
            labels = [label for label, value in zip(self.labels, p) if value >= self.floor]
            reason = "Possible topic match, admitted only with public attention: " + ", ".join(labels)
        else:
            decision = "irrelevant"
            reason = "No clear in-scope primary contribution."
        # Floor rather than round: a score of 80 must not describe a probability below 0.80.
        return ClassificationResult(math.floor(100 * best), decision, reason, labels, classifier="research")

    def broad_ai(self, paper: PaperCandidate) -> bool:
        """A separate semantic comparison for popular AI research outside the taxonomy."""
        vector = self.encoder.encode([paper.title[:600] + ". " + paper.abstract[:3500]])[0]
        broad = float((vector @ self.broad_references.T).max())
        background = float((vector @ self.background.T).max())
        return broad >= self.broad["minimum"] and broad >= background + self.broad["margin"]
