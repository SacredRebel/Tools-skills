# Category: Visual Development & OCR

OCR, screenshot-to-code and design-to-code tools.

- Entries: 19 | Featured: 5
- Related topics (cross-category, read these too when they match): [`rag-memory-documents`](../topics/rag-memory-documents.md), [`ui-design-and-design-to-code`](../topics/ui-design-and-design-to-code.md)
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

- **EasyOCR** (library, Apache-2.0) Ready-to-use OCR with 80+ supported languages and all popular writing scripts including Latin, Chinese, Arabic, Devanagari, Cyrillic and etc. _Use when:_ you need simple multilingual OCR in Python. <https://github.com/JaidedAI/EasyOCR> `id:jaidedai-easyocr`
- **PaddleOCR** (framework, Apache-2.0) Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that bridges the gap between images/PDFs and LLMs. Supports 100+ languages. _Use when:_ turning PDFs and images into structured text for AI. <https://github.com/PaddlePaddle/PaddleOCR> `id:paddlepaddle-paddleocr`
- **screenshot to code** (repository, MIT) Drop in a screenshot and convert it to clean code (HTML/Tailwind/React/Vue) _Use when:_ you want to turn a screenshot into HTML/Tailwind, React or Vue code. <https://github.com/abi/screenshot-to-code> `id:abi-screenshot-to-code`
- **surya** (library, Apache-2.0) OCR, layout analysis, reading order, table recognition in 90+ languages _Use when:_ you need OCR plus layout and table detection. <https://github.com/datalab-to/surya> `id:datalab-to-surya`
- **tesseract** (library, Apache-2.0) Tesseract Open Source OCR Engine (main repository) _Use when:_ you need the classic offline OCR engine. <https://github.com/tesseract-ocr/tesseract> `id:tesseract-ocr-tesseract`

## Full list by group (every entry in this category)

### Frameworks, libraries and SDKs (5)

- **EasyOCR** (library, Apache-2.0) Ready-to-use OCR with 80+ supported languages and all popular writing scripts including Latin, Chinese, Arabic, Devanagari, Cyrillic and etc. _Use when:_ you need simple multilingual OCR in Python. <https://github.com/JaidedAI/EasyOCR> `id:jaidedai-easyocr`
- **PaddleOCR** (framework, Apache-2.0) Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that bridges the gap between images/PDFs and LLMs. Supports 100+ languages. _Use when:_ turning PDFs and images into structured text for AI. <https://github.com/PaddlePaddle/PaddleOCR> `id:paddlepaddle-paddleocr`
- **surya** (library, Apache-2.0) OCR, layout analysis, reading order, table recognition in 90+ languages _Use when:_ you need OCR plus layout and table detection. <https://github.com/datalab-to/surya> `id:datalab-to-surya`
- **tesseract** (library, Apache-2.0) Tesseract Open Source OCR Engine (main repository) _Use when:_ you need the classic offline OCR engine. <https://github.com/tesseract-ocr/tesseract> `id:tesseract-ocr-tesseract`
- **Pillow** (library, MIT-CMU) The maintained fork of the Python Imaging Library for opening, transforming and saving images. _Use when:_ a Python script needs to resize, crop, convert or composite images, e.g. compressing frames for embedded briefings. <https://github.com/python-pillow/Pillow> `id:python-pillow`

### Apps, platforms, APIs and websites (3)

- **MediaFinder** (app, GPL-3.0) Windows desktop media indexer (Python/PySide6) that catalogs local video/audio/image libraries into SQLite FTS5 search with a TV-style continuous playback mode. _Use when:_ you need fast full-text search and continuous playback across a large local media library on Windows without a server or cloud indexing. <https://github.com/xToshiro/MediaFinder> `id:xtoshiro-mediafinder`
- **OCRmyPDF** (utility, MPL-2.0) OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be searched _Use when:_ scanned PDFs must become searchable. <https://github.com/ocrmypdf/OCRmyPDF> `id:ocrmypdf-ocrmypdf`
- **Windows.Media.Ocr** (api) Built-in Windows OCR API (WinRT) — extract text from screenshots, app UIs and saved images offline from PowerShell or C#; nothing to install, no cloud call. _Use when:_ Read text out of screenshots or UI captures on a Windows machine without installing anything or sending images to a service. <https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr> `id:windows-media-ocr`

### Learning, examples and other (11)

- **screenshot to code** (repository, MIT) Drop in a screenshot and convert it to clean code (HTML/Tailwind/React/Vue) _Use when:_ you want to turn a screenshot into HTML/Tailwind, React or Vue code. <https://github.com/abi/screenshot-to-code> `id:abi-screenshot-to-code`
- **agent vision toolkit** (repository, MIT) 为纯文本模型"看图“设计更好的视觉工具箱和技能，支持多图理解，图片问答，前端UI还原、GUI 自动化等，并可选无缝接入多个主流agent，直接识别粘贴图片｜ A vision toolkit and skill designed for text-only llms — image Q&A, long-screenshot OCR, frontend UI restoration, and GUI automation, with optional seamless integration for Codex, Claude Code, Pi, Oh My Pi, and OpenCode _Use when:_ a text-only LLM needs to understand images: multi-image Q&A, long-screenshot OCR, UI recreation and GUI automation. <https://github.com/Anionex/agent-vision-toolkit> `id:anionex-agent-vision-toolkit`
- **Codeexpander** (repository, unknown) Cross-platform text expansion tool that instantly inserts snippets, code templates, and dynamic content via abbreviations — complete with built-in screenshot annotation and clipboard manager to supercharge productivity for developers, writers, and everyday workflows. _Use when:_ you want cross-platform text expansion for snippets and code templates, with built-in screenshot annotation. <https://github.com/oncework/Codeexpander> `id:oncework-codeexpander`
- **codeimage** (repository, MIT) A tool to beautify your code screenshots. Built with SolidJS and Fastify. _Use when:_ you want to make attractive images of code snippets for docs and social posts. <https://github.com/riccardoperra/codeimage> `id:riccardoperra-codeimage`
- **design2code** (repository, MIT) Convert any web design screenshot to clean HTML/CSS code _Use when:_ you want to convert a web design screenshot into HTML and CSS. <https://github.com/mostafasadeghi97/design2code> `id:mostafasadeghi97-design2code`
- **draw ui** (repository, unknown) UI design & mockup skill for Claude Code & Codex, from screenshot to code. 帮你出 UI 设计稿并还原成页面。 _Use when:_ you want Claude Code or Codex to draw a UI mock-up and then rebuild it as a working page. <https://github.com/oil-oil/draw-ui> `id:oil-oil-draw-ui`
- **ScreenCoder** (repository, Apache-2.0) ScreenCoder — Turn any UI screenshot into clean, editable HTML/CSS with full control. Fast, accurate, and easy to customize. _Use when:_ you want to turn a UI screenshot into editable HTML and CSS. <https://github.com/leigest519/ScreenCoder> `id:leigest519-screencoder`
- **Screenshot to code** (repository) A neural network that transforms a design mock-up into a static website. _Use when:_ you want to study a neural network that turns a design mock-up into a static website. <https://github.com/emilwallner/Screenshot-to-code> `id:emilwallner-screenshot-to-code`
- **screenshot to page** (repository, unknown) Convert screenshots, image links, or sketches into code using LLM (supporting OpenAi、 Gemini、 Qwen-VL (open-source )) technology, and transform them into web pages with the ability to deploy to the cloud with just one click ☁️. _Use when:_ you want screenshots, image links or sketches converted into web pages using OpenAI, Gemini or Qwen-VL models. <https://github.com/Mrxyy/screenshot-to-page> `id:mrxyy-screenshot-to-page`
- **ui screenshot to prompt** (repository, unknown) ui-screenshot-to-prompt is an AI-powered tool that analyzes UI images to generate detailed prompts for AI coders. It uses computer vision and natural language processing to break down UI components, analyze design patterns, and create comprehensive descriptions for reproducing the design. Very useful for Bolt.new, v0 and other upcoming SaaS _Use when:_ you want an AI tool to turn a UI image into a detailed prompt for an AI coder. <https://github.com/s-smits/ui-screenshot-to-prompt> `id:s-smits-ui-screenshot-to-prompt`
- **Umi OCR** (repository, MIT) OCR software, free and offline. 开源、免费的离线OCR软件。支持截屏/批量导入图片，PDF文档识别，排除水印/页眉页脚，扫描/生成二维码。内置多国语言库。 _Use when:_ you want free, offline OCR for screenshots, batch images and PDFs, with QR-code support. <https://github.com/hiroi-sora/Umi-OCR> `id:hiroi-sora-umi-ocr`

