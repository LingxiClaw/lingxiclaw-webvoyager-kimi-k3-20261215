# Evaluation methodology

[Report](REPORT.md) · [All 615 tasks](TASKS.md) · [Methodology](METHODOLOGY.md) · [Attempts](ATTEMPTS.md) · [Evidence](EVIDENCE.md)

## Fixed dataset

- [Public task repository](https://github.com/LingxiClaw/lingxiclaw-webvoyager-tasks-20261214) and [frozen 615-task JSONL](https://github.com/LingxiClaw/lingxiclaw-webvoyager-tasks-20261214/blob/0e6299de3d572097edc3cbabc6fad7168de87d8e/WebVoyager_615_tasks_20261214.jsonl), published December 14, 2026 at 02:56 UTC.
- SHA-256 `df41ffdb628fc45df660c4eb4f84204df34f5c1fa85d0a2bf7cd2dbd28d0bf8f`, matching the [execution manifest](run/manifest.json) and [local copy](WebVoyager_615_tasks_20261214.jsonl).
- [Upstream sources and prompt-by-prompt comparison](https://github.com/LingxiClaw/lingxiclaw-webvoyager-tasks-20261214#source-and-scope). Om Labs had already excluded 28 canonical IDs. We added and removed zero tasks. We changed only expired travel dates, preserving durations and the weekend requirement for Booking--19. Loading trims surrounding whitespace on two questions (Google Map--15 and Google Search--42). The JSONL bytes remain unchanged.
- The upstream directory name refers to the source dataset. The system evaluated here is Lingxi AI Assistant with Kimi-K3.

## Execution

The [main run](run/manifest.json) started at 03:20:55 UTC and ended at 16:10:00 UTC on December 14, 2026. The scheduler dispatched 615 unique tasks with four concurrent workers. The requested model was explicitly set for the evaluation. All 619 request records identify the same effective Kimi-K3 model. The runtime snapshot also includes a different worker default. Model names in original logs are preserved.

Each attempt allowed 100 counted V2 host calls. Session lifecycle calls are excluded. A batched browser operation counts once and may perform several primitive actions. The highest allowed count observed was 100. For Google Flights--7, 101 calls were attempted and one was refused. Internal tool calls and available retry telemetry are retained in each run record. No further browser attempts were selected based on Judge results.

The runner allowed at most one new session after a chat exception or an explicit error reply. All four actual retries followed HTTP 500. See [attempt details](ATTEMPTS.md) for the distinct causes and the limits of first-attempt evidence.

## Evaluation

The Ark model `doubao-seed-2-0-pro-260215` evaluated the final answer against the prompt and the supplied browser evidence. Requests used JSON object output, temperature 0, up to 4,096 output tokens, up to 15 ordered images, and four concurrent Judge workers. [System prompt](judge_prompt.txt) · [Input and output files](EVIDENCE.md).

The runner generated a single main execution per task ID with the retries documented above. The primary Judge issued 614 requests. Four transport failures generated no model response. A separate Judge batch repeated just those four requests. The original and supplemental message and image hashes match. One execution failed the tool policy and was skipped. The 614 returned decisions and that one execution error account for all 615 outcomes.
