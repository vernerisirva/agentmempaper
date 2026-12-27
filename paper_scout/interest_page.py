"""Publish the reading list. No provider is contacted and no private state is changed.

Every card keeps apart what the authors report, in their own sentences, and what a model
wrote: the topic, why it might matter to the reader and an idea to try. How well a paper
fits the reader, its methodological limitations and its scientific assessment are separate
too. The reading score never includes the result of a full review, and a poor review never
hides a paper.
"""
from datetime import date, timedelta
from html import escape
import json
from pathlib import Path
import re
from string import Template

from paper_scout import authors, interest
from paper_scout.interest_run import CORE, LISTING_DAYS, SCORE_DAYS, connect, prepare
from paper_scout.batch_population import MIN_TITLE_IDENTITY_LENGTH
from paper_scout.deduplication import normalize_text
from paper_scout.runtime_snapshot import STATE_PATHS

PAGE, DATA, KEEP = "today.html", "data/reading-list.json", 7
UNREAD = "Not read in full yet."
PRELIMINARY = "Only a preliminary full-text note exists. The scientific review has not started."


def reading(row):
    """The Radar's scientific status in words, and whether a full-text review stands behind it."""
    status, review = row.get("status"), row.get("review") or {}
    if review.get("origin") not in (None, "production"):
        return PRELIMINARY, False
    if status == "screened":
        agreed = review.get("second") and review.get("agreement") == "agree"
        return "Passed the full-text review." + (" Both AI readers agreed." if agreed else ""), True
    if status == "inconclusive":
        return "Full-text review inconclusive." + {
            "agree": " Neither AI reader could confirm the main claims.",
            "disagree": " The two AI readers disagreed."}.get(review.get("agreement"), ""), True
    if status == "insufficient":
        return "The full-text review found the evidence insufficient.", True
    if status == "queued" and review:
        return "One AI reader has read the full text. The second review is still open.", True
    if status == "revised":
        return "An earlier version was reviewed. The current version has not been read yet.", False
    if status == "unavailable":
        return "Not reviewed. The last attempt could not be completed.", False
    return "No current full-text review." if status == "details" else UNREAD, False


def _reviews(root):
    """Find a paper's public Radar row. Reserved papers have no result there.

    Two different papers can share a title, so a title counts only when one side has no arXiv identifier."""
    ids, titles = {}, {}
    path = root / "docs/data/radar.json"
    for row in json.loads(path.read_text())["papers"] if path.is_file() else ():
        aid = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", row.get("manuscript") or "")
        if aid and ("arxiv:" + aid[1] not in ids or row.get("review")):
            ids["arxiv:" + aid[1]] = row
        titles.setdefault(normalize_text(row["title"]), []).append((bool(aid), row))

    def find(paper):
        if paper["paper"] in ids:
            return ids[paper["paper"]]
        name, known = normalize_text(paper["title"]), paper["paper"].startswith("arxiv:")
        rows = [row for has_id, row in titles.get(name, ()) if not (known and has_id)]
        return rows[0] if len(rows) == 1 and len(name) > MIN_TITLE_IDENTITY_LENGTH else {}
    return find


def _first(text, limit=260):
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = max(text.rfind(mark, 0, limit) for mark in (". ", "; "))
    return text[:cut + 1] if cut > 80 else text[:text.rfind(" ", 0, limit)] + " …"


def _day(value):
    try:
        return f"{date.fromisoformat(value or ''):%-d %B %Y}"
    except ValueError:
        return value or "date unknown"


def _place(rank):
    """A rank among the reference papers, in words that need no legend."""
    return f"top {max(1, 100 - rank)}%" if rank >= 50 else "below average"


def describe(paper, reviews):
    """One public record with the three separate judgments and where each comes from."""
    row = reviews(paper)
    review, text, ranks = row.get("review") or {}, paper.get("text") or {}, paper["ranks"]
    status, read = reading(row)
    limits = [dict(source="AI note on the abstract", text=text["concern"])] if text.get("concern") else []
    first = "First full-text reader" if read else "Preliminary full-text note"
    for key, source in (("concerns", "Second full-text reader"), ("limitations", first)):
        if review.get(key):
            limits.append(dict(source=source, text=_first(review[key])))
    return dict(
        title=paper["title"], url=paper["url"] if str(paper["url"]).startswith("https://") else None,
        published=paper["published"], place=paper["place"], topic=paper["topic"],
        second=None if paper["second"] in ("none", paper["topic"]) else paper["second"],
        about=text.get("about"), reported=[text[k] for k in ("finding", "limit") if text.get(k)],
        abstract=None if text else paper["abstract"], withdrawn=paper.get("withdrawn"), earlier=bool(text.get("earlier")),
        relevance=dict(score=round(paper["score"]), fit=_place(ranks["relevance"]), novelty=_place(ranks["novelty"]),
                       ideas=_place(ranks["inspiration"]), why=text.get("why"), idea=text.get("idea"),
                       terms_only=paper["terms_only"]),
        reliability=dict(full_text=status, read=read, detail=row.get("detail") if read or review else None,
                         impression=_place(ranks["credibility"])),
        limitations=limits, field=paper.get("wildcard", {}).get("field"))


def _current(db, paper):
    """A stored list keeps what was generated then. The page leaves out an explanation withdrawn since, and
    shows the authors' sentences where an older one had a generated summary of the result."""
    kept = paper.get("text")
    row = kept and db.execute("""SELECT text,abstract FROM interest_texts_v1 JOIN interest_papers_v1 USING(paper)
                                 WHERE paper=? AND version=? AND verified=1""", (paper["paper"], interest.VERSION)).fetchone()
    stored = json.loads(row["text"]) if row else {}
    notice = interest.withdrawal(kept) or interest.withdrawal(stored)   # a list may hold only a part of the stored text
    if kept and "finding" not in kept and not notice:
        kept = interest.shown(stored | kept, row["abstract"]) if row else None
    if kept and not notice:
        return paper | dict(text=kept)
    row = db.execute("SELECT abstract FROM interest_papers_v1 WHERE paper=?", (paper["paper"],)).fetchone()
    return paper | dict(text=None, abstract=authors.opening(row["abstract"]) if row else paper.get("abstract", ""), withdrawn=notice)


def _strings(value):
    if isinstance(value, dict):
        value = list(value.values())
    return [s for item in value for s in _strings(item)] if isinstance(value, list) else [value] if isinstance(value, str) else []


def collect(root, today=None):
    path = root / STATE_PATHS[0]
    prepare(path)
    reviews, lists = _reviews(root), []
    with connect(path) as db:
        for row in db.execute("SELECT day,created,feed FROM interest_feeds_v1 ORDER BY day DESC LIMIT ?", (KEEP,)):
            papers = [describe(_current(db, p), reviews) for p in json.loads(row["feed"])["papers"]]
            lists.append(dict(day=row["day"], created=row["created"], papers=papers))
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
    days = [str(newest - timedelta(days=i)) for i in range(LISTING_DAYS)]
    return dict(version=interest.VERSION, day=lists[0]["day"], scored=scored,
                unscored=last.get("unscored", 0), dropped=last.get("dropped", 0),
                missing_days=sorted(d for d in days if not listed.get(d)), lists=lists)


def _card(paper, *, lead=False):
    def p(value, kind=""):
        return f'<p{kind}>{escape(value)}</p>' if value else ""
    fit, known = paper["relevance"], paper["reliability"]
    title = escape(paper["title"])
    title = f'<a href="{escape(paper["url"], quote=True)}">{title}</a>' if paper["url"] else title
    topic = paper["field"] if paper["place"] == "wildcard" else " · ".join(filter(None, (paper["topic"], paper["second"])))
    gone = paper["withdrawn"]
    about = f'<div class="about"><h3>What it is about <span>AI description</span></h3>{p(paper["about"])}</div>' if paper["about"] else ""
    if paper["reported"]:
        words = "<p class=\"note\">The abstract adds elsewhere:</p>".join(f"<blockquote>{escape(x)}</blockquote>" for x in paper["reported"])
        heading, note = "What the authors report", p(
            "The AI text on this card was written before 28 December 2026, when it could still restate a result. "
            "Rely on the quoted sentences." if paper["earlier"] else "", ' class="note"')
    else:
        words = f'<blockquote>{escape(paper["abstract"])}</blockquote>'
        heading = "How the authors begin"
        note = p(f'The generated explanation was withdrawn on {_day(gone["day"])}: {gone["reason"]}' if gone else
                 "No generated text has passed the check against the abstract.", ' class="note"')
    terms = '<p class="flag">The abstract leans on fashionable terms and says little about what was done.</p>' if fit["terms_only"] else ""
    review = escape(known["full_text"])
    if known["detail"]:
        review += f' <a href="{escape(known["detail"], quote=True)}">See the review</a>'
    limits = "".join(f'<p><b>{escape(x["source"])}:</b> {escape(x["text"])}</p>' for x in paper["limitations"])
    why = "Why it might matter to you <span>AI</span>" if fit["why"] else "Reading relevance"
    idea = f'<div><dt>Research idea to try <span>AI</span></dt><dd>{p(fit["idea"])}</dd></div>' if fit["idea"] else ""
    return f"""<article{' class="lead"' if lead else ''}>
<p class="meta">{escape(topic)} · {escape(_day(paper["published"]))} · reading relevance {fit["score"]}/100</p>
<h2>{title}</h2>
{about}
<div class="reported"><h3>{heading} <span>quoted from the abstract</span></h3>{words}{note}</div>
<dl>
<div><dt>{why}</dt><dd>{p(fit["why"])}
<p class="note">Topic fit {fit["fit"]} · novelty {fit["novelty"]} · reusable ideas {fit["ideas"]}</p>{terms}</dd></div>
{idea}
<div><dt>Methodological limitations</dt><dd>{limits or "<p>No limitation has been confirmed yet. That does not mean there is none.</p>"}</dd></div>
<div><dt>Independent scientific assessment</dt><dd><p>{review}</p>
<p class="note">Credibility judged from the abstract alone: {known["impression"]}. Provisional.</p></dd></div>
</dl></article>"""


def render(data, navigation):
    today, earlier = data["lists"][0], data["lists"][1:]
    groups = {k: [p for p in today["papers"] if p["place"] == k] for k in ("pick", "reserve", "wildcard")}
    day = date.fromisoformat(today["day"])
    warnings = []
    if data["missing_days"]:
        names = ", ".join(f"{d:%-d %B}" for d in map(date.fromisoformat, data["missing_days"]))
        warnings.append(f"This list is incomplete. arXiv did not return every paper submitted on {names}. "
                        "They will be considered as soon as they arrive.")
    if data["unscored"]:
        warnings.append(f"{data['unscored']} new papers have not been scored yet." + (
            f" {data['dropped']} of them have waited a week and will not be tried again." if data["dropped"] else ""))
    body = f"""<p class="warning" id="stale" data-day="{day}" hidden>This is the list for {day:%A %-d %B}. No newer list has been made yet.</p>
<script>(function(){{var e=document.getElementById("stale"),n=new Date();n.setMinutes(n.getMinutes()-n.getTimezoneOffset());e.hidden=n.toISOString().slice(0,10)<=e.dataset.day}})()</script>"""
    body += "".join(f'<p class="warning">{escape(w)}</p>' for w in warnings)
    body += "".join(_card(p, lead=i == 0) for i, p in enumerate(groups["pick"]))
    if groups["wildcard"]:
        body += '<section class="wild"><h2 class="part">Outside your interests</h2>' + "".join(
            map(_card, groups["wildcard"])) + "</section>"
    if groups["reserve"]:
        body += f'<details><summary>{len(groups["reserve"])} more worth a look</summary>' + "".join(
            map(_card, groups["reserve"])) + "</details>"
    if earlier:
        body += '<section><h2 class="part">Earlier lists</h2>' + "".join(
            f'<details><summary>{date.fromisoformat(x["day"]):%A %-d %B}</summary>' + "".join(map(_card, x["papers"]))
            + "</details>" for x in earlier) + "</section>"
    template = Template((Path(__file__).parent / "templates/today.html").read_text())
    return template.substitute(navigation=navigation, date=f"{day:%A %-d %B}", count=f"{data['scored']:,}", body=body)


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
    return dict(published=True, day=data["day"], papers=len(data["lists"][0]["papers"]))
