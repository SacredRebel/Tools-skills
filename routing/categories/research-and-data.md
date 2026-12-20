# Category: Research & Data

Research data, OSINT-style lookups, vector-graphics and garment research code.

- Entries: 52 | Featured: 10
- Related topics (cross-category, read these too when they match): [`3d-garment-design-and-shopify-preview`](../topics/3d-garment-design-and-shopify-preview.md), [`vector-and-image-prep`](../topics/vector-and-image-prep.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md), [`research-and-knowledge`](../topics/research-and-knowledge.md)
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

- **AmazonMonitor** (app, GPL-3.0) Amazon price checker, item monitor and stock monitor, all shoved into a Discord bot _Use when:_ you want Amazon price and stock alerts in a Discord community. <https://github.com/SpikeHD/AmazonMonitor> `id:spikehd-amazonmonitor`
- **Consensus** (platform) AI search engine over scientific papers that summarizes evidence. _Use when:_ you need evidence from peer-reviewed research. <https://consensus.app/> `id:consensus`
- **Crawl4AI** (framework, Apache-2.0) Open-source web crawler and scraper that outputs LLM-ready markdown and structured data, with a hosted cloud option. _Use when:_ pages can be read directly and you need clean text for an agent. <https://github.com/unclecode/crawl4ai> `id:unclecode-crawl4ai`
- **Elicit** (platform) AI research assistant that finds papers and extracts data for literature reviews. _Use when:_ doing systematic literature reviews. <https://elicit.com/> `id:elicit`
- **Google Maps Grounding Lite MCP** (agent-tool) Google's hosted MCP server (mapstools.googleapis.com/mcp) giving LLMs place search, weather and route data from Google Maps. _Use when:_ an agent must find local businesses and their details, for example shops with no website. <https://developers.google.com/maps/ai/grounding-lite> `id:google-maps-grounding-lite-mcp`
- **NotebookLM** (platform) Google's source-grounded notebook that answers from documents you upload and can create audio summaries. _Use when:_ you want answers grounded only in your own documents. <https://notebooklm.google/> `id:notebooklm`
- **opensanctions** (dataset, MIT) An open database of international sanctions data, persons of interest and politically exposed persons _Use when:_ Explore sanctions, PEP and entity datasets for compliance and investigative research, checking legal context. <https://github.com/opensanctions/opensanctions> `id:github-opensanctions-opensanctions`
- **Perplexity** (platform) AI answer engine that searches the web and cites sources. _Use when:_ you want quick cited research answers. <https://www.perplexity.ai/> `id:perplexity`
- **pricebuddy** (app, GPL-3.0) A self hostable app that tracks prices and sends you notifications when prices match your preferences _Use when:_ you want a self-hosted price tracker to power deal posts and price-drop alerts. <https://github.com/jez500/pricebuddy> `id:jez500-pricebuddy`
- **star-vector** (model, Apache-2.0) StarVector is a foundation model for SVG generation that transforms vectorization into a code generation task. Using a vision-language modeling architecture, StarVector processes both visual and textual inputs to produce high-quality SVG code with remarkable precision. _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/joanrod/star-vector> `id:joanrod-star-vector`

## Full list by group (every entry in this category)

### Agent skills and collections (4)

- **Awesome 3D Garments** (collection) Curated list of research papers and datasets on 3D garment digitisation. _Use when:_ you want a map of the 3D garment research landscape. <https://github.com/Shanthika/Awesome-3D-Garments> `id:shanthika-awesome-3d-garments`
- **awesome ai anatomy** (agent-skill, MIT) Source code teardowns of 15 AI coding agents. What is actually inside Claude Code, Dify, OpenHands, Cline, MemPalace, oh-my-codex, Goose, Codex CLI, and 7 more. Architecture diagrams, design patterns. Every claim fact-checked. _Use when:_ you want source-code teardowns of 15 AI coding agents, such as Claude Code, Cline and Goose, to compare architectures. <https://github.com/NeuZhou/awesome-ai-anatomy> `id:neuzhou-awesome-ai-anatomy`
- **Awesome Cloth Simulation** (collection) Collection of cloth simulation papers. _Use when:_ you want a reading list for cloth simulation methods. <https://github.com/coreqode/awesome-cloth-simulation> `id:coreqode-awesome-cloth-simulation`
- **rare-big-deal** (collection) App deals for Black Friday/Cyber Monday etc. Free to submit yours! _Use when:_ sourcing software and app deals for seasonal deal roundups. <https://github.com/danmindru/rare-big-deal> `id:danmindru-rare-big-deal`

### MCP servers and agent tools (1)

- **Google Maps Grounding Lite MCP** (agent-tool) Google's hosted MCP server (mapstools.googleapis.com/mcp) giving LLMs place search, weather and route data from Google Maps. _Use when:_ an agent must find local businesses and their details, for example shops with no website. <https://developers.google.com/maps/ai/grounding-lite> `id:google-maps-grounding-lite-mcp`

### Frameworks, libraries and SDKs (7)

- **Crawl4AI** (framework, Apache-2.0) Open-source web crawler and scraper that outputs LLM-ready markdown and structured data, with a hosted cloud option. _Use when:_ pages can be read directly and you need clean text for an agent. <https://github.com/unclecode/crawl4ai> `id:unclecode-crawl4ai`
- **DiffCloth** (library, MIT) Differentiable cloth simulation with dry frictional contact for optimizing garment parameters. _Use when:_ fitting cloth parameters by gradient descent. <https://github.com/omegaiota/DiffCloth> `id:omegaiota-diffcloth`
- **diffvg** (library, Apache-2.0) Differentiable vector graphics rasterization, the SIGGRAPH Asia 2020 code that lets you optimize SVG paths by gradient descent. _Use when:_ you want to fit or optimize vector graphics against images or models. <https://github.com/BachiLi/diffvg> `id:bachili-diffvg`
- **img2vec** (library) PyTorch library that extracts a feature vector for any image, for ranking in recommenders, clustering and similarity search. _Use when:_ an agent needs image embeddings for similarity or clustering. <https://github.com/christiansafka/img2vec> `id:christiansafka-img2vec`
- **PyTorch-SVGRender** (library) Open-source PyTorch toolkit collecting SVG rendering and text-to-SVG research methods built on differentiable rasterization such as DiffVG. _Use when:_ you want to try generating or optimizing SVGs with text or image guidance. <https://github.com/ximinng/PyTorch-SVGRender> `id:ximinng-pytorch-svgrender`
- **Soup — LLM Fine-tuning** (framework, Apache-2.0) Fine-tune LLMs from YAML configurations with layer-streaming techniques intended to reduce GPU memory needs; upstream claims 8B-model training with a 4 GB GPU. _Use when:_ Experiment with low-memory LLM fine-tuning; independently verify hardware, performance and model compatibility. <https://github.com/MakazhanAlpamys/Soup> `id:makazhanalpamys-soup`
- **tiefvision** (library, Apache-2.0) End-to-end deep-learning image-similarity search engine. _Use when:_ you want image similarity search built from learned features. <https://github.com/paucarre/tiefvision> `id:paucarre-tiefvision`

### Apps, platforms, APIs and websites (13)

- **AmazonMonitor** (app, GPL-3.0) Amazon price checker, item monitor and stock monitor, all shoved into a Discord bot _Use when:_ you want Amazon price and stock alerts in a Discord community. <https://github.com/SpikeHD/AmazonMonitor> `id:spikehd-amazonmonitor`
- **Consensus** (platform) AI search engine over scientific papers that summarizes evidence. _Use when:_ you need evidence from peer-reviewed research. <https://consensus.app/> `id:consensus`
- **Elicit** (platform) AI research assistant that finds papers and extracts data for literature reviews. _Use when:_ doing systematic literature reviews. <https://elicit.com/> `id:elicit`
- **NotebookLM** (platform) Google's source-grounded notebook that answers from documents you upload and can create audio summaries. _Use when:_ you want answers grounded only in your own documents. <https://notebooklm.google/> `id:notebooklm`
- **Perplexity** (platform) AI answer engine that searches the web and cites sources. _Use when:_ you want quick cited research answers. <https://www.perplexity.ai/> `id:perplexity`
- **pricebuddy** (app, GPL-3.0) A self hostable app that tracks prices and sends you notifications when prices match your preferences _Use when:_ you want a self-hosted price tracker to power deal posts and price-drop alerts. <https://github.com/jez500/pricebuddy> `id:jez500-pricebuddy`
- **gallery-dl** (utility, GPL-2.0) Command-line downloader for image galleries and media collections from many sites. Respect each site's terms and copyright. _Use when:_ you need to bulk-collect images or media from supported sites you may legally use. <https://github.com/mikf/gallery-dl> `id:mikf-gallery-dl`
- **Gemini Notebook (formerly NotebookLM)** (platform) Google's source-grounded AI research and study notebook, formerly called NotebookLM, for working with uploaded documents and other supported source materials. _Use when:_ Summarize, explore and study a curated set of documents or research sources using Google's notebook assistant. <https://notebook.google/> `id:gemini-notebook`
- **Google Maps** (platform) Google's mapping and local-business directory, a main source for local lead lists and location research. _Use when:_ you need local-business discovery or location research; for agent access use google-maps-grounding-lite-mcp. <https://www.google.com/maps/about/> `id:google-maps`
- **Hugging Face Daily Papers** (website) Daily curated feed of trending AI research papers on Hugging Face with discussion and linked models. _Use when:_ you want a fast daily scan of notable new AI papers with linked code and models. <https://huggingface.co/papers> `id:huggingface-papers`
- **Obsidian** (app) Markdown-based knowledge management and note-taking application with backlinks, graph views and a plugin ecosystem. _Use when:_ Organize an interconnected personal knowledge base or serve local notes to an AI research and memory workflow. <https://obsidian.md/> `id:obsidian-notes`
- **Vane (formerly Perplexica)** (platform, MIT) Open-source, self-hostable AI answer engine for web research with cited sources, configurable models and retrieval modes. _Use when:_ Run Perplexity-style research with a chosen model and search backend; model, search, hosting and API costs may still apply. <https://github.com/ItzCrazyKns/Vane> `id:github-itzcrazykns-vane`
- **Visualping** (platform) Website change-detection service that alerts by email, SMS, Slack or API when a page changes. _Use when:_ you need hosted page-change alerts without running a server; github-dgtlmoon-changedetection-io is the self-hosted alternative. <https://visualping.io/> `id:visualping`

### Models, research and datasets (23)

- **opensanctions** (dataset, MIT) An open database of international sanctions data, persons of interest and politically exposed persons _Use when:_ Explore sanctions, PEP and entity datasets for compliance and investigative research, checking legal context. <https://github.com/opensanctions/opensanctions> `id:github-opensanctions-opensanctions`
- **star-vector** (model, Apache-2.0) StarVector is a foundation model for SVG generation that transforms vectorization into a code generation task. Using a vision-language modeling architecture, StarVector processes both visual and textual inputs to produce high-quality SVG code with remarkable precision. _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/joanrod/star-vector> `id:joanrod-star-vector`
- **Deep Fashion3D** (dataset) Dataset and benchmark for 3D garment reconstruction from a single image. _Use when:_ you need 3D garment examples for training or evaluation. <https://github.com/GAP-LAB-CUHK-SZ/deepFashion3D> `id:gap-lab-cuhk-sz-deepfashion3d`
- **deepsvg** (model, MIT) Official NeurIPS 2020 code for DeepSVG, a hierarchical generative network for vector graphics animation. _Use when:_ you want a learned model for generating or interpolating SVG icons. <https://github.com/alexandre01/deepsvg> `id:alexandre01-deepsvg`
- **DeepVIV** (research) Deep-learning research on vortex-induced vibrations in fluid mechanics. _Use when:_ you want deep-learning research code for vortex-induced vibrations in fluid mechanics. <https://github.com/maziarraissi/DeepVIV> `id:deepviv`
- **Focal Frequency Loss** (research) Frequency-domain loss function for image reconstruction and synthesis. _Use when:_ training image-reconstruction or synthesis models and you want a frequency-domain loss function. <https://github.com/EndlessSora/focal-frequency-loss> `id:focal-frequency-loss`
- **Frequency Connectedness** (research) Spectral decomposition of financial connectedness measures. _Use when:_ you are analysing how financial assets spill over to each other at different time horizons. <https://github.com/tomaskrehlik/frequencyConnectedness> `id:frequency-connectedness`
- **Frequency Law** (research) Research code for statistical frequency laws in text. _Use when:_ you want research code on statistical frequency laws in text (not audio). <https://github.com/HongyuanLuke/frequencylaw> `id:frequency-law`
- **FrequencyWords** (dataset) Word-frequency lists and generator tools for language analysis. _Use when:_ you need word-frequency lists or tools to generate them for language analysis (not audio). <https://github.com/hermitdave/FrequencyWords> `id:frequencywords`
- **GarmageNet** (model) Official implementation of a multimodal generative framework for sewing pattern design and garment modeling. _Use when:_ studying generative models that output complete sewing pattern sets. <https://github.com/Style3D/garmagenet-impl> `id:style3d-garmagenet-impl`
- **Garment-Pattern-Generator** (dataset, MIT) Official implementation of Generating Datasets of 3D Garments with Sewing Patterns _Use when:_ you need garment sewing-pattern data and code for apparel research. <https://github.com/maria-korosteleva/Garment-Pattern-Generator> `id:maria-korosteleva-garment-pattern-generator`
- **GarmentDiffusion** (model) Official implementation of a generative diffusion model for sewing patterns, for generating garment pattern pieces. _Use when:_ you want a diffusion approach to producing sewing patterns. <https://github.com/Shenfu-Research/GarmentDiffusion> `id:shenfu-research-garmentdiffusion`
- **HiVG** (research, MIT) Hierarchical SVG tokenization that learns compact visual programs for scalable vector graphics modeling. _Use when:_ studying how to tokenize SVG for generative models. <https://github.com/ximinng/HiVG> `id:ximinng-hivg`
- **ISP (Implicit Sewing Patterns)** (model) Code for multi-layered garment draping with implicit sewing patterns. _Use when:_ studying how to drape layered garments from learned sewing patterns. <https://github.com/liren2515/ISP> `id:liren2515-isp`
- **LLM4SVG** (research, MIT) CVPR 2025 official implementation for empowering LLMs to understand and generate complex vector graphics. _Use when:_ you want research code for having an LLM write SVG. <https://github.com/ximinng/LLM4SVG> `id:ximinng-llm4svg`
- **NeuralClothSim** (model) Neural cloth simulation research code for fast learned garment drape. _Use when:_ exploring learned cloth models faster than physics solvers. <https://github.com/hbertiche/NeuralClothSim> `id:hbertiche-neuralclothsim`
- **OmniSVG** (model, Apache-2.0) [NeurIPS 2025] OmniSVG is the first family of end-to-end multimodal SVG generators that leverage pre-trained Vision-Language Models (VLMs), capable of generating complex and detailed SVGs, from simple icons to intricate anime characters. _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/OmniSVG/OmniSVG> `id:omnisvg-omnisvg`
- **OpenStreetMap** (dataset, ODbL-1.0) Community-built open map of the world, free to use under the ODbL licence. _Use when:_ you need free, licence-clear map data or tiles for an app instead of a paid commercial maps API. <https://www.openstreetmap.org/> `id:openstreetmap`
- **sketch-rnn** (model) Multilayer LSTM and mixture density network that models path-level SVG vector graphics, the sketch-rnn drawing model. _Use when:_ you want a classic model that draws strokes as vector paths. <https://github.com/hardmaru/sketch-rnn> `id:hardmaru-sketch-rnn`
- **SVGDreamer** (model, MIT) [CVPR 2024] Official implementation for "SVGDreamer: Text Guided SVG Generation with Diffusion Model" https://arxiv.org/abs/2312.16476 _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/ximinng/SVGDreamer> `id:ximinng-svgdreamer`
- **SVGDreamerV2** (model, MIT) [T-PAMI 2025] Official implementation for "SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation" https://arxiv.org/abs/2411.17832 _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/ximinng/SVGDreamerV2> `id:ximinng-svgdreamerv2`
- **VectorFusion-pytorch** (model, MIT) [CVPR 2023] Unofficial implementation for "VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models" _Use when:_ you want a model that outputs editable SVG code directly from an image or a prompt. <https://github.com/ximinng/VectorFusion-pytorch> `id:ximinng-vectorfusion-pytorch`
- **vto-garment-collisions** (model) Self-supervised collision handling via generative 3D garment models for virtual try-on. _Use when:_ you want garments to fit bodies without mesh intersections. <https://github.com/isantesteban/vto-garment-collisions> `id:isantesteban-vto-garment-collisions`

### Learning, examples and other (4)

- **GhostTrack** (security-tool, unknown) Useful tool to track location or mobile number _Use when:_ For consent-based education or authorized security research; do not use to track individuals without their permission. <https://github.com/HunxByts/GhostTrack> `id:github-hunxbyts-ghosttrack`
- **ignorant** (security-tool, GPL-3.0) ignorant allows you to check if a phone number is used on different sites like snapchat, instagram. _Use when:_ Analyze potential phone-account exposure only for your own numbers or with explicit authorization. <https://github.com/megadose/ignorant> `id:github-megadose-ignorant`
- **MotionPlanning** (repository, unknown) Motion planning algorithms commonly used on autonomous vehicles. (path planning + path tracking) _Use when:_ you want reference implementations of autonomous-vehicle path planning and path tracking algorithms. <https://github.com/zhm-real/MotionPlanning> `id:zhm-real-motionplanning`
- **phoneinfoga** (security-tool, GPL-3.0) Information gathering framework for phone numbers _Use when:_ Investigate phone-number metadata in an authorized privacy or fraud review; respect individual privacy. <https://github.com/sundowndev/phoneinfoga> `id:github-sundowndev-phoneinfoga`

