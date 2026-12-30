# Private Gemini observation

**Draft, disabled.** `gemini_observation.ENABLED` is a source constant set to `False`. There is no workflow, environment switch, credential, service or public output. This change contains no accounting migration. Leave the switch off pending separate review and explicit authorization.

## Scope and trust boundary

The ordinary production and recovery scientific primary on the pinned Google endpoint and the ordinary interest client are the only hook sites. Scientific experiments, different endpoints, alternate providers, failed admissions and unsent calls are outside the observer. Interest requests retain separate fresh scoring, library history, recovered history, comparison, wildcard, explanation, checking and reviewed-list labels. The original clients keep their own wire and receipt formats, error handling, retries, financial ledger and decision logic.

The first sample is an in-memory read just after a committed reservation. A non-current day, invalid reference shape, newer concurrent reservation, disputed provider, busy connection or malformed input can cause a gap. The time is the observation instant, with microsecond units. It is not the atomic commit timestamp. The sample includes the actual maximum and exposure excluding this commitment. Interest records distinguish the original run allocation, remaining balance before this call, any protected tail, science and recovery floors and outside commitments on possible billing dates. The list allowance left by history is conservatively bounded. The observation does not recover the precise earlier run-opening transaction or unobserved work.

After the original settlement attempt, a separate SQLite transaction on the same private database reads back its authoritative debit and basis. The observer never modifies the provider tables. It stores one row per opaque ticket in `gemini_observations_v1`. A trigger guard, fixed schema check, no wait on SQLite locks and insert-once semantics favor omissions over interference. This is best effort. A new SQLite writer can still introduce contention or disk usage when enabled. Expect added local work inside the existing client lock, including scans of provider commitments. Measure large restored databases, lock delays, file growth and request deadlines before considering activation.

## Stored information

* A one-way link derived from a random reservation reference, and for interest a separate digest of the random run nonce. These are private pseudonyms. Neither is anonymous to a ledger custodian.
* Day, sampling times, integer nanodollars, workload, group size, financial basis, coarse response success and missing-data indicators.
* Reported prompt, completion, total, reasoning and cached counters, including genuine zeroes. Missing, partial, contradictory and unusable envelopes remain distinguishable. The bounded compatibility parser accepts one response, including a one-element array. Duplicate JSON keys and nonfinite numbers are rejected.
* Requested tier (omission means Standard) and separately returned tier. Unknown tier never proves a discount. A returned Flex marker is attribution evidence only. A compatible response's numeric cost is rounded up to nanodollars for comparison only. Neither its unit nor its status as a final invoice is guaranteed.
* Requested model, narrowly recognized returned model and separately reported `modelVersion`. An echoed alias cannot establish a serving revision. Unrecognized strings become `other`. No response ID, provider text, prompt, title, manuscript, score, paper identifier, raw error, credential, endpoint or arbitrary provider label is retained in the observation.

Only the private state database and its existing snapshots can contain this table. Never expose it in a site build, public log, artifact or study export. Timestamp and cost combinations may still identify a request. On successful writes, rows older than the most recent 42 UTC dates are removed logically. Reconcile any future-dated rows separately before using a restored copy. Disabled or idle databases, backups and free SQLite pages can retain older data. The observer does not rewrite old archives, vacuum, transmit or delete external copies.

## Recovery and review

Use `coverage(db, day)` inside a consistent read-only snapshot. It compares eligible ordinary ledger rows, excluding interest holds and unsent rows, to observed tickets, maxima, debits and bases. The denominator intentionally includes unsupported origins without observing their contents. Missing, conflicting or unmatched rows, an unavailable table shape or unresolved maximum preclude reliable financial inference. A complete financial match alone does not establish successful completion, access, public visibility or billing. Do not repair a gap by redispatching, releasing money or guessing counters. Resolve disputes against original records.

The table travels only via the existing SQLite file. The snapshot manifest verifies the database bytes but does not track a separate observer row count. Verify coverage after every restore. A return to an earlier coherent archive still requires external generation verification. Rollback leaves data intact and turns off future observation. No deletion, automatic repair, credit or change to a previous decision is part of this proposal.

Run `python3 -B -m unittest discover -s tests -p test_gemini_observation.py` from the repository root with project dependencies installed. Tests use synthetic responses and disposable databases, including a four-database snapshot round trip. They require no service access.

## Timing and verification

Near the UTC boundary, run expiry or client cutoff the observer skips collection with a two-second margin. A monotonic SQLite progress callback abandons long read scans after 100 ms of elapsed time. These controls affect only observation. They cannot bound an operating-system stall or provide a real-time guarantee. Disabled hooks perform no database work. The retention sweep is a separate post-settlement write. An additional synthetic notice measures an aged table of 12,600 rows with padded metadata. An actual restore can differ.

The offline suite uses synthetic SQLite state, including the production WAL preparation helper, four-database packaging and restore. The worker benchmark alternates two modes after warm-up over 50,000 expired commitments and emits a single notice containing only aggregate synthetic timings, event counts and metadata length. It uses a fake transport only. Use identical-input comparisons, contention, malformed-schema, deadline and failure-injection tests to check behavior. Shared runners are noisy, so evaluate timing separately from correctness. A successful synthetic check is no authority to activate.
