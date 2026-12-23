# AI Engineering Practice

Hands-on AI engineering projects: LLMs, RAG, evaluation, agents and deployment, plus daily SQL and algorithm practice. Each folder has a `README.md` with the goal, the steps, a definition of done, and the technical questions the project helps answer.

## Projects

The projects are listed in the order they make sense: each one builds on the previous.

| # | Project | Topics | Time |
| --- | --- | --- | --- |
| 01 | [Summarizing documents with the Claude API](projects/01-llm-summarizer/) | API, system prompts, streaming, tokens | 2 h |
| 02 | [Tool use](projects/02-llm-tool-use/) | Tools, JSON Schema | 2 h |
| 03 | [Question answering over a thesis (RAG)](projects/03-rag-thesis-qa/) | Chunking, embeddings, citations | 4 h |
| 04 | [Evaluating the RAG system](projects/04-rag-evaluation/) | Hit rate, LLM-as-judge | 2 h |
| 05 | [RAG over insurance policy terms on Azure](projects/05-rag-insurance-azure/) | Azure AI Search, Microsoft Foundry | 4 to 6 h |
| 06 | [Job application assistant](projects/06-job-application-assistant/) | LangGraph, MCP, CI evaluation, Docker | 12 to 15 h |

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
