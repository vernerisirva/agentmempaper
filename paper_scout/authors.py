"""The authors' own sentences. A reading card reports results only in these words, never in a model's.

Code copies whole neighbouring sentences from the abstract. A model may only say which ones.
"""
import re
import unicodedata

ABSTRACT = 2200   # as much of an abstract as a request carries
RUN = 3           # sentences the writer may pick for the finding
#: Real markup only. "p < 0.05 and a gain > 10%" is the authors' text.
_TAG = re.compile(r"</?(?:jats:)?(?:p|i|b|u|em|strong|sub|sup|br|span|div|italic|bold|sec|title|list|list-item)"
                  r"(?:\s+[\w:-]+\s*=\s*(?:\"[^\"]*\"|'[^']*'))*\s*/?>", re.I)
_SIGNS = {name: sign for name, sign in dict(
    times="×", sim="~", approx="≈", leq="≤", le="≤", leqslant="≤", geq="≥", ge="≥", geqslant="≥", ll="≪", gg="≫", pm="±", to="→",
    rightarrow="→", Rightarrow="⇒", mapsto="↦", colon=":", cdot="·", ldots="…", dots="…", cdots="…", infty="∞", neq="≠", ne="≠",
    equiv="≡", propto="∝", sqrt="√", sum="Σ", ell="ℓ", star="*", ast="*", circ="∘", epsilon="ε", varepsilon="ε", alpha="α", beta="β",
    gamma="γ", Gamma="Γ", delta="δ", Delta="Δ", eta="η", theta="θ", Theta="Θ", kappa="κ", mu="μ", nu="ν", xi="ξ", pi="π", rho="ρ",
    sigma="σ", Sigma="Σ", tau="τ", phi="φ", varphi="φ", Phi="Φ", chi="χ", psi="ψ", Psi="Ψ", omega="ω", Omega="Ω", zeta="ζ",
    partial="∂", nabla="∇", forall="∀", exists="∃", cup="∪", cap="∩", subset="⊂", subseteq="⊆", mid="|", vert="|", Vert="‖",
    langle="⟨", rangle="⟩", lfloor="⌊", rfloor="⌋", lceil="⌈", rceil="⌉", simeq="≃", asymp="≍", top="ᵀ", dagger="†", checkmark="✓", S="§", log="log", det="det", dim="dim", Var="Var", ln="ln", exp="exp", min="min", max="max", sup="sup",
    inf="inf", arg="arg", argmax="argmax", argmin="argmin", Pr="Pr", poly="poly", quad=" ", qquad=" ",
    **{"in": "∈", "notin": "∉", "lambda": "λ", "Lambda": "Λ"}).items()}
_ACCENTS = dict(tilde="\u0303", hat="\u0302", bar="\u0304", overline="\u0304", dot="\u0307", vec="\u20d7")
#: Commands that only change how the words in their group look.
_LOOKS = r"(?:text|math)(?:rm|bf|cal|bb|sf|it|tt|sc|normal|scr|frak)?|emph|operatorname\*?|mbox|textsuperscript|textsubscript|bm|boldsymbol|underline|url|uline"
_OPEN, _CLOSE = "\x01", "\x02"   # braces that belong to the text, as in the set {2, 4}
#: A full stop after these ends no sentence.
_SHORT = re.compile(r"(?:\b(?:vs|e\.g|i\.e|et al|cf|figs?|eqs?|secs?|tabs?|approx|resp|nos?|st|dr|prof|mr|ms|mrs)|\b[A-Z])\.$", re.I)
#: A sentence that opens like this says something about the one before it.
_BACK = re.compile(r"""(?:this|these|those|that|it|they|its|their|such|here|however|but|yet|conversely|consequently|therefore|thus|hence|
    instead|nevertheless|nonetheless|still|meanwhile|both|then|even\ so|only|by\ contrast|in\ contrast|in\ turn|as\ a\ result|
    on\ the\ other\ hand|otherwise|neither|none\ of|most\ of\ (?:them|these|those)|and|or|so|also|
    (?:the|at\ the)\ (?:same|latter|former|resulting|first|second|third|other|two)|
    (?:under|in|with|on|for|across|from|at|by|after|without)\ (?:this|these|that|those|both|the\ same|such|it|them)|
    (?:under|in|with|on|for|across|from|at|by|after|without)\ (?:[\w-]+,?\ ){1,6}(?:it|they))\b""", re.I | re.X)
#: One that opens like this, or says this, takes something back from the one before it.
_AHEAD = re.compile(r"""(?:however|but|yet|conversely|nevertheless|nonetheless|still|only|except|although|though|even\ so|that\ said|unlike|
    by\ contrast|in\ contrast|on\ the\ other\ hand)\b""", re.I | re.X)
_LIMITS = re.compile(r"""\b(?:only\ (?:when|if|for|under|in|on|with)|does\ not\ (?:hold|transfer|generali[sz]e|extend)|do\ not\ (?:hold|transfer|generali[sz]e|extend)|
    disappears?|vanish(?:es)?|except|however|no\ longer)\b""", re.I | re.X)
#: Words inside a sentence that point at the one before it.
_WITHIN = re.compile(r"\b(?:this (?:way|manner|setting|regime|gap|effect)|these (?:settings|conditions|cases)|the (?:latter|former))\b", re.I)


def _whole(group):
    """A group that lost its braces keeps parentheses where the mathematics needs them: 2^{n-1} is not 2^n-1."""
    group = group.strip()
    simple = re.fullmatch(r"[-+−]?[^\s+\-−*/=<>,;^_·×≤≥→√|()]*", group) or re.fullmatch(r"\([^()]*\)", group)
    return group if simple else f"({group})"


def _apart(match):
    """A space where two symbols would run together."""
    return " " if match.start() and match.string[match.start() - 1].isalnum() else ""


def _ratio(match):
    text = f"{_whole(match[1])}/{_whole(match[2])}"
    before, after = match.string[:match.start()], match.string[match.end():]
    return _apart(match) + (f"({text})" if before.endswith(("/", "^")) or re.match(r"[\w\\(√]", after) else text)


def _raised(match):
    return match[1] + _whole(match[2]) + (" " if match.string[match.end():match.end() + 1].isalnum() else "")


def _space(match):
    """A thin space groups the digits of 10\\,000. Elsewhere it parts words."""
    return "" if match.string[:match.start()][-1:].isdigit() and match.string[match.end():][:1].isdigit() else " "


def _sign(match):
    sign = _SIGNS.get(match[1], match[0])
    return (_apart(match) if sign.isascii() and len(sign) > 1 and sign != match[0] else "") + sign


def _accent(match):
    word = match[2] or match[3]
    mark = _ACCENTS[match[1].replace("wide", "")]
    return unicodedata.normalize("NFC", word + mark) if len(word) == 1 else match[0]


def readable(text):
    """The authors' text without the marks of its file format. What it says does not change.

    Mathematics keeps its meaning: groups become parentheses, and a command that is not known here stays as it is."""
    text = re.sub(r"<(?:jats:)?(su[pb])>([^<>]*)</(?:jats:)?\1>",
                  lambda m: ("^" if m[1].lower() == "sup" else "_") + _whole(m[2]), text, flags=re.I)
    text = _TAG.sub(" ", text).replace("\\{", _OPEN).replace("\\}", _CLOSE).replace("\\|", "‖")
    text = re.sub(r"\\(?:href\{[^{}]*\}|(?:text)?color\{[^{}]*\}|(?:left|right|[bB]igg?[lr]?|displaystyle|textstyle|limits)(?![A-Za-z])|!)", "", text)
    text = re.sub(r"\\[,;:]", _space, text)
    before = None
    while before != text:   # from the innermost group outwards
        before = text
        text = re.sub(r"\\(?!sqrt\s*[\[{])([A-Za-z]+)(?![A-Za-z{])", _sign, text)
        text = re.sub(r"\\(?:" + _LOOKS + r")\s*\{([^{}]*)\}", r"\1", text)
        text = re.sub(r"\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", _ratio, text)
        text = re.sub(r"\\sqrt\s*\{([^{}]*)\}", lambda m: "√" + _whole(m[1]), text)
        text = re.sub(r"([\^_])\s*\{([^{}]*)\}", _raised, text)
        text = re.sub(r"\\((?:wide)?(?:tilde|hat)|bar|overline|dot|vec)(?:\s*\{\s*(\w)\s*\}|(?:\s+|(?=[^\W\x00-\x7f]))(\w)(?![A-Za-z]))", _accent, text)
        text = re.sub(r"\\(?:mathcal|mathbb|mathrm|mathbf|mathsf)\s+(?=\w\b)", "", text)
        if before == text:   # a bare group, as in {B}ayesian. One that a command still needs stays.
            text = re.sub(r"(?<![\\A-Za-z\]}])\{([^{}]*)\}|(?<![A-Za-z])(?<=[A-Za-z])\{([^{}]*)\}", lambda m: m[1] or m[2] or "", text)
    # "$x$" is mathematics and loses its marks. "$3 and $5" and "\\$3" are money and keep them.
    text = re.sub(r"(?<!\\)\$\s*([<>=≤≥~≈±×→+−≪≫·-]+)\s*\$", r"\1", text)
    text = re.sub(r"(?<!\\)\$(?=\S)([^$]*(?:[^$\s\\]\$(?!\d)|[×·±≈]\$(?=\d)))", lambda m: m[1].replace("$", ""), text).replace("\\$", "$")
    text = re.sub(r"\\([%&_#])", r"\1", text)
    return " ".join(text.replace(_OPEN, "{").replace(_CLOSE, "}").split())


def split(text):
    """Every whole sentence, in order. In doubt two stay together, because half a sentence can mislead."""
    found = []
    for piece in re.split(r"(?:(?<=[.!?])|(?<=[.!?][)\]\"”]))\s+(?=[\"“(\[]?[A-Z])", text):
        if found and (_SHORT.search(found[-1]) or found[-1].count("(") > found[-1].count(")")):
            found[-1] += " " + piece
        else:
            found.append(piece)
    return [s for s in found if s.strip(" .")]


def sentences(abstract):
    text = readable(abstract)
    found = split(text[:ABSTRACT])
    return found[:-1] if len(text) > ABSTRACT and len(found) > 1 else found   # the last one may be cut


def unreadable(sentence):
    """Marks are left that no reader knows, so the sentence is not quoted."""
    return bool(re.search(r"\\|\$(?!\d)", sentence))


def leans_back(sentence):
    return bool(_BACK.match(sentence) or _WITHIN.search(sentence))


def run(found, first, last):
    """Sentences ``first`` to ``last`` (from 1) with the neighbours that carry their subject or take something back."""
    if not 1 <= first <= last <= len(found) or last - first >= RUN:
        raise ValueError(f"first and last must name one to {RUN} neighbouring sentences")
    for _ in range(2):
        if first > 1 and leans_back(found[first - 1]):
            first -= 1
    for _ in range(2):
        if last < len(found) and (_AHEAD.match(found[last]) or _LIMITS.search(found[last])):
            last += 1
    if any(map(unreadable, found[first - 1:last])):
        raise ValueError(f"sentences {first} to {last} hold unreadable mathematics, so choose others")
    return first, last


def quote(found, first, last, limit=0):
    """The finding and the sentence that limits it. They become one passage only where they touch."""
    first, last = run(found, first, last)
    if not limit:
        return " ".join(found[first - 1:last]), ""
    start, end = run(found, limit, limit)
    if start <= last + 1 and end >= first - 1:
        return " ".join(found[min(first, start) - 1:max(last, end)]), ""
    return " ".join(found[first - 1:last]), " ".join(found[start - 1:end])


_LICENCE = re.compile(r"(?:(?:copyright\s*)?(?:\(c\)|©)|copyright\s+\d{4}|licen[sc]ed under\b)", re.I)


def opening(abstract, limit=520):
    """The authors' first sentences, shown when nothing better may be. A copyright line is not one of them."""
    text, chosen = readable(abstract), ""
    for sentence in sentences(abstract):
        if not chosen and (unreadable(sentence) or _LICENCE.match(sentence)):
            continue
        if chosen and (unreadable(sentence) or len(chosen) + len(sentence) > limit):
            break
        chosen = (chosen + " " + sentence).strip()
    return chosen or text
