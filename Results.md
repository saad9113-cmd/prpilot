# PRPilot main results

Setup: 30 hand-made snippets (20 with a planted bug, 10 clean), model gemini-3.5-flash-lite, 0 API failures in every run.

| Prompt version | Detection | False-alarm share |
|---|---|---|
| Baseline | 90% (18/20) | 0% |
| + hardcoded-secrets rule | 100% (20/20) | 5% (1 false alarm, clean_6) |
| + error-handling rule, Run 1 | 100% (20/20) | 0% |
| + error-handling rule, Run 2 | 95% (19/20) | 10% (clean_9 false alarm; except_1 flagged line 4 instead of 3) |

Findings:
- Run-to-run results vary slightly for the same prompt.
- The confidence filter (0.5, 0.7, 0.9) changed nothing, because the model rated nearly every comment 0.9 or higher.
- The prompt was tuned on these same cases, so real-world scores will likely be lower.

## Benchmark

30 hand-made snippets: 20 with a planted bug, 10 clean. Model: gemini-3.5-flash-lite.

| Prompt version | Detection | False-alarm share |
|---|---|---|
| Baseline | 90% (18/20) | 0% |
| + hardcoded-secrets rule | 100% (20/20) | 5% |
| + error-handling rule (2 runs) | 95 to 100% | 0 to 10% |

Findings:
- Results vary slightly between runs of the same prompt.
- The confidence filter (0.5, 0.7, 0.9) changed nothing, because the model rated nearly every comment 0.9 or higher.
- One miss in run 2 was a one-line offset (flagged `pass` instead of `except`), not a missed bug.

Limitations: the benchmark is small and synthetic, and the prompt was tuned on the same cases, so scores on real-world code are likely lower.