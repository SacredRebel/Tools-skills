# Category: RAG, Memory & Documents

Document parsing, vector databases, RAG engines and agent memory. Start here when an LLM must read files or remember things.

- Entries: 73 | Featured: 14
- Related topics (cross-category, read these too when they match): [`deep-development-and-agent-orchestration`](../topics/deep-development-and-agent-orchestration.md), [`rag-memory-documents`](../topics/rag-memory-documents.md), [`research-and-knowledge`](../topics/research-and-knowledge.md), [`token-and-cost-management`](../topics/token-and-cost-management.md), [`property-studio`](../topics/property-studio.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **chroma** (platform, Apache-2.0) Open-source search and vector database for AI apps, known for being the simplest to start with. _Use when:_ you want the simplest vector store to prototype RAG. <https://github.com/chroma-core/chroma> `id:chroma-core-chroma`
- **cognee** (platform, Apache-2.0) Cognee is the open-source AI memory platform for agents. Give your AI agents persistent long-term memory with small models for free _Use when:_ you want an open-source memory layer for agents. <https://github.com/topoteretes/cognee> `id:topoteretes-cognee`
- **docling** (library, MIT) Document parsing toolkit that converts PDFs and other files into structured, AI-ready data including layout and tables. _Use when:_ you need to parse PDFs, tables and layouts for AI. <https://github.com/docling-project/docling> `id:docling-project-docling`
- **graphiti** (framework, Apache-2.0) Framework for building real-time, temporally aware knowledge graphs that give AI agents memory. _Use when:_ agents need a real-time knowledge graph memory. <https://github.com/getzep/graphiti> `id:getzep-graphiti`
- **LightRAG** (framework, MIT) EMNLP2025] LightRAG: Simple and Fast Retrieval-Augmented Generation _Use when:_ you want a simple, fast graph-based RAG. <https://github.com/HKUDS/LightRAG> `id:hkuds-lightrag`
- **marker** (utility, Apache-2.0) Convert PDF to markdown + JSON quickly with high accuracy _Use when:_ you need fast accurate PDF to Markdown. <https://github.com/datalab-to/marker> `id:datalab-to-marker`
- **markitdown** (utility, MIT) Python tool for converting files and office documents to Markdown. _Use when:_ files such as PDF, Word and Excel must become clean Markdown for an LLM. <https://github.com/microsoft/markitdown> `id:microsoft-markitdown`
- **mem0** (library, Apache-2.0) The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production. _Use when:_ an agent needs persistent memory across sessions. <https://github.com/mem0ai/mem0> `id:mem0ai-mem0`
- **memvid** (library, Apache-2.0) Memory layer for AI Agents. Replace complex RAG pipelines with a serverless, single-file memory layer. Give your agents instant retrieval and long-term memory. _Use when:_ you want agent memory without running a RAG stack. <https://github.com/memvid/memvid> `id:memvid-memvid`
- **MinerU** (utility) Transforms complex documents like PDFs and Office docs into LLM-ready markdown/JSON for your Agentic workflows. _Use when:_ complex PDFs and Office files must become LLM-ready Markdown or JSON. <https://github.com/opendatalab/MinerU> `id:opendatalab-mineru`
- **qdrant** (platform, Apache-2.0) High-performance vector database and search engine written in Rust, with filtering and a cloud option. _Use when:_ you need a fast vector database with filtering. <https://github.com/qdrant/qdrant> `id:qdrant-qdrant`
- **ragflow** (platform, Apache-2.0) RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure. _Use when:_ you want a full RAG engine with document understanding. <https://github.com/infiniflow/ragflow> `id:infiniflow-ragflow`
- **RepoMapper** (utility, MIT) A tool to produce a map of a codebase within a git repository. Based entirely on the "Repo Map" functionality in Aider.chat _Use when:_ you want a compact map of a repository so agents read less. <https://github.com/pdavis68/RepoMapper> `id:pdavis68-repomapper`
- **unstructured** (library, Apache-2.0) Convert documents to structured data effortlessly. Unstructured is open-source ETL solution for transforming complex documents into clean, structured formats for language models. Visit our website to learn more about our enterprise grade Platform product for production grade workflows, partitioning, enrichments, chunking and embedding. _Use when:_ ingesting many document types into structured data. <https://github.com/Unstructured-IO/unstructured> `id:unstructured-io-unstructured`

## Full list by group (every entry in this category)

Large list (73 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (1) - full detail: [rag-memory-and-documents/agent-skills-and-collections.md](rag-memory-and-documents/agent-skills-and-collections.md)

- **ai-second-brain-skills (LLM wiki)** (agent-skill): an agent keeps losing context and you want a compounding Markdown knowledge folder. `id:jensheitmann-ai-second-brain-skills`

### MCP servers and agent tools (4) - full detail: [rag-memory-and-documents/mcp-servers-and-agent-tools.md](rag-memory-and-documents/mcp-servers-and-agent-tools.md)

- **claude-context** (agent-tool): Claude Code should search an entire codebase semantically through MCP. `id:zilliztech-claude-context`
- **codebase-memory-mcp** (agent-tool): agents need a local graph and memory of your code, docs and infrastructure. `id:deusdata-codebase-memory-mcp`
- **repo-context-mcp** (agent-tool): agents need token-aware context packs and code search over a repo. `id:nduc99911-repo-context-mcp`
- **semble** (agent-tool): agents burn tokens grepping code and you want fast accurate search instead. `id:minishlab-semble`

### Frameworks, libraries and SDKs (30) - full detail: [rag-memory-and-documents/frameworks-libraries-and-sdks.md](rag-memory-and-documents/frameworks-libraries-and-sdks.md)

- **docling** (library): you need to parse PDFs, tables and layouts for AI. `id:docling-project-docling`
- **graphiti** (framework): agents need a real-time knowledge graph memory. `id:getzep-graphiti`
- **LightRAG** (framework): you want a simple, fast graph-based RAG. `id:hkuds-lightrag`
- **mem0** (library): an agent needs persistent memory across sessions. `id:mem0ai-mem0`
- **memvid** (library): you want agent memory without running a RAG stack. `id:memvid-memvid`
- **unstructured** (library): ingesting many document types into structured data. `id:unstructured-io-unstructured`
- **Camelot** (library): Use for area schedules and rent rolls in PDFs. `id:camelot-dev-camelot`
- **Chonkie** (library): Use to compare chunking methods before indexing documents. `id:chonkie-inc-chonkie`
- **datasketch** (library): Use to find near-duplicate documents before they pollute a search index. `id:ekzhu-datasketch`
- **ExtractThinker** (library): Use to build invoice or form processing for a client. `id:enoch3712-extractthinker`
- **FlagEmbedding (BGE)** (library): Use for self-hosted multilingual search and second-pass reranking. `id:flagopen-flagembedding`
- **GPTCache** (library): repeated LLM questions should be answered from a semantic cache. `id:zilliztech-gptcache`
- **graphrag** (framework): questions need relationships across a large document set. `id:microsoft-graphrag`
- **jsPDF** (library): a brand kit, website or campaign needs jsPDF for design and content work. `id:parallax-jspdf`
- **lancedb** (library): you want an embedded vector store with no server. `id:lancedb-lancedb`
- **LangExtract** (library): extracted figures must be checkable against the original document. `id:google-langextract`
- **liteparse** (library): you need a fast, lightweight document parser for LLM pipelines. `id:run-llama-liteparse`
- **mammoth.js** (library): .docx content must be turned into clean HTML or text for an agent or web page. `id:mwilliamson-mammoth-js`
- **PageIndex** (framework): you want reasoning-based retrieval without vector databases. `id:vectifyai-pageindex`
- **pdf-lib** (library): code must merge, split, fill forms in or draw on PDF files in the browser or Node. `id:hopding-pdf-lib`
- **pdf-lib (Cantoo fork)** (library): you need pdf-lib with fixes the original has not released, for example encrypted-PDF handling. `id:cantoo-scribe-pdf-lib`
- **PDF.js** (library): PDF text or page images must be extracted or rendered in the browser. `id:mozilla-pdf-js`
- **pdfplumber** (library): Use to read rent rolls, loan terms and listings out of PDFs. `id:jsvine-pdfplumber`
- **pgvector** (library): you already run Postgres and want vector search inside it. `id:pgvector-pgvector`
- **PyMuPDF** (library): Use to pull dimensions and vector geometry out of plan PDFs; AGPL or commercial. `id:pymupdf-pymupdf`
- **pypdf** (library): Use to fill official PDF forms. `id:py-pdf-pypdf`
- **python-docx-template** (library): Use to fill application and report documents. `id:elapouya-python-docx-template`
- **Sentence Transformers** (library): Use to try different embedding models and rerankers with little code. `id:huggingface-sentence-transformers`
- **WeasyPrint** (library): Use to print reports and letters. `id:kozea-weasyprint`
- **WeKnora** (framework): you want a self-hosted document-to-RAG knowledge platform as an alternative to Notion AI or hosted RAG services. `id:tencent-weknora`

### Apps, platforms, APIs and websites (17) - full detail: [rag-memory-and-documents/apps-platforms-apis-and-websites.md](rag-memory-and-documents/apps-platforms-apis-and-websites.md)

- **chroma** (platform): you want the simplest vector store to prototype RAG. `id:chroma-core-chroma`
- **cognee** (platform): you want an open-source memory layer for agents. `id:topoteretes-cognee`
- **marker** (utility): you need fast accurate PDF to Markdown. `id:datalab-to-marker`
- **markitdown** (utility): files such as PDF, Word and Excel must become clean Markdown for an LLM. `id:microsoft-markitdown`
- **MinerU** (utility): complex PDFs and Office files must become LLM-ready Markdown or JSON. `id:opendatalab-mineru`
- **qdrant** (platform): you need a fast vector database with filtering. `id:qdrant-qdrant`
- **ragflow** (platform): you want a full RAG engine with document understanding. `id:infiniflow-ragflow`
- **RepoMapper** (utility): you want a compact map of a repository so agents read less. `id:pdavis68-repomapper`
- **khoj** (app): you want a self-hostable AI assistant over your notes and the web. `id:khoj-ai-khoj`
- **meilisearch** (platform): you need fast typo-tolerant and hybrid search for a site or app. `id:meilisearch-meilisearch`
- **milvus** (platform): you need a scalable vector database. `id:milvus-io-milvus`
- **Neomas** (app): you want an AI second brain that keeps all notes as local files on a Mac rather than in a cloud workspace. `id:neomas`
- **Onyx** (platform): a team wants ready-made internal search before building one. `id:onyx-dot-app-onyx`
- **python-repomix** (utility): you want to pack a whole repo into one AI-friendly file from Python. `id:andersonby-python-repomix`
- **repo-map** (utility): you want a Markdown tree of a repo with notes on each file. `id:cyanheads-repo-map`
- **SolidKG** (utility): you want an advanced knowledge graph of a codebase for agents. `id:valid-systems-solidkg`
- **weaviate** (platform): you want a vector database that also stores objects and does hybrid search. `id:weaviate-weaviate`

### Models, research and datasets (1) - full detail: [rag-memory-and-documents/models-research-and-datasets.md](rag-memory-and-documents/models-research-and-datasets.md)

- **Qwen3 Embedding and Reranker** (model): open weight retrieval models are needed on your own hardware. `id:qwenlm-qwen3-embedding`

### Learning, examples and other (20) - full detail: [rag-memory-and-documents/learning-examples-and-other.md](rag-memory-and-documents/learning-examples-and-other.md)

- **cc-crossbeam** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:mikeonbreeze-cc-crossbeam`
- **documenso** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:documenso-documenso`
- **docxtemplater** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:open-xml-templating-docxtemplater`
- **ebau** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:inosca-ebau`
- **fdf-utility** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:wesnick-fdf-utility`
- **fdfgen** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:ccnmtl-fdfgen`
- **Form-Flow-AI** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:atharvakarval-dev-form-flow-ai`
- **formPDF** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:nodemode-dev-formpdf`
- **freesign** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:salocin93-freesign`
- **HOUS-permit-portal** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:bcgov-hous-permit-portal`
- **jsreport** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:jsreport-jsreport`
- **lupapiste** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:lupapiste-lupapiste`
- **OpenSign** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:opensignlabs-opensign`
- **paperwing** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:rohanvijaykumar-paperwing`
- **Parchment** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:papyrine-parchment`
- **pdf** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:casualoffice-pdf`
- **pdf-filler-desktop** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:silverstein-pdf-filler-desktop`
- **signcraft** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:steviewonders99-signcraft`
- **SimplePdfGenAPI** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:shuhanmirza-simplepdfgenapi`
- **trexo-pdf-signer** (repository): Use for permit documents, forms and signatures; check it against the property's own country and city. `id:trexolab-solution-trexo-pdf-signer`

