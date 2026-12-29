# 02 · Tool use

**Estimated time: 2.5 hours · Topics: tool use, JSON Schema, the tool loop**

## Goal

Give the model a tool that it decides when to call: a function that searches a list of job postings and returns the ones that match a criterion.

## Before starting

- [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101): lessons 4 to 6 (agent loop, tool use, thinking).
- Create `data/jobs.json` with 10 sample jobs: company, title, location, work mode (remote/hybrid), seniority, link.

## Steps

1. Write the function `search_jobs(work_mode, seniority, keyword)` that filters the JSON.
2. Define the tool with a name, a description and an `input_schema` in JSON Schema.
3. Implement the full loop: user question, the model requests the tool (`stop_reason == "tool_use"`), run the function, send back the `tool_result`, the model answers.
4. Test with 3 questions: one that needs the tool, one that doesn't, and one that is ambiguous.
5. Add a second tool (for example `job_details(id)`) and check whether the model chains both.

## Done when

- [ ] The script answers "which junior remote data jobs are there?" using the tool.
- [ ] It answers "what is RAG?" without calling the tool.
- [ ] The loop handles tool errors (for example, an unknown id) and returns them to the model.

## Interview questions this prepares for

- How does the model decide to call a tool?
- What is the difference between tool use and an agent?
- How do you validate the arguments the model sends to a tool?
