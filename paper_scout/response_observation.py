"""Passive counts from the ordinary walk. No change to a receipt or future eligibility."""


def count_responses(totals, execution, last_outcome):
    completed = execution.get("outcome") == "success"
    resumed = "resumption" in execution
    calls = execution.get("calls", [])[int(resumed) :]
    counts = {"turns": 1}

    def tally(key, value=True):
        counts[key] = counts.get(key, 0) + int(bool(value))

    for call in calls:
        role = call.get("kind")
        if role not in ("primary", "adjudicator"):
            tally("unclassified")
            continue
        tally(role)
        tally(role + "_malformed", call.get("malformed_envelope") is True)
        tally(role + "_invalid_json", call.get("invalid_envelope_json") is True)
        tally(role + "_length", call.get("finish_reason") == "length")
        tally(role + "_contract", call.get("status") == "contract_failure")

    if last_outcome == "protocol_failure":
        tally("after_protocol")
        tally("after_protocol_completed", completed)
    if not resumed and any(
        c.get("kind") == "adjudicator" and c.get("status") == "contract_failure" for c in calls
    ):
        tally("contract_retry_candidates")
        tally("contract_retry_completed", completed)
    if resumed:
        previous = execution.get("deferred_attempts", [])[-1]["calls"]
        for key, present in (
            ("after_malformed", any(c.get("malformed_envelope") is True for c in previous)),
            ("after_contract", any(c.get("status") == "contract_failure" for c in previous)),
        ):
            if present:
                tally(key)
                tally(key + "_completed", completed)
    for k, v in counts.items():
        totals[k] = totals.get(k, 0) + v
