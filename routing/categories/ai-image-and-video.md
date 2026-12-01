# Category: AI Image & Video

Image and video generation, upscaling, background removal and segmentation models and tools.

- Entries: 74 | Featured: 4
- Related topics (cross-category, read these too when they match): [`vector-and-image-prep`](../topics/vector-and-image-prep.md), [`print-on-demand-and-fashion`](../topics/print-on-demand-and-fashion.md)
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
- **Real-ESRGAN** (app, BSD-3-Clause) Real-ESRGAN aims at developing Practical Algorithms for General Image/Video Restoration. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/xinntao/Real-ESRGAN> `id:xinntao-real-esrgan`
- **Segment Anything (SAM)** (model, Apache-2.0) Meta AI's Segment Anything Model: produces object masks from point or box prompts, or for every object in an image. A newer SAM 2 release covers video. _Use when:_ you need prompt-driven object masks, for example for cutouts, editing or dataset labelling. <https://github.com/facebookresearch/segment-anything> `id:facebookresearch-segment-anything`
- **upscayl** (app, AGPL-3.0) Upscayl - #1 Free and Open Source AI Image Upscaler for Linux, MacOS and Windows. _Use when:_ a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. <https://github.com/upscayl/upscayl> `id:upscayl-upscayl`

## Full list by group (every entry in this category)

Large list (74 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Frameworks, libraries and SDKs (7) - full detail: [ai-image-and-video/frameworks-libraries-and-sdks.md](ai-image-and-video/frameworks-libraries-and-sdks.md)

- **BasicSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xpixelgroup-basicsr`
- **ESRGAN** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xinntao-esrgan`
- **KAIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:cszn-kair`
- **rembg** (library): you need to cut subjects out of images offline, in scripts or batches, without a cloud API. `id:danielgatis-rembg`
- **StableSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:iceclear-stablesr`
- **swin2sr** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:mv-lab-swin2sr`
- **SwinIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:jingyunliang-swinir`

### Apps, platforms, APIs and websites (34) - full detail: [ai-image-and-video/apps-platforms-apis-and-websites.md](ai-image-and-video/apps-platforms-apis-and-websites.md)

- **Real-ESRGAN** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan`
- **upscayl** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-upscayl`
- **Adobe Firefly** (platform): you need commercially safer generative images in the Adobe ecosystem. `id:adobe-firefly`
- **clarity-upscaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:philz1337x-clarity-upscaler`
- **ComfyUI** (app): you want a node-based pipeline for image and video diffusion models with an API. `id:comfy-org-comfyui`
- **ComfyUI-Manager** (utility): you need to install and manage ComfyUI custom nodes. `id:comfy-org-comfyui-manager`
- **custom-models** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-custom-models`
- **Dzine** (platform): you want generation plus editing in one design tool. `id:dzine`
- **Final2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:eutropicai-final2x`
- **Freepik AI** (platform): you want AI generation next to stock assets. `id:freepik-ai`
- **FreeVideo** (app): you want to generate AI video on your own GPU instead of a paid cloud service. `id:flashml-org-freevideo`
- **Google Flow** (platform): you want scene-based AI video creation with Google's models. `id:google-flow`
- **HeyGen** (platform): you need avatar videos or dubbed translations. `id:heygen`
- **Higgsfield AI** (platform): you want hosted top-tier video and image models inside Claude via MCP and accept a subscription. `id:higgsfield-ai`
- **HiPixel** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:okooo5km-hipixel`
- **Ideogram** (platform): images need legible typography such as posters and logos. `id:ideogram`
- **Kling AI** (platform): you need generated video clips from prompts or stills. `id:kling-ai`
- **Krea** (platform): you want fast iterative visual exploration and upscaling. `id:krea`
- **Midjourney** (platform): you need stylized concept art and imagery. `id:midjourney`
- **MuMuAINovel** (app): Open-source AI-assisted novel writing environment for outlines, characters, worldbuilding and chapters; likely the 'MooMoo AI Novel' shown in the scre `id:github-xiamuceer-j-mumuainovel`
- **Open Generative AI** (app): you want an open-source AI image and video studio you can modify; check API costs before relying on it. `id:anil-matcha-open-generative-ai`
- **Open Higgsfield** (app): you want one studio to generate images and video with unified controls across several models. `id:open-higgsfield`
- **Open Higgsfield AI** (app): you want a self-hostable image-generation studio that supports multiple models. `id:open-higgsfield-ai`
- **Open-AI-UGC** (app): you want a self-hosted AI UGC video ad studio; disclose AI-generated people where required. `id:anil-matcha-open-ai-ugc`
- **Real-ESRGAN-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan-ncnn-vulkan`
- **RealScaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:djdefrag-realscaler`
- **Recraft** (platform): you need AI-generated vectors and design assets. `id:recraft`
- **Runway** (platform): you need generative video and AI editing tools. `id:runway`
- **Synthesia** (platform): you need talking-avatar videos without filming. Follow consent rules for likenesses. `id:synthesia`
- **Vectorizer.AI API** (api): a pipeline needs high-quality automatic bitmap-to-vector conversion; review pricing and terms first. `id:vectorizer-ai-api`
- **Vectorizer.AI CLI** (utility): you want to batch convert bitmaps to vectors from scripts or CI through the official client. `id:clv-vectorizer-ai-cli`
- **waifu2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nagadomi-waifu2x`
- **waifu2x-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nihui-waifu2x-ncnn-vulkan`
- **web-realesrgan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xororz-web-realesrgan`

### Models, research and datasets (32) - full detail: [ai-image-and-video/models-research-and-datasets.md](ai-image-and-video/models-research-and-datasets.md)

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

