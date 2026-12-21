"""Private development scheduling only. Never dispatch or mutate production here."""
from paper_scout import provider_suspension
from . import paired_verification as paired


def next_request(lock, pin, receipts, available, slots):
    """Choose one exact wire from an authenticated lock and reconciled receipt prefix.

    The caller must independently verify provider records against the ledger, check
    the UTC date and production floor, then acquire and persist a real reservation.
    A projection from this function is never permission to send a request.
    """
    if paired.digest(lock) != pin or lock["protocol"] != paired.protocol_pin():
        raise ValueError("unrecognized frozen experiment")
    if any(type(n) is not int or n < 0 for n in (available, slots)):
        raise ValueError("unverified headroom")
    cases = lock["cases"]
    entries = [c["verified"] for c in cases.values()]
    if len(entries) != paired.SIZE or len({e["wire"] for e in entries}) != paired.SIZE:
        raise ValueError("incomplete or duplicated panel")
    for e in entries:
        inputs, outputs = e["upper_inputs"], e["output_limit"]
        if (type(inputs) is not int or not 4096 < inputs <= 200000
                or type(outputs) is not int or outputs != 4096
                or type(e["maximum"]) is not int
                or e["maximum"] != inputs * 10000 + outputs * 40000):
            raise ValueError("unexpected frozen reservation")
    # Largest first prevents a small request stranding a large one at day end.
    # Never skip a case to fit the balance or choose by response content.
    entries.sort(key=lambda e: (-e["maximum"], e["wire"]))
    if len(receipts) > len(entries):
        raise ValueError("unexpected receipts")
    for entry, row in zip(entries, receipts):
        if (row["wire"] != entry["wire"] or row["maximum"] != entry["maximum"]
                or row["status"] not in ("complete", "invalid")
                or type(row["debit"]) is not int or not 0 < row["debit"] <= entry["maximum"]):
            raise ValueError("unreconciled or out-of-order work")
    if len(receipts) == len(entries):
        return None
    # Every correction in this panel is an OpenAI request.
    provider_suspension.check("openai")
    item = entries[len(receipts)]
    return item["wire"] if slots and item["maximum"] <= available else None
