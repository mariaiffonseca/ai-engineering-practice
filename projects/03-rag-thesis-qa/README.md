# 03 · Question answering over a thesis (RAG)

**Estimated time: 6 hours · Topics: RAG, chunking, embeddings, citations, evaluation**

## Goal

Build a question-answering system over my master's thesis that answers with page citations and says when it doesn't know.

## Before starting

- RAG section of the course [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api).
- Unit 3 (agentic RAG) of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course).

## Steps

1. **Extract**: read the PDF page by page and keep the text with its page number.
2. **Chunk**: blocks of about 500 tokens with a 50-token overlap. Keep the source page in each chunk.
3. **Embed**: generate embeddings with an open-source model (for example `sentence-transformers/all-MiniLM-L6-v2`) and store them in an index (FAISS, Chroma or a NumPy array).
4. **Retrieve**: for each question, fetch the 5 nearest chunks.
5. **Answer**: send the question and the chunks to Claude, asking for an answer based only on the chunks, with citations like `[p. 12]`. If the answer isn't in the chunks, it must say so.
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
