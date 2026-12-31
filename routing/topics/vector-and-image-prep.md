# Topic: Vectorizing, upscaling and cutting out images

Turning images into clean print or web assets: segmentation and background removal, upscaling, color reduction, raster-to-SVG tracing, AI SVG models and SVG cleanup.

- Entries: 134 across 15 categories
- Categories to also check: [`AI Image & Video`](../categories/ai-image-and-video.md), [`Creative Apps & Editors`](../categories/creative-apps-and-editors.md), [`Research & Data`](../categories/research-and-data.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **vtracer** (app, MIT) Fast raster-to-vector converter that traces color images to SVG with a CLI, web app and Rust library. _Use when:_ you need the best open-source color image-to-SVG tracer. <https://github.com/visioncortex/vtracer> `id:visioncortex-vtracer`
- **Real-ESRGAN** (app, BSD-3-Clause) Real-ESRGAN aims at developing Practical Algorithms for General Image/Video Restoration. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/xinntao/Real-ESRGAN> `id:xinntao-real-esrgan`
- **BiRefNet** (model, MIT) [CAAI AIR'24] Bilateral Reference for High-Resolution Dichotomous Image Segmentation _Use when:_ you need a clean cutout of a graphic or garment design from a concept image or screenshot. <https://github.com/ZhengPeng7/BiRefNet> `id:zhengpeng7-birefnet`
- **Segment Anything (SAM)** (model, Apache-2.0) Meta AI's Segment Anything Model: produces object masks from point or box prompts, or for every object in an image. A newer SAM 2 release covers video. _Use when:_ you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. <https://github.com/facebookresearch/segment-anything> `id:facebookresearch-segment-anything`
- **upscayl** (app, AGPL-3.0) Upscayl - #1 Free and Open Source AI Image Upscaler for Linux, MacOS and Windows. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/upscayl/upscayl> `id:upscayl-upscayl`

Step-by-step guide: [`workflows/concept-to-print.md`](../../workflows/concept-to-print.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (134 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (10) - full detail: [vector-and-image-prep/agent-skills-and-collections.md](vector-and-image-prep/agent-skills-and-collections.md)

- **pattern-making-skill** (agent-skill): an agent must draft real sewing pattern pieces from measurements and export them as SVG or DXF. `id:adriendelmas-pattern-making-skill`
- **anatomy** (agent-skill): you want an agent to make detailed isometric SVG illustrations of machines or complex systems, optionally with WebGL shaders. `id:wheresryan22-anatomy`
- **awesome-vector-tools** (collection): you want a curated map of SVG and vector tools to choose from. `id:vectosolve-awesome-vector-tools`
- **diagram-design** (agent-skill): you need clean architecture or flow diagrams that match a brand instead of default Mermaid output. `id:cathrynlavery-diagram-design`
- **Fluent UI Emoji** (collection): a design needs a consistent emoji or icon asset set in several styles. `id:microsoft-fluentui-emoji`
- **iart-ai/web-animation-skills** (collection): you want web-motion skills installed as a Claude Code plugin rather than copied by hand. `id:iart-ai-web-animation-skills`
- **image2svg-awesome** (collection): you are choosing a raster-to-vector tool and want a survey of options. `id:fromtheexchange-image2svg-awesome`
- **logo-generator-skill** (agent-skill): an agent should design logo options and export them as files. `id:op7418-logo-generator-skill`
- **pixel2motion** (agent-skill): you want a logo animated for web or video. `id:nolangz-pixel2motion`
- **SVG-Claude-Skill** (agent-skill): you want Claude to follow a skill for producing clean SVGs. `id:dhseadev-svg-claude-skill`

### MCP servers and agent tools (2) - full detail: [vector-and-image-prep/mcp-servers-and-agent-tools.md](vector-and-image-prep/mcp-servers-and-agent-tools.md)

- **AI Creative Servers (resollo)** (agent-tool): you want an agent to edit images or SVGs in local GIMP and Inkscape without cloud APIs; vet the code first. `id:resollo-mcp-servers`
- **svgl-mcp-server** (agent-tool): an agent needs official brand logos as SVG. `id:souravrax-svgl-mcp-server`

### Frameworks, libraries and SDKs (40) - full detail: [vector-and-image-prep/frameworks-libraries-and-sdks.md](vector-and-image-prep/frameworks-libraries-and-sdks.md)

- **d3** (library): you need full control over custom data visualization in the browser. `id:d3-d3`
- **Lottie Web** (library): you need lightweight vector animations from After Effects playing in a web page instead of video files. `id:airbnb-lottie-web`
- **lucide** (library): you need a consistent open-source icon set (2,000+ icons) for a polished UI. `id:lucide-icons-lucide`
- **Anime.js** (library): you want a small animation library for choreographed web animation with timelines and staggers. `id:juliangarnier-anime`
- **BasicSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xpixelgroup-basicsr`
- **canvg** (library): you must rasterize SVG on a canvas in JavaScript. `id:canvg-canvg`
- **dicebear** (library): you want generated avatar styles and an avatar API for user profiles and characters. `id:dicebear-dicebear`
- **diffvg** (library): you want to fit or optimize vector graphics against images or models. `id:bachili-diffvg`
- **ESRGAN** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xinntao-esrgan`
- **fabric.js** (library): building an in-browser image or design editor. `id:fabricjs-fabric-js`
- **html-to-image** (library): an app or agent needs to capture a rendered page element as an image. `id:bubkoo-html-to-image`
- **Hunyuan3D-Part** (library): an AI mesh must be separated into doors, wheels or limbs. `id:tencent-hunyuan-hunyuan3d-part`
- **iconoir** (library): you want a free MIT icon set with solid variants as an alternative to Lucide. `id:iconoir-icons-iconoir`
- **KAIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:cszn-kair`
- **lancedb** (library): you want an embedded vector store with no server. `id:lancedb-lancedb`
- **line-art-animation** (library): Use to show a service at work as a living line drawing on a web page. `id:jdhruv14-line-art-animation`
- **lunasvg** (library): a C++ project needs to render or edit SVG. `id:sammycage-lunasvg`
- **Material Line Icons (line-md)** (library): you need ready animated icons. `id:cyberalien-line-md`
- **node-potrace** (library): a Node script or agent tool needs to vectorize bitmaps. `id:iwsfg-node-potrace`
- **paper.js** (library): you want scriptable vector drawing on the web. `id:paperjs-paper-js`
- **perfect-freehand** (library): implementing pen input in a custom whiteboard and you want polished pressure-sensitive strokes without designing stroke smoothing geometry yourself. `id:steveruizok-perfect-freehand`
- **pgvector** (library): you already run Postgres and want vector search inside it. `id:pgvector-pgvector`
- **potrace** (library): a web page must vectorize images client-side. `id:kilobtye-potrace`
- **potrace** (library): you want the reference Potrace tracer as a dependency. `id:skyrpex-potrace`
- **pts** (library): you want a compact TypeScript library for geometry, canvas or SVG visuals, particles and pattern studies. `id:williamngan-pts`
- **pypotrace** (library): a Python pipeline needs Potrace vectorization. `id:flupke-pypotrace`
- **PyTorch-SVGRender** (library): you want to try generating or optimizing SVGs with text or image guidance. `id:ximinng-pytorch-svgrender`
- **react-hexgrid** (library): you want an interactive hexagon grid in React, the base for a note-hexagon lattice. `id:hellenic-react-hexgrid`
- **rembg** (library): you need to cut subjects out of images offline, in scripts or batches, without a cloud API. `id:danielgatis-rembg`
- **resvg** (library): you need reliable SVG to PNG conversion in a pipeline. `id:linebender-resvg`
- **Rive runtime** (library): embedding interactive Rive animations. `id:rive-app-rive-runtime`
- **rough.js** (library): custom canvas or SVG output should look hand-drawn, but you are providing your own editor, object model and interaction layer. `id:rough-stuff-rough`
- **satori** (library): an agent must render a layout to SVG or an OG image without a browser. `id:vercel-satori`
- **StableSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:iceclear-stablesr`
- **svgpathtools** (library): a script must analyze, simplify or transform SVG paths programmatically. `id:mathandy-svgpathtools`
- **swin2sr** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:mv-lab-swin2sr`
- **SwinIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:jingyunliang-swinir`
- **text-to-svg** (library): you need text outlined as SVG paths. `id:shrhdk-text-to-svg`
- **thorvg** (library): embedding lightweight SVG and Lottie rendering in an app. `id:thorvg-thorvg`
- **vexflow** (library): you want to render music notation and guitar tablature on a page. `id:0xfe-vexflow`

### Apps, platforms, APIs and websites (52) - full detail: [vector-and-image-prep/apps-platforms-apis-and-websites.md](vector-and-image-prep/apps-platforms-apis-and-websites.md)

- **Caimera** (platform): you need concept images turned into vector sketches, repeat prints and a tech pack in one tool. `id:caimera-ai`
- **islamic-patterns** (app): you want a girih and star pattern generator (tiling plus contact angle) with SVG and PNG export, to generate many sacred-geometry patterns for backgro `id:evoluteur-islamic-patterns`
- **Real-ESRGAN** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan`
- **upscayl** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-upscayl`
- **vpype** (utility): you want to prepare SVGs for a pen plotter, for example linedraw output. `id:abey79-vpype`
- **vtracer** (app): you need the best open-source color image-to-SVG tracer. `id:visioncortex-vtracer`
- **AniCraft** (app): you want a free Flash-style 2D animation studio with a timeline. `id:storytold-anicraft`
- **autotrace** (utility): you want a classic scriptable bitmap tracer in a pipeline. `id:autotrace-autotrace`
- **Blender Seams to Sewing Pattern** (utility): you want to flatten a 3D garment model into printable pattern pieces in Blender. `id:artyredd-blender-seams-to-sewing-pattern`
- **clarity-upscaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:philz1337x-clarity-upscaler`
- **coltrace** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:arnehilmann-coltrace`
- **ComfyUI-SeedVR2_VideoUpscaler** (utility): upscaling and restoring video inside ComfyUI. `id:numz-comfyui-seedvr2-videoupscaler`
- **custom-models** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-custom-models`
- **draw-your-font** (app): you want a personal handwriting font from a photograph. `id:danilo-znamerovszkij-draw-your-font`
- **ecommerce-image-ai-processor** (app): you want a desktop tool that batch-processes product images (background removal, product compositing) with the qwen-image-edit model; docs mostly Chin `id:mf-yang-ecommerce-image-ai-processor`
- **Final2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:eutropicai-final2x`
- **Genpire** (platform): you want idea to tech pack to factory quote with built-in vectorize, print file and pattern steps. `id:genpire`
- **GodSVG** (app): you want an editor that works directly on SVG code structure. `id:mewpurpur-godsvg`
- **goku-image-to-svg-tool** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:goku-open-goku-image-to-svg-tool`
- **google-font-to-svg-path** (utility): you need Google Font text converted to SVG for cutting or plotting. `id:danmarshall-google-font-to-svg-path`
- **grizzly-stitch** (app): a design must be turned into embroidery stitches for hats or apparel. `id:carlsapp-grizzly-stitch`
- **HiPixel** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:okooo5km-hipixel`
- **inkdrop** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:matze-inkdrop`
- **inkscape-applytransforms** (utility): SVG exports from Inkscape need matrix transforms flattened before cutting or printing. `id:klowner-inkscape-applytransforms`
- **inkstitch** (app): a design must be turned into embroidery stitches for hats or apparel. `id:inkstitch-inkstitch`
- **Islamic Patterns generator (Evoluteur)** (website): you want to explore and export many star patterns quickly for a sacred-geometry pattern library. `id:islamic-patterns-generator-evoluteur`
- **linedraw** (utility): you want a plotter-ready line drawing from a photo. `id:lingdong-linedraw`
- **Magnific** (platform): Use as the finishing step when AI or draft renders need resolution and micro-detail for client presentation. `id:magnific`
- **pdf2svg** (utility): you need to extract PDF pages as SVG. `id:dawbarton-pdf2svg`
- **Photoroom** (platform): you want the most established hosted tool to turn a product photo into clean, on-brand listing images in bulk. `id:photoroom`
- **Pixelcut** (platform): you need cheap cutouts, white backgrounds and quick product shots, from a phone or the web. `id:pixelcut`
- **potrace** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:cmisenas-potrace`
- **Real-ESRGAN-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan-ncnn-vulkan`
- **RealScaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:djdefrag-realscaler`
- **Recraft** (platform): you need AI-generated vectors and design assets. `id:recraft`
- **Roidery** (app): a design must be turned into embroidery stitches for hats or apparel. `id:lork-fork-roidery`
- **scour** (utility): you want a Python-based SVG minifier. `id:scour-project-scour`
- **spreet** (utility): you need to build MapLibre sprite sheets from your own SVG icons. `id:flother-spreet`
- **svg-path-editor** (app): you need to hand-tweak SVG path commands visually. `id:yqnn-svg-path-editor`
- **svg2tikz** (utility): SVG artwork must be embedded in a LaTeX document as vector TikZ. `id:xyz2tex-svg2tikz`
- **SVGcode** (app): you need to turn a bitmap into an SVG without installing anything. `id:tomayac-svgcode`
- **svgexport** (utility): you want a quick SVG-to-bitmap export step in a script. `id:piqnt-svgexport`
- **svgo** (utility): generated or traced SVGs need to be made small and clean. `id:svg-svgo`
- **vecto** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:danielmevit-vecto`
- **vectorizer** (utility): you want multi-colour vectorizing built on the proven Potrace engine. `id:btk-vectorizer`
- **Vectorizer.AI CLI** (utility): you want to batch convert bitmaps to vectors from scripts or CI through the official client. `id:clv-vectorizer-ai-cli`
- **vectorizer.ai-automation** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:ramyodev-vectorizer-ai-automation`
- **VectorMagic** (utility): you want another image-to-SVG tracer to compare against vtracer and Potrace for logo and artwork quality. `id:matthewblam-vectormagic`
- **video2x** (utility): upscaling or smoothing video with machine learning. `id:k4yt3x-video2x`
- **waifu2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nagadomi-waifu2x`
- **waifu2x-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nihui-waifu2x-ncnn-vulkan`
- **web-realesrgan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xororz-web-realesrgan`

### Models, research and datasets (30) - full detail: [vector-and-image-prep/models-research-and-datasets.md](vector-and-image-prep/models-research-and-datasets.md)

- **BiRefNet** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:zhengpeng7-birefnet`
- **Segment Anything (SAM)** (model): you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. `id:facebookresearch-segment-anything`
- **star-vector** (model): you want a model that outputs editable SVG code directly from an image or a prompt. `id:joanrod-star-vector`
- **background-removal-js** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:imgly-background-removal-js`
- **bg-remove** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:addyosmani-bg-remove`
- **ComfyUI-Inspyrenet-Rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:john-mnz-comfyui-inspyrenet-rembg`
- **Comfyui-LayerForge** (model): an agent must find and separate every individual design element in a concept image. `id:azornes-comfyui-layerforge`
- **ComfyUI-RMBG** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:1038lab-comfyui-rmbg`
- **deepsvg** (model): you want a learned model for generating or interpolating SVG icons. `id:alexandre01-deepsvg`
- **FastSAM** (model): an agent must find and separate every individual design element in a concept image. `id:casia-lmc-lab-fastsam`
- **floorplan-to-3d** (model): an existing plan image should become rough 3D walls. `id:yytsi-floorplan-to-3d`
- **Grounded-Segment-Anything** (model): an agent must find and separate every individual design element in a concept image. `id:idea-research-grounded-segment-anything`
- **HiVG** (research): studying how to tokenize SVG for generative models. `id:ximinng-hivg`
- **Inpaint-Anything** (model): an agent must find and separate every individual design element in a concept image. `id:geekyutao-inpaint-anything`
- **lang-segment-anything** (model): an agent must find and separate every individual design element in a concept image. `id:luca-medeiros-lang-segment-anything`
- **LLM4SVG** (research): you want research code for having an LLM write SVG. `id:ximinng-llm4svg`
- **magic-copy** (model): an agent must find and separate every individual design element in a concept image. `id:kevmo314-magic-copy`
- **Matte-Anything** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:hustvl-matte-anything`
- **OmniSVG** (model): you want a model that outputs editable SVG code directly from an image or a prompt. `id:omnisvg-omnisvg`
- **RMBG-3.0** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:bria-ai-rmbg-3-0`
- **sam-hq** (model): an agent must find and separate every individual design element in a concept image. `id:syscv-sam-hq`
- **sam2** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam2`
- **sam3** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam3`
- **sketch-rnn** (model): you want a classic model that draws strokes as vector paths. `id:hardmaru-sketch-rnn`
- **stable-diffusion-webui-rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:automatic1111-stable-diffusion-webui-rembg`
- **SVGDreamer** (model): you want a model that outputs editable SVG code directly from an image or a prompt. `id:ximinng-svgdreamer`
- **SVGDreamerV2** (model): you want a model that outputs editable SVG code directly from an image or a prompt. `id:ximinng-svgdreamerv2`
- **VectorFusion-pytorch** (model): you want a model that outputs editable SVG code directly from an image or a prompt. `id:ximinng-vectorfusion-pytorch`
- **withoutbg-python** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:withoutbg-withoutbg-python`
- **ZIM** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:naver-ai-zim`

