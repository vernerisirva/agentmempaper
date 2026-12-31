"""The fixed aggregate wire format. No free text, raw references or arbitrary group names."""

from datetime import date, timedelta
from math import isfinite

FIRST, LAST = date(2026, 12, 31), date(2027, 2, 1)
MAX_SIZE = 900_000
BANDS = {"80", "85", "90", "95"}
CAPS = {"30", "40", "45", "55", "60", "75", "100"}
POLICIES = set("ABDJ")
BASE = "n high unknown urgent second historical history85 retry topics median_days oldest_days"
PREFIX = BASE + " overlap_A unique_vs_A google_proxy_usd openrouter_proxy_usd"
FLOW = (
    "opening closing net changes_inside revision_inside ordinary recovery broad other_entry "
    "late_score score_up revision_in score_down revision_out score_lost completed_exit other_exit"
)
REACHED = (
    "budget_only reused reached not_reached paid completed promoted technical cooldown exhausted deferred resumed resumption_attempt nominated integrity_failed "
    "accessible coverage_failed acquisition_failed unknown"
)
SAME = "n high urgent due overdue explore second historical history85 outside unscored same_paid displaced older90d topics oldest"
ENUM = dict(
    status="unverified detail_gap stale_checkpoint snapshot_unavailable owner_unverified collection_unverified excluded "
    "execution_unverified unreconciled valid close_unverified invalid_evidence",
    owner="unknown absent_table missing_row duplicate one takeover rerun unfinished nonautomatic completed",
    collection="unknown absent_table missing_row duplicate one owner_mismatch malformed matched",
    execution="unknown duplicate mismatch_or_failure matched",
    settlement="unknown duplicate unverified_binding absent_table missing_row held attempt_mismatch reconciled",
    reservation_evidence="unknown refused incomplete mismatch balanced unresolved",
    interval="profile_change consecutive unavailable",
)


def require(ok):
    if not ok:
        raise ValueError("invalid private aggregate")


def number(v, limit=1_000_000):
    require(type(v) is int and 0 <= v <= limit)


def fields(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()))
    for k, v in obj.items():
        if k == "high":
            require(type(v) is list and len(v) == 4)
            for x in v:
                number(x, obj["n"])
            require(v == sorted(v, reverse=True))
        elif k in ("p50", "p90", "p95", "oldest", "median_days", "oldest_days"):
            require(
                v is None
                or (type(v) in (float, int) and isfinite(v) and 0 <= v <= 100000 and int(2 * v) == 2 * v)
            )
        elif k in ("google_proxy_usd", "openrouter_proxy_usd"):
            require(type(v) in (float, int) and isfinite(v) and 0 <= v <= 100)
        elif k == "net":
            require(type(v) is int and abs(v) <= 1_000_000)
        else:
            number(v)


def validate(rows, cutoff, generation):
    require(type(rows) is list and FIRST <= cutoff and len(rows) == (min(cutoff, LAST) - FIRST).days + 1)
    number(generation, 99_999_999)
    for i, r in enumerate(rows):
        day = FIRST + timedelta(days=i)
        required = {"schema", "day", "valid", "status"}
        optional = {
            "generation",
            "closed",
            "rotation",
            "observed",
            "nomination_proxy",
            "stock",
            "stages",
            "movement",
            "deadlines",
            "equivalent",
        } | set(ENUM)
        require(type(r) is dict and required <= set(r) <= required | optional)
        require(r["day"] == str(day) and type(r["schema"]) is int and r["schema"] == 1)
        if "generation" in r:
            require(type(r["generation"]) is int and r["generation"] == generation)
        for key, allowed in ENUM.items():
            if key in r:
                require(type(r[key]) is str and r[key] in allowed.split())
        for key in ("valid", "closed"):
            require(type(r.get(key, False)) is bool)
        require(not r.get("closed") or day < cutoff)
        require(r["valid"] == (r["status"] == "valid"))
        if r["valid"]:
            require(
                r["closed"]
                and r["owner"] == "completed"
                and r["collection"] == r["execution"] == "matched"
                and r["settlement"] == "reconciled"
                and r["reservation_evidence"] == "balanced"
                and {
                    "nomination_proxy",
                    "observed",
                    "rotation",
                    "generation",
                    "stages",
                    "stock",
                    "deadlines",
                    "equivalent",
                }
                <= set(r)
            )
        if "deadlines" in r:
            d = r["deadlines"]
            fields(d, "eligible reached paid within24 within48 late debt_completed")
            require(
                d["within24"] <= d["within48"]
                and d["within48"] + d["late"] <= d["paid"] <= d["reached"] <= d["eligible"]
            )
        if "rotation" in r:
            fields(r["rotation"], "start end")
        if "observed" in r:
            fields(r["observed"], "reached skipped paid completed promoted")
        if "nomination_proxy" in r:
            plan = r["nomination_proxy"]
            require(set(plan) == {"frame", "fallback_B", "prefixes", "reference_capacity"})
            require(type(plan["fallback_B"]) is bool and set(plan["prefixes"]) == CAPS)
            number(plan["reference_capacity"], 45)
            fields(plan["frame"], BASE)
            for block in plan["prefixes"].values():
                require(set(block) == POLICIES)
                for item in block.values():
                    fields(item, PREFIX)
        for name, columns in (
            ("stock", "stock p50 p90 p95 oldest"),
            ("stages", REACHED),
            ("movement", FLOW),
            ("equivalent", SAME),
        ):
            if name in r:
                require(set(r[name]) == (POLICIES | {"actual"} if name == "equivalent" else BANDS))
                for record in r[name].values():
                    fields(record, columns)
                    if name == "movement":
                        require(record["net"] == record["closing"] - record["opening"])

        if "movement" in r:
            require(r.get("interval") == "consecutive")
            for key, value in r["movement"].items():
                entered = sum(
                    value[n]
                    for n in (
                        "ordinary",
                        "recovery",
                        "broad",
                        "other_entry",
                        "late_score",
                        "score_up",
                        "revision_in",
                    )
                )
                left = sum(
                    value[n]
                    for n in ("score_down", "revision_out", "score_lost", "completed_exit", "other_exit")
                )
                require(value["net"] == entered - left and r["stock"][key]["stock"] == value["closing"])
        if "stages" in r:
            for key, v in r["stages"].items():
                require(v["promoted"] <= v["completed"] <= v["paid"] <= v["reached"] <= v["nominated"])
                require(v["reached"] + v["not_reached"] == r["stock"][key]["stock"])
                require(v["technical"] == v["cooldown"] + v["exhausted"])
                require(
                    v["reached"]
                    == sum(
                        v[n]
                        for n in (
                            "accessible",
                            "coverage_failed",
                            "integrity_failed",
                            "acquisition_failed",
                            "unknown",
                        )
                    )
                )
        if "equivalent" in r:
            total = r["observed"]["paid"]
            require(r["equivalent"]["actual"]["n"] == r["equivalent"]["actual"]["same_paid"] == total)
            for v in r["equivalent"].values():
                require(v["same_paid"] <= v["n"] <= total and v["same_paid"] + v["displaced"] == total)
                require(v["due"] <= v["urgent"] <= v["n"])
