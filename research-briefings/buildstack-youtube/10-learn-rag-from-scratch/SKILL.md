---
name: build-and-audit-rag-pipeline
description: Build, evaluate, debug, and modernize a retrieval-augmented generation pipeline using the architecture taught in freeCodeCamp/Lance Martin's 2024 RAG-from-scratch course, with production safeguards the course itself does not cover.
---

# Build and audit a RAG pipeline

Use this skill when a user needs question answering or analysis over a private corpus — municipal code, plan/spec text, product manuals, investor documents, research notes, or the tools catalog — and the answer must be grounded in retrievable evidence rather than model memory.

## When to use

Use this procedure when:

- The answer depends on private, changing, large, or permissioned documents.
- You need citations/provenance and an audit trail.
- Retrieval failure is costly and must be detected rather than hidden.
- The corpus can be represented as text or text extracted from documents.
- You can create even a small evaluation set before shipping.

## When not to use

Do **not** use this procedure as the whole solution when:

- The task is deterministic arithmetic, database lookup, or exact symbolic calculation — use a database, calculator, spreadsheet, or solver directly.
- The primary evidence is visual geometry, CAD/BIM objects, drawings, photos or video. Text-only RAG does not parse those reliably; add a vision/CAD/BIM extraction stage first.
- The user needs live transactional writes or actions; retrieval is only the evidence layer.
- There is no permission to expose the retrieved documents to the selected model/provider.
- Latency or cost constraints make multiple LLM grading passes unacceptable.

## Prerequisites

1. A scoped corpus with document IDs, source URLs or file paths, effective dates, permissions and revision metadata.
2. A model/provider policy: hosted API, local model, or mixed. Confirm data exposure and license constraints.
3. API keys stored in environment variables or a secret manager. Never hard-code or commit them.
4. Python environment with pinned dependencies. The course used unpinned installs such as:

   ```bash
   pip install langchain_community tiktoken langchain-openai langchainhub chromadb langchain
   # later examples add: youtube-transcript-api pytube cohere
   # graph examples add: langgraph tavily-python
   ```

   Do not copy those unpinned commands blindly into production. Create a constraints file after confirming current upstream compatibility:

   ```bash
   python -m venv .venv
   # activate it, then install the currently verified compatible versions
   python -m pip install --upgrade pip
   python -m pip freeze > constraints.txt
   ```

5. Observability. LangSmith is the course's example, but any trace/log store that captures inputs, outputs, prompts, retrieval results, model versions, latency and cost can satisfy the requirement.
6. A minimum evaluation set: 20–50 real questions with known relevant source IDs/passages and expected answer behavior. The course does not build this; production requires it.

## Core mental model

RAG is a pipeline, not a single vector search:

1. **Index**: parse documents, choose parent evidence units, derive retrieval units, embed/index them.
2. **Analyze/route the query**: rewrite, decompose, classify, construct structured filters, or choose a datasource.
3. **Retrieve**: fetch candidate evidence using dense, sparse, metadata-filtered, hierarchical, or token-level search.
4. **Rank/filter**: fuse, rerank, grade, and/or drop irrelevant evidence.
5. **Generate**: explicitly format evidence into the model input and require grounded output.
6. **Verify/retry**: grade groundedness and answer usefulness; rewrite, search elsewhere, or abstain within strict iteration limits.

## Procedure

### 1. Define the evidence contract before indexing

Write down:

- What counts as a parent document or answerable evidence unit? Examples: one municipal code section, one plan sheet plus revision, one spec section, one complete investor memo, one product manual section.
- What metadata is mandatory? Minimum recommended fields:

  ```text
  doc_id, parent_id, source_uri, title, jurisdiction_or_project, document_type,
  section_or_sheet, effective_date, revision, acl_tags, ingestion_hash, extraction_method
  ```

- What must never be answered without evidence? Examples: zoning allowances, quantities, costs, investor returns, legal/code compliance.
- What freshness means: effective date, crawl date, revision date, superseded status.

Stop if these are undefined. Embedding first and inventing metadata later creates un-debuggable indexes.

### 2. Parse and normalize with provenance

For HTML, the course's quickstart pattern is still a good example of deliberate parsing:

```python
import bs4
from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader(
    web_paths=("https://lilianweng.github.io/posts/2023-06-23-agent/",),
    bs_kwargs=dict(
        parse_only=bs4.SoupStrainer(
            class_=("post-content", "post-title", "post-header")
        )
    ),
)
docs = loader.load()
```

Adapt the parser to the real corpus. Preserve raw source location and extraction method. For PDFs/plans/specs, keep page/sheet coordinates when available; do not flatten away provenance needed for audit.

### 3. Choose parent units first, retrieval units second

Do not start with an arbitrary chunk size.

- **Parent unit**: what the generator/citation system should return — a full code section, full spec section, complete short document, or controlled excerpt with surrounding context.
- **Retrieval unit**: what is embedded or indexed — a chunk, proposition, summary, metadata record, table row, or hierarchical cluster summary.

Useful patterns from the course:

1. **Chunk retrieval baseline**: split parent text into moderate token chunks with overlap.
2. **Multi-representation indexing**: embed concise summaries/propositions but retrieve the full parent document.
3. **Parent-document retrieval**: embed smaller children but return their parent context.
4. **RAPTOR-style hierarchy**: cluster related units, summarize clusters recursively, index leaves and summaries when cross-document synthesis matters.
5. **Token-level retrieval** such as ColBERT when exact terms, labels, symbols or fine-grained wording matter and the infrastructure cost is justified.

The tutorial examples used chunk settings of 1000 characters/200 overlap in a quickstart, 300 tokens/50 overlap in detailed indexing, 250 tokens/0 overlap in CRAG, and 512 tokens/0 overlap in the Cohere adaptive demo. These are **examples, not recommendations**. Measure on your corpus.

### 4. Build the smallest working baseline first

Baseline recipe:

1. Parse documents.
2. Create retrieval units and metadata.
3. Embed with one explicitly named embedding model. Record the exact model name/version. The course calls `OpenAIEmbeddings()` without naming a model; do not copy that ambiguity.
4. Store vectors plus raw text and metadata in a vector index.
5. Retrieve top-k for a test question.
6. Inspect the actual returned documents before involving an LLM.
7. Explicitly format context. Do not rely on implicit serialization of Document objects.

Minimal formatting function:

```python
def format_docs(docs):
    return "\n\n".join(
        f"[source: {d.metadata.get('source_uri', 'unknown')} | "
        f"section: {d.metadata.get('section_or_sheet', 'unknown')}]\n"
        f"{d.page_content}"
        for d in docs
    )
```

The course's public hub prompt was:

```text
You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Use three sentences maximum and keep the answer concise.
Question: {question} 
Context: {context} 
Answer:
```

Use it only as a starting template. Production answers normally need citations, uncertainty handling, scope limits and a citation format. The “three sentences maximum” rule is often too restrictive.

### 5. Inspect retrieval before generation

For every test question record:

- Rewritten/original query
- Datasource/route chosen
- Metadata filters
- Candidate IDs and scores/ranks
- Final context IDs passed to the generator
- Model name/version, prompt template hash, token counts, latency, cost
- Final answer and citation/source list

If retrieval is wrong, do not tune the generation prompt first. Fix parsing, metadata, retrieval units, embedding consistency, index contents, filters, k, or ranking.

### 6. Add query transformation only for a measured reason

Choose one or more, not all by default.

#### 6a. Multi-Query — ambiguous or underspecified recall

Course prompt:

```text
You are an AI language model assistant. Your task is to generate five 
different versions of the given user question to retrieve relevant documents from a vector 
database. By generating multiple perspectives on the user question, your goal is to help
the user overcome some of the limitations of the distance-based similarity search. 
Provide these alternative questions separated by newlines. Original question: {question}
```

Use when one wording may miss relevant evidence. Risks: extra cost, noisy perspectives, unordered union. Prefer structured output instead of newline parsing in new implementations.

#### 6b. RAG-Fusion — combine multiple result lists with rank information

Course prompt:

```text
You are a helpful assistant that generates multiple search queries based on a single input query. 
Generate multiple search queries related to: {question} 
Output (4 queries):
```

Reciprocal rank fusion adds `1 / (rank + k)` per ranked list, with `k=60` in the tutorial. Use when variants retrieve overlapping but not identical evidence. It does not judge truth; it only fuses ranks.

#### 6c. Decomposition — multi-part or dependent questions

Course prompt:

```text
You are a helpful assistant that generates multiple sub-questions related to an input question. 
The goal is to break down the input into a set of sub-problems / sub-questions that can be answers in isolation. 
Generate multiple search queries related to: {question} 
Output (3 queries):
```

Use recursive answering when later subquestions depend on earlier answers. Use independent answering plus synthesis when subquestions are parallel. Track each subquestion's evidence separately. Errors compound in recursive mode.

#### 6d. Step-Back — overly narrow conceptual question

System instruction from the course:

```text
You are an expert at world knowledge. Your task is to step back and paraphrase a question to a more generic step-back question, which is easier to answer. Here are a few examples:
```

Retrieve for both the original and abstracted question. Use sparingly; abstraction can discard constraints.

#### 6e. HyDE — short question versus long-passage mismatch

Course prompt:

```text
Please write a scientific paper passage to answer the question
Question: {question}
Passage:
```

Embed the hypothetical passage only as a retrieval query. Never treat it as factual evidence. Measure benefit; Lance himself notes the toy demo may retrieve the same documents as the raw question.

### 7. Add routing and query construction when the corpus has structure

Use structured output or tool calling to produce machine-checkable objects, not prose.

Example logical-route schema from the 2024 tutorial:

```python
class RouteQuery(BaseModel):
    """Route a user query to the most relevant datasource."""
    datasource: Literal["python_docs", "js_docs", "golang_docs"]
```

Router instruction:

```text
You are an expert at routing a user question to the appropriate data source.

Based on the programming language the question is referring to, route it to the relevant data source.
```

For real corpora, include an explicit fallback such as `unknown`, `general`, or `human_review`. Do not force every question into a wrong literal label.

For metadata filtering, design a schema around real fields. Example fields from the tutorial: content search, title search, min/max views, earliest/latest publish date, min/max length. For zoning/plan/product/investor data, use jurisdiction, document type, effective date, sheet, revision, supplier, asset type, etc.

Validate outputs. In the tutorial, “published before 2024” incorrectly produced an **earliest** date of 2024-01-01. Schema validation did not catch a semantic error. Add tests and operator-specific assertions.

### 8. Add reranking when precision is the bottleneck

Options:

- Reciprocal rank fusion across query variants.
- A neural cross-encoder or hosted reranker such as Cohere Rerank.
- Token-level retrieval/ranking such as ColBERT.
- LLM relevance grading for high-stakes filtering.

The companion notebook's Cohere pattern was:

```python
retriever = vectorstore.as_retriever(search_kwargs={"k": 10})
compressor = CohereRerank()
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, base_retriever=retriever
)
compressed_docs = compression_retriever.get_relevant_documents(question)
```

Modernize class names/imports against current docs. Measure whether reranking improves hit rate enough to justify cost/latency.

### 9. Implement corrective retrieval as a bounded state machine

Use corrective RAG when retrieval can silently fail or the question may be outside the index.

Minimum gates:

1. **Document relevance grader** — is each retrieved document relevant?
2. **Query rewrite** — improve query when evidence is insufficient.
3. **Fallback search** — web, alternate index, or human evidence request.
4. **Hallucination grader** — is the answer supported by retrieved evidence?
5. **Answer grader** — does the answer resolve the user's question?

The course's document-grader instruction was:

```text
You are a grader assessing relevance of a retrieved document to a user question. 
If the document contains keyword(s) or semantic meaning related to the user question, grade it as relevant. 
Give a binary score 'yes' or 'no' score to indicate whether the document is relevant to the question.
```

The hallucination grader instruction was:

```text
You are a grader assessing whether an LLM generation is grounded in / supported by a set of retrieved facts. 
Give a binary score 'yes' or 'no'. 'Yes' means that the answer is grounded in / supported by the set of facts.
```

The answer grader instruction was:

```text
You are a grader assessing whether an answer addresses / resolves a question 
Give a binary score 'yes' or 'no'. Yes' means that the answer resolves the question.
```

Production requirements the demo omits:

```python
MAX_REWRITE_LOOPS = 1
MAX_REGENERATION_LOOPS = 1
MAX_TOTAL_LLM_CALLS = 8
```

- Separate local evidence, web evidence and model-memory fallback in the state object.
- Preserve source metadata through every transformation.
- If all evidence fails, abstain or request better evidence. Do not force an answer.
- Log every grader input/output; never hide grader uncertainty.
- Treat binary structured output as format control, not truth.

### 10. Evaluate systematically

Before and after every enhancement, measure:

- Retrieval recall/hit rate: was at least one known relevant source retrieved?
- Precision/context noise: how much irrelevant material entered the prompt?
- Groundedness: are answer claims supported by cited evidence?
- Answer usefulness: does it actually answer the question?
- Abstention correctness: does it correctly say insufficient evidence?
- Latency/cost per question and per correction loop.
- Failure classes: wrong datasource, bad metadata filter, missing document, stale document, hallucinated number, irrelevant web result.

Use fast unit-test-like checks for every code/prompt change. Use deeper model/human review on a cadence. The video references Hamel Husain's evaluation essay conceptually but does not implement the eval harness — you must.

### 11. Modernize the 2024 tutorial code deliberately

Known dated elements in the video:

- `langchain_core.pydantic_v1` compatibility imports.
- `retriever.get_relevant_documents(...)` rather than modern `invoke` in several examples.
- beta warnings for `with_structured_output` and LangChain `loads`.
- unpinned `pip install` commands.
- `OpenAIEmbeddings()` without an explicit model name.
- 2024 model choices (`gpt-3.5-turbo`, `gpt-3.5-turbo-0125`, `command-r`) that may be deprecated, renamed, or inferior now.
- Cohere Command R research weights are CC-BY-NC/non-commercial; “open weights” does not mean permissive open source.

Modernization procedure:

1. Freeze the historical example in a scratch environment if exact reproduction matters.
2. Read current official LangChain/LangGraph/provider docs; do not guess import paths.
3. Choose explicit current model names and record them in metadata.
4. Port one notebook cell at a time with tests.
5. Replace newline parsing with structured outputs.
6. Replace implicit Document serialization with explicit context formatting.
7. Re-run retrieval and end-answer evaluations before accepting the port.

## Failure modes and fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| No documents returned | loader parsed nothing; index empty; wrong collection; metadata filter too restrictive | inspect raw parsed docs, count index records, run unfiltered diagnostic query |
| Irrelevant documents returned | wrong embedding model, poor retrieval unit, vague query, wrong route | verify embedding consistency, inspect chunks/parents, test metadata/routing, use rewrite/rerank only after baseline diagnosis |
| Correct retrieval but wrong answer | prompt formatting loss, context truncation, weak model, conflicting instructions | print exact rendered prompt, explicit source formatting, increase/evidence-select context, tighten grounded-answer instructions |
| Answer hallucinates numbers or code requirements | insufficient evidence, model completing gaps | force citations per claim, abstain on missing evidence, add hallucination gate and human review |
| Structured extraction syntactically valid but semantically wrong | schema validation only checks shape | add unit tests for operators/date logic, examples, and semantic validators |
| Multi-query floods context | union has no ranking, too many variants | cap variants and final context, use RRF or reranker, dedupe semantically |
| Corrective loop never ends | no iteration cap, grader oscillation | max rewrite/regeneration loops, max LLM calls, abstention path |
| Web fallback contaminates answer | low-quality or irrelevant web results mixed with trusted local evidence | provenance separation, source ranking, citation labels, domain allowlist, human review for high-stakes output |
| Long context still misses facts | recency/position effects, subtle facts, overloaded prompt | retrieve less but better evidence, document hierarchy, citation-aware composition, re-test multi-needle behavior on your corpus |
| Local model too slow | model too large for hardware or graph makes many calls | use smaller grader model, limit loops, batch/cache, hosted model for latency-sensitive path |

## Mistakes to avoid

- Treating tutorial chunk sizes as universal constants.
- Believing a large context window guarantees retrieval.
- Indexing chunks before deciding what the parent evidence/citation unit should be.
- Debugging generation before inspecting retrieval.
- Passing a hypothetical HyDE document to the generator as evidence.
- Treating structured yes/no output as correctness rather than format control.
- Letting an agent loop without cost, time or iteration limits.
- Omitting effective dates, revisions, permissions or source URIs from metadata.
- Copying 2024 package imports/model names into a current production system without checking upstream docs.
- Claiming a method improves retrieval because it is conceptually attractive; measure it.

## Application blueprint distillation

- **LA zoning / lot research:** index municipal code sections with jurisdiction, district, section and effective-date metadata. Use query construction, routing, parent-section retrieval and corrective fallback. GIS geometry remains separate.
- **Floor plans / estimates:** retrieve over plan notes, sheets, schedules, specifications and cost evidence. Decompose estimate questions, return parent evidence for audit, and never infer missing quantities.
- **EU building-material product shop:** index concise normalized product attributes while preserving full supplier/manual records. Filter by certification, country, unit system, dimensions, lead time and supplier capability. RAG improves discovery/QA, not 3D geometry generation.
- **Investor numbers:** use hierarchical summaries across offering memoranda, rent rolls, leases and comp evidence; decompose underwriting questions; require evidence or abstention for every number.
- **3D concept houses:** only indirect. Use RAG for briefs, precedents, codes and product documentation; do not expect it to parse or generate spatial models.

## Definition of done

A RAG implementation is not done until all are true:

1. Every answer can cite evidence IDs/source URIs.
2. Retrieval inputs/outputs are inspectable independent of generation.
3. Evaluation covers retrieval, groundedness, usefulness, abstention, latency and cost.
4. Corrective loops have hard iteration/call limits.
5. Metadata filters and routing decisions are validated with test cases.
6. Versions of models, embedding models, prompts and dependencies are recorded.
7. Web/model-memory fallback is labeled and never silently mixed with trusted local evidence.
8. Missing evidence produces an explicit insufficient-evidence response rather than a guessed answer.
