# Category: AI Image & Video

Image and video generation, upscaling, background removal and segmentation models and tools.

- Entries: 104 | Featured: 8
- Related topics (cross-category, read these too when they match): [`brand-image-and-video-studio`](../topics/brand-image-and-video-studio.md), [`vector-and-image-prep`](../topics/vector-and-image-prep.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md)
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

Large list (104 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (8) - full detail: [ai-image-and-video/agent-skills-and-collections.md](ai-image-and-video/agent-skills-and-collections.md)

- **skills** (agent-skill): an agent should prompt FLUX image and video models correctly, from the model's own makers. `id:black-forest-labs-skills`
- **awesome-gpt-image-2** (collection): you need tested example prompts for GPT image generation to adapt for brand work. `id:freestylefly-awesome-gpt-image-2`
- **awesome-gpt-image-2** (collection): you want a large daily-updated GPT Image prompt library. `id:youmind-openlab-awesome-gpt-image-2`
- **awesome-gpt-image-2-API-Prompts** (collection): you want GPT Image prompts with API usage examples. `id:evolink-ai-awesome-gpt-image-2-api-prompts`
- **awesome-nano-banana-pro-prompts** (collection): you want a very large prompt library for Nano Banana image generation. `id:youmind-openlab-awesome-nano-banana-pro-prompts`
- **ComfyUI_examples** (collection): learning ComfyUI by loading official example workflows. `id:comfyanonymous-comfyui-examples`
- **comfyui-workflow-skill** (agent-skill): an agent should turn a plain-language request into a ComfyUI workflow. `id:lingyichen-ai-comfyui-workflow-skill`
- **gpt-image-2-skill** (agent-skill): Claude Code or Codex should generate and edit images with GPT Image, with a CLI, web UI and desktop workbench. `id:wangnov-gpt-image-2-skill`

### MCP servers and agent tools (1) - full detail: [ai-image-and-video/mcp-servers-and-agent-tools.md](ai-image-and-video/mcp-servers-and-agent-tools.md)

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

### Apps, platforms, APIs and websites (53) - full detail: [ai-image-and-video/apps-platforms-apis-and-websites.md](ai-image-and-video/apps-platforms-apis-and-websites.md)

- **ComfyUI** (app): you want a node-based pipeline for image and video diffusion models with an API. `id:comfy-org-comfyui`
- **OpenAI image prompting guide** (website): working with ChatGPT or the API for images and you want the official prompt structure. `id:openai-image-prompting-guide`
- **Real-ESRGAN** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan`
- **Runway: image to video prompting guide** (website): animating brand images into short clips. `id:runway-image-to-video-prompting-guide`
- **upscayl** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-upscayl`
- **Adobe Firefly** (platform): you need commercially safer generative images in the Adobe ecosystem. `id:adobe-firefly`
- **AI video prompt framework (8 layers)** (website): you want a reusable checklist for structuring video prompts. `id:ai-video-prompt-framework-8-layers`
- **clarity-upscaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:philz1337x-clarity-upscaler`
- **ComfyUI-fal-API** (utility): you want hosted fal.ai image and video models inside ComfyUI. `id:gokayfem-comfyui-fal-api`
- **ComfyUI-Manager** (utility): you need to install and manage ComfyUI custom nodes. `id:comfy-org-comfyui-manager`
- **ComfyUI-to-Python-Extension** (utility): you want to turn a ComfyUI workflow into a Python script for batch runs. `id:pydn-comfyui-to-python-extension`
- **custom-models** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-custom-models`
- **Dzine** (platform): you want generation plus editing in one design tool. `id:dzine`
- **Final2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:eutropicai-final2x`
- **fluxgym** (app): you want to train a FLUX LoRA on your brand style or product with a simple UI. `id:cocktailpeanut-fluxgym`
- **Freepik AI** (platform): you want AI generation next to stock assets. `id:freepik-ai`
- **FreeVideo** (app): you want to generate AI video on your own GPU instead of a paid cloud service. `id:flashml-org-freevideo`
- **Gemini Omni Flash prompt guide** (website): generating video with sound in Google's Gemini models. `id:gemini-omni-flash-prompt-guide`
- **Google Flow** (platform): you want scene-based AI video creation with Google's models. `id:google-flow`
- **Google video generation prompt guide (Veo)** (website): writing prompts for Veo or Gemini video generation. `id:google-video-generation-prompt-guide-veo`
- **Google: best practices for generating videos** (website): you need reliable video outputs from Veo and want the vendor's tips. `id:google-best-practices-for-generating-videos`
- **HeyGen** (platform): you need avatar videos or dubbed translations. `id:heygen`
- **Higgsfield AI** (platform): you want hosted top-tier video and image models inside Claude via MCP and accept a subscription. `id:higgsfield-ai`
- **HiPixel** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:okooo5km-hipixel`
- **Ideogram** (platform): images need legible typography such as posters and logos. `id:ideogram`
- **Kling 4.0 prompt guide** (website): writing structured, timed prompts for Kling. `id:kling-4-0-prompt-guide`
- **Kling AI** (platform): you need generated video clips from prompts or stills. `id:kling-ai`
- **Krea** (platform): you want fast iterative visual exploration and upscaling. `id:krea`
- **LTX prompting guide** (website): generating video with LTX models, which differ from Kling-style prompts. `id:ltx-prompting-guide`
- **Luma: 50 AI video prompts** (website): you want prompt examples to adapt for brand videos. `id:luma-50-ai-video-prompts`
- **Luma: video generation API docs** (api): generating video through Luma's API with controlled camera moves. `id:luma-video-generation-api-docs`
- **Midjourney** (platform): you need stylized concept art and imagery. `id:midjourney`
- **MuMuAINovel** (app): Open-source AI-assisted novel writing environment for outlines, characters, worldbuilding and chapters; likely the 'MooMoo AI Novel' shown in the scre `id:github-xiamuceer-j-mumuainovel`
- **Open Generative AI** (app): you want an open-source AI image and video studio you can modify; check API costs before relying on it. `id:anil-matcha-open-generative-ai`
- **Open Higgsfield** (app): you want one studio to generate images and video with unified controls across several models. `id:open-higgsfield`
- **Open Higgsfield AI** (app): you want a self-hostable image-generation studio that supports multiple models. `id:open-higgsfield-ai`
- **Open-AI-UGC** (app): you want a self-hosted AI UGC video ad studio; disclose AI-generated people where required. `id:anil-matcha-open-ai-ugc`
- **Phosphene** (app): you want a free local Mac app for AI video, images, speech and music. `id:mrbizarro-phosphene`
- **Real-ESRGAN-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan-ncnn-vulkan`
- **RealScaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:djdefrag-realscaler`
- **Recraft** (platform): you need AI-generated vectors and design assets. `id:recraft`
- **Runway** (platform): you need generative video and AI editing tools. `id:runway`
- **Runway: camera terms and examples** (website): you need film vocabulary for camera direction in any AI video model. `id:runway-camera-terms-and-examples`
- **Runway: introduction to prompting** (website): starting with Runway and you want the vendor's prompt structure. `id:runway-introduction-to-prompting`
- **Runway: text to video prompting guide** (website): writing text-to-video prompts for Runway. `id:runway-text-to-video-prompting-guide`
- **Synthesia** (platform): you need talking-avatar videos without filming. Follow consent rules for likenesses. `id:synthesia`
- **Vectorizer.AI API** (api): a pipeline needs high-quality automatic bitmap-to-vector conversion; review pricing and terms first. `id:vectorizer-ai-api`
- **Vectorizer.AI CLI** (utility): you want to batch convert bitmaps to vectors from scripts or CI through the official client. `id:clv-vectorizer-ai-cli`
- **Vinc: camera language for AI video prompts** (website): you need correct camera terms that AI video models understand. `id:vinc-camera-language-for-ai-video-prompts`
- **Vinc: what official AI video prompt guides say** (website): adapting one shot across several video models and you want to see where the vendors disagree. `id:vinc-what-official-ai-video-prompt-guides-say`
- **waifu2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nagadomi-waifu2x`
- **waifu2x-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nihui-waifu2x-ncnn-vulkan`
- **web-realesrgan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xororz-web-realesrgan`

### Models, research and datasets (33) - full detail: [ai-image-and-video/models-research-and-datasets.md](ai-image-and-video/models-research-and-datasets.md)

- **BiRefNet** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:zhengpeng7-birefnet`
- **Segment Anything (SAM)** (model): you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. `id:facebookresearch-segment-anything`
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
- **magic-copy** (model): an agent must find and separate every individual design element in a concept image. `id:kevmo314-magic-copy`
- **Matte-Anything** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:hustvl-matte-anything`
- **OOTDiffusion** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:levihsu-ootdiffusion`
- **opentryon** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:tryonlabs-opentryon`
- **OutfitAnyone** (model): you want to preview designs on garments or models, or study how fashion image generation works. `id:humanaigc-outfitanyone`
- **PersonaLive** (research): Study expressive portrait animation for live streaming, with consent from people whose images are processed. `id:github-gvclab-personalive`
- **RMBG-3.0** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:bria-ai-rmbg-3-0`
- **sam-hq** (model): an agent must find and separate every individual design element in a concept image. `id:syscv-sam-hq`
- **sam2** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam2`
- **sam3** (model): an agent must find and separate every individual design element in a concept image. `id:facebookresearch-sam3`
- **stable diffusion** (research): you want the original latent text-to-image diffusion model code and weights reference. `id:compvis-stable-diffusion`
- **stable-diffusion-webui-rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:automatic1111-stable-diffusion-webui-rembg`
- **withoutbg-python** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:withoutbg-withoutbg-python`
- **ZIM** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:naver-ai-zim`

### Learning, examples and other (1) - full detail: [ai-image-and-video/learning-examples-and-other.md](ai-image-and-video/learning-examples-and-other.md)

- **text to image** (repository): Use only as a historical reference for early text-to-image synthesis with thought vectors. `id:paarthneekhara-text-to-image`

