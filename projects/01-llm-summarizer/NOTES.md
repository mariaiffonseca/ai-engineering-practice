# Notes

Model: claude-sonnet-5. Input: chapter 4 of my thesis.

| Run | Prompt | Effort | Input | Output | Cost | Limitations |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | with rule | high | 3766 | 819 | $0.0157 | 4 |
| A2 | with rule | high | 3766 | 916 | $0.0167 | 5 |
| B1 | with rule | low | 3766 | 932 | $0.0169 | 7 |
| B2 | with rule | low | 3766 | 771 | $0.0152 | 6 |
| C1 | no rule | high | 3754 | 763 | $0.0151 | 5 |
| C2 | no rule | low | 3754 | 779 | $0.0153 | 5 |

The rule, in the Limitations section of the system prompt:
"only limitations the chapter states explicitly; do not infer others".
Without it, the prompt only asks for "the limitations of the approach".

## Prompts: with and without the rule

Without the rule, both runs listed limitations that are not in the chapter, such as "may cause some loss of detail". With the rule, these inferences almost disappeared. The rule didn't fix everything. Several runs said the thresholds were not validated by the maintenance team, but the chapter only says that about the weights.

## Effort levels: high and low

I expected low effort to be cheaper, but the average cost was about the same ($0.016). The difference between two identical runs was larger than the difference between effort levels. With the rule, low effort listed tuning details (such as the gamma range) as limitations as limitations. High effort was more selective. Also, high effort listed the missing RUL (Remaining Useful Life) estimate as a limitation in 3 of 3 runs, low effort in 1 of 3.

## What I would use, and why

The prompt with the rule and high effort: same cost, fewer invented limitations and a better selection. The summary still needs to be checked against the chapter.

## Limits of this test

One chapter, one or two runs per configuration, and the quality was judged by hand. These are indications, not proof.