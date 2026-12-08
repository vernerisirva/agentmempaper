import json, collections, sys
sys.path.insert(0, sys.argv[1])
from paper_scout.promotion_protocol import agreement
R = collections.defaultdict(dict)
for l in open(sys.argv[2]):
    r = json.loads(l); R[(r["id"], r["version"])][r["condition"]] = r
def dec(v, role):
    if v is None: return None
    return v["decision"] if role == "p" else v["promotion_decision"]
rows = []
for (pid, ver), c in sorted(R.items()):
    p = (c.get("primary") or {}).get("value"); pr = (c.get("primary_reasoning") or {}).get("value")
    out = {"id": pid, "ver": ver, "planted": (c.get("primary") or {}).get("planted_in_context")}
    out["primary"] = dec(p, "p"); out["primary_r"] = dec(pr, "p")
    for k in ("adjudicator_anchored", "adjudicator_blind", "adjudicator_blind_reasoning"):
        a = (c.get(k) or {}).get("value"); out[k] = dec(a, "a")
        out["gate_" + k] = None if (p is None or a is None) else ("pass" if agreement(p, a) else "uncertain")
    a = (c.get("adjudicator_blind_reasoning") or {}).get("value")
    out["gate_both_reasoning"] = None if (pr is None or a is None) else ("pass" if agreement(pr, a) else "uncertain")
    rows.append(out)
cols = ["primary", "primary_r", "adjudicator_anchored", "adjudicator_blind", "adjudicator_blind_reasoning",
        "gate_adjudicator_anchored", "gate_adjudicator_blind", "gate_adjudicator_blind_reasoning", "gate_both_reasoning"]
print("cell = passes / judged   (clean: higher is better; defects A,B: lower is better)")
for ver in ("clean", "A", "B"):
    sub = [r for r in rows if r["ver"] == ver]
    print(ver, len(sub), "planted-in-context:", sum(bool(r["planted"]) for r in sub) if ver != "clean" else "-")
    for k in cols:
        vals = [r[k] for r in sub if r[k] is not None]
        print(f"   {k:34s} {sum(v=='pass' for v in vals)}/{len(vals)}")
print()
for r in rows: print(r["id"], r["ver"], " ".join(f"{k[:14]}={str(r[k])[:4]}" for k in cols))
