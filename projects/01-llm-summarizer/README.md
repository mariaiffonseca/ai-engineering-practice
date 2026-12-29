# 01 · Summarizing documents with the Claude API

**Estimated time: 3 hours · Topics: Claude API, system prompts, streaming, tokens**

## Goal

Build a first LLM application: a Python script that reads a chapter of my master's thesis and returns a structured summary. It covers API requests, system prompts, streaming and token counting.

## Before starting

- [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101): lessons 1 to 3.
- [Give Claude the right context](https://academy.claude.com/courses/give-claude-the-right-context): lesson 5 (request size and cost).
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), for the system prompt.
- Create a key at [platform.claude.com](https://platform.claude.com/) (option "Somewhere else"), check that the account has credit, and store it in `.env` as `ANTHROPIC_API_KEY`.
- Export a thesis chapter to text (`pdftotext` or `pypdf`) and save it as `data/private/chapter.txt`. That folder and the PDF do not go into Git.

## Steps

1. `pip install anthropic python-dotenv` and create `summarize.py`.
2. Send the chapter with a system prompt that sets the role ("you are a scientific reviewer") and the output format: title, 3 contributions, method, limitations.
3. Stream the response to the terminal.
4. At the end, print input and output tokens (`response.usage`) and the approximate cost.
5. Try two `effort` levels (`output_config`) and two different system prompts. Write down the differences in `NOTES.md`. Recent Claude models no longer use `temperature`, so learn it as theory only.

## Done when

- [ ] `python summarize.py data/private/chapter.txt` returns the summary in the requested format.
- [ ] `NOTES.md` compares at least 2 prompt variants and 2 `effort` levels.
- [ ] No keys or PDFs are in the repository.

## Interview questions this prepares for

- What is a token, and how is the cost of a request calculated?
- What is the system prompt for, and what changes with temperature?
- How would you handle a document larger than the context window?
