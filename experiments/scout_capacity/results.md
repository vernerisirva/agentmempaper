# December 19 planning tables

See [assumptions and limitations](README.md) before using any projection.

## Measured assessment days

| UTC | Walked | Attempts | Complete | Promoted | Gemini in / out | DS in / out | Gemini nominal USD¹ | DS USD | DS USD / completion | DS USD / promotion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-16 | 154 | 110 | 104 | 46 | 4,645,694 / 119,398 | 4,325,936 / 78,329 | 3.93201 | 2.78005 | 0.02673 | 0.06044 |
| 2026-12-17 | 110 | 72 | 69 | 62 | 2,957,251 / 77,803 | 2,330,761 / 46,631 | 2.50970 | 2.80683 | 0.04068 | 0.04527 |
| 2026-12-18 | 96 | 71 | 51 | 49 | 3,094,572 / 73,794 | 2,350,027 / 45,275 | 2.59766 | 2.74057 | 0.05374 | 0.05593 |
| 2026-12-19 | 1 | 1 | 1 | 1 | 54,685 / 1,058 | 43,672 / 696 | 0.04498 | 0.03662 | 0.03662 | 0.03662 |

¹ Reported tokens repriced at December 19 list rates. Additional Gemini expenditure is unknown.

## Measured DeepSeek routes

| Route | Valid / calls | Failure 95% interval | Mean input / output | Cache % of input | Mean seconds | Total USD | USD / valid | USD / M input incl. output |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Alibaba | 0 / 9 | 70.1%–100.0% | 39,995 / 964 | 0.0% | 10.30 | 0.25474 | — | 0.708 |
| Baidu | 2 / 2 | 0.0%–65.8% | 33,374 / 782 | 1.5% | 13.11 | 0.03869 | 0.01934 | 0.580 |
| DigitalOcean | 63 / 65 | 0.8%–10.5% | 37,639 / 694 | 1.8% | 7.47 | 3.35308 | 0.05322 | 1.371 |
| Nebius | 11 / 11 | 0.0%–25.9% | 39,250 / 713 | 0.0% | 11.31 | 0.60098 | 0.05463 | 1.392 |
| Wafer | 43 / 43 | 0.0%–8.2% | 35,586 / 739 | 1.1% | 6.59 | 1.42259 | 0.03308 | 0.930 |

## December 2026 sensitivity at constant prices

| Scenario | Attempts | Complete | Incomplete | Reviews O / D | Daily USD G / O / D | USD day / 30 days | Daily tokens M G / O / D | Runner min¹ | Recent days² | Historical days² | Net / day³ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Existing pair | 62 | 58.1 | 6.3% | 0.0 / 58.2 | 2.46 / 0.00 / 2.63 | 5.08 / 153 | 3.00 / 0.00 / 2.20 | 49 | 26.7 | 367 | +65.3 |
| Wafer sensitivity | 86 | 81.9 | 4.8% | 0.0 / 80.7 | 3.41 / 0.00 / 2.67 | 6.08 / 182 | 4.16 / 0.00 / 2.93 | 59 | 18.9 | 260 | +41.5 |
| 5 / 2 / 3 mini | 109 | 100.6 | 7.7% | 44.0 / 58.3 | 4.32 / 1.78 / 2.63 | 8.73 / 262 | 5.27 / 2.13 / 2.20 | 69 | 15.4 | 212 | +22.7 |
| 10 / 5 / 3 mini | 181 | 165.8 | 8.4% | 111.0 / 58.8 | 7.17 / 4.49 / 2.66 | 14.32 / 430 | 8.75 / 5.36 / 2.22 | 99 | 9.4 | 129 | -42.5 |
| 10 / 5 / 3 nano | 227 | 205.5 | 9.5% | 212.9 / 0.0 | 8.99 / 2.31 / 0.00 | 11.30 / 339 | 10.97 / 10.29 / 0.00 | 117 | 7.6 | 104 | -82.2 |
| 25% batch nano | 259 | 234.5 | 9.5% | 243.0 / 0.0 | 8.98 / 2.31 / 0.00 | 11.28 / 338 | 12.52 / 11.74 / 0.00 | 131 | 6.6 | 91 | -111.2 |
| All batch mini | 299 | 272.7 | 8.8% | 222.0 / 58.5 | 5.92 / 4.49 / 2.64 | 13.06 / 392 | 14.45 / 10.73 / 2.21 | 147 | 5.7 | 79 | -149.3 |
| All batch nano | 300 | 271.6 | 9.5% | 281.4 / 0.0 | 5.94 / 1.53 / 0.00 | 7.47 / 224 | 14.50 / 13.60 / 0.00 | 148 | 5.7 | 79 | -148.3 |

Expected completions per day under the stated assumptions. Each block represents about ten.

```text
Existing pair       ██████ 58
Wafer sensitivity   ████████ 82
5 / 2 / 3 mini      ██████████ 101
10 / 5 / 3 mini     █████████████████ 166
10 / 5 / 3 nano     █████████████████████ 206
25% batch nano      ███████████████████████ 235
All batch mini      ███████████████████████████ 273
All batch nano      ███████████████████████████ 272
```

## January 2027 sensitivity at constant prices

| Scenario | Attempts | Complete | Incomplete | Reviews O / D | Daily USD G / O / D | USD day / 30 days | Daily tokens M G / O / D | Runner min¹ | Recent days² | Historical days² | Net / day³ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Existing pair | 62 | 58.1 | 6.3% | 0.0 / 58.2 | 4.91 / 0.00 / 2.63 | 7.54 / 226 | 3.00 / 0.00 / 2.20 | 49 | 26.7 | 367 | +65.3 |
| Wafer sensitivity | 86 | 81.9 | 4.8% | 0.0 / 80.7 | 6.81 / 0.00 / 2.67 | 9.48 / 284 | 4.16 / 0.00 / 2.93 | 59 | 18.9 | 260 | +41.5 |
| 5 / 2 / 3 mini | 56 | 51.0 | 8.9% | 44.0 / 8.5 | 4.44 / 1.78 / 0.39 | 6.60 / 198 | 2.71 / 2.13 / 0.32 | 47 | 30.4 | 418 | +72.4 |
| 10 / 5 / 3 mini | 113 | 102.3 | 9.5% | 106.0 / 0.0 | 8.95 / 4.29 / 0.00 | 13.24 / 397 | 5.46 / 5.12 / 0.00 | 70 | 15.2 | 209 | +21.0 |
| 10 / 5 / 3 nano | 113 | 102.3 | 9.5% | 106.0 / 0.0 | 8.95 / 1.15 / 0.00 | 10.10 / 303 | 5.46 / 5.12 / 0.00 | 70 | 15.2 | 209 | +21.0 |
| 25% batch nano | 129 | 116.8 | 9.5% | 121.0 / 0.0 | 8.94 / 1.15 / 0.00 | 10.09 / 303 | 6.23 / 5.85 / 0.00 | 77 | 13.3 | 183 | +6.6 |
| All batch mini | 227 | 205.5 | 9.5% | 212.9 / 0.0 | 8.99 / 4.31 / 0.00 | 13.30 / 399 | 10.97 / 10.29 / 0.00 | 117 | 7.6 | 104 | -82.2 |
| All batch nano | 227 | 205.5 | 9.5% | 212.9 / 0.0 | 8.99 / 1.15 / 0.00 | 10.15 / 304 | 10.97 / 10.29 / 0.00 | 117 | 7.6 | 104 | -82.2 |

Expected completions per day under the stated assumptions. Each block represents about ten.

```text
Existing pair       ██████ 58
Wafer sensitivity   ████████ 82
5 / 2 / 3 mini      █████ 51
10 / 5 / 3 mini     ██████████ 102
10 / 5 / 3 nano     ██████████ 102
25% batch nano      ████████████ 117
All batch mini      █████████████████████ 206
All batch nano      █████████████████████ 206
```

G = Gemini, O = OpenAI, D = DeepSeek. Totals use unrounded numbers. Figures are estimates, never dispatch budgets.

¹ Serial-equivalent runtime including fixed overhead. Batch waiting and extra workflow invocations are excluded.

² Time to serve the current queues separately at a fixed 75/25 split, no arrivals, no aging or overflow. These are service-time comparisons, not individual latency guarantees.

³ Daily backlog change if arrivals equal the 123.4 eligible submissions/day proxy. A positive value means growth.

## Storage at the current publication mix

| Component | MB |
|---|---:|
| Complete JSON downloads | 135.47 |
| Frozen computer vision | 166.15 |
| Other pages, search, CSV and BibTeX | 27.04 |
| Paper HTML | 106.24 |
| Paper JSON | 162.37 |
| **Pages total** | **597.26** |

| Active export status | Rows | Mean compact bytes per row | With JSON and HTML cards |
|---|---:|---:|---:|
| AI assessment inconclusive | 314 | 102,978 | 241,608 |
| Awaiting AI assessment | 6,752 | 3,493 | 16,150 |
| Passed AI screen | 248 | 125,679 | 293,921 |

| Feed papers | Projected Pages MB | 1 GB margin, MB | SQLite GB | Archive GB | Five archives GB |
|---|---:|---:|---:|---:|---:|
| 7,983 | 597.3 | +402.7 | 1.10 | 0.23 | 1.15 |
| 10,000 | 706.2 | +293.8 | 1.38 | 0.29 | 1.44 |
| 25,000 | 1,516.2 | -516.2 | 3.44 | 0.72 | 3.61 |
| 50,000 | 2,866.3 | -1,866.3 | 6.88 | 1.44 | 7.22 |
| 100,000 | 5,566.5 | -4,566.5 | 13.76 | 2.89 | 14.45 |

A typical transition from queued to completed adds an estimated 248,543 bytes in the three public representations at this outcome mix.

## What the targets require

| Completed / day | Max USD per outcome | Attempts at 90.5% yield | Serial min | 30-day receipts GB | Pages MB/day | Days until 1 GB |
|---|---:|---:|---:|---:|---:|---:|
| 200 | 0.090 | 221 | 115 | 2.26 | 49.7 | 8.1 |
| 300 | 0.060 | 332 | 161 | 3.39 | 74.6 | 5.4 |
| 500 | 0.036 | 553 | 252 | 5.65 | 124.3 | 3.2 |
| 1,000 | 0.018 | 1,105 | 480 | 11.29 | 248.5 | 1.6 |
