"""Static, linkable leaderboard windows in the unified Paper Scout library."""
from html import escape
import json
from pathlib import Path
from string import Template

from paper_scout.leaderboard import NAMES

label_days = {"48h": 2, "7d": 7, "14d": 14}
PAGES = {"48h":("Trending now · 48 hours","leaderboard-48h.html"),
         "7d":("Top 7 days","leaderboard.html"), "14d":("Top 14 days","leaderboard-14d.html")}


def metric_text(m):
    if m["metric"] == "Discussion":
        name = NAMES[m["source"]]
        text = f'{name} · {m["posts"]} posts, {m["accounts"]} posting accounts'
        if m["source"]=="hackernews":
            return text + f', {m["likes"]} points, {m["replies"]} comments'
        return text + f', {m["likes"]} likes, {m["reposts"]} reposts, {m["replies"]} replies'
    delta = m["change"]
    growth = "baseline only" if delta is None else f"net {delta:+,}"
    if m["metric"]=="HF trending rank" and delta is not None:
        growth = f'up {-delta} places' if delta<0 else f'down {delta} places' if delta>0 else "no rank change"
    return f'{m["metric"]} · {m["value"]:,} ({growth}, {m["samples"]} observations)'


def paper_html(p):
    def link(url,label):
        return f'<a href="{escape(url,quote=True)}">{escape(label)}</a>'
    why = p["reason"]
    platforms = len(p["signals"])
    why += f' Evidence from {platforms} scoring source{"s" if platforms!=1 else ""}.'
    links = ([link(p["manuscript"],"Manuscript")] if p["manuscript"] else []) + [
        link(url,label) for label,url in p["links"].items()]
    metrics = "".join("<li>"+escape(metric_text(m))+"</li>" for m in p["metrics"])
    topics = " · ".join(p["topics"]) or "Broader AI & LLM research"
    return f'''<li class="paper"><div class="rank">{p["rank"]:02}</div><div class="paper-body">
    <div class="meta"><span>{escape(str(p["publication_date"] or "Publication date unavailable"))}</span>
    <span>{escape(p["status"])}</span></div><h2>{link(p["detail"],p["title"])}</h2>
    <p class="topics">{escape(topics)}</p><p>{escape(why)}</p><ul class="metrics">{metrics}</ul>
    <div class="links">{" · ".join(links)}</div></div><strong class="score">{p["score"]:.2f}<small>trend score</small></strong></li>'''


def write_leaderboards(root, board, nav):
    template = Template((Path(__file__).parent/"templates/leaderboard.html").read_text())
    for window,(label,filename) in PAGES.items():
        w = board["windows"][window]
        coverage = []
        for source,c in w["coverage"].items():
            period = f'{c["earliest"]} to {c["latest"]}' if c["sample_dates"] else "no observations"
            coverage.append(f'<li><b>{NAMES[source]}</b> · {c["status"]} · {c["collection_dates"]} UTC collection dates, {c["sample_dates"]} dates with matched observations ({period}). Longest collection gap {c["largest_gap_hours"]:g} hours. {escape(c["detail"])}</li>')
        h = w["history"]
        history = "" if h["complete"] else (
            f'<p class="notice"><b>Short history.</b> Observations began on {escape(str(h["first_observation"] or "no date"))}, '
            f'so this window currently reflects {h["days"]} of its {label_days[window]} days. '
            'Rankings will stabilise as the window fills.</p>')
        def page(url, age):
            return url if age == 90 else url.replace(".html", f"-age-{age}.html")
        for age in (30, 60, 90):
            view = w if age == 90 else w["publication_filters"][str(age)]
            tabs = " ".join(f'<a href="{page(url,age)}"'+(' aria-current="page"' if k==window else '')+f'>{name}</a>' for k,(name,url) in PAGES.items())
            filters = " ".join(f'<a href="{page(filename,n)}"'+(' aria-current="page"' if n==age else '')+f'>{n} days</a>' for n in (30,60,90))
            rows = "".join(paper_html(p) for p in view["papers"]) or "<li>No papers have qualifying observations in this window.</li>"
            html = template.substitute(nav=nav, tabs=tabs, filters=filters, age=age, label=label, start=w["start_utc"][:16].replace("T"," "),
                end=board["as_of_utc"][:16].replace("T"," "), eligible=view["eligible"],count=len(view["papers"]),
                rows=rows, coverage="".join(coverage), history=history)
            (root/page(filename,age)).write_text(html,encoding="utf-8")
    (root/"data").mkdir(exist_ok=True)
    (root/"data/leaderboard.json").write_text(json.dumps(board,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
