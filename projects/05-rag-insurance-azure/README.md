# 05 · RAG over insurance policy terms on Azure

**Estimated time: 4 to 6 hours · Topics: Azure AI Search, Microsoft Foundry, hybrid search, content filters**

## Goal

Take the RAG system from projects 03 and 04 to the cloud, using the services that companies on Microsoft Azure ask for. An assistant that answers questions about public insurance policy terms, citing the clause and the page, using Azure AI Search and a model in Microsoft Foundry.

## Before starting

- An Azure free account (USD 200 credit for 30 days) and a resource group just for this, with a budget alert.
- Quickstart [Generative search (RAG) with Azure AI Search](https://learn.microsoft.com/en-us/azure/search/search-get-started-rag), Python version.
- To go deeper: the [classic RAG tutorial in 5 notebooks](https://github.com/Azure-Samples/azure-search-classic-rag).

## Steps

1. **Data**: collect 3 to 5 public PDFs of insurance policy terms (car, health, home) from Portuguese insurers. The PDFs do not go into Git: keep only the links in `data/sources.md`.
2. **Indexing**: create an Azure AI Search index with the fields `content`, `vector`, `product`, `insurer`, `clause`, `page`. Split by clause whenever possible, rather than by a fixed number of tokens.
3. **Retrieval**: use hybrid search (text + vector) and, if your tier allows it, the semantic ranker. Filter by `product` when the question names one.
4. **Answer**: a chat model in Foundry answers only from the retrieved passages, cites `[Insurer, Clause X, p. N]`, and says when the information isn't in the policy terms.
5. **Evaluation**: write 15 questions in `evaluation/questions.json` (for example "does the car policy cover broken glass?"), with the correct answer and clause. Measure retrieval hit rate, answer accuracy and refusals. Save the results in `evaluation/RESULTS.md`.
6. **Safety**: turn on a content filter in Foundry and test a question that contains a prompt injection.
7. **README**: an architecture diagram (PDF → AI Search → Foundry → answer), the observed cost per question, and 3 technical decisions with the reasoning.
8. **Delete the resources** at the end so you don't spend credit.

## Done when

- [ ] `python ask.py "does the health policy cover dental care?"` answers with citations.
- [ ] A question that the policy terms don't answer returns "I couldn't find that in the policy terms".
- [ ] `RESULTS.md` has the 3 metrics.
- [ ] A 2-minute answer to "have you used Azure?" is in `PITCH.md`, with numbers from this project.

## Interview questions this prepares for

- Have you used Azure? For what?
- Why split by clause rather than by fixed size?
- How do you make sure the assistant doesn't invent coverage?
- How much does each question cost, and how would you reduce it?
- How would you take this to production (Foundry, CI/CD, monitoring)?
