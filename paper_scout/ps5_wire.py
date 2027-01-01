"""Strict, dependency-free PS5-v1 report contract shared by sender and owner reader."""
from datetime import date, datetime, timedelta
import re

FIRST, START, LAST = date(2027, 1, 2), date(2027, 1, 4), date(2027, 3, 2)
REPORT = "paper-scout-ps5-v1"
VAULT = REPORT + "-bindings"
SIZE = 900_000
PRIVATE_SIZE = 12_000_000


def require(ok):
    if not ok:
        raise ValueError("unverified PS5 record")


def unique(pairs):
    require(len(dict(pairs)) == len(pairs))
    return dict(pairs)


def count(n, limit):
    require(type(n) is int and 0 <= n <= limit)
    return n


def digest(s):
    require(type(s) is str and re.fullmatch("[0-9a-f]{64}", s))


def exact(row, fields):
    require(type(row) is dict and set(row) == set(fields.split()))


def vector(v, n, limit):
    require(type(v) is list and len(v) == n)
    for x in v:
        count(x, limit)


def check_private(p, s):
    exact(p, "witness orders walk text complement")
    digest(p["witness"])
    exact(p["orders"], "A B D J H")
    for k, entries in p["orders"].items():
        require(type(entries) is list and len(entries) == s["prefixes"]["100"][k]["n"])
        for row in entries:
            require(type(row) is list and len(row) == 8)
            digest(row[0])
            digest(row[1])
            if row[2] is None:
                require(row[3] is None)
            else:
                count(row[2], 4)
                digest(row[3])
            require(all(type(v) is bool for v in row[4:7]))
            require(row[7] is None or (k == "H" and row[7] in ("oldest","underserved","history","breadth")))
        require(len({x[0] for x in entries}) == len(entries))
    require(type(p["text"]) is dict and set(p["text"]) ==
            {row[1] for entries in p["orders"].values() for row in entries})
    for value in p["text"].values():
        if value is not None:
            digest(value)
    occupied = {row[0] for entries in p["orders"].values() for row in entries[:45]}
    require(type(p["complement"]) is list)
    expected = s["population"]-len(occupied) if date.fromisoformat(s["day"]).weekday()==0 else 0
    require(len(p["complement"]) == expected)
    for row in p["complement"]:
        require(type(row) is list and len(row)==4 and row[0] not in occupied)
        occupied.add(row[0])
        digest(row[0])
        digest(row[1])
        if row[2] is not None:
            digest(row[2])
        count(row[3],3)
    require(type(p["walk"]) is list and len(p["walk"]) == s["reached"])
    for row in p["walk"]:
        require(type(row) is list and len(row) == 6)
        digest(row[0])
        digest(row[1])
        require(all(type(v) is bool for v in row[2:5]) and row[3] <= row[2])
        require(row[5] in ("accessible", "coverage_failed", "integrity_failed", "acquisition_failed", "unknown"))
    for i, key in enumerate(("paid","completed","technical"), 2):
        require(sum(x[i] for x in p["walk"]) == s[key])


def incoming(previous, day):
    if day <= START or not previous or date.fromisoformat(previous["day"]) + timedelta(days=1) != day:
        return [0, 0]
    return previous["end"]


def validate(rows):
    require(type(rows) is list and 1 <= len(rows) <= (LAST-FIRST).days+1)
    prev = None
    for r in rows:
        exact(r, """day run attempt event generation source checkout captured binding version at profile
                    start end rotation reference population fallback reached paid completed technical prefixes""")
        day = date.fromisoformat(r["day"])
        require(str(day) == r["day"] and FIRST <= day <= LAST and r["version"] == 1
                and type(r["version"]) is int and r["event"] in ("schedule","clock")
                and re.fullmatch("[1-9][0-9]{0,19}", r["run"]) and r["attempt"] == "1")
        require(count(r["generation"], 99999999) > 0)
        for k in ("source", "checkout"):
            require(re.fullmatch("[0-9a-f]{40}", r[k]))
        for k in ("binding","profile"):
            digest(r[k])
        a, b = [datetime.fromisoformat(r[k]) for k in ("at","captured")]
        require(a.utcoffset() == b.utcoffset() == timedelta() and a.date() == b.date() == day and a < b)
        require(not prev or (r["day"] > prev["day"] and r["generation"] > prev["generation"]))
        for key in ("start","end"):
            vector(r[key], 2, 9)
            require(r[key][0] < 4)
        require(r["start"] == incoming(prev, day))
        vector(r["rotation"], 2, 10000000)
        require(0 <= r["rotation"][1]-r["rotation"][0] <= count(r["reference"],45))
        require(type(r["fallback"]) is bool and count(r["population"], 1000000) > 0)
        require(count(r["completed"],300) <= count(r["paid"],300) <= count(r["reached"],1800))
        require(r["paid"] > 0 and count(r["technical"],1800) <= r["reached"])
        caps = {30,40,45,55,60,75,100,r["reference"]} | {v for v in [r["paid"],r["reached"]] if v <= 100}
        exact(r["prefixes"], " ".join(map(str,caps)))
        for cap in sorted(caps):
            arms = r["prefixes"][str(cap)]
            exact(arms,"A B D J H")
            for arm, x in arms.items():
                exact(x,"n high mandatory history unknown topics shared_d shared_paid swaps")
                n = count(x["n"],min(cap,r["population"]))
                for k,v in x.items():
                    if k != "high":
                        count(v,n)
                vector(x["high"],4,n)
                require(x["high"] == sorted(x["high"], reverse=True) and
                        x["high"][0]+x["unknown"] <= n and x["topics"]+x["unknown"] <= n and
                        x["shared_paid"] <= r["paid"] and (arm=="H" or not x["swaps"]))
            d,h = arms["D"], arms["H"]
            require(d["n"] == d["shared_d"] == h["n"] == h["shared_d"]+h["swaps"]
                    and d["mandatory"] == h["mandatory"])
            if r["fallback"]:
                require(arms["B"] == arms["A"])
        ref = r["prefixes"][str(r["reference"])]["H"]
        credit = r["start"][1]+ref["n"]-ref["mandatory"]
        require(ref["swaps"] <= credit//10 and r["end"] ==
                [(r["start"][0]+ref["swaps"])%4,credit%10])
        prev = r
    require(len({x["run"] for x in rows}) == len(rows))


def continuity(rows, through):
    """Report gaps and breaks without silently splicing new segments or counting partial days."""
    if rows:
        validate(rows)
    lookup = {date.fromisoformat(x["day"]):x for x in rows}
    previous = None
    clean = True
    result = {}
    day = FIRST
    while day <= min(through,LAST):
        x = lookup.get(day)
        if day == START:
            clean = True
        status = "missing" if not x else "matched"
        if x and previous and (x["rotation"][0] != previous["rotation"][1] or
                               x["profile"] != previous["profile"]):
            status = "break"
        clean &= status == "matched"
        result[str(day)] = status if status != "matched" or clean else "after_gap"
        previous = x
        day += timedelta(days=1)
    return result
