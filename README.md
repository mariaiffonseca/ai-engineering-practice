# AI Engineering Practice

Hands-on AI engineering projects: LLMs, RAG, evaluation, agents and deployment, plus daily SQL and algorithm practice. Each folder has a `README.md` with the goal, the steps, a definition of done, and the technical questions the project helps answer.

## Projects

The projects are listed in the order they make sense: each one builds on the previous.

| # | Project | Topics | Time |
| --- | --- | --- | --- |
| 01 | [Summarizing documents with the Claude API](projects/01-llm-summarizer/) | API, system prompts, streaming, tokens | 3 h |
| 02 | [Tool use](projects/02-llm-tool-use/) | Tools, JSON Schema | 2.5 h |
| 03 | [Question answering over a thesis (RAG), with evaluation](projects/03-rag-thesis-qa/) | Chunking, embeddings, citations, hit rate, LLM-as-judge | 8.5 h |
| 04 | [RAG over insurance policy terms on Azure](projects/04-rag-insurance-azure/) | Azure AI Search, Microsoft Foundry | 4 to 6 h |
| 05 | [Job application assistant](projects/05-job-application-assistant/) | LangGraph, MCP, CI evaluation, Docker | 12 to 15 h |

## Study plan (projects 01 to 03)

Seven sessions, about 14 hours. Each one pairs a short piece of theory with something that runs. The links are in each project's README.

| Done | Session | Learn | Build | Time |
| --- | --- | --- | --- | --- |
| ☐ | 1 · First request | [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101), lessons 1 to 3 | API key, `.env`, and a `summarize.py` that answers a simple question | 1 h |
| ☐ | 2 · Thesis summary | [Give Claude the right context](https://academy.claude.com/courses/give-claude-the-right-context), lesson 5 | [Project 01](projects/01-llm-summarizer/) complete | 2 h |
| ☐ | 3 · Tool use | Claude Platform 101, lessons 4 to 6 | [Project 02](projects/02-llm-tool-use/) complete | 2.5 h |
| ☐ | 4 · Retrieval | [Embeddings guide](https://platform.claude.com/docs/en/build-with-claude/embeddings) | [Project 03](projects/03-rag-thesis-qa/), steps 1 to 4: a question returns 5 chunks with their pages | 2 h |
| ☐ | 5 · Answers | Give Claude the right context, lessons 3 and 4 | Project 03, step 5: `ask.py` cites pages and refuses off-topic questions | 2 h |
| ☐ | 6 · Evaluation | [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals), lessons 2 and 3 | [Evaluation](projects/03-rag-thesis-qa/evaluation/), steps 1 to 4 | 2.5 h |
| ☐ | 7 · Improvement | [Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval) | Evaluation, step 5: change one thing, measure again, compare. Then write the project 03 README | 2 h |

## Daily practice

- [SQL 50](daily-practice/sql-50/)
- [NeetCode 150](daily-practice/neetcode-150/)

## Structure

```
projects/          code projects, numbered in order
daily-practice/    SQL and algorithm solutions
```

## Conventions

- Python 3.12, one virtual environment per project (`python -m venv .venv`).
- One `requirements.txt` per project.
- API keys live in a `.env` file, which never goes into Git (it is in `.gitignore`).
- Private data (PDFs, CV) lives in `data/private/`, also kept out of Git.
