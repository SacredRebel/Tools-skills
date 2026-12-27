# Category: AI Image & Video

Image and video generation, upscaling, background removal and segmentation models and tools.

- Entries: 149 | Featured: 8
- Related topics (cross-category, read these too when they match): [`brand-image-and-video-studio`](../topics/brand-image-and-video-studio.md), [`vector-and-image-prep`](../topics/vector-and-image-prep.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md), [`product-listing-and-ad-creative`](../topics/product-listing-and-ad-creative.md), [`episodic-content-studio`](../topics/episodic-content-studio.md)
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

- **BiRefNet** (model, MIT) [CAAI AIR'24] Bilateral Reference for High-Resolution Dichotomous Image Segmentation _Use when:_ you need a clean cutout of a graphic or garment design from a concept image or screenshot. <https://github.com/ZhengPeng7/BiRefNet> `id:zhengpeng7-birefnet`
- **ComfyUI** (app, GPL-3.0) The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the world. _Use when:_ you want a node-based pipeline for image and video diffusion models with an API. <https://github.com/Comfy-Org/ComfyUI> `id:comfy-org-comfyui`
- **OpenAI image prompting guide** (website) OpenAI's official guide to prompting its image models for generation and editing, including structure, style and text-in-image tips. _Use when:_ working with ChatGPT or the API for images and you want the official prompt structure. <https://developers.openai.com/api/docs/guides/image-prompting> `id:openai-image-prompting-guide`
- **Real-ESRGAN** (app, BSD-3-Clause) Real-ESRGAN aims at developing Practical Algorithms for General Image/Video Restoration. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/xinntao/Real-ESRGAN> `id:xinntao-real-esrgan`
- **Runway: image to video prompting guide** (website) Runway's guide to animating a still image: prompts should focus almost entirely on motion. _Use when:_ animating brand images into short clips. <https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide> `id:runway-image-to-video-prompting-guide`
- **Segment Anything (SAM)** (model, Apache-2.0) Meta AI's Segment Anything Model: produces object masks from point or box prompts, or for every object in an image. A newer SAM 2 release covers video. _Use when:_ you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. <https://github.com/facebookresearch/segment-anything> `id:facebookresearch-segment-anything`
- **skills** (agent-skill, MIT) Official agent skills from Black Forest Labs for FLUX image and video generation — prompting guides and API integration patterns for Claude Code, Codex, and any agentskills.io-compatible agent. _Use when:_ an agent should prompt FLUX image and video models correctly, from the model's own makers. <https://github.com/black-forest-labs/skills> `id:black-forest-labs-skills`
- **upscayl** (app, AGPL-3.0) Upscayl - #1 Free and Open Source AI Image Upscaler for Linux, MacOS and Windows. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/upscayl/upscayl> `id:upscayl-upscayl`

## Full list by group (every entry in this category)

Large list (149 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (15) - full detail: [ai-image-and-video/agent-skills-and-collections.md](ai-image-and-video/agent-skills-and-collections.md)

- **skills** (agent-skill): an agent should prompt FLUX image and video models correctly, from the model's own makers. `id:black-forest-labs-skills`
- **awesome-gpt-image-2** (collection): you need tested example prompts for GPT image generation to adapt for brand work. `id:freestylefly-awesome-gpt-image-2`
- **awesome-gpt-image-2** (collection): you want a large daily-updated GPT Image prompt library. `id:youmind-openlab-awesome-gpt-image-2`
- **awesome-gpt-image-2-API-Prompts** (collection): you want GPT Image prompts with API usage examples. `id:evolink-ai-awesome-gpt-image-2-api-prompts`
- **awesome-nano-banana-pro-prompts** (collection): you want a very large prompt library for Nano Banana image generation. `id:youmind-openlab-awesome-nano-banana-pro-prompts`
- **ComfyUI_examples** (collection): learning ComfyUI by loading official example workflows. `id:comfyanonymous-comfyui-examples`
- **comfyui-workflow-skill** (agent-skill): an agent should turn a plain-language request into a ComfyUI workflow. `id:lingyichen-ai-comfyui-workflow-skill`
- **creative-architect** (agent-skill): you want a Claude Code skill that acts as an art director for product photos, avatars, UGC and ad video; written in Spanish. `id:hainrixz-creative-architect`
- **ecommerce-image-skills** (agent-skill): an agent should produce marketplace images (white-background main image, A+ content, scene and model shots) with GPT Image; docs mostly Chinese. `id:xianyu110-ecommerce-image-skills`
- **ecommerce-skills** (agent-skill): you want composable agent skills that go from flat-lay photo to on-model shots, image sets, detail pages and main-image video. `id:dlazy-ai-ecommerce-skills`
- **gpt-image-2-skill** (agent-skill): Claude Code or Codex should generate and edit images with GPT Image, with a CLI, web UI and desktop workbench. `id:wangnov-gpt-image-2-skill`
- **gpt-image-2.5-for-e-commerce** (collection): you need a prompt cookbook for listing photos, model try-on, product showcases and interaction scenes with GPT Image. `id:evolink-ai-gpt-image-2-5-for-e-commerce`
- **gpt-image2-ecommerce** (agent-skill): you want an e-commerce product image skill with 39 scenario templates routed to GPT Image models. `id:buluslan-gpt-image2-ecommerce`
- **product-shots** (agent-skill): an agent should turn one product photo into a set of e-commerce visuals (main images, A+ detail pages and more) as Claude Code skills. `id:motiful-product-shots`
- **shop-tryon-skill** (agent-skill): an agent should create try-on images from a garment photo and a model photo or a text description; docs Chinese. `id:wzj177-shop-tryon-skill`

### MCP servers and agent tools (2) - full detail: [ai-image-and-video/mcp-servers-and-agent-tools.md](ai-image-and-video/mcp-servers-and-agent-tools.md)

- **codexQIYU-image-workflow** (agent-tool): a Codex user wants a cross-border e-commerce image workflow (quick generation, main image and detail page batches, one-to-one recreation); docs mostly `id:qiyu-jackman-codexqiyu-image-workflow`
- **nanobanana-mcp-server** (agent-tool): an agent should generate or edit images with Google's Gemini image models through MCP. `id:zhongweili-nanobanana-mcp-server`

### Frameworks, libraries and SDKs (8) - full detail: [ai-image-and-video/frameworks-libraries-and-sdks.md](ai-image-and-video/frameworks-libraries-and-sdks.md)

- **BasicSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xpixelgroup-basicsr`
- **ESRGAN** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xinntao-esrgan`
- **KAIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:cszn-kair`
- **rembg** (library): you need to cut subjects out of images offline, in scripts or batches, without a cloud API. `id:danielgatis-rembg`
- **StableSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:iceclear-stablesr`
- **swin2sr** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:mv-lab-swin2sr`
- **SwinIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:jingyunliang-swinir`
- **unsplash-js** (library): a site or agent should fetch licensed stock photos via the official Unsplash API. `id:unsplash-unsplash-js`

### Apps, platforms, APIs and websites (82) - full detail: [ai-image-and-video/apps-platforms-apis-and-websites.md](ai-image-and-video/apps-platforms-apis-and-websites.md)

- **ComfyUI** (app): you want a node-based pipeline for image and video diffusion models with an API. `id:comfy-org-comfyui`
- **OpenAI image prompting guide** (website): working with ChatGPT or the API for images and you want the official prompt structure. `id:openai-image-prompting-guide`
- **Real-ESRGAN** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan`
- **Runway: image to video prompting guide** (website): animating brand images into short clips. `id:runway-image-to-video-prompting-guide`
- **upscayl** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-upscayl`
- **Adobe Firefly** (platform): you need commercially safer generative images in the Adobe ecosystem. `id:adobe-firefly`
- **AI video prompt framework (8 layers)** (website): you want a reusable checklist for structuring video prompts. `id:ai-video-prompt-framework-8-layers`
- **AI-Flow print-on-demand product photos** (platform): turning flat POD mockups into lifestyle images; check the print stays exact. `id:ai-flow-print-on-demand-product-photos`
- **ArcReel** (app): you want a ready studio from text to video; generation calls hosted models. `id:arcreel-arcreel`
- **BeatDesign** (app): you want a Higgsfield-style board you control. `id:beatapi-beatdesign`
- **Botika** (platform): apparel or merch needs model photos without booking models; check that prints and text stay accurate. `id:botika`
- **Claid.ai** (platform): you sell clothing and want on-model shots from flat or hanger photos, or an API to automate catalog images. `id:claid-ai`
- **clarity-upscaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:philz1337x-clarity-upscaler`
- **clipforge** (app): you want an open-source app that takes one product image and produces a short-form sales video (selling points, script, voiceover); the interface and  `id:xixihhhh-clipforge`
- **ComfyUI-Background-Replacement** (utility): a ComfyUI pipeline must swap a product photo's background. `id:meap158-comfyui-background-replacement`
- **ComfyUI-fal-API** (utility): you want hosted fal.ai image and video models inside ComfyUI. `id:gokayfem-comfyui-fal-api`
- **ComfyUI-Manager** (utility): you need to install and manage ComfyUI custom nodes. `id:comfy-org-comfyui-manager`
- **ComfyUI-to-Python-Extension** (utility): you want to turn a ComfyUI workflow into a Python script for batch runs. `id:pydn-comfyui-to-python-extension`
- **Creatify** (platform): you want many avatar ad drafts per SKU from product pages. `id:creatify`
- **custom-models** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-custom-models`
- **DevAssistant** (platform): an agent-driven pipeline needs hosted video/image/3D generation through one MCP connection - e.g. turning Blender camera moves plus room stills into p `id:devassistant`
- **DiffusionBee** (app): you want local, offline Stable Diffusion on a Mac without installing Python environments. `id:diffusionbee`
- **Dzine** (platform): you want generation plus editing in one design tool. `id:dzine`
- **EcomGen** (app): a seller wants a local-first AI image suite that storyboards and generates sets of e-commerce images from templates. `id:linbei0-ecomgen`
- **ecommerce-image-ai-processor** (app): you want a desktop tool that batch-processes product images (background removal, product compositing) with the qwen-image-edit model; docs mostly Chin `id:mf-yang-ecommerce-image-ai-processor`
- **exiftool** (utility): a brand kit, website or campaign needs exiftool for design and content work. `id:exiftool-exiftool`
- **Final2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:eutropicai-final2x`
- **Flair.ai** (platform): you want to stage a product scene by hand with props and then let AI render it. `id:flair-ai`
- **fluxgym** (app): you want to train a FLUX LoRA on your brand style or product with a simple UI. `id:cocktailpeanut-fluxgym`
- **Freepik AI** (platform): you want AI generation next to stock assets. `id:freepik-ai`
- **FreeVideo** (app): you want to generate AI video on your own GPU instead of a paid cloud service. `id:flashml-org-freevideo`
- **Gemini Omni Flash prompt guide** (website): generating video with sound in Google's Gemini models. `id:gemini-omni-flash-prompt-guide`
- **Google Flow** (platform): you want scene-based AI video creation with Google's models. `id:google-flow`
- **Google video generation prompt guide (Veo)** (website): writing prompts for Veo or Gemini video generation. `id:google-video-generation-prompt-guide-veo`
- **Google: best practices for generating videos** (website): you need reliable video outputs from Veo and want the vendor's tips. `id:google-best-practices-for-generating-videos`
- **Graphite** (app): you need free vector and raster graphics editor. `id:graphiteeditor-graphite`
- **GreenOnion AI** (platform): you want a no-prompt image set per marketplace from one photo. `id:greenonion-ai`
- **Hedra** (platform): you need a talking avatar video from a script or voice, as an alternative to HeyGen. `id:hedra`
- **HeyGen** (platform): you need avatar videos or dubbed translations. `id:heygen`
- **Higgsfield AI** (platform): you want hosted top-tier video and image models inside Claude via MCP and accept a subscription. `id:higgsfield-ai`
- **HiPixel** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:okooo5km-hipixel`
- **Ideogram** (platform): images need legible typography such as posters and logos. `id:ideogram`
- **Jellyfish** (app): a chapter has to become a storyboard with consistent references. `id:forget-c-jellyfish`
- **Kling 4.0 prompt guide** (website): writing structured, timed prompts for Kling. `id:kling-4-0-prompt-guide`
- **Kling AI** (platform): you need generated video clips from prompts or stills. `id:kling-ai`
- **Krea** (platform): you want fast iterative visual exploration and upscaling. `id:krea`
- **LTX prompting guide** (website): generating video with LTX models, which differ from Kling-style prompts. `id:ltx-prompting-guide`
- **Luma: 50 AI video prompts** (website): you want prompt examples to adapt for brand videos. `id:luma-50-ai-video-prompts`
- **Luma: video generation API docs** (api): generating video through Luma's API with controlled camera moves. `id:luma-video-generation-api-docs`
- **MakeUGC** (platform): you want an actor holding your product in a UGC-style ad; disclose AI people. `id:makeugc`
- **Midjourney** (platform): you need stylized concept art and imagery. `id:midjourney`
- **MiniMax** (platform): you need speech or video generation through one API, as an alternative to ElevenLabs for voice. `id:minimax`
- **MuMuAINovel** (app): Open-source AI-assisted novel writing environment for outlines, characters, worldbuilding and chapters; likely the 'MooMoo AI Novel' shown in the scre `id:github-xiamuceer-j-mumuainovel`
- **MxPage** (app): you want a local, self-hostable workbench for product main images and detail pages, batch image translation and agent workflows; docs mostly Chinese. `id:ziguishian-mxpage`
- **Open AI Micro-Drama Generator** (app): you accept paid hosted models for vertical drama clips. `id:anil-matcha-open-ai-micro-drama-generator`
- **Open Generative AI** (app): you want an open-source AI image and video studio you can modify; check API costs before relying on it. `id:anil-matcha-open-generative-ai`
- **Open Higgsfield** (app): you want one studio to generate images and video with unified controls across several models. `id:open-higgsfield`
- **Open Higgsfield AI** (app): you want a self-hostable image-generation studio that supports multiple models. `id:open-higgsfield-ai`
- **Open-AI-UGC** (app): you want a self-hosted AI UGC video ad studio; disclose AI-generated people where required. `id:anil-matcha-open-ai-ugc`
- **Phosphene** (app): you want a free local Mac app for AI video, images, speech and music. `id:mrbizarro-phosphene`
- **Photoroom** (platform): you want the most established hosted tool to turn a product photo into clean, on-brand listing images in bulk. `id:photoroom`
- **Pippit** (platform): your main channel is TikTok Shop and you want cheap link-to-video drafts. `id:pippit`
- **Pixelcut** (platform): you need cheap cutouts, white backgrounds and quick product shots, from a phone or the web. `id:pixelcut`
- **Real-ESRGAN-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan-ncnn-vulkan`
- **RealScaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:djdefrag-realscaler`
- **Recraft** (platform): you need AI-generated vectors and design assets. `id:recraft`
- **Runway** (platform): you need generative video and AI editing tools. `id:runway`
- **Runway: camera terms and examples** (website): you need film vocabulary for camera direction in any AI video model. `id:runway-camera-terms-and-examples`
- **Runway: introduction to prompting** (website): starting with Runway and you want the vendor's prompt structure. `id:runway-introduction-to-prompting`
- **Runway: text to video prompting guide** (website): writing text-to-video prompts for Runway. `id:runway-text-to-video-prompting-guide`
- **Synthesia** (platform): you need talking-avatar videos without filming. Follow consent rules for likenesses. `id:synthesia`
- **Topview** (platform): you want product ads or UGC-style videos from a link, or to adapt a winning ad's structure (only with rights). `id:topview`
- **Topview AI product video** (platform): you only need product videos, not films. `id:topview-ai-product-video`
- **Vectorizer.AI API** (api): a pipeline needs high-quality automatic bitmap-to-vector conversion; review pricing and terms first. `id:vectorizer-ai-api`
- **Vectorizer.AI CLI** (utility): you want to batch convert bitmaps to vectors from scripts or CI through the official client. `id:clv-vectorizer-ai-cli`
- **Vinc: camera language for AI video prompts** (website): you need correct camera terms that AI video models understand. `id:vinc-camera-language-for-ai-video-prompts`
- **Vinc: what official AI video prompt guides say** (website): adapting one shot across several video models and you want to see where the vendors disagree. `id:vinc-what-official-ai-video-prompt-guides-say`
- **waifu2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nagadomi-waifu2x`
- **waifu2x-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nihui-waifu2x-ncnn-vulkan`
- **web-realesrgan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xororz-web-realesrgan`
- **Wind Comic** (app): studying or trying a one-idea-to-episode pipeline. `id:chrischen667788-wind-comic`
- **Zemith for ecommerce sellers** (platform): you want photos, listing text and a video ad from one subscription. `id:zemith-for-ecommerce-sellers`

### Models, research and datasets (40) - full detail: [ai-image-and-video/models-research-and-datasets.md](ai-image-and-video/models-research-and-datasets.md)

- **BiRefNet** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:zhengpeng7-birefnet`
- **Segment Anything (SAM)** (model): you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. `id:facebookresearch-segment-anything`
- **Any2anyTryon** (model): you need research code for versatile virtual clothing tasks; check its licence before any commercial use. `id:logn-2024-any2anytryon`
- **awesome-virtual-try-on** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:minar09-awesome-virtual-try-on`
- **background-removal-js** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:imgly-background-removal-js`
- **bg-remove** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:addyosmani-bg-remove`
- **CatVTON-Page** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:zheng-chong-catvton-page`
- **comfyui_controlnet_aux** (model): you want to regenerate a design while holding its composition, pose or line work from a reference image. `id:fannovel16-comfyui-controlnet-aux`
- **ComfyUI-Inspyrenet-Rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:john-mnz-comfyui-inspyrenet-rembg`
- **Comfyui-LayerForge** (model): an agent must find and separate every individual design element in a concept image. `id:azornes-comfyui-layerforge`
- **ComfyUI-RMBG** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:1038lab-comfyui-rmbg`
- **ControlNet** (model): you want to regenerate a design while holding its composition, pose or line work from a reference image. `id:lllyasviel-controlnet`
- **FastSAM** (model): an agent must find and separate every individual design element in a concept image. `id:casia-lmc-lab-fastsam`
- **FitDiT** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:boyuanjiang-fitdit`
- **Grounded-Segment-Anything** (model): an agent must find and separate every individual design element in a concept image. `id:idea-research-grounded-segment-anything`
- **IDM-VTON** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:yisol-idm-vton`
- **IMAGDressing** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:muzishen-imagdressing`
- **Inpaint-Anything** (model): an agent must find and separate every individual design element in a concept image. `id:geekyutao-inpaint-anything`
- **joycaption** (model): you need captions for images, for example to prepare LoRA training data. `id:fpgaminer-joycaption`
- **lang-segment-anything** (model): an agent must find and separate every individual design element in a concept image. `id:luca-medeiros-lang-segment-anything`
- **LTX-2** (model): a strong graphics card or rented GPU is available for consistent video shots. `id:lightricks-ltx-2`
- **magic-copy** (model): an agent must find and separate every individual design element in a concept image. `id:kevmo314-magic-copy`
- **Magic-TryOn** (model): you need research code for video virtual try-on; check its licence before any commercial use. `id:vivocameraresearch-magic-tryon`
- **Matte-Anything** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:hustvl-matte-anything`
- **MuseTalk** (model): a speaking face must match narration or dubbing. `id:tmelyralab-musetalk`
- **OOTDiffusion** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:levihsu-ootdiffusion`
- **opentryon** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:tryonlabs-opentryon`
- **OutfitAnyone** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:humanaigc-outfitanyone`
- **PersonaLive** (research): Study expressive portrait animation for live streaming, with consent from people whose images are processed. `id:github-gvclab-personalive`
- **Phantom** (model): a character from reference images must appear in generated video on a GPU. `id:phantom-video-phantom`
- **RMBG-3.0** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:bria-ai-rmbg-3-0`
- **sam-hq** (model): an agent must find and separate every individual design element in a concept image. `id:syscv-sam-hq`
- **sam2** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam2`
- **sam3** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam3`
- **stable diffusion** (research): you want the original latent text-to-image diffusion model code and weights reference. `id:compvis-stable-diffusion`
- **stable-diffusion-webui-rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:automatic1111-stable-diffusion-webui-rembg`
- **StableVITON** (model): you need research code for diffusion-based virtual try-on; check its licence before any commercial use. `id:rlawjdghek-stableviton`
- **Wan2.2** (model): you need open-weights video generation you can run locally or in your own pipeline instead of a hosted video API; the 5B variant fits a single high-en `id:wan-video-wan22`
- **withoutbg-python** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:withoutbg-withoutbg-python`
- **ZIM** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:naver-ai-zim`

### Learning, examples and other (2) - full detail: [ai-image-and-video/learning-examples-and-other.md](ai-image-and-video/learning-examples-and-other.md)

- **AI animation pipeline (lyrics to video)** (example): Use as a worked example of making animation without paid tools. `id:xliuliu66x-maker-ai-animation-pipeline`
- **text to image** (repository): Use only as a historical reference for early text-to-image synthesis with thought vectors. `id:paarthneekhara-text-to-image`

