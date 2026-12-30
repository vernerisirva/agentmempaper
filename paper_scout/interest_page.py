"""Publish the reading list. No provider is contacted and no private state is changed.

Every card keeps apart what the authors report, in their own sentences, and what a model
wrote: the topic, why it might matter to the reader and an idea to try. How well a paper
fits the reader, its methodological limitations and its scientific assessment are separate
too. The reading score never includes the result of a full review, and a poor review never
hides a paper. A second section holds up to three papers that have such a review
(``interest_reviewed``). A paper that nobody has assessed is never described like one that
an assessment found wanting.
"""
from datetime import date, timedelta
from html import escape
import json
from pathlib import Path
import re
from string import Template

from paper_scout import authors, interest
from paper_scout.interest_reviewed import NAMES, NO, WAITING, YES, assessment, radar, shown, then
from paper_scout.interest_run import CORE, LISTING_DAYS, SCORE_DAYS, connect, prepare
from paper_scout.runtime_snapshot import STATE_PATHS

PAGE, DATA, KEEP = "today.html", "data/reading-list.json", 7
#: Assessments with a result. Everything else is missing evidence, which says nothing against a paper.
SETTLED = ("passed", "disputed", "failed")
ABSTRACT_NOTE = "AI note on the abstract"
#: How long the page tells what changed for a paper that a list showed.
FOLLOWED = 14
_CODE = r"E[0-9a-f]{12,}-B\d+"
_CODES = re.compile(rf"\s*(?:\[{_CODE}(?:[,;]\s*{_CODE})*\]|\({_CODE}(?:[,;]\s*{_CODE})*\)|\b{_CODE}(?:[,;]\s*{_CODE})*)")


def _whole(text):
    """What a reader wrote, without the references to its evidence."""
    return _CODES.sub("", " ".join((text or "").split()))


def _first(text, limit=330):
    """The first whole sentences, at least one. The full text is one click away."""
    kept = []
    for sentence in authors.split(_whole(text)):
        if kept and len(" ".join([*kept, sentence])) > limit:
            break
        kept.append(sentence)
    return " ".join(kept)


def _day(value):
    try:
        return f"{date.fromisoformat(value or ''):%-d %B %Y}"
    except ValueError:
        return value or "date unknown"


def _place(rank):
    """A rank among the reference papers, in words that need no legend."""
    return f"top {max(1, 100 - rank)}%" if rank >= 50 else "below average"


def _voices(readers, review):
    """What each AI reader of the full text said. Only what the public review holds."""
    return [dict(who=who, verdict="passed it" if reader == YES else "was not convinced", text=_whole(review.get(key)) or None)
            for (who, key), reader in zip((("First AI reader", "support"), ("Second AI reader", "concerns")), readers)
            if review and reader in (YES, NO)]


def describe(paper, find, created):
    """One public record with the separate judgments and where each comes from."""
    row = find(paper)
    review, text, ranks, state = row.get("review") or {}, paper.get("text") or {}, paper["ranks"], assessment(row)
    read = state["state"] != "awaiting" or bool(review)
    limits = [dict(source=ABSTRACT_NOTE, text=text["concern"])] if text.get("concern") else []
    if review.get("limitations"):
        limits.append(dict(source="First AI reader of the full text" if review.get("origin") in (None, "production")
                           else "Preliminary full-text note", text=_first(review["limitations"])))
    if state["readers"] in ([YES, NO], [NO, NO]) and review.get("concerns"):   # The doubt belongs here as much as the praise.
        limits.append(dict(source="Second AI reader, who was not convinced", text=_first(review["concerns"])))
    related = [(r["title"], find(r)) for r in paper.get("related", ())]
    before = then(paper, row, created)
    return dict(
        paper=paper["paper"], title=paper["title"], url=_link(paper["url"]),
        manuscript=_manuscript(paper["url"], row.get("manuscript")),
        published=paper["published"], place=paper["place"], topic=paper["topic"],
        second=None if paper["second"] in ("none", paper["topic"]) else paper["second"],
        about=text.get("about"), reported=[text[k] for k in ("finding", "limit") if text.get(k)],
        abstract=None if text else paper["abstract"], withdrawn=paper.get("withdrawn"), earlier=bool(text.get("earlier")),
        relevance=dict(score=round(paper["score"]), fit=_place(ranks["relevance"]), novelty=_place(ranks["novelty"]),
                       ideas=_place(ranks["inspiration"]), why=text.get("why"), idea=text.get("idea"),
                       terms_only=paper["terms_only"]),
        assessment=state | dict(then=before if before != state["state"] else None, day=(review.get("reviewed_at") or "")[:10] or None,
                                voices=_voices(state["readers"], review), detail=row.get("detail") if read else None,
                                impression=_place(ranks["credibility"])),
        limitations=limits, returned=paper.get("returned"), field=paper.get("wildcard", {}).get("field"),
        related=[dict(title=title, detail=r["detail"], state=assessment(r)["name"]) for title, r in related if r.get("detail")])


def _link(url):
    return url if str(url).startswith("https://") else None


def _manuscript(url, manuscript):
    """Keep the listed revision when Radar supplies a floating link for the same arXiv paper."""
    listed = re.fullmatch(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5})(v[1-9]\d*)", str(url))
    if listed and manuscript == "https://arxiv.org/pdf/" + listed[1]:
        return manuscript + listed[2]
    return _link(manuscript)


def _current(db, paper):
    """A stored list keeps what was generated then. The page leaves out an explanation withdrawn since, and
    shows the authors' sentences where an older one had a generated summary of the result."""
    kept = paper.get("text")
    row = db.execute("""SELECT text,abstract FROM interest_texts_v1 LEFT JOIN interest_papers_v1 USING(paper)
                                 WHERE paper=? AND version=? AND verified=1""", (paper["paper"], interest.VERSION)).fetchone()
    stored = json.loads(row["text"]) if row else {}
    notice = interest.withdrawal(kept) or interest.withdrawal(stored)   # a list may hold a part of the stored text, or none
    if kept and "finding" not in kept and not notice:
        kept = interest.shown(stored | kept, row["abstract"]) if row and row["abstract"] else None
    if kept and not notice:
        return paper | dict(text=kept)
    row = db.execute("SELECT abstract FROM interest_papers_v1 WHERE paper=?", (paper["paper"],)).fetchone()
    return paper | dict(text=None, abstract=authors.opening(row["abstract"]) if row else paper.get("abstract", ""), withdrawn=notice)


def _strings(value):
    if isinstance(value, dict):
        value = list(value.values())
    return [s for item in value for s in _strings(item)] if isinstance(value, list) else [value] if isinstance(value, str) else []


def _followed(db, find, newest):
    """The present assessment of every paper on a recent list. The reader's own browser compares it with the last visit."""
    result = {}
    for row in db.execute("SELECT feed FROM interest_feeds_v1 WHERE day>? AND day<=? ORDER BY day",
                          (str(newest - timedelta(days=FOLLOWED)), str(newest))):
        for paper in shown(json.loads(row["feed"])):
            row = find(paper)
            state = assessment(row)
            result[paper["paper"]] = dict(state=state["state"]) | (
                dict(title=paper["title"], note=state["note"], detail=row.get("detail")) if state["state"] in SETTLED else {})
    return result


def collect(root, today=None):
    path = root / STATE_PATHS[0]
    prepare(path)
    find, lists = radar(root), []
    with connect(path) as db:
        for row in db.execute("SELECT day,created,feed FROM interest_feeds_v1 ORDER BY day DESC LIMIT ?", (KEEP,)):
            feed = json.loads(row["feed"])
            papers, reviewed = ([describe(_current(db, p), find, row["created"]) for p in part]
                                for part in (feed["papers"], feed.get("reviewed", [])))
            lists.append(dict(day=row["day"], created=row["created"], papers=papers, reviewed=reviewed))
        if not lists:
            return None
        newest = date.fromisoformat(lists[0]["day"])
        listed = {r["day"]: r["complete"] for r in db.execute(
            "SELECT day,complete FROM interest_listings_v1 WHERE origin=? AND day<=?", (CORE, str(newest)))}
        # Historical papers share the scores table and are not this list's work.
        scored, = db.execute("""SELECT COUNT(*) FROM interest_scores_v1 s JOIN interest_papers_v1 p USING(paper)
                                WHERE s.version=? AND s.step='score' AND s.day=? AND p.first_seen>=?""",
                             (interest.VERSION, str(newest), str(newest - timedelta(days=SCORE_DAYS)))).fetchone()
        last = db.execute("SELECT report FROM interest_reports_v1 WHERE day=? ORDER BY rowid DESC LIMIT 1",
                          (str(newest),)).fetchone()
        last = json.loads(last["report"]) if last else {}
        followed = _followed(db, find, newest)
    days = [str(newest - timedelta(days=i)) for i in range(LISTING_DAYS)]
    return dict(version=interest.VERSION, day=lists[0]["day"], scored=scored,
                unscored=last.get("unscored", 0), dropped=last.get("dropped", 0),
                missing_days=sorted(d for d in days if not listed.get(d)), lists=lists, followed=followed)


def _p(value, kind=""):
    kind = f' class="{kind}"' if kind else ""
    return f"<p{kind}>{escape(value)}</p>" if value else ""


def _a(url, words, about=""):
    """``about`` completes a short link for readers who hear the links alone."""
    label = f' aria-label="{escape(words + ": " + about, quote=True)}"' if about else ""
    return f'<a href="{escape(url, quote=True)}"{label}>{words}</a>'


def _fold(summary, body, kind="inner"):
    return f'<details class="{kind}"><summary>{summary}</summary>{body}</details>' if body else ""


def _dots(readers):
    """One dot per AI reader. Filled: passed it. A bar: not convinced. Grey: has read it, no result yet. Dashed: has not read it."""
    marks = ""
    for i, reader in enumerate(readers):
        x = 6 + 14 * i
        marks += f'<circle class="{reader}" cx="{x}" cy="6" r="4.7"/>' + (f'<path d="M{x - 2.4:g} 6h4.8"/>' if reader == NO else "")
    return f'<svg class="glyph" viewBox="0 0 {14 * len(readers) - 2} 12" width="{14 * len(readers) - 2}" height="12" aria-hidden="true">{marks}</svg>'


def _facts(paper):
    """How well it fits the reader and what the review found, side by side and never merged."""
    known = paper["assessment"]
    since = '<span class="new">New since this list</span>' if known["then"] and known["state"] in SETTLED and paper["place"] != "reviewed" else ""
    return f"""<dl class="facts"><dt>Relevance to you</dt><dd><b>{paper["relevance"]["score"]}</b> of 100</dd>
<dt>Scientific assessment</dt><dd class="{known["state"]}"><span class="verdict">{_dots(known["readers"])}<b>{escape(known["name"])}</b></span><span class="agree">{escape(known["note"])}</span>{since}</dd></dl>"""


def _reported(paper):
    gone = paper["withdrawn"]
    if paper["reported"]:
        words = "<p class=\"note\">Elsewhere in the abstract:</p>".join(f"<blockquote>{escape(x)}</blockquote>" for x in paper["reported"])
        heading, note = "What the authors report", _p(
            "The AI text on this card was written before 28 December 2026 and may repeat a result in its own words. "
            "Trust the quoted sentences." if paper["earlier"] else "", "note")
    else:
        words, heading = f'<blockquote>{escape(paper["abstract"])}</blockquote>', "How the authors begin"
        note = _p(f'The generated explanation was withdrawn on {_day(gone["day"])}: {gone["reason"]}' if gone else
                  "This card has no AI text, because none has passed the check against the abstract.", "note")
    return f'<div class="reported"><h4>{heading} <span>quoted from the abstract</span></h4>{words}{note}</div>'


def _personal(paper):
    fit = paper["relevance"]
    terms = _p("The abstract leans on fashionable terms and says little about what was done.", "flag") if fit["terms_only"] else ""
    why = "Why it might matter to you <span>AI</span>" if fit["why"] else "Relevance to you"
    idea = f'<div><dt>Research idea to try <span>AI suggestion</span></dt><dd>{_p(fit["idea"])}</dd></div>' if fit["idea"] else ""
    return f"""<div><dt>{why}</dt><dd>{_p(fit["why"])}
<p class="note">The score combines topic fit ({fit["fit"]}), novelty ({fit["novelty"]}), reusable ideas ({fit["ideas"]}) and a first guess at credibility from the abstract ({paper["assessment"]["impression"]}).</p>{terms}</dd></div>{idea}"""


def _said(limits):
    return "".join(f'<p><b>{escape(x["source"])}:</b> {escape(x["text"])}</p>' for x in limits)


def _limits(paper):
    # A reader of the full text knows more than a note on the abstract. A short card keeps that note in a fold.
    full = [x for x in paper["limitations"] if x["source"] != ABSTRACT_NOTE]
    rows = _said(full if full and paper["place"] == "reviewed" else paper["limitations"])
    rows = rows or "<p>No limitation is recorded yet. That does not mean there is none.</p>"
    if paper["assessment"]["state"] == "awaiting":
        pending = ("The current revision in Research Radar awaits assessment. The listed manuscript may be an earlier version."
                   if paper["assessment"]["note"] == WAITING["revised"] else "No full assessment of this version exists yet.")
        rows += _p(pending + " That is missing evidence, not a finding against the paper.", "note")
    return f'<div class="limits"><h4>Methodological limitations</h4>{rows}</div>'


def _readers(paper):
    """Where the readers agree or disagree, in their own words. Closed at first, so the page stays short on a phone."""
    known = paper["assessment"]
    said = "".join(f'<p class="said"><b>{escape(v["who"])} {escape(v["verdict"])}.</b> '
                   f'{escape(v["text"] or "It recorded no concern.")}</p>' for v in known["voices"])
    if not said:
        return ""
    day = f"Read in full on {_day(known['day'])}. " if known["day"] else ""
    one = len(known["voices"]) == 1
    said += _p(day + ("The reader is an AI model, and its reasons can be wrong too." if one else
                      "Both readers are AI models, and their reasons can be wrong too."), "note")
    return _fold({"passed": "What the two AI readers said", "disputed": "Why the two AI readers disagreed"}.get(
        known["state"], "Why the first AI reader was not convinced" if one else "Why the two AI readers were not convinced"), said)


def _related(paper):
    related = "".join(f'<li>{_a(r["detail"], escape(r["title"]))} <span class="note">{escape(r["state"])}</span></li>' for r in paper["related"])
    return _fold(f"Related papers ({len(paper['related'])})", f"<ul>{related}</ul>" if related else "")


def _links(paper):
    url = paper["manuscript"] or paper["url"]
    label = "Manuscript"
    if paper["assessment"]["note"] == WAITING["revised"]:
        pinned = re.fullmatch(r"https://arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(v[1-9]\d*)", str(url))
        if pinned and paper["url"] == "https://arxiv.org/abs/" + pinned[1] + pinned[2]:
            label += f" (listed {pinned[2]})"
    links = [_a(url, label, paper["title"])] if url else []
    if paper["assessment"]["detail"]:
        links.append(_a(paper["assessment"]["detail"], "Full scientific assessment", paper["title"]))
    return f'<p class="links">{" ".join(links)}</p>' if links else ""


def _card(paper, *, lead=False, compact=False):
    """Everything on a card says whose word it is: the reader's fit, the authors' report, the review, or an AI suggestion."""
    known, old = paper["assessment"], paper["place"] == "reviewed"
    topic = paper["field"] if paper["place"] == "wildcard" else " · ".join(filter(None, (paper["topic"], paper["second"])))
    title = _a(paper["url"], escape(paper["title"])) if paper["url"] else escape(paper["title"])
    read = f" · read in full {date.fromisoformat(known['day']):%-d %B}" if old and known["day"] else ""
    back = paper["returned"]
    back = _p(f"You saw this paper in the list of {date.fromisoformat(back['day']):%-d %B}. "
              f"Its assessment then: {NAMES[back['state']].lower()}.", "back") if back else ""
    head = f"""<article class="{'lead ' if lead else ''}{'short' if old else 'full'}">
<p class="meta">{escape(topic)} · {escape(_day(paper["published"]))}{read}</p>
<h3 class="title">{title}</h3>
{_facts(paper)}{back}"""
    about = f'<div class="about"><h4>What it is about <span>AI description</span></h4>{_p(paper["about"])}</div>' if paper["about"] else ""
    note = _said(x for x in paper["limitations"] if x["source"] == ABSTRACT_NOTE) if old else ""
    # Fold only current cards with a description and a verified quotation.
    # Keep withdrawals, fallback abstracts and older attribution warnings in view.
    if compact and about and paper["reported"] and not paper["withdrawn"] and not paper["earlier"]:
        summary = "Author quotes, reviews" if known["voices"] else "Author quotes"
        summary += " and research ideas" if paper["relevance"]["idea"] else " and relevance"
        body = f'{_reported(paper)}<dl>{_personal(paper)}</dl>{note}{_readers(paper)}{_related(paper)}'
        return f"{head}{about}{_limits(paper)}{_fold(summary, body, 'inner evidence')}{_links(paper)}</article>"
    if old:
        about = f'<p class="said"><b>What it is about (AI description).</b> {escape(paper["about"])}</p>' if paper["about"] else ""
        return f"""{head}{_reported(paper)}{_limits(paper)}{_readers(paper)}
{_fold("Why it might matter to you, and an idea to try <span>AI</span>" if paper["relevance"]["why"] else "More about the relevance to you <span>AI</span>",
       f'{about}<dl>{_personal(paper)}</dl>{note}')}
{_related(paper)}{_links(paper)}</article>"""
    return f"""{head}{about}{_reported(paper)}
<dl>{_personal(paper)}</dl>
{_limits(paper)}{_readers(paper)}{_related(paper)}{_links(paper)}</article>"""


_COUNT = "no one two three four five".split()


def _several(count, one, many):
    return f"{_COUNT[count] if count < len(_COUNT) else count} {one if count == 1 else many}"


def _summary(papers):
    """How the papers of a section stand, in words."""
    states = [p["assessment"]["state"] for p in papers]
    parts = [_several(states.count(k), one, many) for k, one, many in (
        ("passed", "has passed the full-text review", "have passed the full-text review"), ("disputed", "is disputed", "are disputed"),
        ("failed", "did not pass", "did not pass"), ("unclear", "has no clear result", "have no clear result"),
        ("awaiting", "awaits assessment", "await assessment")) if k in states]
    if len(parts) == 1 and len(papers) > 1:
        parts[0] = "all " + parts[0]
    text = ", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]
    return text[0].upper() + text[1:] + "."


def _earlier(day):
    papers = [*day["papers"], *day["reviewed"]]
    since = sum(bool(p["assessment"]["then"]) and p["assessment"]["state"] in SETTLED for p in papers)
    note = f' <span class="note">{_several(since, "paper", "papers")} assessed since</span>' if since else ""
    return (f'<details><summary>{date.fromisoformat(day["day"]):%A %-d %B}{note}</summary>' + "".join(map(_card, day["papers"]))
            + ('<h3 class="part">Reviewed papers of that day</h3>' + "".join(map(_card, day["reviewed"])) if day["reviewed"] else "") + "</details>")


def render(data, navigation):
    today, earlier = data["lists"][0], data["lists"][1:]
    groups = {k: [p for p in today["papers"] if p["place"] == k] for k in ("pick", "reserve", "wildcard")}
    reviewed, day = today["reviewed"], date.fromisoformat(today["day"])
    warnings = []
    if data["missing_days"]:
        names = ", ".join(f"{d:%-d %B}" for d in map(date.fromisoformat, data["missing_days"]))
        warnings.append(f"This list is incomplete. arXiv did not return every paper submitted on {names}. "
                        "They will be considered as soon as they arrive.")
    if data["unscored"]:
        one, gone = data["unscored"] == 1, data["dropped"]
        warnings.append(f"{data['unscored']} new {'paper has' if one else 'papers have'} not been scored yet." + (
            f" {gone} of them {'has' if gone == 1 else 'have'} waited a week and will not be tried again." if gone else ""))
    body = f"""<p class="warning" id="stale" data-day="{day}" hidden>This is the list for {day:%A %-d %B}. No newer list has been made yet.</p>
<script>(function(){{var e=document.getElementById("stale"),n=new Date();n.setMinutes(n.getMinutes()-n.getTimezoneOffset());e.hidden=n.toISOString().slice(0,10)<=e.dataset.day}})()</script>"""
    body += "".join(f'<p class="warning">{escape(w)}</p>' for w in warnings)
    if reviewed:
        body += f'<p class="jump"><a href="#reviewed">Go to the {_several(len(reviewed), "reviewed paper", "reviewed papers")}</a></p>'
    body += '<div id="changed" class="changed" hidden></div><section id="new"><h2 class="part">New papers</h2>'
    if groups["pick"]:
        body += _p(_summary(groups["pick"]), "intro")
    body += "".join(_card(p, lead=i == 0, compact=True) for i, p in enumerate(groups["pick"])) + "</section>"
    if reviewed:
        body += f"""<section id="reviewed"><h2 class="part">Reviewed papers</h2>
<p class="intro">These papers were selected after scientific review and can be older than a week. Each card shows the current assessment. A new revision may still await review. {_summary(reviewed)}</p>
{"".join(_card(p, compact=True) for p in reviewed)}<p class="all"><a href="radar.html?review=independent">All reviewed papers in the Research Radar</a></p></section>"""
    if groups["wildcard"]:
        body += '<section class="wild"><h2 class="part">Outside your interests</h2>' + "".join(
            map(_card, groups["wildcard"])) + "</section>"
    if groups["reserve"]:
        body += _fold(f'{len(groups["reserve"])} more worth a look', "".join(map(_card, groups["reserve"])), "outer")
    if earlier:
        body += '<section><h2 class="part">Earlier lists</h2>' + "".join(map(_earlier, earlier)) + "</section>"
    # Nothing in this block can end it early: a "<" of a title is written as an escape.
    body += '<script type="application/json" id="followed">' + json.dumps(data["followed"], ensure_ascii=False).replace("<", "\\u003c") + "</script>"
    template = Template((Path(__file__).parent / "templates/today.html").read_text())
    return template.substitute(navigation=navigation, date=f"{day:%A %-d %B}", count=f"{data['scored']:,}", body=body,
                               also=", and reviewed papers worth your time" if reviewed else "")


def publish(root):
    """Write the page and its data. With no list yet, leave the site exactly as it is."""
    from paper_scout.feed import navigation
    data = collect(root)
    if not data:
        return dict(published=False)
    if interest.withdrawals().keys() & map(interest.fingerprint, _strings(data)):
        raise ValueError("A withdrawn explanation would be published again")
    docs = root / "docs"
    (docs / "data").mkdir(parents=True, exist_ok=True)
    (docs / DATA).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    # Text extracted from a PDF can carry control characters, which the site check refuses.
    (docs / PAGE).write_text(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", render(data, navigation(""))))
    with connect(root / STATE_PATHS[0]) as db:
        runs = [json.loads(r["report"]) for r in db.execute(
            "SELECT report FROM interest_reports_v1 WHERE day=? ORDER BY rowid", (data["day"],))]
    reports = root / "reports/paper_scout"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / f"interest-{data['day']}.json").write_text(json.dumps(dict(day=data["day"], runs=runs), indent=1) + "\n")
    return dict(published=True, day=data["day"], papers=len(data["lists"][0]["papers"]), reviewed=len(data["lists"][0]["reviewed"]))
