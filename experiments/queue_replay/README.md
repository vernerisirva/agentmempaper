# Scope correction for offline queue evaluations

A previously external replay used every configured track for selection. This changes the round robin and can admit retired records. Production passes active configurations as nomination sources while consulting assessment history from all tracks for duplicate prevention. Match those two scopes before ranking. Leave existing evaluation exports, judgments and studies intact.

For a new offline evaluation only, use this replacement at the selector call in the external analysis. The caller supplies the authorized offline configurations and the original evaluation parameters.

```python
from experiments.queue_replay.selection import check_rows, selection_inputs

selected, summaries = select_operational_candidates(
    **selection_inputs(cfg), build_time=now.isoformat(), now=now,
    budget=b, walk_limit=100000, screen_automatic=True, publication=pub,
)
# Build the usual export from selected, then validate before writing or sampling.
check_rows(rows)
```

The large walk bound describes a pool enumeration. It cannot certify an actual production walk, claim, date or receipt. Preserve every other exclusion and the distinction between absent scores and low scores. An invalid existing export needs a fresh, separately authorized reconstruction. Deleting retired rows after selection cannot restore the lost ordering or alias choices.

The helpers perform no I/O. There is no import from production, change to a scheduler, or modification of any previous comparison. Run the synthetic tests from the repository root.

```sh
python3 -B -m unittest discover -s experiments/queue_replay
```
