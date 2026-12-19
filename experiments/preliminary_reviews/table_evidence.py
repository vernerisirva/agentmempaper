"""Offline PDF evidence. Layout addresses support inspection, never scientific credit.

Only use extract_page inside an isolated, resource-limited reader. The optional
pdfplumber dependency is deliberately outside the production acquisition path.
"""
from dataclasses import asdict, dataclass
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
import math
import re
import unicodedata

from paper_scout.promotion_protocol import reviewer_directed_text
from .sources import verified


class Abstain(ValueError):
    """The evidence cannot establish a unique observation."""


def _digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def _clean(value):
    if (not isinstance(value, str) or not value.strip() or len(value) > 500
            or any(unicodedata.category(c) in {"Cf", "Cc", "Cs"} for c in value)
            or reviewer_directed_text(value)):
        raise Abstain("unusable evidence text")
    return value


def _number(v):
    if type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 1:
        raise Abstain("invalid normalized coordinate")
    return v


@dataclass(frozen=True)
class Word:
    text: str
    left: float
    top: float
    right: float
    bottom: float

    @property
    def x(self):
        return (self.left + self.right) / 2

    @property
    def y(self):
        return (self.top + self.bottom) / 2


@dataclass(frozen=True)
class Page:
    manuscript: str
    revision: str
    pdf_hash: str
    context: str
    page: int
    parser: str
    words: tuple[Word, ...]

    @property
    def key(self):
        return _digest(asdict(self))


def _layout(payload, number, count):
    import pdfplumber
    with pdfplumber.open(BytesIO(payload), pages=[number]) as pdf:
        if len(pdf.pages) != 1 or pdf.pages[0].page_number != number:
            raise Abstain("page unavailable")
        p = pdf.pages[0]
        if not (0 < p.width <= 10000 and 0 < p.height <= 10000 and 0 < number <= count):
            raise Abstain("bad geometry")
        words = p.extract_words(x_tolerance=1, y_tolerance=2)
        return "pdfplumber-" + pdfplumber.__version__, words, p.width, p.height


def extract_page(source, payload, number):
    ctx = verified(source)
    count = source["coverage"]["source_pages"]
    if (type(number) is not int or not 1 <= number <= min(count, 1000)
            or not isinstance(payload, bytes) or len(payload) > 30_000_000 or not payload.startswith(b"%PDF-")
            or sha256(payload).hexdigest() != ctx.source_hash):
        raise Abstain("wrong PDF, version or page")
    parser, raw, width, height = _layout(payload, number, count)
    if not 0 < len(raw) <= 12000:
        raise Abstain("empty or oversized page")
    words = []
    for w in raw:
        left, right = (_number(w[a]/width) for a in ("x0", "x1"))
        top, bottom = (_number(w[a]/height) for a in ("top", "bottom"))
        if left >= right or top >= bottom:
            raise Abstain("invalid box")
        words.append(Word(_clean(w["text"]), left, top, right, bottom))
    return Page(ctx.canonical_id, source["revision"], ctx.source_hash, ctx.context_id,
                number, parser, tuple(words))


@dataclass(frozen=True)
class Anchor:
    key: str
    refs: tuple[int, ...]
    text: str


def anchor(page, refs):
    refs = tuple(refs)
    if (not 1 <= len(refs) <= 80 or any(type(i) is not int or not 1 <= i <= len(page.words) for i in refs)
            or list(refs) != sorted(set(refs))):
        raise Abstain("invalid evidence address")
    return Anchor(page.key, refs, _clean(" ".join(page.words[i-1].text for i in refs)))


def resolve(page, item):
    if not isinstance(item, Anchor) or anchor(page, item.refs) != item:
        raise Abstain("stale or changed evidence")
    return tuple(page.words[i-1] for i in item.refs)


def _line(page, y):
    _number(y)
    candidates = [(abs(w.y-y), w.y) for w in page.words if abs(w.y-y) <= .006]
    if not candidates:
        raise Abstain("row unavailable")
    mid = min(candidates)[1]
    return sorted(((i, w) for i, w in enumerate(page.words, 1)
                   if abs(w.y-mid) <= min(.004, .45*(w.bottom-w.top))), key=lambda p: p[1].left)


# A sign, percent, uncertainty or interval is part of the cell. Never
# salvage a substring from merged columns or reconstruct a missing digit.
_VALUE = r"[+\-−]?(?:\d+(?:\.\d+)?|\.\d+)"
_CELL = re.compile(rf"({_VALUE})(%?)(?:(±(?:\d+(?:\.\d+)?|\.\d+)|\((?:\d+(?:\.\d+)?|\.\d+)\)|\[{_VALUE},{_VALUE}\])(%?))?")


def _scalar(s):
    return Decimal(s.replace("−", "-"))


def _parse(text):
    m = _CELL.fullmatch(text.replace(" ", ""))
    if not m or len(text) > 90 or len(m[1]) > 18:
        raise Abstain("ambiguous numeric cell")
    value, percent, uncertainty, suffix = m.groups()
    if uncertainty and uncertainty.startswith("["):
        low, high = map(_scalar, uncertainty[1:-1].split(","))
        if not low <= _scalar(value) <= high:
            raise Abstain("inconsistent interval")
    return _scalar(value), percent or suffix or "", uncertainty or ""


def locate(page, x, y):
    """Find an isolated numerical cell from an approximate column and row click."""
    _number(x)
    line = _line(page, y)
    if not line:
        raise Abstain("no row")
    # Build atomic values before choosing by x. A heading often sits directly
    # over the SD or the confidence interval rather than over the estimate.
    candidates = []
    j = 0
    signs = {"+", "-", "−", "–", "—", "﹣", "－"}
    while j < len(line):
        start = j
        token = line[j][1].text
        if not re.match(r"[+−\-.\d–—﹣－]", token):
            j += 1
            continue
        if token in signs and j+1 < len(line):
            j += 1
        while j+1 < len(line):
            word = line[j+1][1].text
            if (word.startswith(("±", "%", "[", "("))
                    or line[j][1].text.endswith(("±", ",", "(", "["))):
                j += 1
            else:
                break
        left, right = line[start][1].left, line[j][1].right
        if left-.012 <= x <= right+.012:
            distance = max(0, left-x, x-right)
            candidates.append((distance, start, j))
        j += 1
    candidates.sort()
    if not candidates or (len(candidates) > 1 and candidates[1][0]-candidates[0][0] < .003):
        raise Abstain("ambiguous column")
    _, start, end = candidates[0]
    if start and line[start][1].left - line[start-1][1].right < .012:
        if re.search(r"(?:→|/|×|^[eE][+\-−]?)$", line[start-1][1].text):
            raise Abstain("clipped expression")
    if end+1 < len(line) and line[end+1][1].left - line[end][1].right < .012:
        if re.match(r"(?:→|/|–|—|﹣|－|[eE][+\-−]?(?:\d|$))", line[end+1][1].text):
            raise Abstain("clipped expression")
    if any(line[k+1][1].left - line[k][1].right > .012 for k in range(start, end)):
        raise Abstain("separate numeric columns")
    if ((line[start][1].text in signs and start and re.search(r"\d", line[start-1][1].text))
            or (end+1 < len(line) and line[end+1][1].text in signs)):
        raise Abstain("possible numeric range")
    if start and line[start-1][1].text.endswith(("±", "[", ",", "/", "(", "=", ">", "<", "≤", "≥")):
        raise Abstain("clipped or qualified number")
    if end+1 < len(line) and line[end+1][1].text in (
            "ms", "s", "×", "‰", "/", "pp", "points", "seconds", "MB", "GB", "MiB", "GiB"):
        raise Abstain("unparsed unit")
    if ((start and line[start][1].left - line[start-1][1].right < .012
         and (line[start-1][1].text.startswith("×") or
              (line[start][1].text[0] in signs and _CELL.fullmatch(line[start-1][1].text))))
            or (end+1 < len(line) and line[end+1][1].left - line[end][1].right < .012
                and line[end+1][1].text.startswith(("×", "-", "−", "+")))):
        raise Abstain("possible split range or exponent")
    refs = tuple(i for i, _ in line[start:end+1])
    left, right = line[start][1], line[end][1]
    for i, w in enumerate(page.words, 1):
        overlap = min(left.bottom, w.bottom)-max(left.top, w.top)
        if i in refs or overlap < .2 * min(w.bottom-w.top, left.bottom-left.top):
            continue
        if (w.left <= right.right+.005 and w.right >= left.left-.005
                and re.search(r"[\d+−–—﹣－±%‰<≥≤>\-]", w.text)):
            raise Abstain("possible split numeric glyph or annotation")
    cell = anchor(page, refs)
    _parse(cell.text)
    return cell


@dataclass(frozen=True)
class Observation:
    dataset: str
    task: str
    model: str
    size: str
    training: str
    evaluation: str
    metric: str
    unit: str
    direction: str
    arm: str
    row: Anchor
    value: Anchor
    headers: tuple[Anchor, ...]
    context: tuple[Anchor, ...]


def _validate(page, obs):
    for field in ("dataset", "task", "model", "size", "training", "evaluation", "metric", "arm"):
        if _clean(getattr(obs, field)).strip().casefold() in {"unknown", "n/a", "?", "unspecified"}:
            raise Abstain("scope missing")
    if obs.direction not in ("higher", "lower") or obs.unit not in ("%", "fraction", "score", "s", "ms"):
        raise Abstain("unit or direction unknown")
    if not obs.headers or not obs.context:
        raise Abstain("header and contextual evidence required")
    labels = resolve(page, obs.row)
    values = resolve(page, obs.value)
    for a in obs.headers + obs.context:
        resolve(page, a)
    evidence = {a.text for a in obs.headers + obs.context}
    for field in ("dataset", "task", "model", "size", "training", "evaluation"):
        if getattr(obs, field) not in evidence:
            raise Abstain("missing contextual evidence")
    heading = " ".join(a.text for a in obs.headers)
    if (("↑" in heading and obs.direction != "higher") or ("↓" in heading and obs.direction != "lower")
            or ("%" in heading and obs.unit != "%")
            or any(unit != obs.unit for unit in re.findall(r"(?<!\w)(ms|s)(?!\w)", heading))):
        raise Abstain("unit or direction contradicts heading")
    if (obs.arm != obs.row.text or obs.metric != obs.headers[-1].text
            or any(abs(w.y-values[0].y) > .005 or w.right >= values[0].left for w in labels)
            or any(w.bottom > values[0].top for a in obs.headers for w in resolve(page, a))):
        raise Abstain("row or header mismatch")
    leaf = resolve(page, obs.headers[-1])
    for w in page.words:
        if (w not in leaf and abs(w.y-leaf[0].y) < .005
                and w.left < leaf[-1].right+.018 and w.right > leaf[0].left-.018
                and re.search(r"[↑↓%‰]|\b(?:ms|s|pp|seconds)\b", w.text)):
            raise Abstain("missing heading qualifier")
    x = (min(w.left for w in leaf) + max(w.right for w in leaf))/2
    for part in (labels, leaf):
        if any(abs(a.y-b.y) > .005 or b.left-a.right > .02 for a, b in zip(part, part[1:])):
            raise Abstain("disconnected label")
    if any(w.left < values[0].left and w.left > labels[-1].right and abs(w.y-values[0].y) < .004
           and re.match(r"[A-Za-z]{2}", w.text) for w in page.words):
        raise Abstain("possible competing row label")
    for w in page.words:
        if (leaf[0].bottom < w.y < values[0].top and w.left-.002 <= x <= w.right+.002
                and re.search(r"[A-Za-z↑↓]", w.text)):
            raise Abstain("intervening column header")
    for parent in obs.headers[:-1]:
        level = resolve(page, parent)
        if (max(w.bottom for w in level) > min(w.top for w in leaf)
                or any(abs(w.y-level[0].y) < .003 and w not in level
                       and abs(w.x-x) < min(abs(a.x-x) for a in level) and re.search(r"[A-Za-z]", w.text)
                       for w in page.words)):
            raise Abstain("competing parent header")
    if locate(page, x, values[0].y) != obs.value:
        raise Abstain("cell does not resolve under the supplied header")
    score, unit, uncertainty = _parse(obs.value.text)
    if (unit and obs.unit != unit) or (obs.unit == "%" and not unit and "%" not in heading):
        raise Abstain("unit mismatch")
    if obs.unit == "fraction" and not 0 <= score <= 1:
        raise Abstain("invalid fraction")
    return score, uncertainty


def compare(page, treatment, baseline, *, baseline_label):
    """Check a proposed same-scope contrast. Never infer baseline or publish a result."""
    a, ea = _validate(page, treatment)
    b, eb = _validate(page, baseline)
    if (baseline.arm != baseline_label or treatment.arm == baseline_label
            or abs(resolve(page, treatment.value)[0].y - resolve(page, baseline.value)[0].y) < .005
            or any(getattr(treatment, k) != getattr(baseline, k) for k in (
                "dataset", "task", "model", "size", "training", "evaluation",
                "metric", "headers", "unit", "direction", "context"))):
        raise Abstain("unmatched scope, baseline or configuration")
    delta = a-b
    return dict(treatment=treatment, baseline=baseline, uncertainty=(ea, eb),
                difference=delta, difference_unit="percentage points" if treatment.unit == "%" else treatment.unit,
                relative_percent=delta*100/b if b > 0 else None,
                favorable=delta > 0 if treatment.direction == "higher" else delta < 0,
                requires_semantic_review=True, publishable=False)
