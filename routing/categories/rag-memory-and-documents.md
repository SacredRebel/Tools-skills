# Category: RAG, Memory & Documents

Document parsing, vector databases, RAG engines and agent memory. Start here when an LLM must read files or remember things.

- Entries: 44 | Featured: 14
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

### Agent skills and collections (1)

- **ai-second-brain-skills (LLM wiki)** (agent-skill, MIT) Two Claude Code skills that set up and self-heal a Markdown LLM wiki from raw sources, without a database or embeddings. _Use when:_ an agent keeps losing context and you want a compounding Markdown knowledge folder. <https://github.com/JensHeitmann/ai-second-brain-skills> `id:jensheitmann-ai-second-brain-skills`

### MCP servers and agent tools (4)

- **claude-context** (agent-tool, MIT) Code search MCP for Claude Code. Make entire codebase the context for any coding agent. _Use when:_ Claude Code should search an entire codebase semantically through MCP. <https://github.com/zilliztech/claude-context> `id:zilliztech-claude-context`
- **codebase-memory-mcp** (agent-tool, MIT) Local code intelligence for developers and AI agents. Connect code, docs and infrastructure in a persistent graph, with CBM Lens, MCP tools, agent integrations and change-aware test selection. _Use when:_ agents need a local graph and memory of your code, docs and infrastructure. <https://github.com/DeusData/codebase-memory-mcp> `id:deusdata-codebase-memory-mcp`
- **repo-context-mcp** (agent-tool, MIT) MCP server: repo map, code search, and token-aware context packs for AI coding agents _Use when:_ agents need token-aware context packs and code search over a repo. <https://github.com/nduc99911/repo-context-mcp> `id:nduc99911-repo-context-mcp`
- **semble** (agent-tool, MIT) Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read _Use when:_ agents burn tokens grepping code and you want fast accurate search instead. <https://github.com/MinishLab/semble> `id:minishlab-semble`

### Frameworks, libraries and SDKs (23)

- **docling** (library, MIT) Document parsing toolkit that converts PDFs and other files into structured, AI-ready data including layout and tables. _Use when:_ you need to parse PDFs, tables and layouts for AI. <https://github.com/docling-project/docling> `id:docling-project-docling`
- **graphiti** (framework, Apache-2.0) Framework for building real-time, temporally aware knowledge graphs that give AI agents memory. _Use when:_ agents need a real-time knowledge graph memory. <https://github.com/getzep/graphiti> `id:getzep-graphiti`
- **LightRAG** (framework, MIT) EMNLP2025] LightRAG: Simple and Fast Retrieval-Augmented Generation _Use when:_ you want a simple, fast graph-based RAG. <https://github.com/HKUDS/LightRAG> `id:hkuds-lightrag`
- **mem0** (library, Apache-2.0) The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production. _Use when:_ an agent needs persistent memory across sessions. <https://github.com/mem0ai/mem0> `id:mem0ai-mem0`
- **memvid** (library, Apache-2.0) Memory layer for AI Agents. Replace complex RAG pipelines with a serverless, single-file memory layer. Give your agents instant retrieval and long-term memory. _Use when:_ you want agent memory without running a RAG stack. <https://github.com/memvid/memvid> `id:memvid-memvid`
- **unstructured** (library, Apache-2.0) Convert documents to structured data effortlessly. Unstructured is open-source ETL solution for transforming complex documents into clean, structured formats for language models. Visit our website to learn more about our enterprise grade Platform product for production grade workflows, partitioning, enrichments, chunking and embedding. _Use when:_ ingesting many document types into structured data. <https://github.com/Unstructured-IO/unstructured> `id:unstructured-io-unstructured`
- **Camelot** (library, MIT) Extracts tables from text based PDFs. _Use when:_ Use for area schedules and rent rolls in PDFs. <https://github.com/camelot-dev/camelot> `id:camelot-dev-camelot`
- **GPTCache** (library, MIT) Semantic cache for LLMs. Fully integrated with LangChain and llama_index. _Use when:_ repeated LLM questions should be answered from a semantic cache. <https://github.com/zilliztech/GPTCache> `id:zilliztech-gptcache`
- **graphrag** (framework, MIT) A modular graph-based Retrieval-Augmented Generation (RAG) system _Use when:_ questions need relationships across a large document set. <https://github.com/microsoft/graphrag> `id:microsoft-graphrag`
- **lancedb** (library, Apache-2.0) Developer-friendly OSS embedded retrieval library for multimodal AI. Search More; Manage Less. _Use when:_ you want an embedded vector store with no server. <https://github.com/lancedb/lancedb> `id:lancedb-lancedb`
- **liteparse** (library, Apache-2.0) Fast open-source document parser from LlamaIndex for turning files into text for LLM pipelines. _Use when:_ you need a fast, lightweight document parser for LLM pipelines. <https://github.com/run-llama/liteparse> `id:run-llama-liteparse`
- **mammoth.js** (library, BSD-2-Clause) Converts Word .docx documents to HTML and plain text. _Use when:_ .docx content must be turned into clean HTML or text for an agent or web page. <https://github.com/mwilliamson/mammoth.js> `id:mwilliamson-mammoth-js`
- **PageIndex** (framework, MIT) PageIndex: Document Index for Vectorless, Reasoning-based RAG _Use when:_ you want reasoning-based retrieval without vector databases. <https://github.com/VectifyAI/PageIndex> `id:vectifyai-pageindex`
- **pdf-lib** (library, MIT) Library to create and modify PDF documents in any JavaScript environment. _Use when:_ code must merge, split, fill forms in or draw on PDF files in the browser or Node. <https://github.com/Hopding/pdf-lib> `id:hopding-pdf-lib`
- **pdf-lib (Cantoo fork)** (library, MIT) Maintained fork of pdf-lib for creating and modifying PDF documents in JavaScript. _Use when:_ you need pdf-lib with fixes the original has not released, for example encrypted-PDF handling. <https://github.com/cantoo-scribe/pdf-lib> `id:cantoo-scribe-pdf-lib`
- **PDF.js** (library, Apache-2.0) PDF reader and renderer written in JavaScript, maintained by Mozilla. _Use when:_ PDF text or page images must be extracted or rendered in the browser. <https://github.com/mozilla/pdf.js> `id:mozilla-pdf-js`
- **pdfplumber** (library, MIT) Extracts text and tables from PDFs. _Use when:_ Use to read rent rolls, loan terms and listings out of PDFs. <https://github.com/jsvine/pdfplumber> `id:jsvine-pdfplumber`
- **pgvector** (library) Postgres extension for vector similarity search, so embeddings live next to your relational data. _Use when:_ you already run Postgres and want vector search inside it. <https://github.com/pgvector/pgvector> `id:pgvector-pgvector`
- **PyMuPDF** (library, AGPL-3.0) Reads text, vector lines and images from PDFs. _Use when:_ Use to pull dimensions and vector geometry out of plan PDFs; AGPL or commercial. <https://github.com/pymupdf/PyMuPDF> `id:pymupdf-pymupdf`
- **pypdf** (library, unknown) Split, merge and fill PDFs in pure Python. _Use when:_ Use to fill official PDF forms. <https://github.com/py-pdf/pypdf> `id:py-pdf-pypdf`
- **python-docx-template** (library, LGPL-2.1) Fill Word templates with data. _Use when:_ Use to fill application and report documents. <https://github.com/elapouya/python-docx-template> `id:elapouya-python-docx-template`
- **WeasyPrint** (library, BSD-3-Clause) Turns HTML and CSS into PDF documents. _Use when:_ Use to print reports and letters. <https://github.com/Kozea/WeasyPrint> `id:kozea-weasyprint`
- **WeKnora** (framework, MIT (third-party components excepted)) Tencent's open-source LLM knowledge platform that turns raw documents into a queryable RAG store, a reasoning agent and a self-maintaining wiki. _Use when:_ you want a self-hosted document-to-RAG knowledge platform as an alternative to Notion AI or hosted RAG services. <https://github.com/Tencent/WeKnora> `id:tencent-weknora`

### Apps, platforms, APIs and websites (16)

- **chroma** (platform, Apache-2.0) Open-source search and vector database for AI apps, known for being the simplest to start with. _Use when:_ you want the simplest vector store to prototype RAG. <https://github.com/chroma-core/chroma> `id:chroma-core-chroma`
- **cognee** (platform, Apache-2.0) Cognee is the open-source AI memory platform for agents. Give your AI agents persistent long-term memory with small models for free _Use when:_ you want an open-source memory layer for agents. <https://github.com/topoteretes/cognee> `id:topoteretes-cognee`
- **marker** (utility, Apache-2.0) Convert PDF to markdown + JSON quickly with high accuracy _Use when:_ you need fast accurate PDF to Markdown. <https://github.com/datalab-to/marker> `id:datalab-to-marker`
- **markitdown** (utility, MIT) Python tool for converting files and office documents to Markdown. _Use when:_ files such as PDF, Word and Excel must become clean Markdown for an LLM. <https://github.com/microsoft/markitdown> `id:microsoft-markitdown`
- **MinerU** (utility) Transforms complex documents like PDFs and Office docs into LLM-ready markdown/JSON for your Agentic workflows. _Use when:_ complex PDFs and Office files must become LLM-ready Markdown or JSON. <https://github.com/opendatalab/MinerU> `id:opendatalab-mineru`
- **qdrant** (platform, Apache-2.0) High-performance vector database and search engine written in Rust, with filtering and a cloud option. _Use when:_ you need a fast vector database with filtering. <https://github.com/qdrant/qdrant> `id:qdrant-qdrant`
- **ragflow** (platform, Apache-2.0) RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure. _Use when:_ you want a full RAG engine with document understanding. <https://github.com/infiniflow/ragflow> `id:infiniflow-ragflow`
- **RepoMapper** (utility, MIT) A tool to produce a map of a codebase within a git repository. Based entirely on the "Repo Map" functionality in Aider.chat _Use when:_ you want a compact map of a repository so agents read less. <https://github.com/pdavis68/RepoMapper> `id:pdavis68-repomapper`
- **khoj** (app, AGPL-3.0) Your AI second brain. Self-hostable. Get answers from the web or your docs. Build custom agents, schedule automations, do deep research. Turn any online or local LLM into your personal, autonomous AI (gpt, claude, gemini, llama, qwen, mistral). Get started - free. _Use when:_ you want a self-hostable AI assistant over your notes and the web. <https://github.com/khoj-ai/khoj> `id:khoj-ai-khoj`
- **meilisearch** (platform) A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications. _Use when:_ you need fast typo-tolerant and hybrid search for a site or app. <https://github.com/meilisearch/meilisearch> `id:meilisearch-meilisearch`
- **milvus** (platform, Apache-2.0) Milvus is a high-performance, cloud-native vector database built for scalable vector ANN search _Use when:_ you need a scalable vector database. <https://github.com/milvus-io/milvus> `id:milvus-io-milvus`
- **Neomas** (app) Local-first AI knowledge-management app for macOS that connects notes and documents into a personal memory you own as files. _Use when:_ you want an AI second brain that keeps all notes as local files on a Mac rather than in a cloud workspace. <https://neomas.app/> `id:neomas`
- **python-repomix** (utility) python-repomix is a powerful tool that packs your entire repository into a single, AI-friendly file. Perfect for when you need to feed your codebase to Large Language Models (LLMs) or other AI tools like Claude, ChatGPT, and Gemini. _Use when:_ you want to pack a whole repo into one AI-friendly file from Python. <https://github.com/AndersonBY/python-repomix> `id:andersonby-python-repomix`
- **repo-map** (utility, Apache-2.0) Map a repository as a Markdown tree with LLM-written notes on each file. _Use when:_ you want a Markdown tree of a repo with notes on each file. <https://github.com/cyanheads/repo-map> `id:cyanheads-repo-map`
- **SolidKG** (utility, MIT) Advanced codebase knowledge graph for agents. _Use when:_ you want an advanced knowledge graph of a codebase for agents. <https://github.com/Valid-Systems/SolidKG> `id:valid-systems-solidkg`
- **weaviate** (platform) Weaviate is an open-source vector database that stores both objects and vectors, allowing for the combination of vector search with structured filtering with the fault tolerance and scalability of a cloud-native database​. _Use when:_ you want a vector database that also stores objects and does hybrid search. <https://github.com/weaviate/weaviate> `id:weaviate-weaviate`

