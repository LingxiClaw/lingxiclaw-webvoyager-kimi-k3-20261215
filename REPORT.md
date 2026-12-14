# WebVoyager evaluation report

**Lingxi AI Assistant (Kimi-K3) achieved 570/615 (92.68%)** on a fixed 615-task WebVoyager subset. This result is self-reported by China Mobile (Hangzhou) Information Technology Co., Ltd (中移（杭州）信息技术有限公司) on December 15, 2026.

[Report](REPORT.md) · [All 615 tasks](TASKS.md) · [Methodology](METHODOLOGY.md) · [Attempts](ATTEMPTS.md) · [Evidence](EVIDENCE.md)

## Scope and scoring

We used the [task set published before execution](https://github.com/LingxiClaw/lingxiclaw-webvoyager-tasks-20261214) and the built-in Browser Operation V2 interface with four concurrent tasks. Each attempt had a budget of 100 browser host calls. The Ark Judge used `doubao-seed-2-0-pro-260215`, the [frozen system prompt](judge_prompt.txt) and at most 15 images. There were no manual verdict changes.

The [Om Labs source](https://github.com/omxyz/webvoyager/blob/df42681582be8125c5296473ad8efcd86f926cb6/benchmark/data/browser-control-fable-5/WebVoyager_data.jsonl) contains 615 of the original 643 task IDs. We retained all 615 and moved only expired dates in 50 travel prompts. Compare results across task variants, live-site conditions, attempt budgets and judges with care.

## By website

| Website | Tasks | Success | Failure | Unknown | Execution error | Success rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Allrecipes | 40 | 40 | 0 | 0 | 0 | 100.00% |
| Amazon | 40 | 31 | 9 | 0 | 0 | 77.50% |
| Apple | 40 | 36 | 2 | 2 | 0 | 90.00% |
| ArXiv | 43 | 39 | 1 | 3 | 0 | 90.70% |
| BBC News | 39 | 36 | 3 | 0 | 0 | 92.31% |
| Booking | 40 | 40 | 0 | 0 | 0 | 100.00% |
| Cambridge Dictionary | 41 | 41 | 0 | 0 | 0 | 100.00% |
| Coursera | 40 | 39 | 1 | 0 | 0 | 97.50% |
| ESPN | 44 | 40 | 2 | 2 | 0 | 90.91% |
| GitHub | 41 | 38 | 2 | 1 | 0 | 92.68% |
| Google Flights | 40 | 34 | 3 | 2 | 1 | 85.00% |
| Google Map | 40 | 34 | 5 | 1 | 0 | 85.00% |
| Google Search | 42 | 41 | 1 | 0 | 0 | 97.62% |
| Huggingface | 39 | 35 | 1 | 3 | 0 | 89.74% |
| Wolfram Alpha | 46 | 46 | 0 | 0 | 0 | 100.00% |
| **All sites** | **615** | **570** | **30** | **14** | **1** | **92.68%** |

## Reconciliation

The [initial Judge batch](run/judge.log) recorded 566 successes, 30 failures, 14 unknowns, four connection errors and one skipped execution error. Only those four connection errors received a [supplemental judgment](supplemental/provenance.json). All four yielded success on the same frozen inputs. The score is (566 + 4) / 615.

A separate group of four tasks succeeded after a single whole-task retry following HTTP 500. Counting these initial browser errors as unsuccessful while keeping the four recovered judgments would give 566/615 (92.03%). [Review the two groups separately](ATTEMPTS.md).

`Google Flights--12` violated the tool policy by calling `web_search` and `execute`. It received no judgment or replacement run and counts as unsuccessful. All other non-successes, including unavailable listings and insufficient evidence, also stay in the denominator.

Public evidence includes [each task](TASKS.md), [original and public hashes](evidence-lineage.json) and [the scope of masking](EVIDENCE.md). Original Judge outputs and screenshots are unchanged. Selected URL parameters are masked in 106 of 615 main task input files.
