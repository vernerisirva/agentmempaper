"""Static "Most cited" pages in the unified Paper Scout library, one per ranking view."""
from html import escape
import json
from pathlib import Path
from string import Template

from paper_scout.citations import BROADER, SORTS
from paper_scout.research import settings

LABELS = {**SORTS, "year": "Citations this year", "frozen": "Year-end citations"}


def page_name(key, current):
    return "most-cited.html" if key == str(current) else f"most-cited-{key}.html"


def number(value):
    return "unavailable" if value is None else f"{value:,}"


def paper_html(p, year, kind):
    def link(url, label):
        return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'
    title_url = p.get("detail") or p.get("manuscript") or p["source"]
    links = []
    if p.get("manuscript"):
        links.append(link(p["manuscript"], "Manuscript"))
    links.append(link(p["source"], "OpenAlex citation record"))
    if p.get("detail"):
        links.append(link(p["detail"], "Paper Scout card"))
    metrics = []
    if kind == "frozen":
        metrics.append(f'{p["year_end_total"]:,} citations at the year-end reading of {p["year_end_on"]}')
        if p.get("total") is not None:
            metrics.append(f'{p["total"]:,} citations now (lifetime count, still updating)')
    else:
        metrics.append(f'{p["total"]:,} citations in OpenAlex on {p["observed_on"]}')
    if p.get("total") is not None:
        metrics.append(f'{p["growth"]:+,} since the weekly reading of {p["growth_since"]}' if p.get("growth") is not None
                       else f'Growth not yet measured: first weekly reading {p["first_observed"]}')
        metrics.append(f'{p["per_month"]:,} citations per month since publication')
        metrics.append(f'{number(p.get("this_year"))} from works published in {year}')
    if p.get("versions"):
        metrics.append(f'OpenAlex lists {len(p["versions"]) + 1} versions of this manuscript; the most-cited version is '
                       'counted and the others are not added (' + ", ".join(f'{v["total"]:,}' for v in p["versions"]) + ")")
    categories = " · ".join(p["categories"]) or BROADER
    # An empty attribute marks a missing value; a count can legitimately fall between readings.
    data = {"total": p.get("total"), "growth": p.get("growth"), "rate": p.get("per_month"), "year": p.get("this_year"),
            "frozen": -p["frozen_rank"] if p.get("frozen_rank") else None, "yearend": p.get("year_end_total")}
    attributes = " ".join(f'data-{k}="{"" if v is None else v}"' for k, v in data.items())
    published = p.get("published") or "Publication date unavailable"
    return f'''<li class="paper" {attributes} data-topics="{escape("|".join(p["categories"]), quote=True)}"><div class="rank">00</div><div class="paper-body">
    <div class="meta"><span>Published {escape(published)}</span><span>{escape(p.get("status") or "")}</span></div>
    <h2>{link(title_url, p["title"])}</h2><p class="topics">{escape(categories)}</p>
    <ul class="metrics">{"".join("<li>" + escape(m) + "</li>" for m in metrics)}</ul>
    <div class="links">{" · ".join(links)}</div></div><strong class="score"><span class="value"></span><small></small></strong></li>'''


def coverage_html(board, view):
    c = board["coverage"]
    if not c.get("collected"):
        return "<li>Citation collection has not run yet. The first weekly collection creates the baseline.</li>"
    run = c["last_run"]
    failed = f' It stopped early ({escape(run["error"])}); earlier readings remain in use.' if run.get("error") else ""
    scopes = ", ".join(f"{k} ({v})" for k, v in c["scopes_collected"].items()) or "none"
    items = [
        f'<b>Source</b> · OpenAlex only, a free open scholarly index. Counts from other providers, such as Semantic Scholar or Google Scholar, differ and are never added.',
        f'<b>Collection</b> · {c["runs"]} weekly run(s); the first reading was {c["first_observation"]} and the latest {c["latest_observation"]}. '
        f'The last run, {run["observed_at"][:16].replace("T", " ")} UTC, was {run["status"]}: {run["requests"]} OpenAlex requests, '
        f'{run.get("snapshots", 0)} counts read, {len(run.get("admitted", []))} new papers added to the assessment queue.{failed}',
        f'<b>Discovery</b> · Citation-ranked OpenAlex queries per category and per publication year, plus the most cited Artificial Intelligence works. '
        f'Scopes last collected: {escape(scopes)}. Papers outside these queries are not ranked even when highly cited.',
        f'<b>Scope</b> · {c["papers"]:,} papers from {c["tracked_works"]:,} OpenAlex records pass the Paper Scout topic classifier '
        f'(Computer Science only; computer vision only for core agentic topics). {c["title_only"]:,} were screened on the title alone because OpenAlex has no abstract.',
        f'<b>Versions</b> · {c["merged_versions"]:,} additional records were merged as versions of the same manuscript (shared arXiv id or DOI, '
        'or the same title and first author). The most-cited version is counted; counts are never added.',
        f'<b>Growth</b> · Measured only between two weekly readings at least six days apart; {c["with_growth"]:,} papers have one. '
        'No earlier counts are reconstructed.',
        '<b>Categories</b> · Assigned by the Paper Scout topic classifier, which was trained on recent arXiv abstracts. '
        'It is less reliable for older papers, whose categories may be imprecise.',
        '<b>Citations this year</b> · OpenAlex counts citing works by their publication year, not by the date a citation was indexed.',
        '<b>Original date</b> · The earliest of the OpenAlex publication date and the arXiv submission month. A paper whose citing works include '
        'earlier years than its own is treated as an earlier manuscript and left out of that year.',
    ]
    if view.get("excluded_earlier_versions"):
        items.append(f'{view["excluded_earlier_versions"]} papers indexed under {board["current_year"]} were left out because their citations show an earlier version.')
    if view.get("missing"):
        items.append(f'{view["missing"]} older papers lack yearly citation data and are not ranked in this view.')
    return "".join(f"<li>{item}</li>" for item in items)


def write_citation_pages(root, board, nav):
    template = Template((Path(__file__).parent / "templates/citations.html").read_text())
    year = board["current_year"]
    views = board["views"]
    for old in root.glob("most-cited*.html"):
        old.unlink()
    for key, label in ((str(year), f"Published in {year}"), ("classics", "All-time classics"),
                       ("cited-this-year", f"Older papers most cited in {year}")):
        views.setdefault(key, dict(label=label, kind="observed", eligible=0, sorts=["total"], papers=[], note=""))
    years = [k for k in views if k.isdigit()]
    for key, view in views.items():
        name = page_name(key, year)
        tabs = " ".join(f'<a href="{page_name(k, year)}"' + (' aria-current="page"' if k == key else "")
                        + f'>{escape(label)}</a>' for k, label in ((str(year), f"Published in {year}"), ("classics", "All-time classics"),
                                                                   ("cited-this-year", f"Older papers cited in {year}")))
        selector = " ".join(f'<a href="{page_name(y, year)}"' + (' aria-current="page"' if y == key else "") + f">{y}</a>" for y in years)
        kind = view["kind"]
        if kind == "frozen":
            notice = (f'<p class="notice"><b>Historical observation.</b> Ranked by the citation counts read on {view["snapshot_on"]}, '
                      f'the last weekly reading of {key}. Lifetime counts continue to update and are shown alongside.</p>')
        elif kind == "retrospective":
            notice = (f'<p class="notice"><b>Retrospective ranking.</b> Paper Scout was not collecting citations in {key}. '
                      f'This ranking uses the current lifetime counts, not counts as they stood at the end of {key}.</p>')
        elif key == str(year):
            notice = (f'<p class="notice"><b>Year in progress.</b> Only papers first published in {year} qualify. The ranking is '
                      f'preserved from its year-end reading when {year} ends, and the {year + 1} ranking begins.</p>')
        else:
            notice = ""
        options = "".join(f'<option value="{escape(t, quote=True)}">{escape(t)}</option>' for t in [*settings()["topics"], BROADER])
        sorts = "".join(f'<option value="{s}">{escape(LABELS[s])}</option>' for s in view["sorts"])
        rows = "".join(paper_html(p, year, kind) for p in view["papers"]) or "<li>No papers qualify yet.</li>"
        if not view["papers"] and str(year - 1) in views and key in (str(year), "cited-this-year"):
            rows = (f'<li>The {year} ranking has just begun, and no paper qualifies yet. '
                    f'<a href="{page_name(str(year - 1), year)}">See the ranking for {year - 1}.</a></li>')
        html = template.substitute(nav=nav, tabs=tabs, selector=selector, label=escape(view["label"]), eligible=f'{view["eligible"]:,}',
                                   options=options, sorts=sorts, default_sort=view["sorts"][0], rows=rows, notice=notice,
                                   coverage=coverage_html(board, view), display=view.get("display", 50), as_of=board.get("as_of_utc") or "no reading yet",
                                   labels=escape(json.dumps(LABELS), quote=True),
                                   counts=escape(json.dumps({"": view["eligible"], **view.get("category_counts", {})}), quote=True))
        (root / name).write_text(html, encoding="utf-8")
    (root / "data").mkdir(exist_ok=True)
    (root / "data/citations.json").write_text(json.dumps(board, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
