"""Bounded public observations. No inference, credentials, or requests to user-supplied hosts."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
import json
import re
from urllib.parse import urlsplit, unquote
from xml.etree.ElementTree import ParseError

from paper_scout.deduplication import normalize_text
from paper_scout.fetchers.arxiv import parse_arxiv_feed
from paper_scout.fetchers.huggingface import DailyPapers
from paper_scout.fetchers.openalex import OpenAlexFetcher
from paper_scout.http import HttpClient, HttpRequestError
from paper_scout.research import SemanticScreen
from paper_scout.state import PaperStore
from paper_scout.trending import measurements, record

ARXIV = r"\d{4}\.\d{4,5}"
DOI = r"10\.\d{4,9}/[-._;()/:a-z0-9]+"
REPO = r"[a-z0-9][a-z0-9-]{0,38}/[a-z0-9._-]{1,100}"
BSKY = "https://public.api.bsky.app/xrpc/app.bsky.feed."
FEEDS = ("at://did:plc:bpuq5cgmyvssgi3iwsyvd4gn/app.bsky.feed.generator/arxiv-feed",
         "at://did:plc:nlvjelw3dy3pddq7qoglleko/app.bsky.feed.generator/ai-feed")
ERRORS = (HttpRequestError, ValueError, TypeError, KeyError, ParseError)

# The daily table still serves the regular feed. Preserve its timestamps, including
# intraday updates, for strict rolling-window comparisons on the leaderboard.
SCHEMA = """
CREATE TABLE IF NOT EXISTS attention_samples(
 canonical_key TEXT, signal TEXT, observed_at TEXT, value INTEGER NOT NULL,
 PRIMARY KEY(canonical_key, signal, observed_at));
CREATE TRIGGER IF NOT EXISTS attention_insert AFTER INSERT ON popularity BEGIN
 INSERT OR REPLACE INTO attention_samples VALUES(NEW.canonical_key,NEW.signal,NEW.observed_at,NEW.value);
END;
CREATE TRIGGER IF NOT EXISTS attention_update AFTER UPDATE ON popularity BEGIN
 INSERT OR REPLACE INTO attention_samples VALUES(NEW.canonical_key,NEW.signal,NEW.observed_at,NEW.value);
END;
CREATE TABLE IF NOT EXISTS attention_posts(
 source TEXT, item TEXT, observed_at TEXT, canonical_key TEXT NOT NULL, created_at TEXT NOT NULL,
 actor TEXT NOT NULL, likes INTEGER, reposts INTEGER, replies INTEGER,
 PRIMARY KEY(source,item,observed_at));
CREATE TABLE IF NOT EXISTS attention_runs(
 source TEXT, observed_at TEXT, status TEXT, items INTEGER, detail TEXT,
 PRIMARY KEY(source,observed_at));
CREATE TABLE IF NOT EXISTS attention_shared_repos(repo TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS attention_repos(
 canonical_key TEXT, repo TEXT, verified_at TEXT, PRIMARY KEY(canonical_key,repo));
"""


def instant(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("missing timezone")
    return dt.astimezone(UTC)


def reference(url):
    """Match whole manuscript URLs only. Normalize versions and the arXiv DOI alias."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return None
    if parts.scheme not in {"https", "http"} or parts.username or parts.password:
        return None
    path = unquote(parts.path).rstrip("/")
    host = parts.netloc.lower()
    if host in {"arxiv.org", "www.arxiv.org", "export.arxiv.org", "huggingface.co"}:
        prefix = "papers" if host == "huggingface.co" else "(?:abs|pdf|html)"
        match = re.fullmatch(rf"/{prefix}/({ARXIV})(?:v\d+)?(?:\.pdf)?", path, re.I)
        return "arxiv:" + match[1] if match else None
    if host in {"doi.org", "dx.doi.org"} and re.fullmatch(DOI, path[1:], re.I):
        doi = path[1:].lower()
        match = re.fullmatch(rf"10\.48550/arxiv\.({ARXIV})(?:v\d+)?", doi)
        return "arxiv:" + match[1] if match else "doi:" + doi
    return None


def marked_links(text):
    # An explicit identifier outside a URL is also usable. Ignore naked numbers
    # and remove URL tokens so an untrusted host cannot masquerade as an ID.
    plain = re.sub(r"https?://\S+", " ", text, flags=re.I)
    links = ["https://arxiv.org/abs/"+m for m in re.findall(rf"\barxiv:\s*({ARXIV})(?:v\d+)?\b", plain, re.I)]
    links.extend("https://doi.org/"+m.rstrip(".,;") for m in re.findall(rf"\bdoi:\s*({DOI})", plain, re.I))
    return links


def number(value):
    return min(value, 2**31 - 1) if type(value) is int and value >= 0 else None


@dataclass(frozen=True)
class Post:
    source: str
    item: str
    actor: str
    created: str
    links: tuple
    title: str
    likes: int | None
    reposts: int | None
    replies: int | None


def hn_posts(rows):
    for row in rows:
        item, actor = str(row.get("objectID", "")), row.get("author")
        if item.isdigit() and isinstance(actor, str) and actor and row.get("url"):
            yield Post("hackernews", item, actor, row.get("created_at"), (row["url"], *marked_links(row.get("title") or "")),
                       row.get("title") or "", number(row.get("points")), None, number(row.get("num_comments")))


def sky_posts(rows):
    for row in rows:
        post = row.get("post") or {}
        uri = post.get("uri", "")
        m = re.fullmatch(r"at://(did:plc:[a-z2-7]{24}|did:web:[A-Za-z0-9.-]+)/app\.bsky\.feed\.post/([a-zA-Z0-9._~-]+)", uri)
        record = post.get("record") or {}
        if not m or post.get("author", {}).get("did") != m[1]:
            continue
        links = [f["uri"] for facet in record.get("facets", []) for f in facet.get("features", [])
                 if isinstance(f.get("uri"), str)]
        embed = post.get("embed") or {}
        ext = (embed.get("media") or embed).get("external") or {}
        if isinstance(ext.get("uri"), str):
            links.append(ext["uri"])
        body = record.get("text") or ""
        links.extend(marked_links(body))
        links.extend(re.findall(r"https?://[^\s<>]+", body))
        yield Post("bluesky", uri, m[1], record.get("createdAt"), tuple(links),
                   body.partition("\n")[0], number(post.get("likeCount")), number(post.get("repostCount")),
                   number(post.get("replyCount")))


def repo_name(value):
    m = re.fullmatch(rf"https://github\.com/({REPO})/?", value or "", re.I)
    return m[1].lower() if m and all(p not in {".", ".."} for p in m[1].split("/")) else None


def repository_confirms(readme, arxiv, title):
    # Both directions are required: HF associates this repository with the paper,
    # and the repository's introduction identifies the same manuscript.
    intro = readme[:6000]
    intro = re.split(r"(?im)^#{1,4}\s+(?:related work|publications|references|bibliography)\b", intro)[0]
    refs = {ref for url in re.findall(r"https?://[^\s)\]>\"']+", intro) if (ref := reference(url))}
    if refs:
        return refs == {"arxiv:" + arxiv}
    title = normalize_text(title)
    return len(title.split()) >= 8 and f" {title} " in " " + normalize_text(intro) + " "


def collect_attention(path, *, observed=None, http=None, screen=None):
    now = observed or datetime.now(UTC)
    stamp = now.isoformat()
    since = now - timedelta(days=14)
    http = http or HttpClient(timeout_seconds=12, retries=1, min_interval_seconds=.15)
    screen = screen or SemanticScreen()
    store = PaperStore(path)
    stats = {}
    seen_posts = {}
    repo_candidates = defaultdict(dict)
    associated_ids = defaultdict(set)
    counts = Counter()

    def fetch(url, **params):
        return json.loads(http.get_text(url, params=params))

    def status(source, n, detail, errors=0, successes=1):
        state = "unavailable" if not successes else "partial" if errors else "sampled"
        stats[source] = dict(status=state, items=n, detail=detail)
        with store._connect() as db:
            db.execute("INSERT OR REPLACE INTO attention_runs VALUES(?,?,?,?,?)", (source, stamp, state, n, detail))

    def admit(paper):
        match = screen.classify(paper)
        if match.decision != "relevant" and not screen.broad_ai(paper):
            return None
        existing = store.existing_key(paper)
        if existing and match.decision == "relevant":
            store.upsert_paper(store.candidate_by_key(existing), match)
        key = existing or store.upsert_paper(paper, match if match.decision == "relevant" else replace(match, decision="maybe"))
        with store._connect() as db:
            db.execute("UPDATE papers SET broad_ai=1 WHERE canonical_key=?", (key,))
        return key

    with store._connect() as db:
        db.executescript(SCHEMA)
        db.execute("""INSERT OR IGNORE INTO attention_samples SELECT canonical_key,signal,observed_at,value
                      FROM popularity WHERE day >= ?""", ((since-timedelta(days=1)).date().isoformat(),))
        for table in ("attention_posts", "attention_samples", "attention_runs"):
            db.execute(f"DELETE FROM {table} WHERE observed_at < ?", ((now-timedelta(days=45)).isoformat(),))

    try:
        _, papers = DailyPapers(http).listing({"sort": "trending", "limit": 100}, date.min, now.date())
        for paper in papers:
            repo = repo_name(paper.raw.get("github_repo"))
            if repo:
                associated_ids[repo].add(paper.arxiv_id)
            key = admit(paper)
            if not key:
                continue
            with store._connect() as db:
                record(db, key, stamp, measurements(paper))
            if repo:
                repo_candidates[repo][key] = paper
            counts["hf"] += 1
        status("huggingface", counts["hf"], f"Global trending list, {len(papers)} returned; daily listing snapshots also contribute.")
    except ERRORS:
        status("huggingface", counts["hf"], "Global trending list unavailable; retained snapshots may contribute.", successes=0)

    # Read bounded recent submissions as well as highly discussed stories in the window.
    for source in ("hackernews", "bluesky"):
        errors = successes = 0
        if source == "hackernews":
            routes = [("https://hn.algolia.com/api/v1/" + method,
                       dict(tags="story", restrictSearchableAttributes="url", query=domain, hitsPerPage=100,
                            numericFilters=f"created_at_i>{int(since.timestamp())}"))
                      for domain in ("arxiv.org", "doi.org", "huggingface.co/papers") for method in ("search", "search_by_date")]
        else:
            routes = [(BSKY+"getFeed", dict(feed=feed, limit=100)) for feed in FEEDS]
        for url, params in routes:
            try:
                payload = fetch(url, **params)
                batch = hn_posts(payload["hits"]) if source == "hackernews" else sky_posts(payload["feed"])
                for post in batch:
                    try:
                        when = instant(post.created)
                    except (TypeError, ValueError):
                        continue
                    if since <= when <= now:
                        seen_posts[source, post.item] = post
                successes += 1
            except ERRORS:
                errors += 1
        amount = sum(s == source for s, _ in seen_posts)
        status(source, amount, f"{successes}/{len(routes)} public queries succeeded; {amount} distinct recent posts sampled.", errors, successes)

    with store._connect() as db:
        known = {}
        titles = defaultdict(set)
        for key, title, arxiv, doi in db.execute("SELECT canonical_key,title,arxiv_id,doi FROM papers"):
            for ref in (key, reference("https://arxiv.org/abs/"+(arxiv or "")), reference("https://doi.org/"+(doi or ""))):
                if ref:
                    known[ref] = key
            title = normalize_text(title)
            if len(title.split()) >= 8 and len(title) >= 55:
                titles[title].add(key)

    by_ref = defaultdict(list)
    for post in seen_posts.values():
        refs = {ref for link in post.links if (ref := reference(link))}
        if not refs:
            # Use only an exact, distinctive, unambiguous full title. Never use a
            # fuzzy substring, or override conflicting linked manuscript identities.
            refs = titles.get(normalize_text(post.title), set())
        if len(refs) == 1:
            by_ref[next(iter(refs))].append(post)

    def attention(ref):
        return max((p.likes or 0) + (p.replies or 0) + (p.reposts or 0) for p in by_ref[ref])

    unknown = sorted(by_ref.keys()-known.keys(), key=lambda k:(-attention(k), k))
    ids = [r[6:] for r in unknown if r.startswith("arxiv:")][:60]
    resolved = {}
    for start in range(0, len(ids), 20):
        batch = ids[start:start+20]
        try:
            xml = http.get_text("https://export.arxiv.org/api/query", params={"id_list": ",".join(batch), "max_results":len(batch)})
            for paper in parse_arxiv_feed(xml):
                if paper.arxiv_id in batch:
                    resolved["arxiv:"+paper.arxiv_id] = paper
        except ERRORS:
            counts["lookup_errors"] += 1
    for ref in [r for r in unknown if r.startswith("doi:")][:5]:
        try:
            paper = OpenAlexFetcher(http).fetch_by_doi(ref[4:])
            if paper and paper.doi == ref[4:]:
                resolved[ref] = paper
        except ERRORS:
            counts["lookup_errors"] += 1

    for ref, posts in by_ref.items():
        old = known.get(ref)
        paper = store.candidate_by_key(old) if old else resolved.get(ref)
        new_paper = bool(paper and not store.existing_key(paper))
        if not paper or not (key := admit(paper)):
            continue
        counts["new_from_discussions"] += int(new_paper)
        with store._connect() as db:
            for post in posts:
                actor = sha256((post.source + ":" + post.actor).encode()).hexdigest()[:24]
                db.execute("INSERT OR REPLACE INTO attention_posts VALUES(?,?,?,?,?,?,?,?,?)",
                           (post.source, post.item, stamp, key, instant(post.created).isoformat(), actor,
                            post.likes, post.reposts, post.replies))
                counts[post.source+"_matched"] += 1
    for source in ("hackernews", "bluesky"):
        prev = stats[source]
        matched = counts[source+"_matched"]
        detail = prev["detail"] + f" {matched} matched in-scope posts. Metadata lookup limit 60 arXiv and 5 DOI records across sources."
        status(source, matched, detail, counts["lookup_errors"] or prev["status"]=="partial", int(prev["status"]!="unavailable"))

    # Sample a stable, bounded set. Shared toolkits, forks and unconfirmed mappings
    # cannot attribute stars to one paper. Never sum stars across repositories.
    successes = errors = verified = 0
    with store._connect() as db:
        prior = {repo:(key, checked) for key,repo,checked in db.execute("SELECT * FROM attention_repos")}
        for repo,ids in associated_ids.items():
            previous = prior.get(repo)
            old_paper = store.candidate_by_key(previous[0]) if previous else None
            if len(ids)>1 or (old_paper and old_paper.arxiv_id and old_paper.arxiv_id not in ids):
                db.execute("INSERT OR IGNORE INTO attention_shared_repos VALUES(?)",(repo,))
        shared = {r[0] for r in db.execute("SELECT repo FROM attention_shared_repos")}
    # Revisit a rotating slice of verified projects even after the HF listing changes.
    # This allows a previously discovered repository to re-emerge on star growth.
    returning = sorted(set(prior).difference(repo_candidates, shared))
    if returning:
        offset = (now.date().toordinal()*5) % len(returning)
        returning = (returning[offset:]+returning[:offset])[:5]
    checks = [(r,m) for r,m in repo_candidates.items() if r not in shared][:20-len(returning)]
    for repo in returning:
        key, _ = prior[repo]
        paper = store.candidate_by_key(key)
        if paper and paper.arxiv_id:
            checks.append((repo,{key:paper}))
    for repo, mapping in checks:
        if len(mapping) != 1:
            continue
        key, paper = next(iter(mapping.items()))
        try:
            info = fetch("https://api.github.com/repos/"+repo)
            successes += 1
            stars = number(info.get("stargazers_count"))
            if info.get("fork") or info.get("full_name","").lower()!=repo or stars is None:
                continue
            previous = prior.get(repo)
            if previous and previous[0]!=key:
                continue
            if not previous or instant(previous[1]) < now-timedelta(days=14):
                readme = http.get_text("https://api.github.com/repos/"+repo+"/readme",
                                       headers={"Accept":"application/vnd.github.raw+json"})
                if not repository_confirms(readme, paper.arxiv_id, paper.title):
                    continue
                with store._connect() as db:
                    db.execute("INSERT OR REPLACE INTO attention_repos VALUES(?,?,?)",(key,repo,stamp))
            with store._connect() as db:
                db.execute("INSERT OR REPLACE INTO attention_samples VALUES(?,?,?,?)",
                           (key,"github_stars/"+repo,stamp,stars))
            verified += 1
        except ERRORS as exc:
            errors += 1
            if isinstance(exc,HttpRequestError) and exc.status_code in {403,429}:
                break
    status("github", verified, f"{verified} verified repository totals; up to 20 public repository checks.", errors, successes)
    return {"sources":stats, "new_from_discussions":counts["new_from_discussions"], "lookup_errors":counts["lookup_errors"]}
