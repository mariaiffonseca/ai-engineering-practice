# Notes

Model: claude-sonnet-5. Data: 10 sample jobs in `data/jobs.json`. Two tools: `search_jobs(work_mode, seniority, keyword)` and `job_details(job_id)`. The first two tests below were done with `search_jobs` only.

## When does the model call the tool?

Each question ran 3 times, each time in a new conversation.

| Question | Type | Called the tool | What happened |
| --- | --- | --- | --- |
| Which junior remote data jobs are there? | needs the tool | 3 of 3 | Same arguments every time, found jobs 1 and 2 |
| Which senior remote ai jobs are there? | needs the tool | 3 of 3 | "AI" found nothing, then "machine learning" found job 9 |
| What is RAG? | doesn't need it | 0 of 3 | Answered directly |
| Is it hard to find a junior job? | ambiguous | 1 of 3 | Searched once; the other two times it offered to search |

The decision was stable when the question was clear and varied when it was ambiguous.

## The tool description changes the behaviour

`search_jobs` only matches the exact text in the job title, so "AI" does not find "Senior Machine Learning Engineer".

| `keyword` description | Runs | After the empty result |
| --- | --- | --- |
| Original | 1 | Suggested "machine learning", but asked before searching |
| Says there are no synonyms, and to try related terms if nothing is found | 4 | Searched "machine learning" by itself in 4 of 4 |

Only the description changed, not the function.

## The tool loop

- One question can take several rounds: `tool_use`, `tool_use`, `end_turn`. That is why the loop is a `while True`.
- One response can ask for several tool calls. In one run, "machine learning" and "artificial intelligence" were requested together. The loop has to run all of them and send all the results back in one message.

## Chaining two tools

Question: "What are the requirements for the senior remote machine learning job?" (1 run)

1. `search_jobs` returned a summary of job 9, including its `id`.
2. `job_details` used that `id` and returned the full posting.
3. The answer listed the four requirements correctly.

The order is not in the code: the model worked it out from the question and the tool descriptions. For this to make sense, `search_jobs` returns only a summary. If it returned the full posting, there would be no reason to call `job_details`. A summary also uses fewer input tokens.

## Tool errors

`job_details` raises a `ValueError` when the id does not exist. The loop catches it and sends the message back in the `tool_result` with `is_error: True`, so the program does not stop and the model can react.

The `tool_result` has to be sent in both cases, success or error, because every `tool_use` needs a matching `tool_result`.

## Limits of this test

Few runs per question, one model and a small invented dataset. These are indications, not proof.
