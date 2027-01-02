---
name: rag-production-systems
title: Build a document question system that holds up in real use
description: How to build retrieval augmented generation, from a first search to a client-ready system, with a post's claims checked.
status: documented
captured: 2027-01-01
---
# Build a document question system that holds up in real use

## Summary
Retrieval augmented generation means: search your own documents, hand the best passages to a model, and have it answer from them with sources. A post by an engineer who builds these for companies says the demo is easy and the work is in messy files, metadata, testing and access control.

## When to use
- The documents are too many or change too often to paste into a prompt.
- People need to see which document an answer came from.
- Skip it for a small set: under about 200,000 tokens (roughly 500 pages), test putting everything in the prompt with caching first.

## The working system
1. **Questions first**: collect 30 to 50 real questions, the document that answers each, and a few that have no answer.
2. **Clean the files**: extract text, score extraction quality, send poor scans to OCR or a human, remove near-duplicates.
3. **Chunk by structure**: keep headings and tables together; start around 200 to 400 tokens with a little overlap.
4. **Add metadata**: source, date, type, owner, who may read it, and a domain field or two.
5. **Add context**: put a short line saying what document and section a chunk came from before indexing it.
6. **Search two ways**: keyword search and meaning search, merged, so exact codes and paraphrases both match.
7. **Rerank**: have a second model reorder a few dozen hits and keep the best handful.
8. **Filter by permission in the search itself**: a passage the user may not read must never reach the model.
9. **Answer with citations**: answer only from the passages, cite each claim, and say when nothing fits.
10. **Treat documents as untrusted**: text inside a file is data, never an instruction.
11. **Test every change**: rerun the questions, then log queries, sources and feedback once people use it.

## Tools
| Job | Catalog id |
|---|---|
| Read PDFs and office files | `docling-project-docling`, `pymupdf-pymupdf`, `microsoft-markitdown` |
| OCR | `tesseract-ocr-tesseract`, `paddlepaddle-paddleocr` |
| Near-duplicates | `ekzhu-datasketch` |
| Chunking | `chonkie-inc-chonkie` |
| Vector store | `qdrant-qdrant`, `pgvector-pgvector` |
| Embeddings and reranking | `flagopen-flagembedding`, `qwenlm-qwen3-embedding`, `huggingface-sentence-transformers` |
| Frameworks | `run-llama-llama-index`, `langchain-ai-langchain`, `langchain-ai-langgraph`, `deepset-ai-haystack` |
| Ready-made products | `infiniflow-ragflow`, `onyx-dot-app-onyx`, `open-webui-open-webui` |
| Linked documents | `microsoft-graphrag`, `hkuds-lightrag` |
| Testing and tracing | `vibrantlabsai-ragas`, `confident-ai-deepeval`, `promptfoo-promptfoo`, `langfuse-langfuse`, `arize-ai-phoenix` |
| Local models | `ollama-ollama`, `vllm-project-vllm` |
| Learning | `nirdiamant-rag-techniques`, `anthropics-claude-cookbooks`, `deeplearning-ai-agentic-rag-llamaindex` |
| Codebases the author studied | `github-openhands-openhands`, `cline-cline` |

## A build order
1. **This repository**: index the catalog and notes with SQLite keyword search and write the test questions. No paid service.
2. **Add meaning search**: one open embedding model, merged with the keyword results. Keep it only if the test score rises.
3. **Add a reranker and cited answers**: measure again, including the questions with no answer.
4. **Client pilot**: one department, one document set, permissions, logs and an agreed score before wider use.

## Claims
| Claim | Verdict | Why |
|---|---|---|
| A 200,000-token model struggles after 100 to 200 pages | partly | Written in 2025; windows and recall have moved, so measure on your own documents. |
| Fine-tuning changes style and does not load a document library | partly | A fair rule of thumb; it is a poor way to keep changing facts, though it does affect knowledge. |
| Keyword plus meaning search with reranking beats plain vector search | sound | Anthropic measured 67 percent fewer failed retrievals with context added and reranking. |
| Metadata work took about 40 percent of development time | unverifiable | One person's account. |
| Deals are worth 50,000 to 200,000 dollars or more | unverifiable | No contracts or evidence shown; do not use it in a sales forecast. |

## Not seen
- The post's newsletter link was not requested.
- The courses were not taken and no tool was run.
- The author's own product was not reviewed.

## Agent instructions
- Start with the test questions, not the framework.
- Never send client documents to an outside service without the client's written approval.
- For health, legal or finance data, get the client's compliance owner involved before indexing.
- Keep the permission filter, citations and a no-answer path in every version.

## Check
On the test questions the right document is in the top five, answers cite it, unanswerable ones are declined, and a user without access gets nothing.

## Sources
- https://www.instagram.com/p/DhKv3ZbFjI3/
- https://libreddit.winscloud.net/r/LLMDevs/comments/1nl9oxo/i_built_rag_systems_for_enterprises_20k_docs
- https://libreddit.winscloud.net/r/LLMDevs/comments/1n98lsf/building_rag_systems_at_enterprise_scale_20k_docs
- https://www.anthropic.com/engineering/contextual-retrieval
