# Passive nomination comparison v1

The order engine in paper_scout/ps5_order.py is a pure research module. No runtime entry point, database, network, configuration, automatic enrollment or execution path. It uses the public in-memory comparator. It makes no provider calls, invokes no acquisition and does not write to the existing observation series. Run synthetic tests explicitly from the repository root.

```sh
python3 -B -m unittest discover -s experiments/queue_observer_v1 -p 'test_*.py'
```

## Input contract

The isolated PS5 collector supplies the transient inputs. It must first establish the unique normal owner, exclusions, revision evidence, score vintage, alias closure and unchanged scoring profile. Use the same exclusion-filtered pool, selected candidates, day, stored scores, nominal maximum, prior attempts, J cursor, seed and pre-reservation comparison used by the existing queue comparator. Use only a copied input. Never restore private state for an offline comparison. The module checks the deterministic four-order replay against that witness. Matching orders do not prove identical unseen outsiders. The adapter must bind the entire input at capture, before any result is known. A serialized historical band trace alone cannot recreate it.

Opaque joins, snapshots and even small counts are private. The result is a research record, never a queue of dispatchable candidates. Keep the opaque day, work and revision bindings inside the trusted boundary. They are pseudonyms, not anonymization. Do not write to the frozen tables, share identifiers, install a callback or place this module on the production critical path. A collector would need independent resource limits, storage, immutable input provenance, exactly-once owner and generation checks, a gap register and explicit approval. Failure, lateness or a mismatched witness invalidates only this new comparison. Never catch a fault by substituting the current plan for the hybrid.

## Policy specification

The existing A, B, D and J orders are the reference, including B's fallback and J's supplied cursor. D and J honor their original per-track walk limits. The primary horizon is fixed at 100 nominations for all five orders, with a 45-nomination reference prefix to settle the separate H state. Observe the same slices at 30, 40, 45, 55, 60, 75 and 100. At a realized depth greater than 100 report unavailable. Never regenerate at a depth learned after execution. Underfill remains visible.

H starts from D. Protect second reads, fresh core, overdue debt and the global oldest if present. Exclude every original horizon member from the alternative set. Earn one tenth of a turn per non-mandatory position. A whole credit waits within a day until a safe substitution is possible. Removing an original above a threshold may never displace more than floor(originals seen / 10) at that threshold in any prefix, for all four nested thresholds. Replacements never reimburse losses. Simulate the track count after removing the exact displaced copy, preserving capacity for the entire untouched suffix. Never promote another copy of a mandatory case as an outsider.

Cycle on actual swaps through oldest, underserved high-score topic, older high-score history and broad topic breadth. For history prefer 95+ then 85+. For scarcity count the rest of the entire planned list, excluding the displaced slot. Within topic favor score, then age and stable opaque work token. For the broad lane admit any known topic. Fall back to the oldest feasible outsider. A substitution is an exploration opportunity even if the replacement scores highly. This label does not certify novelty. Day-end carry is the fractional remainder and the phase after actual substitutions at the original 45-turn reference (or shorter original capacity / D supply). Unused whole credits expire. Suffix diagnostics do not advance the carried state. A missing day breaks continuity. A new segment must start explicitly.

This is conditional nomination analysis on the observed queue. It cannot prove counterfactual reach, spend, scientific decisions, backlog trajectories or deadlines. No changes to routing, budgets, exclusions, scientific rules, scheduler settings, approval flags or other studies are proposed by this draft.


The history indicator uses the exact selected copy before any trending promotion. The separate routed flag preserves A's production presentation and B's fallback presentation. For the history substitution lane, inspect feasible backlog copies specifically. Oldest ties prefer a higher known score, then opaque work reference. A lane fallback records the actual oldest substitution. The returned state and plan witness contain private evidence, never authority to dispatch. The caller must enforce segment initiation, unique owner, day closure, simultaneous immutable source and previous state provenance. No field in a plan certifies those facts.

Supply only an opaque version identifier for profile, never a profile description. Provide a nonempty revision tuple for each eligible copy. An all-null or empty revision fails closed. The exploration() result reports discretionary positions, whole credits earned including fractional carry in, swaps, expirations and tenths remaining at the reference cut.
