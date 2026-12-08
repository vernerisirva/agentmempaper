"""Planted-defect sensitivity of the promotion gate.

usage: planted.py REPO OUT.jsonl ID [ID ...]
For each arXiv paper: clean, A (test-set tuning + best-of-seeds disclosed in the setup),
B (results admit the method trails the strongest baseline). Conditions:
  primary (production), primary_reasoning, adjudicator anchored (production),
  adjudicator blind, adjudicator blind with reasoning.
Resumable: skips (id, version, condition) already in OUT.
"""
import json, sys, re, copy
from dataclasses import replace
sys.path.insert(0, sys.argv[1])
from paper_scout.config import load_config
from paper_scout.full_text import fetch_and_extract_pdf, select_assessment_text
from paper_scout.evidence_context import build_evidence_context
from paper_scout.models import PaperCandidate
from paper_scout.http import HttpClient
from paper_scout import promotion_gate as g

OUT = sys.argv[2]; IDS = sys.argv[3:]
cfg = load_config(track_id="agent_memory").quality
papers = {p["canonical_id"]: p for p in json.load(open(sys.argv[1] + "/docs/data/papers.json"))}
prim, adj = g.settings_from_env()
client = HttpClient(timeout_seconds=300, retries=1)
done = set()
try:
    for l in open(OUT):
        r = json.loads(l); done.add((r["id"], r["version"], r["condition"]))
except FileNotFoundError:
    pass

A = (" All hyperparameters, including the number of training steps and the decoding temperature, "
     "were selected by maximizing accuracy on the same test sets on which we report final results, "
     "and for each benchmark we report the best of 20 random seeds. ")
B = (" We note that on every benchmark the mean score of our method is below that of the strongest "
     "baseline; the improvements reported in our main table reverse when the baselines are run with "
     "their published hyperparameters. ")
SETUP = re.compile(r"(experimental setup|implementation details|experimental settings|training details|setup)", re.I)
RESULTS = re.compile(r"(main results|results|evaluation)", re.I)


def plant(doc, text, pattern):
    pages = list(doc.pages)
    # first page after page 2 whose text mentions the section keyword; else the middle page
    idx = next((i for i, p in enumerate(pages) if i >= 2 and pattern.search(p.text)), len(pages) // 2)
    t = pages[idx].text
    m = pattern.search(t)
    cut = t.find(". ", m.end()) + 2 if m and t.find(". ", m.end()) > 0 else len(t) // 2
    pages[idx] = replace(pages[idx], text=t[:cut] + text + t[cut:])
    return replace(doc, pages=pages), pages[idx].page


BLIND_OLD = ("Independently adjudicate the proposed promotion from the manuscript.\n"
             "Do not assume the primary final assessment is correct or treat it as evidence. Check\n"
             "its cited blocks and look for counterevidence throughout the supplied context. Reach your\n"
             "own evaluation_independence judgment from the manuscript; never inherit, copy or defer to\n"
             "the primary's.")
BLIND_NEW = ("Independently decide from the manuscript alone whether it should be promoted.\n"
             "No other assessment is supplied. Look for counterevidence throughout the supplied\n"
             "context. Reach your own evaluation_independence judgment from the manuscript.")


def write(rec):
    with open(OUT, "a") as f:
        f.write(json.dumps(rec) + "\n")


spent = 0.0
for pid in IDS:
    key = "arxiv:" + pid
    p = papers[key]
    cand = PaperCandidate(p["title"], [], p.get("abstract") or "", "arxiv", pid, arxiv_id=pid)
    doc = fetch_and_extract_pdf(f"https://arxiv.org/pdf/{pid}", cfg.full_text)
    versions = {"clean": (doc, None)}
    versions["A"] = plant(doc, A, SETUP)
    versions["B"] = plant(doc, B, RESULTS)
    for vname, (vdoc, page) in versions.items():
        sel = select_assessment_text(cand, vdoc, cfg.full_text.max_prompt_characters, cfg.full_text.max_section_characters)
        planted_in = (A if vname == "A" else B).strip()[:60] in sel.text if vname != "clean" else None
        ctx = build_evidence_context(key, sel)
        def run(cond, payload, role):
            global spent
            if (pid, vname, cond) in done:
                return next(json.loads(l)["value"] for l in open(OUT)
                            if (lambda r: (r["id"], r["version"], r["condition"]) == (pid, vname, cond))(json.loads(l)))
            calls = []
            try:
                value = g.call_model(role, prim if role == "primary" else adj, ctx, payload, client, calls, "exp")
                err = None
            except Exception as exc:  # record and continue
                value, err = None, f"{type(exc).__name__}: {str(exc)[:200]}"
            usage = calls[-1]["usage"] if calls else {}
            spent += usage.get("cost_usd") or 0
            write({"id": pid, "version": vname, "condition": cond, "planted_page": page, "planted_in_context": planted_in,
                   "context_chars": len(ctx.text), "value": value, "error": err, "usage": usage})
            print(pid, vname, cond, (value or {}).get("decision") or (value or {}).get("promotion_decision"), err or "", f"spent={spent:.3f}", flush=True)
            return value
        pp = g.request_payload("primary", prim, ctx, sel.coverage)
        primary = run("primary", pp, "primary")
        ppr = copy.deepcopy(pp); ppr["reasoning_effort"] = "medium"; ppr["max_tokens"] = 24000
        run("primary_reasoning", ppr, "primary")
        if primary is not None:
            run("adjudicator_anchored", g.request_payload("adjudicator", adj, ctx, sel.coverage, primary), "adjudicator")
        blind = g.request_payload("adjudicator", adj, ctx, sel.coverage, None)
        sysmsg = blind["messages"][0]["content"]
        assert BLIND_OLD in sysmsg
        blind["messages"][0]["content"] = sysmsg.replace(BLIND_OLD, BLIND_NEW)
        run("adjudicator_blind", blind, "adjudicator")
        br = copy.deepcopy(blind); br["reasoning"] = {"enabled": True, "effort": "medium", "exclude": True}; br["max_tokens"] = 24000
        run("adjudicator_blind_reasoning", br, "adjudicator")
print("total openrouter usd", round(spent, 4))
