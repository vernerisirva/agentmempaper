"""Reproduce the December 19 planning tables from a public repository snapshot.

Run at the repo root with python -m experiments.scout_capacity.estimate [snapshot root].
No network, credential access, private state, model invocation or dispatch logic.
"""
from collections import Counter, defaultdict
from datetime import datetime
import json
from math import ceil, floor, sqrt
from pathlib import Path
import sys

# Aggregate sizes from the separately verified private restore. No local DB required.
DATABASE_BYTES = 1_098_321_920
ARCHIVE_BYTES = 230_671_495
RECEIPT_BYTES = 340_546
TARGETS = (200, 300, 500, 1000)


def read(path):
    return json.loads(path.read_bytes())


def site_bytes(docs):
    """Expand the public Git index in memory. Respect the Pages packer's size rule."""
    from paper_scout.export_index import MARKER, _compact_download, _restore, expand_reference

    sizes = Counter()
    costs = defaultdict(list)
    details = {}
    entries = []
    for path in docs.rglob('*'):
        if path.is_symlink():
            raise ValueError('unexpected symlink')
        if not path.is_file():
            continue
        size = path.stat().st_size
        frozen = path.relative_to(docs).parts[0] == 'computer-vision'
        category = 'Other pages, search, CSV and BibTeX'
        if path.parent.name == 'papers':
            category = 'Paper HTML'
            if path.suffix == '.json':
                category = 'Paper JSON'
                size = min(size, len(_compact_download(path)))
            details[path] = size
        elif path.name == 'papers.json' and path.parent.name == 'data':
            category = 'Complete JSON downloads'
            track = path.parent.parent
            rows = read(path)
            for i, row in enumerate(rows):
                rows[i] = expand_reference(row, track)
                quality = rows[i].get('scholarly_quality') or {}
                if MARKER in quality:
                    _restore(rows[i], track)
            compact = json.dumps(rows, ensure_ascii=False, separators=(',', ':')).encode()
            size = min(len(compact), len(json.dumps(rows, indent=2, sort_keys=True).encode()))
            if not frozen:
                for row in rows:
                    label = row['assessment_label']
                    if label in {'Awaiting AI assessment', 'Passed AI screen', 'AI assessment inconclusive'}:
                        length = len(json.dumps(row, ensure_ascii=False, separators=(',', ':')).encode())
                        entries.append((label, length, track / row['detail_json'], track / row['detail_page']))
        sizes['Frozen computer vision' if frozen else category] += size
    for label, size, card, html in entries:
        costs[label].append((size, size + details[card] + details[html]))
    return sizes, {k: (len(v), *(sum(column)/len(v) for column in zip(*v))) for k, v in costs.items()}


def wilson(failures, total):
    """Approximate binomial interval, ignoring routing and time dependence."""
    p = failures / total
    z = 1.96
    d = 1 + z*z/total
    m = (p + z*z/(2*total)) / d
    w = z * sqrt(p*(1-p)/total + z*z/(4*total*total)) / d
    return max(0, m-w), min(1, m+w)


def route_metrics(records):
    routes = defaultdict(Counter)
    for record in records:
        responses = record['budget'].get('router_responses')
        if responses is None:
            continue
        if sum(r['calls'] for r in responses.values()) != record['cost']['deepseek_calls']:
            raise ValueError('missing route counts')
        for name, row in responses.items():
            if row['unpriced'] or row['success'] + row['contract_failures'] + row['other_failures'] != row['calls']:
                raise ValueError('incomplete response accounting')
            routes[name].update(row)
    return routes


def per_call(usage, rates):
    return sum(t*r for t, r in zip(usage, rates, strict=True)) / 1e6


def project(bulk, deepseek, *, ceilings=(10, 5, 3), model='mini', batch_share=0,
            january=False, limit=300, openai_failure=.05):
    """Cold, single-call economic projection. Expected reviews can be fractional."""
    if not 0 <= batch_share <= 1 or not 0 <= openai_failure <= 1:
        raise ValueError('invalid fraction')
    if not all(0 <= c <= cap for c, cap in zip(ceilings, (10, 5, 3), strict=True)) or not 0 <= limit <= 300:
        raise ValueError('outside approved planning range')
    cost, decisions = bulk['cost'], bulk['adjudication']
    primary = cost['gemini_calls']
    success = decisions['primary_assessments'] / primary
    need = (decisions['primary_passes'] + .10 * decisions['primary_uncertain']) / primary
    inputs = cost['gemini_input_tokens']/primary
    outputs = cost['gemini_output_tokens']/primary
    gemini = per_call((inputs, outputs), (1.50, 7.50) if january else (.75, 3.75))
    openai = per_call((inputs, outputs), {'mini': (.75, 4.50), 'nano': (.20, 1.25)}[model])
    # Sensitivity only. Requires full completion of all discounted calls.
    gemini *= 1 - .5 * batch_share
    openai *= 1 - .5 * batch_share
    ds = deepseek['known_cost_usd'] / deepseek['calls']
    ds_failure = 1 - deepseek['success']/deepseek['calls']
    # Keep planning margin for request-size variance and partial days. The production
    # ledger must instead check hard upper bounds on every dispatch and retry.
    g, o, d = (floor(.90 * cap / unit) for cap, unit in zip(ceilings, (gemini, openai, ds)))
    attempts = min(limit, g, floor((o+d)/need))
    reviewers = attempts * need
    first = min(reviewers, o if openai <= ds else d)
    o_calls, d_calls = (first, reviewers - first) if openai <= ds else (reviewers - first, first)
    complete = attempts * success - o_calls * openai_failure - d_calls * ds_failure
    spend = attempts*gemini, o_calls*openai, d_calls*ds
    tokens = ((inputs + outputs) * attempts, (inputs + outputs) * o_calls,
              d_calls * (deepseek['prompt_tokens'] + deepseek['completion_tokens']) / deepseek['calls'])
    elapsed = (datetime.fromisoformat(bulk['completed_at']) - datetime.fromisoformat(bulk['started_at']))
    # Fixed overhead = median of 3 observed regular workflows excluding assessment.
    minutes = 1433 / 60 + attempts * elapsed.total_seconds() / (60 * primary)
    return dict(attempts=attempts, complete=complete, spend=spend, tokens=tokens, minutes=minutes,
                reviews=(o_calls, d_calls), failure=(1 - complete/attempts if attempts else None))


def storage_projection(papers, sizes, target):
    fixed = sizes['Frozen computer vision']
    return fixed + (sum(sizes.values()) - fixed) * target / papers


def outcome_growth(costs):
    """Use a row-weighted average across observed current passes and inconclusives."""
    completed = [costs[k] for k in ('Passed AI screen', 'AI assessment inconclusive')]
    mean = sum(n*size for n, _, size in completed) / sum(n for n, _, _ in completed)
    return mean - costs['Awaiting AI assessment'][2]


def daily_selected(reports):
    records = []
    for path in sorted(reports.glob('operational-metrics-2026-12-1[6-9]-*.json')):
        record = read(path)
        # Freeze the analysis before the new December 19 discovery and pilot.
        if record['completed_at'] <= '2026-12-19T09:10:00':
            records.append(record)
    return records


def render(root):
    reports = root / 'reports/paper_scout'
    records = daily_selected(reports)
    bulk = read(reports / 'operational-metrics-2026-12-18-local-20261218-bulk-1.json')
    coverage = read(root / 'docs/data/coverage.json')
    days = [d for month in coverage['months'] for d in month['days']
            if '2026-12-04' <= d['day'] <= '2026-12-17' and d['state'] == 'scanned']
    if len(days) != 14:
        raise ValueError('incomplete submission window')
    base = sum(d['eligible'] for d in days) / len(days)
    print('# December 19 planning tables\n\nSee [assumptions and limitations](README.md) before using any projection.')
    print('\n## Measured assessment days\n')
    print('| UTC | Walked | Attempts | Complete | Promoted | Gemini in / out | DS in / out | Gemini nominal USD¹ | DS USD | DS USD / completion | DS USD / promotion |')
    print('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    by_day = defaultdict(Counter)
    for record in records:
        day = record['budget']['reservation_day_utc']
        fields = by_day[day]
        for name in ['papers_walked','papers_attempted','papers_successfully_assessed','promoted']:
            fields[name] += record['assessment'][name]
        for name in ['gemini_input_tokens','gemini_output_tokens','deepseek_input_tokens','deepseek_output_tokens','deepseek_cost_usd']:
            fields[name] += record['cost'][name]
    for day, r in sorted(by_day.items()):
        complete = r['papers_successfully_assessed']
        nominal = per_call((r['gemini_input_tokens'], r['gemini_output_tokens']), (.75, 3.75))
        print(f"| {day} | {r['papers_walked']} | {r['papers_attempted']} | {complete} | {r['promoted']} "
              f"| {r['gemini_input_tokens']:,} / {r['gemini_output_tokens']:,} | {r['deepseek_input_tokens']:,} / {r['deepseek_output_tokens']:,} "
              f"| {nominal:.5f} | {r['deepseek_cost_usd']:.5f} | {r['deepseek_cost_usd']/complete:.5f} | {r['deepseek_cost_usd']/r['promoted']:.5f} |")
    print('\n¹ Reported tokens repriced at December 19 list rates. Additional Gemini expenditure is unknown.')
    print('\n## Measured DeepSeek routes\n')
    print('| Route | Valid / calls | Failure 95% interval | Mean input / output | Cache % of input | Mean seconds | Total USD | USD / valid | USD / M input incl. output |')
    print('|---|---:|---:|---:|---:|---:|---:|---:|---:|')
    routes = route_metrics(records)
    for name, row in sorted(routes.items()):
        n, k = row['calls'], row['success']
        lower, upper = wilson(n-k, n)
        prompt, cost = row['prompt_tokens'], row['known_cost_usd']
        valid_cost = f"{cost/k:.5f}" if k else '—'
        print(f"| {name} | {k} / {n} | {lower:.1%}–{upper:.1%} | {prompt/n:,.0f} / {row['completion_tokens']/n:,.0f} "
              f"| {row['cached_prompt_tokens']/prompt:.1%} | {row['elapsed_ms']/n/1000:.2f} | {cost:.5f} | {valid_cost} | {cost*1e6/prompt:.3f} |")
    ds = sum((routes[name] for name in ['DigitalOcean', 'Nebius', 'Wafer']), Counter())
    plans = {
        'Existing pair': dict(ceilings=(10, 0, 3)),
        'Wafer sensitivity': dict(ceilings=(10, 0, 3), deepseek=routes['Wafer']),
        '5 / 2 / 3 mini': dict(ceilings=(5, 2, 3)),
        '10 / 5 / 3 mini': {},
        '10 / 5 / 3 nano': dict(model='nano'),
        '25% batch nano': dict(model='nano', batch_share=.25),
        'All batch mini': dict(batch_share=1),
        'All batch nano': dict(model='nano', batch_share=1),
    }
    for january in (False, True):
        period = 'January 2027' if january else 'December 2026'
        print(f'\n## {period} sensitivity at constant prices\n')
        print('| Scenario | Attempts | Complete | Incomplete | Reviews O / D | Daily USD G / O / D | USD day / 30 days | Daily tokens M G / O / D | Runner min¹ | Recent days² | Historical days² | Net / day³ |')
        print('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
        chart = []
        for label, kwargs in plans.items():
            result = project(bulk, **({'deepseek': ds, 'january': january} | kwargs))
            c = result['complete']
            g, o, d = result['spend']
            total = sum(result['spend'])
            o_calls, d_calls = result['reviews']
            tokens = ' / '.join(f'{v/1e6:.2f}' for v in result['tokens'])
            print(f"| {label} | {result['attempts']} | {c:.1f} | {result['failure']:.1%} | {o_calls:.1f} / {d_calls:.1f} "
                  f"| {g:.2f} / {o:.2f} / {d:.2f} | {total:.2f} / {total*30:.0f} | {tokens} | {result['minutes']:.0f} "
                  f"| {coverage['recent']/(.75*c):.1f} | {ceil(coverage['historical']/(.25*c))} | {base-c:+.1f} |")
            chart.append(f"{label:<19} {'█'*round(c/10)} {c:.0f}")
        print('\nExpected completions per day under the stated assumptions. Each block represents about ten.\n\n```text')
        print(*chart, sep='\n')
        print('```')
    print('\nG = Gemini, O = OpenAI, D = DeepSeek. Totals use unrounded numbers. Figures are estimates, never dispatch budgets.')
    print('\n¹ Serial-equivalent runtime including fixed overhead. Batch waiting and extra workflow invocations are excluded.')
    print('\n² Time to serve the current queues separately at a fixed 75/25 split, no arrivals, no aging or overflow. These are service-time comparisons, not individual latency guarantees.')
    print(f'\n³ Daily backlog change if arrivals equal the {base:.1f} eligible submissions/day proxy. A positive value means growth.')
    print('\n## Storage at the current publication mix\n')
    sizes, costs = site_bytes(root / 'docs')
    print('| Component | MB |\n|---|---:|')
    for name, count in sorted(sizes.items()):
        print(f'| {name} | {count/1e6:.2f} |')
    print(f'| **Pages total** | **{sum(sizes.values())/1e6:.2f}** |')
    print('\n| Active export status | Rows | Mean compact bytes per row | With JSON and HTML cards |\n|---|---:|---:|---:|')
    for name, (count, avg, combined) in sorted(costs.items()):
        print(f'| {name} | {count:,} | {avg:,.0f} | {combined:,.0f} |')
    print('\n| Feed papers | Projected Pages MB | 1 GB margin, MB | SQLite GB | Archive GB | Five archives GB |\n|---|---:|---:|---:|---:|---:|')
    for target in [coverage['papers'], 10_000, 25_000, 50_000, 100_000]:
        mb = storage_projection(coverage['papers'], sizes, target) / 1e6
        factor = target / coverage['papers'] / 1e9
        print(f'| {target:,} | {mb:,.1f} | {1000-mb:+,.1f} | {DATABASE_BYTES*factor:.2f} | '
              f'{ARCHIVE_BYTES*factor:.2f} | {5*ARCHIVE_BYTES*factor:.2f} |')
    increment = outcome_growth(costs)
    print(f'\nA typical transition from queued to completed adds an estimated {increment:,.0f} bytes '
          'in the three public representations at this outcome mix.')
    print('\n## What the targets require\n')
    print('| Completed / day | Max USD per outcome | Attempts at 90.5% yield | Serial min | 30-day receipts GB | Pages MB/day | Days until 1 GB |')
    print('|---|---:|---:|---:|---:|---:|---:|')
    example = project(bulk, ds, model='nano')
    yield_rate = 1 - example['failure']
    minutes_per_attempt = (example['minutes'] - 1433 / 60) / example['attempts']
    for target in TARGETS:
        n = ceil(target/yield_rate)
        print(f'| {target:,} | {18/target:.3f} | {n:,} | {1433/60 + n*minutes_per_attempt:.0f} | '
              f'{30*n*RECEIPT_BYTES/1e9:.2f} | {increment*target/1e6:.1f} | {(1e9-sum(sizes.values()))/increment/target:.1f} |')


if __name__ == '__main__':
    render(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.'))
