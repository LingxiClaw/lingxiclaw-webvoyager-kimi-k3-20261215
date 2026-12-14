# Evidence and verification

[Per-task index](TASKS.md) · [Browser attempts](ATTEMPTS.md) · [Main manifest](run/manifest.json) · [Execution log](run/execution.log) · [Schedule](run/schedule.jsonl) · [Judge prompt](judge_prompt.txt)

## Reading a task

Open a task folder from the [index](TASKS.md). The records preserve source model identifiers and original event order.

| File | Contents |
| --- | --- |
| `run.json` | Task, final answer, browser operations, policy checks, request times and attempt references |
| `lingxi_response.json` and `browser_evidence.jsonl` | Agent event stream and page evidence |
| `screenshots/`, `final_screenshot_capture.json`, `final_state.json` | Capture attempts, diagnostics and final state |
| `judge_input.json` | Ordered messages, model instructions, image paths and hashes |
| `judge_request.json` | Request count and hashes of the text input and assembled messages |
| `judge_raw_response.json` and `judge.json` | Returned SDK response and parsed verdict, or an error record if no response arrived |

The [main batch](run/judge.log) and [supplemental batch](supplemental/judge.log) are separate. The [original workflow status](run/workflow-status.json) describes the main batch before the four connection errors were resolved. The [final index](task-results.json) links each outcome to its effective Judge record. No verdict was overwritten.

The 615 final task folders contain 1,886 PNGs, including repeated capture attempts. Each frozen input references at least one image. The capture diagnostic reports 608 final-window captures with quality marked unknown and seven unavailable final-window captures. Worker screenshots provide the images in the latter cases. These labels describe capture diagnostics, independently of the Judge verdict.

## Public copies

We checked the original inputs, request hashes, image hashes and returned decisions locally before preparing the public copies. The [file inventory](evidence-lineage.json) records the original and public SHA-256 for each of the 8,155 evidence files. We omitted operating-system housekeeping files. The two hashes match for 6,986 files, including every PNG, Judge request record, parsed verdict and raw Judge response.

Public copies mask local home directories, account identifiers in paths and selected URL parameters that can contain session identifiers, keys or access tokens. This affects 106 of the 615 main Judge input files and one additional archived browser attempt input. The original request hashes are retained. For affected messages, the public text alone cannot reproduce the original request hash. The public files support recounting and inspection, subject to that limitation. No API response exists for a failed connection. See [attempt records](ATTEMPTS.md) for the four HTTP 500 responses that lacked browser events.

## Verify locally

Clone the full repository and run the following command with Python 3.10 or later. It uses only the standard library and makes no network requests.

```bash
python3 verify.py
```

The check verifies the evidence inventory, fixed dataset, scheduling, retries, browser call counts, stored screenshot hashes, available message hashes and supplemental request equivalence. It parses all 614 returned decisions, checks the skipped task and reconciles the totals for each website. It cannot independently replay historical sites or recover masked parameter values.
