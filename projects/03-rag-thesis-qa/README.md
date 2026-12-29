# 03 · Question answering over a thesis (RAG)

**Estimated time: 8.5 hours, evaluation included · Topics: RAG, chunking, embeddings, citations, evaluation**

## Goal

Build a question-answering system over my master's thesis that answers with page citations and says when it doesn't know.

## Before starting

- [Embeddings guide](https://platform.claude.com/docs/en/build-with-claude/embeddings), before steps 1 to 4.
- [Give Claude the right context](https://academy.claude.com/courses/give-claude-the-right-context): lessons 3 and 4 (citations and search results), before step 5.
- Optional: the RAG section of [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api). The course is retiring soon.
- Optional, after step 5: Anthropic's [RAG notebook](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation), to compare with this solution.
- Optional: Unit 3 (agentic RAG) of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course).

## Steps

1. **Extract**: read the PDF page by page and keep the text with its page number.
2. **Chunk**: blocks of about 500 tokens with a 50-token overlap. Keep the source page in each chunk.
3. **Embed**: generate embeddings with an open-source model (for example `sentence-transformers/all-MiniLM-L6-v2` for English text, or `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` for Portuguese) and store them in an index (FAISS, Chroma or a NumPy array).
4. **Retrieve**: for each question, fetch the 5 nearest chunks.
5. **Answer**: send Claude the question and each chunk as a [`search_result` block](https://platform.claude.com/docs/en/build-with-claude/search-results), with the page in `source` and citations enabled. Ask for an answer based only on the chunks, and print the citations as `[p. 12]`. If the answer isn't in the chunks, it must say so.
6. Evaluate it, following [evaluation/README.md](evaluation/README.md).
7. Write a README with a simple diagram: PDF → chunks → embeddings → index → retrieval → LLM → answer.

## Done when

- [ ] `python ask.py "what is the main contribution of the thesis?"` answers with page citations.
- [ ] An off-topic question returns "I couldn't find that in the thesis".
- [ ] The README explains the choices: chunk size, embedding model, number of chunks (k).
- [ ] The system is evaluated: see [evaluation/](evaluation/).

## Interview questions this prepares for

- How do you choose chunk size and overlap?
- When would you use RAG instead of fine-tuning?
- How do you stop the model from making up answers?
