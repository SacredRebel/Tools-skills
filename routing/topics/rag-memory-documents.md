# Topic: RAG, memory and document parsing

Parsing documents, vector databases, RAG engines, knowledge graphs and agent memory.

- Entries: 96 across 19 categories
- Categories to also check: [`RAG, Memory & Documents`](../categories/rag-memory-and-documents.md), [`Visual Development & OCR`](../categories/visual-development-and-ocr.md), [`LLM Infrastructure & Fine-tuning`](../categories/llm-infrastructure-and-fine-tuning.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **markitdown** (utility, MIT) Python tool for converting files and office documents to Markdown. _Use when:_ files such as PDF, Word and Excel must become clean Markdown for an LLM. <https://github.com/microsoft/markitdown> `id:microsoft-markitdown`
- **llama_index** (framework, MIT) LlamaIndex is the document processing platform for AI _Use when:_ building RAG and agents over your documents. <https://github.com/run-llama/llama_index> `id:run-llama-llama-index`
- **mem0** (library, Apache-2.0) The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production. _Use when:_ an agent needs persistent memory across sessions. <https://github.com/mem0ai/mem0> `id:mem0ai-mem0`
- **qdrant** (platform, Apache-2.0) High-performance vector database and search engine written in Rust, with filtering and a cloud option. _Use when:_ you need a fast vector database with filtering. <https://github.com/qdrant/qdrant> `id:qdrant-qdrant`
- **ragflow** (platform, Apache-2.0) RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure. _Use when:_ you want a full RAG engine with document understanding. <https://github.com/infiniflow/ragflow> `id:infiniflow-ragflow`

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (96 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (5) - full detail: [rag-memory-documents/agent-skills-and-collections.md](rag-memory-documents/agent-skills-and-collections.md)

- **ai-second-brain-skills (LLM wiki)** (agent-skill): an agent keeps losing context and you want a compounding Markdown knowledge folder. `id:jensheitmann-ai-second-brain-skills`
- **Awesome LLM Apps** (collection): you want runnable example agents and RAG apps to copy from. `id:shubhamsaboo-awesome-llm-apps`
- **Graphify** (agent-skill): an agent keeps re-reading a large project and you want reusable structured context across sessions. `id:safishamsi-graphify`
- **Paper2Anything** (agent-skill): you need an academic paper turned into slides, a poster, a web page or social posts. `id:paper2anything`
- **pro-workflow** (collection): you want a workflow where Claude Code learns from your corrections. `id:rohitg00-pro-workflow`

### MCP servers and agent tools (3) - full detail: [rag-memory-documents/mcp-servers-and-agent-tools.md](rag-memory-documents/mcp-servers-and-agent-tools.md)

- **claude-context** (agent-tool): Claude Code should search an entire codebase semantically through MCP. `id:zilliztech-claude-context`
- **codebase-memory-mcp** (agent-tool): agents need a local graph and memory of your code, docs and infrastructure. `id:deusdata-codebase-memory-mcp`
- **HTML Anything** (agent-tool): you need documents, logs or source files turned into interactive, shareable HTML. `id:html-anything`

### Frameworks, libraries and SDKs (38) - full detail: [rag-memory-documents/frameworks-libraries-and-sdks.md](rag-memory-documents/frameworks-libraries-and-sdks.md)

- **docling** (library): you need to parse PDFs, tables and layouts for AI. `id:docling-project-docling`
- **ECC (Everything Claude Code)** (framework): setting up Claude Code, Codex, Cursor or OpenCode with a full ready-made harness of skills, rules, hooks, memory and security checks instead of buildi `id:affaan-m-ecc`
- **graphiti** (framework): agents need a real-time knowledge graph memory. `id:getzep-graphiti`
- **LightRAG** (framework): you want a simple, fast graph-based RAG. `id:hkuds-lightrag`
- **llama_index** (framework): building RAG and agents over your documents. `id:run-llama-llama-index`
- **mem0** (library): an agent needs persistent memory across sessions. `id:mem0ai-mem0`
- **memvid** (library): you want agent memory without running a RAG stack. `id:memvid-memvid`
- **PaddleOCR** (framework): turning PDFs and images into structured text for AI. `id:paddlepaddle-paddleocr`
- **ragas** (framework): measuring the quality of RAG pipelines. `id:vibrantlabsai-ragas`
- **unstructured** (library): ingesting many document types into structured data. `id:unstructured-io-unstructured`
- **canvg** (library): you must rasterize SVG on a canvas in JavaScript. `id:canvg-canvg`
- **Chonkie** (library): Use to compare chunking methods before indexing documents. `id:chonkie-inc-chonkie`
- **Creator Studio Document Format** (library): a script or agent must generate or edit Keynote decks programmatically on any platform. `id:apple-creator-studio-doc-format`
- **datasketch** (library): Use to find near-duplicate documents before they pollute a search index. `id:ekzhu-datasketch`
- **ExtractThinker** (library): Use to build invoice or form processing for a client. `id:enoch3712-extractthinker`
- **FlagEmbedding (BGE)** (library): Use for self-hosted multilingual search and second-pass reranking. `id:flagopen-flagembedding`
- **graphrag** (framework): questions need relationships across a large document set. `id:microsoft-graphrag`
- **haystack** (framework): building production RAG and agent pipelines. `id:deepset-ai-haystack`
- **hermes-agent** (framework): you want a self-hosted agent that keeps learning skills and memory across sessions. `id:nousresearch-hermes-agent`
- **img2vec** (library): an agent needs image embeddings for similarity or clustering. `id:christiansafka-img2vec`
- **js-yaml** (library): YAML config must be read or written from JavaScript. `id:nodeca-js-yaml`
- **LangExtract** (library): extracted figures must be checkable against the original document. `id:google-langextract`
- **liteparse** (library): you need a fast, lightweight document parser for LLM pipelines. `id:run-llama-liteparse`
- **maplibre-gl-export** (library): you want an export-to-PDF or image control for a MapLibre map. `id:watergis-maplibre-gl-export`
- **marked** (library): Markdown must be rendered to HTML in the browser or Node. `id:markedjs-marked`
- **mastra** (framework): building agents and workflows in TypeScript. `id:mastra-ai-mastra`
- **MidiPlayerJS** (library): you want to parse and play MIDI files in the browser. `id:grimmdude-midiplayerjs`
- **PageIndex** (framework): you want reasoning-based retrieval without vector databases. `id:vectifyai-pageindex`
- **PapaParse** (library): CSV or TSV must be parsed or generated in the browser or Node. `id:mholt-papaparse`
- **pdf-lib** (library): code must merge, split, fill forms in or draw on PDF files in the browser or Node. `id:hopding-pdf-lib`
- **pdf-lib (Cantoo fork)** (library): you need pdf-lib with fixes the original has not released, for example encrypted-PDF handling. `id:cantoo-scribe-pdf-lib`
- **PDF.js** (library): PDF text or page images must be extracted or rendered in the browser. `id:mozilla-pdf-js`
- **PULSE** (library): Use as reading material on NPC personality; no licence file was found, so do not copy its code. `id:gh0stfish-pulse`
- **schema-dts** (library): you need structured data types for schema.org. `id:google-schema-dts`
- **Sentence Transformers** (library): Use to try different embedding models and rerankers with little code. `id:huggingface-sentence-transformers`
- **tiefvision** (library): you want image similarity search built from learned features. `id:paucarre-tiefvision`
- **Vanna** (framework): you want a text-to-SQL layer trained on your own schema. `id:vanna-ai-vanna`
- **WeKnora** (framework): you want a self-hosted document-to-RAG knowledge platform as an alternative to Notion AI or hosted RAG services. `id:tencent-weknora`

### Apps, platforms, APIs and websites (40) - full detail: [rag-memory-documents/apps-platforms-apis-and-websites.md](rag-memory-documents/apps-platforms-apis-and-websites.md)

- **Anthropic: effective context engineering for AI agents** (website): long agent sessions waste tokens or lose track of the goal. `id:anthropic-effective-context-engineering-for-ai-agents`
- **chroma** (platform): you want the simplest vector store to prototype RAG. `id:chroma-core-chroma`
- **cognee** (platform): you want an open-source memory layer for agents. `id:topoteretes-cognee`
- **Dify** (platform): you want a self-hosted visual builder for LLM apps and agents. `id:langgenius-dify`
- **DocuSeal** (platform): Collect digital signatures, create reusable document templates and manage signing requests. `id:docusealco-docuseal`
- **marker** (utility): you need fast accurate PDF to Markdown. `id:datalab-to-marker`
- **markitdown** (utility): files such as PDF, Word and Excel must become clean Markdown for an LLM. `id:microsoft-markitdown`
- **MinerU** (utility): complex PDFs and Office files must become LLM-ready Markdown or JSON. `id:opendatalab-mineru`
- **opik** (platform): you debug, evaluate and monitor LLM applications. `id:comet-ml-opik`
- **qdrant** (platform): you need a fast vector database with filtering. `id:qdrant-qdrant`
- **ragflow** (platform): you want a full RAG engine with document understanding. `id:infiniflow-ragflow`
- **Anki** (app): Turn notes and research concepts into spaced-repetition study cards for durable learning. `id:anki-flashcards`
- **Answerline** (app): the receptionist needs to answer from a client's own documents. `id:khantseithu-answerline`
- **AnythingLLM** (platform): Build a private AI knowledge assistant or agent workspace backed by supported local or hosted models. `id:github-mintplex-labs-anything-llm`
- **Bidwright** (platform): Use for contractor-style workflows where drawing/model takeoff must stay linked to the quote lines it drives. `id:bidwright`
- **Building Agentic RAG with LlamaIndex (course)** (website): Use after building a basic document search, to learn agent routing. `id:deeplearning-ai-agentic-rag-llamaindex`
- **Chatbase** (platform): a business needs a support bot answering from its own documents and the answers already exist in writing somewhere. `id:chatbase`
- **Chatty** (app): Use for a client who needs support chat with handover to staff. `id:personaliai-chatty`
- **Gamma** (platform): you need a polished deck from an outline. `id:gamma`
- **Jellykit** (app): a file task (PDF, image, data conversion) must be done locally in the browser without sending the file to a server. `id:jellykitsite-jellykit`
- **khoj** (app): you want a self-hostable AI assistant over your notes and the web. `id:khoj-ai-khoj`
- **Kiln** (app): you want a desktop tool to build, evaluate and optimize AI systems. `id:kiln-ai-kiln`
- **milvus** (platform): you need a scalable vector database. `id:milvus-io-milvus`
- **MR Office** (platform): you need an AI-assisted office suite or embeddable document editors; check AGPL terms before embedding. `id:xinatian-mroffice`
- **Neomas** (app): you want an AI second brain that keeps all notes as local files on a Mac rather than in a cloud workspace. `id:neomas`
- **Obsidian** (app): Organize an interconnected personal knowledge base or serve local notes to an AI research and memory workflow. `id:obsidian-notes`
- **OCRmyPDF** (utility): scanned PDFs must become searchable. `id:ocrmypdf-ocrmypdf`
- **Onyx** (platform): a team wants ready-made internal search before building one. `id:onyx-dot-app-onyx`
- **OpenTakeoff** (app): a plan set has to become quantities and a price. `id:kentucky-ai-opentakeoff`
- **PDF Trend Lab** (app): you need validated demand data before writing a PDF guide or ebook to sell, instead of picking topics by intuition. `id:pdf-trend-lab`
- **pdf2svg** (utility): you need to extract PDF pages as SVG. `id:dawbarton-pdf2svg`
- **PdfCraft** (app): you need an offline, native tool to merge, split, protect or read PDF files. `id:storytold-printcraft`
- **PDFStitcher** (utility): you need to rejoin or edit tiled pattern PDFs. `id:cfcurtis-pdfstitcher`
- **SignWell** (platform): you need hosted e-signatures fast; docusealco-docuseal is the self-hosted alternative. `id:signwell`
- **SiteChat** (app): Use as a reference only until a licence is confirmed. `id:raksbisht-sitechat`
- **Skill_Seekers** (utility): you want to turn documentation sites, repos or PDFs into agent skills. `id:yusufkaraaslan-skill-seekers`
- **SolidKG** (utility): you want an advanced knowledge graph of a codebase for agents. `id:valid-systems-solidkg`
- **Stirling-PDF** (app): Process and edit PDF documents without relying entirely on a commercial desktop PDF suite; check edition restrictions. `id:github-stirling-tools-stirling-pdf`
- **Toolbench** (website): a Claude user needs a quick local utility, such as packing files into a prompt or estimating tokens, without installing anything. `id:toolbench-claude-artifact`
- **weaviate** (platform): you want a vector database that also stores objects and does hybrid search. `id:weaviate-weaviate`

### Models, research and datasets (3) - full detail: [rag-memory-documents/models-research-and-datasets.md](rag-memory-documents/models-research-and-datasets.md)

- **clamp3** (model): you want music embeddings for similarity and retrieval across formats. `id:sanderwood-clamp3`
- **Embeat** (model): you want an item-to-item music recommendation system approach. `id:gdstudio-org-embeat`
- **Qwen3 Embedding and Reranker** (model): open weight retrieval models are needed on your own hardware. `id:qwenlm-qwen3-embedding`

### Learning, examples and other (7) - full detail: [rag-memory-documents/learning-examples-and-other.md](rag-memory-documents/learning-examples-and-other.md)

- **ai-engineering-hub** (repository): you want deep tutorials on LLMs, RAG and agent apps. `id:patchy631-ai-engineering-hub`
- **Architectural Design Pipeline** (repository): Generating consistent architectural concept deliverables and drawings from one parametric building definition. `id:architectural-design-pipeline`
- **ai-calling-agent (Twilio, OpenAI, Pinecone)** (example): your caller needs to answer from a knowledge base. `id:revolutionarybukhari-ai-calling-agent`
- **claude-code-memory-setup** (example): you want persistent project memory that cuts tokens per session. `id:lucasrosati-claude-code-memory-setup`
- **Hearsay** (example): Use to study how rumours travel and weaken between characters. `id:yashgurav002-hearsay`
- **NPC RAG System** (example): Use as reading material on forgetting curves; no licence file was found, so do not copy its code. `id:olil123-npcragsystem`
- **RAG_Techniques** (repository): you want worked examples of advanced RAG methods. `id:nirdiamant-rag-techniques`

