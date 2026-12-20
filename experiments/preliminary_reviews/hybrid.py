"""Private, offline HTML table discovery with independent PDF word confirmation.

Only pass pages rebuilt from a verified PDF in the isolated reader. The HTML
is untrusted data. No rendering, links, TeX, external resources or decisions.
"""
from collections import Counter
from dataclasses import dataclass, field
from functools import cached_property
from hashlib import sha256
from html.parser import HTMLParser
import re
import unicodedata

from paper_scout.promotion_protocol import reviewer_directed_text
from . import table_evidence as t
from .sources import verified


@dataclass(frozen=True)
class Candidate:
    manuscript: str
    revision: str
    pdf_hash: str
    context: str
    version: str
    parser: str
    html_url: str
    html_hash: str
    table_id: str
    table_number: str
    html_caption: str  # Only the title prefix aligned with the PDF caption anchor.
    html_headers: tuple[str, ...]
    html_row: str
    html_value: str
    row_index: int
    column_index: int
    page: int
    caption: t.Anchor
    group: tuple[t.Anchor, ...]
    headers: tuple[t.Anchor, ...]
    row: t.Anchor
    value: t.Anchor


class _Page(t.Page):
    # Avoid reserializing an immutable page for every word match.
    @cached_property
    def key(self):
        return super().key


def cached_page(source, number, parser, words, width, height):
    """Adapt trusted in-process pdfplumber output, preserving every word index."""
    ctx = verified(source)
    if (type(number) is not int or not 1 <= number <= source["coverage"]["source_pages"]
            or not 0 < width <= 10000 or not 0 < height <= 10000
            or not 0 < len(words) <= 12000):
        raise t.Abstain("invalid page")
    layout = []
    for w in words:
        left, right = (t._number(w[k]/width) for k in ("x0", "x1"))
        top, bottom = (t._number(w[k]/height) for k in ("top", "bottom"))
        if left >= right or top >= bottom or not isinstance(w["text"], str):
            raise t.Abstain("invalid word")
        layout.append(t.Word(w["text"], left, top, right, bottom))
    return _Page(ctx.canonical_id, source["revision"], ctx.source_hash, ctx.context_id,
                 number, t._clean(parser), tuple(layout))


@dataclass
class _Table:
    id: str
    caption: str = ""
    below: bool = False
    rows: list = field(default_factory=list)
    tabulars: int = 0
    invalid: bool = False


class _Tables(HTMLParser):
    """Read only LaTeXML table figures. Never evaluate math annotations."""
    def __init__(self):
        super().__init__()
        self.tables = []
        self.stamps = []
        self.table = self.capture = self.ignore = None
        self.depth = self.figures = self.cells = self.characters = 0
        self.in_table = self.in_row = self.line_break = False

    def handle_starttag(self, tag, attrs):
        if self.ignore:
            if tag == self.ignore:
                self.ignored_depth += 1
            return
        attrs = dict(attrs)
        hidden = ("hidden" in attrs or (attrs.get("aria-hidden") or "").lower() == "true"
                  or re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", attrs.get("style") or "", re.I))
        if hidden or tag in {"script", "style", "annotation", "template", "svg", "noscript"}:
            if hidden and self.table and tag != "span":
                self.table.invalid = True
            if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input",
                           "link", "meta", "param", "source", "track", "wbr"}:
                self.ignore, self.ignored_depth = tag, 1
            return
        if tag == "div" and attrs.get("id") == "watermark-tr" and not self.table:
            self.capture, self.buffer, self.characters = tag, [], 0
        elif tag == "figure":
            self.depth += 1
            if self.table:
                self.table.invalid = True
            elif "ltx_table" in (attrs.get("class") or "").split():
                self.figures += 1
                if self.figures > 250:
                    raise t.Abstain("too many HTML tables")
                self.table = _Table(attrs.get("id"))
                self.in_table = self.in_row = False
                self.level = self.depth
        elif self.table:
            if tag == "table":
                self.table.tabulars += 1
                self.in_table = True
            elif tag == "tr":
                if not self.in_table or self.in_row:
                    self.table.invalid = True
                if len(self.table.rows) >= 300:
                    raise t.Abstain("too many HTML rows")
                self.in_row = True
                self.table.rows.append([])
            elif tag in {"td", "th", "figcaption"}:
                if tag != "figcaption":
                    self.cells += 1
                    if self.cells > 20000 or (self.table.rows and len(self.table.rows[-1]) >= 64):
                        raise t.Abstain("too many HTML cells")
                if (self.capture or (tag == "figcaption" and (self.in_table or self.table.caption))
                        or (tag != "figcaption" and not self.in_row)):
                    self.table.invalid = True
                self.capture, self.buffer, self.characters, self.line_break = tag, [], 0, False
                self.spans = [attrs.get(k, "1") for k in ("rowspan", "colspan")]
            elif tag == "br" and self.capture:
                self.line_break = True
                self.buffer.append(" ")

    def handle_data(self, data):
        if self.ignore == "span" and self.table and data.strip():
            self.table.invalid = True
        if self.capture and not self.ignore:
            self.characters += len(data)
            if self.characters > 5000:
                raise t.Abstain("oversized HTML content")
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if self.ignore:
            if tag == self.ignore:
                self.ignored_depth -= 1
                if self.ignored_depth == 0:
                    self.ignore = None
            return
        if self.capture == tag:
            text = " ".join("".join(self.buffer).replace("\u200b", "").split())
            self.capture = None
            if tag == "div":
                self.stamps.append(text.split(" ", 1)[0])
            elif any(unicodedata.category(c) in {"Cf", "Cc", "Cs"} for c in text):
                self.table.invalid = True
            elif tag == "figcaption":
                self.table.caption = text
                self.table.below = bool(self.table.rows)
            elif self.line_break and _QUANTITY.match(text):
                self.table.invalid = True
            elif (self.table.rows and len(text) <= 500
                  and all(re.fullmatch(r"[1-9][0-9]?", n or "") for n in self.spans)):
                self.table.rows[-1].append((text, *map(int, self.spans)))
            else:
                self.table.invalid = True
        if self.table and tag == "tr":
            if not self.in_row or self.capture:
                self.table.invalid = True
            self.in_row = False
        elif self.table and tag == "table":
            if not self.in_table or self.in_row:
                self.table.invalid = True
            self.in_table = False
        elif tag == "figure":
            if self.table and self.depth == self.level:
                if self.table.tabulars == 1 and not self.in_table and not self.capture and not self.table.invalid:
                    self.tables.append(self.table)
                self.table = self.capture = None
            self.depth -= 1


def _grid(rows):
    """Expand rectangular spans. Retain the origin of each level or row label."""
    if not 2 <= len(rows) <= 300:
        return []
    grid = [{} for _ in rows]
    for i, row in enumerate(rows):
        j = 0
        for text, height, width in row:
            while j in grid[i]:
                j += 1
            if j+width > 64 or i+height > len(rows):
                return []
            for line in grid[i:i+height]:
                for col in range(j, j+width):
                    if col in line:
                        return []
                    line[col] = (text, i, j, width)
    if any(not row or set(row) != set(range(len(grid[0]))) for row in grid):
        return []
    return [[row[k] for k in range(len(row))] for row in grid]


def _compact(text):
    return "".join(unicodedata.normalize("NFC", text).split()).replace("−", "-")


@dataclass(frozen=True)
class _Match:
    y: float
    left: float
    right: float
    refs: tuple[int, ...]

    @property
    def x(self):
        return (self.left+self.right)/2


def _lines(page):
    lines = []
    for i, w in sorted(enumerate(page.words, 1), key=lambda p: p[1].y):
        if not lines or w.y - lines[-1][0][1].y > .004:
            lines.append([])
        lines[-1].append((i, w))
    return [sorted(line, key=lambda p: p[1].left) for line in lines]


def _matches(lines, text, *, small_caps=False):
    """Whole PDF words only."""
    target = _compact(text)
    if small_caps:
        target = target.casefold()
    if not target:
        return
    for line in lines:
        for i, (_, w) in enumerate(line):
            head = _compact(w.text)
            if not target.startswith(head.casefold() if small_caps else head):
                continue
            s, refs = "", []
            for k, item in line[i:i+40]:
                word = _compact(item.text)
                s += word.casefold() if small_caps else word
                refs.append(k)
                if not target.startswith(s):
                    break
                if s == target:
                    yield _Match(w.y, w.left, item.right, tuple(sorted(refs)))
                    break


_TITLE = re.compile(r"Table\s+([A-Z]?[0-9]+|[IVXLCDM]+)(?:[:.]|\s*\|)?(?:\s+|$)", re.I)


def _captions(lines, number, title):
    """Match the number and title prefix even when the PDF uses small caps."""
    target = _compact(title).casefold()
    for i, line in enumerate(lines):
        for start, (ref, word) in enumerate(line[:-1]):
            if word.text.casefold() != "table":
                continue
            k, w = line[start+1]
            if w.text.rstrip(".:") != number:
                continue
            tail = line[start+2:]
            if tail and tail[0][1].text in {"|", ":", "."}:
                tail = tail[1:]
            if not tail and i+1 < len(lines) and lines[i+1][0][1].y-word.y < .03:
                tail = lines[i+1]
            refs, prefix = [ref, k], ""
            for idx, token in tail[:25]:
                prefix += _compact(token.text).casefold()
                if not target.startswith(prefix):
                    break
                refs.append(idx)
                if len(prefix) >= 15 or prefix == target:
                    # Preserve original HTML spelling, excluding all unchecked suffix text.
                    remaining = len(prefix)
                    for end, char in enumerate(title, 1):
                        remaining -= len(_compact(char).casefold())
                        if remaining == 0:
                            stop = _caption_end(lines, i, tail, target)
                            yield _Match(word.y, word.left, token.right, tuple(sorted(refs))), title[:end], stop
                            break
                    break


def _caption_end(lines, index, tail, target):
    """Skip only a contiguous PDF caption. A dataset mentioned later may also be a heading."""
    last = lines[index][0][1].y
    head = "".join(_compact(w.text).casefold() for _, w in tail)
    if not head or not target.startswith(head):
        return last
    if index+1 == len(lines) or tail is not lines[index+1]:
        target = target[len(head):]
    for line in lines[index+1:]:
        y = line[0][1].y
        text = "".join(_compact(w.text).casefold() for _, w in line)
        if y-last > .03 or not text or not target.startswith(text):
            break
        if len(line) < 4 and not text.endswith((".", "!", "?")):
            break
        target = target[len(text):]
        last = y
    return last


def _numeric(text):
    try:
        t._parse(text)
    except t.Abstain:
        return False
    return not re.search(r"\d\s+\d", text)


# A composite measurement can establish the end of the label columns even
# when its contents cannot be safely interpreted as a scalar.
_QUANTITY = re.compile(r"[±+−–—≈≤≥<>-]*\s*(?:\d|\.\d)|[–—-]$")


def _columns(grid, first, hits):
    """Duplicate leaf labels require the exact left-to-right multiplicity."""
    levels = {}
    for i, line in enumerate(grid[:first]):
        for j, cell in enumerate(line):
            label, r, c, _ = cell
            if not label or (r, c) != (i, j):
                continue
            peers = [col for col, x in enumerate(line) if x[0] == label and x[2] == col]
            matches = hits(label)
            if len(matches) == len(peers) and max(m.y for m in matches)-min(m.y for m in matches) <= .004:
                levels[cell] = sorted(matches, key=lambda x: x.left)[peers.index(j)]
        matched = [levels[c] for c in dict.fromkeys(line) if c in levels]
        if any(a.right >= b.left for a, b in zip(matched, matched[1:])):
            return
    paths = [tuple(dict.fromkeys(row[j] for row in grid[:first] if row[j][0]))
             for j in range(1, len(grid[0]))]
    counts = Counter(tuple(c[0] for c in path) for path in paths)
    for j, path in enumerate(paths, 1):
        labels = tuple(c[0] for c in path)
        if not path or counts[labels] > 1 or path[-1][3] != 1 or any(c not in levels for c in path):
            continue
        chain = tuple(levels[cell] for cell in path)
        if any(not 0 < b.y-a.y < .055 for a, b in zip(chain, chain[1:])):
            continue
        # A spanning heading must sit over its own children.
        for cell, m in zip(path[:-1], chain[:-1]):
            children = [levels[c].x for c in grid[first-1][cell[2]:cell[2]+cell[3]] if c in levels]
            if not children or not min(children)-.02 <= m.x <= max(children)+.02:
                break
        else:
            yield j, labels, chain


def _unclipped(page, row, value, preceding):
    """Reconcile the label and every earlier cell, including numeric configuration keys."""
    words = [page.words[k-1] for k in value.refs]
    left, right = min(w.left for w in words), max(w.right for w in words)
    top, bottom = min(w.top for w in words), max(w.bottom for w in words)
    before = []
    for k, w in enumerate(page.words, 1):
        if k in value.refs:
            continue
        if abs(w.y-row.y) <= .004 and w.right > row.left-.018 and w.left < left:
            before.append(w)
        # Include raised or lowered signs and relation glyphs outside the
        # baseline reader's line tolerance, on either side of the estimate.
        if (w.top < bottom+.001 and w.bottom > top-.001
                and w.left < right+.012 and w.right > left-.012
                and re.search(r"[+−–—﹣－±≈≃~∼≲≳≠≤≥<>=×%‰/†‡*‒-]", w.text)):
            return False
    prefix = "".join(w.text for w in sorted(before, key=lambda w: w.left))
    expected = "".join(c[0] for c in dict.fromkeys(preceding))
    return _compact(prefix) == _compact(expected)


def _unclaimed(lines, grid, first, columns, sections, hits, table):
    """Look for omitted PDF heading or section lines, even outside a leaf's x span."""
    heights = {level.y for _, _, path in columns for level in path}
    top, bottom = min(heights), max(heights)
    names = {c[0] for line in grid[:first] for c in line if c[0]}
    headers = {k for name in names for m in hits(name) if top-.018 <= m.y <= bottom+.004 for k in m.refs}
    # Subscripts can be on a separate baseline. Recognize a neighboring
    # heading only when its assembled text exactly reproduces an HTML label.
    # This never adds a new candidate or changes its evidence addresses.
    for y in heights:
        band = sorted(((k, w) for line in lines for k, w in line if abs(w.y-y) <= .006),
                      key=lambda pair: pair[1].left)
        for name in names:
            if not hits(name):
                headers.update(k for m in _matches([band], name) for k in m.refs)
    groups = {k for matches in sections.values() for m in matches for k in m.refs}
    labels = {k for line in grid[first:] if line[0][3] == 1
              for m in hits(next((c[0] for c in line if c[0]), "")) for k in m.refs}
    unknown = []
    for line in lines:
        y = line[0][1].y
        if table.below and y < top-.055:
            continue
        if (any(k in labels for k, _ in line) and any(_QUANTITY.match(w.text) for _, w in line)):
            continue
        unresolved = [w for k, w in line if k not in headers and k not in groups]
        if unresolved:
            unknown.append((y, unresolved))
    return unknown


def _conflict(unknown, row, chain, columns):
    """Keep unknown qualifiers local to a heading, unknown sections table-wide."""
    leaves = [path[-1] for _, _, path in columns]
    edge = max(m.right for m in leaves)
    for y, words in unknown:
        if y >= row.y-.004:
            continue
        nearby = [m for m in chain if abs(m.y-y) <= .006]
        if nearby:
            if any(m.left-.018 < w.right and w.left < m.right+.018 for m in nearby for w in words):
                return True
            continue
        # A new heading precisely aligned with a different leaf only
        # invalidates that leaf, never the columns on either side.
        if (len(words) == 1 and y > chain[-1].y
                and any(m != chain[-1] and abs(m.x-words[0].x) <= .005
                        and words[0].left >= m.left-.012 and words[0].right <= m.right+.012 for m in leaves)):
            continue
        if any(row.left-.012 < w.x < edge+.012 for w in words):
            return True
    return False


def _candidates(table, number, page, caption, prefix, lines, provenance):
    grid = _grid(table.rows)
    if not grid:
        return
    first = next((i for i, line in enumerate(grid)
                  if any(_QUANTITY.match(c[0]) and c[3] == 1 for c in line[1:])), None)
    if not first or first > 5:
        return
    while first > 1 and grid[first-1][0][3] == len(grid[0]):
        first -= 1
    cache = {}

    def hits(text):
        if text not in cache:
            cache[text] = list(_matches(lines, text))
        return cache[text]

    columns = list(_columns(grid, first, hits))
    if not columns:
        return
    sections = {line[0][0]: list(_matches(lines, line[0][0], small_caps=True))
                for line in grid[first:] if line[0][3] == len(line)}
    unknown = _unclaimed(lines, grid, first, columns, sections, hits, table)
    section = None
    for i, line in enumerate(grid[first:], first):
        label, r, _, span = line[0]
        if span == len(line):
            section = label
            continue
        if r != i or span != 1 or (i+1 < len(grid) and line[0] == grid[i+1][0]):
            continue
        begin = next((k for k, x in enumerate(line[1:], 1) if _QUANTITY.match(x[0])), len(line))
        label = " ".join(x[0] for x in line[:begin] if x[0])
        if not label or _numeric(label):
            continue
        for j, labels, chain in columns:
            raw, r, c, width = line[j]
            leaf = chain[-1]
            if (r, c, width) != (i, j, 1) or not _numeric(raw):
                continue
            group = sections.get(section, [])
            if section is not None and (len(group) != 1 or group[0].y <= leaf.y):
                continue
            low = group[0].y if group else leaf.y
            high = min((m.y for matches in sections.values() for m in matches if m.y > low), default=1)
            rows = [m for m in hits(label) if low < m.y < high and m.right < leaf.x]
            if len(rows) != 1:
                continue
            row, = rows
            if _conflict(unknown, row, chain, columns):
                continue
            try:
                value = t.locate(page, leaf.x, row.y)
                if _compact(value.text) != _compact(raw) or not _unclipped(page, row, value, line[:j]):
                    continue
                yield Candidate(
                    *provenance, table.id, number, prefix, labels, label, raw,
                    i+1, j+1, page.page, t.anchor(page, caption.refs),
                    tuple(t.anchor(page, m.refs) for m in group),
                    tuple(t.anchor(page, m.refs) for m in chain), t.anchor(page, row.refs), value)
            except t.Abstain:
                continue


def discover(source, html, html_url, pages):
    """Return layout candidates only. HTML row and column indices start at one."""
    ctx = verified(source)
    if (not pages or len(pages) > 1000 or len(pages) != source["coverage"]["source_pages"]
            or any((p.manuscript, p.revision, p.pdf_hash, p.context, p.parser, p.page) !=
                   (ctx.canonical_id, source["revision"], ctx.source_hash, ctx.context_id, pages[0].parser, n)
                   for n, p in enumerate(pages, 1))):
        raise t.Abstain("wrong PDF provenance or incomplete page set")
    stamps = [s[6:] for w in pages[0].words if w.left < .1 for s in (w.text, w.text[::-1])
              if re.fullmatch(r"arXiv:[0-9]{4}\.[0-9]{4,5}v[1-9][0-9]*", s)]
    if len(stamps) != 1 or not stamps[0].startswith(ctx.canonical_id[6:]+"v"):
        raise t.Abstain("missing or ambiguous PDF version stamp")
    version, = stamps
    pdf_url = source["coverage"]["manuscript_identity"]["source_url"].removesuffix(".pdf")
    if (html_url != "https://arxiv.org/html/"+version
            or pdf_url.split("/")[-1] not in {version, ctx.canonical_id[6:]}
            or not isinstance(html, bytes) or not 0 < len(html) <= 10_000_000):
        raise t.Abstain("HTML and PDF version mismatch")
    reader = _Tables()
    try:
        reader.feed(html.decode("utf-8"))
        reader.close()
    except t.Abstain:
        raise
    except (ValueError, AssertionError) as error:
        raise t.Abstain("unreadable HTML") from error
    if reader.stamps != ["arXiv:"+version]:
        raise t.Abstain("missing or inconsistent HTML version stamp")
    provenance = (ctx.canonical_id, source["revision"], ctx.source_hash, ctx.context_id,
                  version, pages[0].parser, html_url, sha256(html).hexdigest())
    layouts = [(p, _lines(p)) for p in pages]
    found = []
    ids = Counter(table.id for table in reader.tables)
    numbers = Counter(m[1] for table in reader.tables if (m := _TITLE.match(table.caption)))
    for table in reader.tables:
        title = _TITLE.match(table.caption)
        if (not title or not re.fullmatch(r"[a-zA-Z0-9._-]{1,120}", table.id or "")
                or ids[table.id] != 1 or numbers[title[1]] != 1
                or len(table.caption) > 2500 or reviewer_directed_text(table.caption)
                or any(reviewer_directed_text(c[0]) for row in table.rows for c in row)):
            continue
        captions = [(p, lines, m, prefix, stop) for p, lines in layouts
                    for m, prefix, stop in _captions(lines, title[1], table.caption[title.end():])]
        if len(captions) != 1:
            continue
        page, lines, caption, prefix, stop = captions[0]
        boundary = [line[0][1].y for line in lines if _TITLE.match(" ".join(w.text for _, w in line[:3]))]
        if table.below:
            low, high = max((y for y in boundary if y < caption.y-.004), default=0), caption.y
        else:
            low, high = stop, min((y for y in boundary if y > caption.y+.004), default=1)
        region = [line for line in lines if low < line[0][1].y < high]
        found.extend(_candidates(table, title[1], page, caption, title[0]+prefix, region, provenance))
    counts = Counter(item.value for item in found)
    return tuple(item for item in found if counts[item.value] == 1)
