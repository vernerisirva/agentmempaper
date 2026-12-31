"""Private, read-only timing sensitivity on a fixed sequence of observed sends.

A wave is a prefix fitting the remaining hold. Wait for every member to
settle before starting the next wave. Never add, accelerate or reprice a
request. No predictions for calls which production never admitted.
"""
from collections import Counter
from dataclasses import dataclass, replace

from paper_scout import history_measurement as hm

US = 1_000_000
HISTORY = ("historical", "recovered")
FIELDS = frozenset("""requests saved peak busy_peak_nano exposure_peak_nano duration_ms
    concurrent_starts alone_fits_after_wait waves budget_barriers eligible retry_room
    retry_waiting_money other_overlap starts_at_risk""".split())


@dataclass(frozen=True)
class Call:
    start: int
    end: int
    maximum: int
    paid: int
    saved: int
    group: tuple
    retry: bool
    eligible: bool


def _check(test):
    if not test:
        raise ValueError


def _replay(calls, width, hold):
    # Serial probe. Size/lane/tier transitions and retries start new waves.
    # A retry cannot be linked by a ticket alone. Conservatively wait 20s
    # after *every* prior retryable first response before replaying one.
    waves = barriers = spent = next_start = retry_ready = 0
    out = []
    i = 0
    while i < len(calls):
        active = []
        free = hold - spent
        for c in calls[i:i + width]:
            if active and (not i or c.retry or calls[i].retry or c.group != calls[i].group):
                break
            if c.maximum > free:
                barriers += 1
                break
            start = max(c.start, next_start, retry_ready if c.retry else 0)
            active.append(replace(c, start=start, end=start+c.end-c.start))
            free -= c.maximum
        _check(active)
        for c in active:
            if c.eligible:
                retry_ready = max(retry_ready, c.end+20*US)
        spent += sum(c.paid for c in active)
        next_start = max(c.end for c in active)
        waves += 1
        i += len(active)
        out.extend(active)
    return out, waves, barriers


def _used(calls, t):
    return sum(c.maximum if c.end > t else c.paid for c in calls if c.start <= t)


def _metrics(calls, hold, outside, cutoff):
    result = Counter(requests=len(calls), saved=sum(c.saved for c in calls),
                     duration_ms=(max(c.end for c in calls)-calls[0].start+999)//1000)
    for i, c in enumerate(calls):
        busy = [p for p in calls[:i+1] if p.end > c.start]
        result["concurrent_starts"] += len(busy) > 1
        result["peak"] = max(result["peak"], len(busy))
        result["busy_peak_nano"] = max(result["busy_peak_nano"], sum(p.maximum for p in busy))
        result["exposure_peak_nano"] = max(result["exposure_peak_nano"], _used(calls, c.start))
        result["starts_at_risk"] += c.start >= cutoff
        result["other_overlap"] += any(a < c.end and b > c.start for a, b in outside)
        if c.eligible:
            # Independent probes, never additive. Use balances after all
            # same-time settlements and BEFORE any starts at t, including
            # a replayed retry itself. Actual simultaneous order is unknown.
            result["eligible"] += 1
            t = c.end + 20*US
            earlier = [p for p in calls if p.start < t]
            free = hold - _used(earlier, t)
            if t < cutoff and free >= c.maximum:
                result["retry_room"] += 1
            elif t < cutoff:
                result["retry_waiting_money"] += 1
                if hold - sum(p.paid for p in earlier) >= c.maximum:
                    result["alone_fits_after_wait"] += 1
    _check(result["exposure_peak_nano"] <= hold and result["peak"] <= 4)
    return result


def compare(reports, events, flags, blocked):
    """Emit only fully reconciled run counters. Incomplete timing stays absent."""
    retries = Counter()
    actual, seconds_sent, permitted, unknown = Counter(), Counter(), Counter(), Counter()
    for run, second, eligible in flags.values():
        _check(run in reports)
        actual[run] += 1
        seconds_sent[run] += int(second)
        permitted[run] += int(eligible is True)
        unknown[run] += int(eligible is None)
    for owner, (meter, seconds, count) in reports.items():
        _check(hm.valid(meter, count) and actual[owner] == count)
        _check(seconds_sent[owner] == meter.get("second", 0))
        _check(permitted[owner] <= meter.get("eligible", 0) <= permitted[owner] + unknown[owner])
        retries.update(meter)
    out = dict(retries=dict(retries))
    if blocked or any(unknown.values()) or not flags or len(flags) > 512:
        return out
    try:
        by_run = {owner: [] for owner in reports}
        remaining = set(flags)
        for row, meta in events:
            if row["lane"] not in HISTORY:
                continue
            remaining.remove(row["ticket"])
            run, second, eligible = flags[row["ticket"]]
            _check(meta["run"] == run and not meta["keep"] and row["basis"] in ("estimated", "reserved"))
            mx = row["maximum"]
            paid = row["debit"] if row["basis"] == "estimated" else mx
            _check(0 <= paid <= mx and row["settled_us"] > row["reserved_us"])
            c = Call(row["reserved_us"], row["settled_us"], mx, paid, meta["_saved"],
                     (row["lane"], meta["items"], meta["requested"]), second, eligible)
            by_run[run].append((c, meta["hold"], meta["left"]))
        _check(not remaining)
        combined = {k: Counter() for k in ("observed", "two", "four")}
        total = Counter()
        for run, rows in by_run.items():
            meter, seconds, count = reports[run]
            _check(rows and len(rows) == count and type(seconds) is int and 0 <= seconds <= 86400)
            calls = [r[0] for r in rows]
            _check(sum(c.retry for c in calls) == meter.get("second", 0))
            _check(sum(c.eligible for c in calls) == meter.get("eligible", 0))
            hold = rows[0][1]
            for i, (c, current, left) in enumerate(rows):
                _check(hold == current and (not i or c.start > calls[i-1].start))
                _check(left == hold - _used(calls[:i], c.start) and left >= c.maximum)
            paid = sum(c.paid for c in calls)
            total.update(hold_nano=hold, booked_nano=paid, unused_nano=hold-paid, run_seconds=seconds)
            first = calls[0].start
            end = max(c.end for c in calls)
            overhead = (seconds+1)*US - (end-first)
            _check(overhead >= 0)
            cutoff = min(first+1500*US-overhead, (first//(86400*US)+1)*86400*US)
            outside = [(r["reserved_us"], r["settled_us"]) for r, m in events if m.get("run") != run]
            for key, width in (("observed", 0), ("two", 2), ("four", 4)):
                seq, waves, barriers = _replay(calls, width, hold) if width else (calls, 0, 0)
                data = _metrics(seq, hold, outside, cutoff)
                _check(not width or data["peak"] <= width)
                peak = {k: max(combined[key][k], data[k]) for k in ("peak", "busy_peak_nano", "exposure_peak_nano")}
                combined[key].update(data)
                combined[key].update(waves=waves, budget_barriers=barriers)
                for k, v in peak.items():
                    combined[key][k] = v
        out.update(dict(timing=dict(total), **{k: {field: v[field] for field in sorted(FIELDS)}
                                              for k, v in combined.items()}))
    except Exception:
        pass  # Keep valid counters separate from unknown timings.
    return out
