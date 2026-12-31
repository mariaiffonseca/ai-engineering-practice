# Notes

Model: claude-sonnet-5. Data: 10 sample jobs in `data/jobs.json`. One tool: `search_jobs(work_mode, seniority, keyword)`.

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

## Limits of this test

Few runs per question, one model and a small invented dataset. These are indications, not proof.
