# Evaluating the RAG system

**Estimated time: 4.5 hours · Topics: RAG evaluation, hit rate, LLM-as-judge**

## Goal

Measure whether the RAG system in [this project](../) works, instead of relying on "it looks fine".

## Before starting

- [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals): lessons 2 and 3.
- [Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval), before step 5. The article is from 2024: the ideas still apply, but the models it names are old.

## Steps

1. Write `questions.json` with 10 questions about the thesis: the correct answer in one sentence and the page where it is.
2. Include 2 questions whose answer is **not** in the thesis.
3. For each question, measure:
   - **Retrieval**: is the right page among the 5 retrieved chunks? (hit rate @5)
   - **Answer**: an LLM judge compares the answer with the correct one and scores 0 or 1.
   - **Refusal**: for the 2 unanswerable questions, did the system refuse?
4. Save the results as a table in `RESULTS.md`.
5. Change one thing (chunk size or k) and run again. Compare.

## Done when

- [ ] `python evaluate.py` prints hit rate, answer accuracy and refusal rate.
- [ ] `RESULTS.md` compares two configurations and draws a conclusion.

## Interview questions this prepares for

- How do you know a RAG system is working? Which metrics do you use?
- What is LLM-as-judge, and what are its risks?
- How do you tell a retrieval error from a generation error?
