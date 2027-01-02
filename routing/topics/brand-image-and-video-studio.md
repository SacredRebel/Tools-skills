# Topic: Brand image and video studio

Everything for professional brand images and videos: official prompt guides, image and video skills, prompt libraries, ComfyUI and FLUX, image-to-video models, storyboard skills, Remotion and HyperFrames, editing MCPs, upscaling, captions and website delivery.

- Entries: 235 across 12 categories
- Categories to also check: [`AI Image & Video`](../categories/ai-image-and-video.md), [`Video & Motion`](../categories/video-and-motion.md), [`Design & UI`](../categories/design-and-ui.md), [`Creative Apps & Editors`](../categories/creative-apps-and-editors.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md), [`Audio & Music`](../categories/audio-and-music.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **OpenAI image prompting guide** (website) OpenAI's official guide to prompting its image models for generation and editing, including structure, style and text-in-image tips. _Use when:_ working with ChatGPT or the API for images and you want the official prompt structure. <https://developers.openai.com/api/docs/guides/image-prompting> `id:openai-image-prompting-guide`
- **skills** (agent-skill, MIT) Official agent skills from Black Forest Labs for FLUX image and video generation — prompting guides and API integration patterns for Claude Code, Codex, and any agentskills.io-compatible agent. _Use when:_ an agent should prompt FLUX image and video models correctly, from the model's own makers. <https://github.com/black-forest-labs/skills> `id:black-forest-labs-skills`
- **remotion** (framework) 🎥 Make videos programmatically with React _Use when:_ Programmatically render editable video compositions and motion graphics using React. <https://github.com/remotion-dev/remotion> `id:github-remotion-dev-remotion`
- **hyperframes** (app, Apache-2.0) AI video you can actually edit. HyperFrames is a free, open-source AI video editor. Describe any video and get a real project you can change down to the frame. _Use when:_ Generate and refine code-editable videos and motion designs using the HyperFrames editor. <https://github.com/heygen-com/hyperframes> `id:github-heygen-com-hyperframes`
- **shotkit** (framework, Apache-2.0) Ship on-brand video at scale. Plan every shot on a board, check every frame, render every size. A Claude Code plugin and Canvas for Mac. _Use when:_ you want on-brand video at scale with shots planned on a board and every frame checked. <https://github.com/whystrohm/shotkit> `id:whystrohm-shotkit`
- **kinocut** (agent-tool, Apache-2.0) Guardrailed video editing MCP server for AI agents. FFmpeg, Hyperframes, repurposing tools, Python client, and CLI. Local, fast, free. _Use when:_ an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. <https://github.com/KyaniteLabs/kinocut> `id:kyanitelabs-kinocut`
- **motion-design-skill (LottieFiles)** (agent-skill, MIT) Universal motion design principles for AI agents: timing, easing, choreography and the Disney animation principles, so generated animation feels right. _Use when:_ an agent animates UI or video and needs good timing, easing and entry and exit sequences. <https://github.com/LottieFiles/motion-design-skill> `id:lottiefiles-motion-design-skill`
- **Runway: image to video prompting guide** (website) Runway's guide to animating a still image: prompts should focus almost entirely on motion. _Use when:_ animating brand images into short clips. <https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide> `id:runway-image-to-video-prompting-guide`
- **ComfyUI** (app, GPL-3.0) The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the world. _Use when:_ you want a node-based pipeline for image and video diffusion models with an API. <https://github.com/Comfy-Org/ComfyUI> `id:comfy-org-comfyui`
- **community-group** (repository) Official Design Tokens Community Group specification and site for a portable design-token file format. _Use when:_ you want brand colors, type and spacing stored as a portable design-token file that tools and agents can read. <https://github.com/design-tokens/community-group> `id:design-tokens-community-group`

Step-by-step guide: [`workflows/brand-image-and-video-studio.md`](../../workflows/brand-image-and-video-studio.md)

**Cautions:** Check each model's commercial-use terms; disclose AI-generated people where required; get consent for likenesses and cloned voices; use only licensed or owned footage, stock and music.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (235 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (74) - full detail: [brand-image-and-video-studio/agent-skills-and-collections.md](brand-image-and-video-studio/agent-skills-and-collections.md)

- **dream-loop** (agent-skill): an agent should iterate on 3D visuals with self-critique. `id:achimala-dream-loop`
- **ffmpeg-skill** (agent-skill): an agent should edit footage locally with FFmpeg and check its own output. `id:kajisho5-ffmpeg-skill`
- **iart-ai/motion-skills** (collection): you want one install that gives an agent motion-design, animation and programmatic-video know-how across Remotion, Manim and WebGL. `id:iart-ai-motion-skills`
- **skills** (agent-skill): an agent should prompt FLUX image and video models correctly, from the model's own makers. `id:black-forest-labs-skills`
- **37studio** (agent-skill): Claude Code should make on-brand videos and posts from your brand assets. `id:shaitrish-37studio`
- **add-zooms** (agent-skill): a flat talking-head clip needs automatic punch-ins timed to the transcript. `id:github-louisedesadeleer-add-zooms`
- **agent-opus** (agent-skill): an agent should clip locally on a GPU without a subscription. `id:atherion005-byte-agent-opus`
- **agent-video-editor** (agent-skill): raw takes need a clean cut. `id:rahadexe-agent-video-editor`
- **agent-video-kit** (agent-skill): Use for narrated 9:16 explainers from a brief or script. `id:runesleo-agent-video-kit`
- **ai-video-editing-skill** (agent-skill): an agent should turn raw footage into a finished edit. `id:znyupup-ai-video-editing-skill`
- **ai-video-storyboard-skill** (agent-skill): an agent should turn a brief into a multi-shot video storyboard. `id:aicontentskills-ai-video-storyboard-skill`
- **animaciones (30 animation styles)** (agent-skill): you want to name an animation look and have Claude redraw a scene in it as a 1080x1920 video. `id:remonkevin99-collab-animaciones`
- **antialgorithm** (agent-skill): a logo, poster, name or campaign idea comes out generic and you want less average directions. `id:mankidev-antialgorithm`
- **anything2explainer** (agent-skill): you want an agent to produce a full explainer video from just a topic. `id:vincentwei1021-anything2explainer`
- **Auto Captions Skill** (agent-skill): an agent should caption a batch of videos locally. `id:social-media-skills-auto-captions-skill`
- **Awesome-AI-Image-Prompts** (collection): you need 1,000+ copy-ready image prompts including product photography. `id:devanshug2307-awesome-ai-image-prompts`
- **awesome-ai-video-editing** (collection): Use to find further editing tools. `id:supersynergy-awesome-ai-video-editing`
- **Awesome-Design-Tokens** (collection): learning or choosing tools for design tokens. `id:sturobson-awesome-design-tokens`
- **awesome-gpt-image-2** (collection): you need tested example prompts for GPT image generation to adapt for brand work. `id:freestylefly-awesome-gpt-image-2`
- **awesome-gpt-image-2** (collection): you want a large daily-updated GPT Image prompt library. `id:youmind-openlab-awesome-gpt-image-2`
- **awesome-gpt-image-2-API-Prompts** (collection): you want GPT Image prompts with API usage examples. `id:evolink-ai-awesome-gpt-image-2-api-prompts`
- **awesome-nano-banana-pro-prompts** (collection): you want a very large prompt library for Nano Banana image generation. `id:youmind-openlab-awesome-nano-banana-pro-prompts`
- **awesome-seedance-2-prompts** (collection): you want a large library of Seedance 2.0 video prompts to adapt. `id:youmind-openlab-awesome-seedance-2-prompts`
- **b-roll-finder** (agent-skill): an edit needs contextually matching b-roll selected from the transcript rather than manual stock searching. `id:github-louisedesadeleer-b-roll-finder`
- **Bang Motion** (agent-skill): you want an agent to produce motion-designed openers, promos or explainers instead of slide-like output. `id:bangtutorial-bang-motion`
- **brand-design-skill** (agent-skill): you want logo exploration plus applications on real items and a brand guide page. `id:ziguishian-brand-design-skill`
- **brand-identity-skill** (agent-skill): a brand needs logo, fonts and colours decided as one system. `id:fatihaydost-brand-identity-skill`
- **Claude Animated Shorts** (agent-skill): you want an agent to produce a stylised animated short end to end on your own PC. `id:mromidev-claude-animated-shorts`
- **Claude Video Skills (Neel Shah)** (collection): Use for launch films, explainers and product walkthroughs made from plain requests. `id:neelshah1810-claude-video-skills`
- **claude-remotion-skill** (agent-skill): Claude should write Remotion video code. `id:haidrrrry-claude-remotion-skill`
- **claude-shorts** (agent-skill): Claude should turn long videos into short-form clips with Remotion graphics. `id:agricidaniel-claude-shorts`
- **claude-youtube-editor** (agent-skill): you record talking-head footage and want Claude Code to perform the edit rather than cutting manually. `id:github-hassancs91-claude-youtube-editor`
- **color-grade-ai** (agent-skill): you want a generated LUT file for a look instead of hand-grading in Resolve or Premiere. `id:github-isaacrowntree-color-grade-ai`
- **ComfyUI_examples** (collection): learning ComfyUI by loading official example workflows. `id:comfyanonymous-comfyui-examples`
- **comfyui-workflow-skill** (agent-skill): an agent should turn a plain-language request into a ComfyUI workflow. `id:lingyichen-ai-comfyui-workflow-skill`
- **design-buddy** (agent-skill): one toolset should produce brand images, infographics and decks. `id:spacezephyr-design-buddy`
- **design-skills** (agent-skill): auditing an existing brand before redesigning it. `id:zstvns-design-skills`
- **design-taste** (agent-skill): pages or graphics look generic and you want a defined style direction. `id:madebymustafa-design-taste`
- **ecommerce-video-skills** (agent-skill): an agent should make short e-commerce product videos (3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voice, captions, ffmpe `id:xianyu110-ecommerce-video-skills`
- **eva-video-style** (agent-skill): editing talking-head videos with ready templates through an agent. `id:rovereva-eva-video-style`
- **favstash-ai-video-editing-skills** (agent-skill): an agent should create Reels, TikToks and Shorts with captions and adaptive editing. `id:alisadiq-ai-favstash-ai-video-editing-skills`
- **Film Studio Skills** (agent-skill): characters and places must stay identical across many generated shots. `id:machina-exm-film-studio-skills`
- **Generative Media Skills** (agent-skill): Use for media generation when a paid muapi account is acceptable. `id:samuraigpt-generative-media-skills`
- **Ghost Editor** (agent-skill): you want Claude to edit raw talking-head footage into a finished video. `id:kurbaitaev-ghost-editor`
- **gpt-image-2-skill** (agent-skill): Claude Code or Codex should generate and edit images with GPT Image, with a CLI, web UI and desktop workbench. `id:wangnov-gpt-image-2-skill`
- **gpt-image-2.5-for-e-commerce** (collection): you need a prompt cookbook for listing photos, model try-on, product showcases and interaction scenes with GPT Image. `id:evolink-ai-gpt-image-2-5-for-e-commerce`
- **gpt-image2-ecommerce** (agent-skill): you want an e-commerce product image skill with 39 scenario templates routed to GPT Image models. `id:buluslan-gpt-image2-ecommerce`
- **Herk Edit Kit** (agent-skill): an agent edits short-form videos from a ready kit. `id:nateherkai-herk-edit-kit`
- **Hermes video editing skill** (agent-skill): you want a ready toolkit of video operations an agent can call. `id:argus-metis-hermes-video-editing`
- **jstack (JensAI skills collection)** (collection): you need one ready skill for a brand, UI or video chore; install only the folder you need. `id:jensheitmann-jstack`
- **Lemo Opuscar** (agent-skill): you want stylised short films made with Claude Code and code-rendered animation instead of video-generation models. `id:lemomo-lemo-opuscar`
- **logo-brand-designer** (agent-skill): exporting a chosen logo into clean SVG and icon files with a review record. `id:webkubor-logo-brand-designer`
- **logo-design-skill** (agent-skill): designing or testing a logo and you want a method, not one-shot output. `id:kaankiziltug-logo-design-skill`
- **logo-designer-skill** (agent-skill): iterating on logo directions as editable SVG files. `id:neonwatty-logo-designer-skill`
- **logo-generator-skill** (agent-skill): an agent should design logo options and export them as files. `id:op7418-logo-generator-skill`
- **Marketing videos with a coding agent** (agent-skill): Use for product and campaign videos around a series. `id:sub-level-marketing-videos`
- **mg-styles-15** (collection): you want proven style prompts for motion graphics. `id:vincentwei1021-mg-styles-15`
- **Motion-graphics-skill** (agent-skill): an agent should plan and produce motion graphics end to end. `id:mattypark-motion-graphics-skill`
- **open-edits** (agent-skill): you want a Claude-driven editing pipeline or want to reverse-engineer the structure of an existing video edit. `id:github-kevinbadi-open-edits`
- **pixel2motion** (agent-skill): you want a logo animated for web or video. `id:nolangz-pixel2motion`
- **qiaomu-design** (agent-skill): choosing a visual direction by comparing styles on your own content. `id:joeseesun-qiaomu-design`
- **Remotion Agent Skills for Claude Code** (agent-skill): generating or editing Remotion video code with Claude Code; pair with github-remotion-dev-remotion itself. `id:github-remotion-dev-claude-code-plugin`
- **Remotion Skills** (agent-skill): an agent keeps writing outdated or wrong Remotion code and you want the maintainers' guidance loaded. `id:remotion-dev-skills`
- **Remotion Superpowers** (agent-skill): episodes or promos are built as code with Remotion. `id:dojocodinglabs-remotion-superpowers`
- **Remotion templates** (collection): starting a Remotion project from ready effects. `id:reactvideoeditor-remotion-templates`
- **remotion-templates** (collection): an AI coding agent needs curated Remotion templates for captions and visuals. `id:ali-abassi-remotion-templates`
- **Seedance-Product-Video** (agent-skill): an agent should make product videos with Seedance, using ready skills and prompts. `id:op7418-seedance-product-video`
- **seedance-skill** (agent-skill): Claude Code should prompt Seedance 2.0 for motion-graphics-style video through fal. `id:robonuggets-seedance-skill`
- **Seedance2-Storyboard-Generator** (agent-skill): you want a skill that writes scripts and storyboard prompts for Seedance 2.0. `id:liangdabiao-seedance2-storyboard-generator`
- **Shorts Studio Skills** (agent-skill): you want vertical animated shorts with captions rendered on your own PC without an AI video generator. `id:fahniazz-shorts-studio-skills`
- **video-shotcraft** (agent-skill): you want an agent to turn your real product pages into a cinematic, editable promo video. `id:vincentwei1021-video-shotcraft`
- **video-talkcraft** (agent-skill): a script and finished voiceover should become a video whose visuals sync word by word. `id:vincentwei1021-video-talkcraft`
- **video-use** (agent-skill): you want Claude Code to cut raw footage into a finished video without presets or an editing app. `id:browser-use-video-use`
- **YouTube AI Motion Graphics** (collection): making animated explainer visuals for YouTube. `id:sirioberati-youtube-ai-motion-graphics`

### MCP servers and agent tools (9) - full detail: [brand-image-and-video-studio/mcp-servers-and-agent-tools.md](brand-image-and-video-studio/mcp-servers-and-agent-tools.md)

- **kinocut** (agent-tool): an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. `id:kyanitelabs-kinocut`
- **Video Studio Editor** (agent-tool): Claude should cut, caption and reformat videos by itself and check its own output. `id:maowiz-video-studio-editor`
- **AI Creative Servers (resollo)** (agent-tool): you want an agent to edit images or SVGs in local GIMP and Inkscape without cloud APIs; vet the code first. `id:resollo-mcp-servers`
- **Bernard Studio** (agent-tool): you are on a Mac and want guided social posts from your own footage. `id:jensheitmann-bernard-studio`
- **comfyui-mcp** (agent-tool): generating textures or concept targets through ComfyUI. `id:artokun-comfyui-mcp`
- **ffmpeg-mcp (reels and shorts)** (agent-tool): an agent should format and caption vertical videos through MCP. `id:yubraaj11-ffmpeg-mcp`
- **nanobanana-mcp-server** (agent-tool): an agent should generate or edit images with Google's Gemini image models through MCP. `id:zhongweili-nanobanana-mcp-server`
- **Orkas VideoStudio** (agent-tool): an agent should cut episodes from files on this machine. `id:orkas-ai-orkas-videostudio`
- **ReelMimic** (agent-tool): a series look should be derived from a reference you are allowed to learn from. `id:edenfunf-reelmimic`

### Frameworks, libraries and SDKs (24) - full detail: [brand-image-and-video-studio/frameworks-libraries-and-sdks.md](brand-image-and-video-studio/frameworks-libraries-and-sdks.md)

- **Editly** (library): you want to assemble videos from clips and images through code or a JSON spec, for example in an automated pipeline. `id:mifi-editly`
- **shotkit** (framework): you want on-brand video at scale with shots planned on a board and every frame checked. `id:whystrohm-shotkit`
- **WhisperX** (library): you need accurate word timing for captions or speaker-based clipping. `id:m-bain-whisperx`
- **AIEV** (framework): you want Claude to direct a full motion-graphics edit. `id:notivn-aiev`
- **BasicSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xpixelgroup-basicsr`
- **Comfy Tatami** (library): you want an Apache-licensed image-to-material step on a GPU or cloud. `id:comfy-tatami`
- **ComfyUI-Chord** (library): you run material generation in ComfyUI, local or cloud. `id:ubisoft-comfyui-chord`
- **ESRGAN** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:xinntao-esrgan`
- **FireRed-OpenStoryline** (framework): you want an AI agent that turns raw footage into an edited story. `id:fireredteam-firered-openstoryline`
- **KAIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:cszn-kair`
- **liquid-logo** (library): you want to turn a logo into a flowing liquid-metal effect on a landing page with Paper Shaders. `id:paper-design-liquid-logo`
- **live2d-py** (library): you want Live2D models loaded and animated from Python. `id:easylive2d-live2d-py`
- **motion anything** (library): you want an open-source, chat-driven motion engine where you describe the feel and the AI ships the animation. `id:nexu-io-motion-anything`
- **player** (library): you want a lightweight 2.5D animated character player for a website. `id:livliv-dev-player`
- **Practical-RIFE** (library): adding in-between frames for smooth motion. `id:hzwer-practical-rife`
- **react-video-editor** (framework): you want to build a custom online video editor with Remotion. `id:openvideodev-react-video-editor`
- **rembg** (library): you need to cut subjects out of images offline, in scripts or batches, without a cloud API. `id:danielgatis-rembg`
- **snapcn** (component-library): you want a shadcn registry of Remotion components (text reveal, device frame, terminal) for product demo videos. `id:shadcn-labs-snapcn`
- **StableSR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:iceclear-stablesr`
- **swin2sr** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:mv-lab-swin2sr`
- **SwinIR** (library): you want research-grade image restoration and super-resolution models you can run in your own pipeline. `id:jingyunliang-swinir`
- **TalkingHead** (library): a web page needs a 3D avatar with real-time lip-sync. `id:met4citizen-talkinghead`
- **TextureAlchemy** (library): you automate map processing in ComfyUI. `id:amtarr-comfyui-texturealchemy`
- **Theatre.js** (library): you need detailed, editable keyframe animation for the web or Three.js scenes with a visual timeline. `id:theatre-js-theatre`

### Apps, platforms, APIs and websites (92) - full detail: [brand-image-and-video-studio/apps-platforms-apis-and-websites.md](brand-image-and-video-studio/apps-platforms-apis-and-websites.md)

- **AutoClip** (app): you want an agent-drivable clipper that runs on your own machine. `id:zhouxiaoka-autoclip`
- **ClipMint** (app): you want clip finding, captions and YouTube upload in one local tool. `id:klez799-clipmint`
- **ClippyMe** (platform): you want unattended clipping of channels or streams with scheduled posting. `id:fralapo-clippyme`
- **ComfyUI** (app): you want a node-based pipeline for image and video diffusion models with an API. `id:comfy-org-comfyui`
- **OpenAI image prompting guide** (website): working with ChatGPT or the API for images and you want the official prompt structure. `id:openai-image-prompting-guide`
- **Real-ESRGAN** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan`
- **Runway: image to video prompting guide** (website): animating brand images into short clips. `id:runway-image-to-video-prompting-guide`
- **upscayl** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-upscayl`
- **yt-dlp** (utility): Read a video's captions, chapters, tags, storyboard sprites or a playlist's view counts as text/images without pulling the media; download media only  `id:github-yt-dlp-yt-dlp`
- **AI clipping ComfyUI nodes** (utility): your video pipeline already lives in ComfyUI. `id:anil-matcha-ai-clipping-comfyui`
- **AI video prompt framework (8 layers)** (website): you want a reusable checklist for structuring video prompts. `id:ai-video-prompt-framework-8-layers`
- **AI-Flow print-on-demand product photos** (platform): turning flat POD mockups into lifestyle images; check the print stays exact. `id:ai-flow-print-on-demand-product-photos`
- **ai-logo-studio** (app): you want an open-source starting point for AI logo and brand identity generation. `id:samuraigpt-ai-logo-studio`
- **ArcReel** (app): you want a ready studio from text to video; generation calls hosted models. `id:arcreel-arcreel`
- **autoclip mvp** (app): Explore automated video highlights and clips; screenshot match to AutoClip MVP is plausible but unconfirmed. `id:github-zhouxiaoka-autoclip-mvp`
- **automated_mockups** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:ctdave001-automated-mockups`
- **CapCut** (app): Use to finish shorts and captions by hand. `id:capcut-editor`
- **cartcut** (app): edits need motion effects and agent control. `id:cartesiancs-cartcut`
- **clarity-upscaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:philz1337x-clarity-upscaler`
- **ComfyUI HY-Motion1** (app): a missing clip should be generated from text and a strong GPU is available. `id:jtydhr88-comfyui-hy-motion1`
- **ComfyUI-3D-Pack** (utility): you want ComfyUI nodes to process 3D meshes and generate 3D assets. `id:mrforexample-comfyui-3d-pack`
- **ComfyUI-Background-Replacement** (utility): a ComfyUI pipeline must swap a product photo's background. `id:meap158-comfyui-background-replacement`
- **ComfyUI-fal-API** (utility): you want hosted fal.ai image and video models inside ComfyUI. `id:gokayfem-comfyui-fal-api`
- **ComfyUI-Frame-Interpolation** (utility): you need smoother or slow-motion video from generated clips. `id:fannovel16-comfyui-frame-interpolation`
- **ComfyUI-Manager** (utility): you need to install and manage ComfyUI custom nodes. `id:comfy-org-comfyui-manager`
- **ComfyUI-SeedVR2_VideoUpscaler** (utility): upscaling and restoring video inside ComfyUI. `id:numz-comfyui-seedvr2-videoupscaler`
- **ComfyUI-to-Python-Extension** (utility): you want to turn a ComfyUI workflow into a Python script for batch runs. `id:pydn-comfyui-to-python-extension`
- **ComfyUI-Yedp-Action-Director** (utility): you want ControlNet pose and depth passes from Mixamo animations in ComfyUI. `id:yedp123-comfyui-yedp-action-director`
- **Creago** (platform): generating short styled videos with coding agents and you want a proven library of viral-video-derived style prompts. `id:creago`
- **Custom-Mockup-Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:raj-srikar-custom-mockup-generator`
- **custom-models** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:upscayl-custom-models`
- **Cutawan** (app): you want a polished desktop clipper that also hands off to a pro editor. `id:jeremysnr-cutawan`
- **Descript** (app): editing talking-head or podcast content where text-based editing is faster than a timeline, especially repurposing long-form into clips. `id:descript`
- **design-tokens** (utility): you want to export Figma styles as design tokens JSON for Style Dictionary. `id:lukasoppermann-design-tokens`
- **DevAssistant** (platform): an agent-driven pipeline needs hosted video/image/3D generation through one MCP connection - e.g. turning Blender camera moves plus room stills into p `id:devassistant`
- **Diffusion Studio editor** (app): you want an agent-driven editor you can also hand-edit. `id:diffusionstudio-editor`
- **DiffusionBee** (app): you want local, offline Stable Diffusion on a Mac without installing Python environments. `id:diffusionbee`
- **Dynamic Mockups (Shopify app)** (platform): you want automatic mockup galleries for apparel, mugs and wall art in Shopify. `id:dynamic-mockups-shopify-app`
- **EcomGen** (app): a seller wants a local-first AI image suite that storyboards and generates sets of e-commerce images from templates. `id:linbei0-ecomgen`
- **ecommerce-image-ai-processor** (app): you want a desktop tool that batch-processes product images (background removal, product compositing) with the qwen-image-edit model; docs mostly Chin `id:mf-yang-ecommerce-image-ai-processor`
- **Edits by Instagram** (app): you want a free creator editing app with captions and direct Instagram publishing. `id:instagram-edits`
- **EffectCraft** (app): you want a free layer-and-keyframe compositor for motion graphics and VFX, and can accept an early-stage project. `id:storytold-effectcraft`
- **Final2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:eutropicai-final2x`
- **fluxgym** (app): you want to train a FLUX LoRA on your brand style or product with a simple UI. `id:cocktailpeanut-fluxgym`
- **FreeVideo** (app): you want to generate AI video on your own GPU instead of a paid cloud service. `id:flashml-org-freevideo`
- **Google Flow** (platform): you want scene-based AI video creation with Google's models. `id:google-flow`
- **Google video generation prompt guide (Veo)** (website): writing prompts for Veo or Gemini video generation. `id:google-video-generation-prompt-guide-veo`
- **Google: best practices for generating videos** (website): you need reliable video outputs from Veo and want the vendor's tips. `id:google-best-practices-for-generating-videos`
- **HiPixel** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:okooo5km-hipixel`
- **igedits** (platform): you want a self-hosted clipping service your agents can call. `id:tass055-igedits`
- **Jellyfish** (app): a chapter has to become a storyboard with consistent references. `id:forget-c-jellyfish`
- **Kling 4.0 prompt guide** (website): writing structured, timed prompts for Kling. `id:kling-4-0-prompt-guide`
- **Kling AI** (platform): you need generated video clips from prompts or stills. `id:kling-ai`
- **logocreator** (app): you want a free open-source logo generator to start from. `id:nutlope-logocreator`
- **Looka** (platform): a new brand needs a quick logo and kit. `id:looka`
- **Magnific** (platform): Use as the finishing step when AI or draft renders need resolution and micro-detail for client presentation. `id:magnific`
- **Merch Mockup Generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:sanjarbek404-merch-mockup-generator`
- **mockup-generator** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:johnanon9771-mockup-generator`
- **MoneyPrinterTurbo Extended** (app): you want automated short videos with karaoke-style word highlighting. `id:asad-ismail-moneyprinterturbo-extended`
- **Namelix** (platform): starting a business and you need name ideas with a logo preview. `id:namelix`
- **NeonClipping** (utility): Use to cut shorts from recordings you have the rights to; check AGPL terms before building on it. `id:iamajmeena-neonclipping`
- **Open Generative AI** (app): you want an open-source AI image and video studio you can modify; check API costs before relying on it. `id:anil-matcha-open-generative-ai`
- **Open Higgsfield AI** (app): you want a self-hostable image-generation studio that supports multiple models. `id:open-higgsfield-ai`
- **OpenChatCut** (app): chatting an edit into an editable multi-track project. `id:0xsline-openchatcut`
- **OpenMontage** (app): you want an open-source AI studio that turns an idea into script, cast, storyboard, video and voice for short videos and product ads. `id:charliewwdev-openmontage`
- **OpenMotion** (app): you want to copy the editing style of a reel you like with your own assets. `id:nexu-io-openmotion`
- **PhotopeaAPI** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:yikuansun-photopeaapi`
- **Photoroom** (platform): you want the most established hosted tool to turn a product photo into clean, on-brand listing images in bulk. `id:photoroom`
- **pireel** (app): you want to review and adjust an agent's edit on a timeline. `id:pireel-pireel`
- **Pixelcut** (platform): you need cheap cutouts, white backgrounds and quick product shots, from a phone or the web. `id:pixelcut`
- **Pixelle-Video** (app): you want a fully automated short-video pipeline; review output and check rights. `id:ath-maas-pixelle-video`
- **Printful API** (platform): an agent or script should create Printful products and mockups programmatically. `id:printful-api`
- **Printful mockup generator** (platform): you want free, accurate mockups of Printful products. `id:printful-mockup-generator`
- **Printify AI Mockups** (platform): you sell on Printify and want lifestyle mockups without another tool. `id:printify-ai-mockups`
- **Real-ESRGAN-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xinntao-real-esrgan-ncnn-vulkan`
- **RealScaler** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:djdefrag-realscaler`
- **Rebrandly** (platform): campaign links need a branded short domain and click stats. `id:rebrandly`
- **rhubarb-lip-sync** (utility): a 2D character's mouth should follow recorded speech. `id:danielswolf-rhubarb-lip-sync`
- **Runway: camera terms and examples** (website): you need film vocabulary for camera direction in any AI video model. `id:runway-camera-terms-and-examples`
- **Runway: introduction to prompting** (website): starting with Runway and you want the vendor's prompt structure. `id:runway-introduction-to-prompting`
- **Runway: text to video prompting guide** (website): writing text-to-video prompts for Runway. `id:runway-text-to-video-prompting-guide`
- **StableGen** (app): a bare mesh or whole scene needs AI textures. `id:sakalond-stablegen`
- **storybook-design-token** (utility): you want design tokens from your stylesheets documented inside Storybook. `id:ux-and-i-storybook-design-token`
- **Submagic** (platform): you want polished animated captions without running your own pipeline. `id:submagic`
- **threadforge** (utility): you need product mockups of your designs on apparel generated in bulk instead of by hand. `id:zyadhajaji-threadforge`
- **Timeline Studio** (app): Use for light editing in the browser; some AI features use WebGPU. `id:martindelophy-ai-video-editor`
- **video2x** (utility): upscaling or smoothing video with machine learning. `id:k4yt3x-video2x`
- **Vinc: what official AI video prompt guides say** (website): adapting one shot across several video models and you want to see where the vendors disagree. `id:vinc-what-official-ai-video-prompt-guides-say`
- **waifu2x** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nagadomi-waifu2x`
- **waifu2x-ncnn-vulkan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:nihui-waifu2x-ncnn-vulkan`
- **web-realesrgan** (app): a low-resolution concept image must be enlarged to print resolution before vectorizing or printing. `id:xororz-web-realesrgan`
- **yap-editor** (app): you record yourself talking and need a captioned vertical reel; on Windows it needs WSL2, and it is not a gameplay highlight finder. `id:jensheitmann-yap-editor`

### Models, research and datasets (29) - full detail: [brand-image-and-video-studio/models-research-and-datasets.md](brand-image-and-video-studio/models-research-and-datasets.md)

- **BiRefNet** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:zhengpeng7-birefnet`
- **AnimateAnyone** (research): you want to study pose-driven character image animation; check availability and licence. `id:humanaigc-animateanyone`
- **AnimateDiff** (model): you want to animate an existing Stable Diffusion style or character checkpoint. `id:guoyww-animatediff`
- **background-removal-js** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:imgly-background-removal-js`
- **bg-remove** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:addyosmani-bg-remove`
- **CogVideo** (model): you want an open model for text and image to video you can run yourself. `id:zai-org-cogvideo`
- **comfyui_controlnet_aux** (model): you want to regenerate a design while holding its composition, pose or line work from a reference image. `id:fannovel16-comfyui-controlnet-aux`
- **ComfyUI-Inspyrenet-Rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:john-mnz-comfyui-inspyrenet-rembg`
- **ComfyUI-RMBG** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:1038lab-comfyui-rmbg`
- **ControlNet** (model): you want to regenerate a design while holding its composition, pose or line work from a reference image. `id:lllyasviel-controlnet`
- **FramePack** (model): you need clips up to a minute long on your own NVIDIA card with limited video memory. `id:lllyasviel-framepack`
- **HunyuanVideo** (model): you have datacentre-class NVIDIA memory and want open-weight text-to-video; see the I2V entry for image-to-video. `id:tencent-hunyuan-hunyuanvideo`
- **HunyuanVideo-I2V** (model): animating a brand image into video with an open model. `id:tencent-hunyuan-hunyuanvideo-i2v`
- **InfiniteTalk** (model): you need unlimited-length talking video from an image and audio; get consent for real likenesses. `id:meigen-ai-infinitetalk`
- **LatentSync** (model): a character's mouth must match new or translated dialogue and you have an NVIDIA GPU. `id:bytedance-latentsync`
- **LTX-2** (model): a strong graphics card or rented GPU is available for consistent video shots. `id:lightricks-ltx-2`
- **LTX-Video** (model): you need fast local video drafts to try many prompt ideas on a capable GPU. `id:lightricks-ltx-video`
- **Matte-Anything** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:hustvl-matte-anything`
- **MotionClone (Bujiazi)** (research): exploring motion-cloning research implementations. `id:bujiazi-motionclone`
- **MotionClone (LPengYang)** (research): you need to transfer motion from a reference clip to new generated video. `id:lpengyang-motionclone`
- **MuseTalk** (model): a speaking face must match narration or dubbing. `id:tmelyralab-musetalk`
- **PBRify Remix** (model): Use to give an old flat colour texture depth and roughness. `id:kim2091-pbrify-remix`
- **PersonaLive** (research): Study expressive portrait animation for live streaming, with consent from people whose images are processed. `id:github-gvclab-personalive`
- **Phantom** (model): a character from reference images must appear in generated video on a GPU. `id:phantom-video-phantom`
- **RMBG-3.0** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:bria-ai-rmbg-3-0`
- **stable-diffusion-webui-rembg** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:automatic1111-stable-diffusion-webui-rembg`
- **Wan2.2** (model): you need open-weights video generation you can run locally or in your own pipeline instead of a hosted video API; the 5B variant fits a single high-en `id:wan-video-wan22`
- **withoutbg-python** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:withoutbg-withoutbg-python`
- **ZIM** (model): you need a clean cutout of a graphic or garment design from a concept image or screenshot. `id:naver-ai-zim`

### Learning, examples and other (7) - full detail: [brand-image-and-video-studio/learning-examples-and-other.md](brand-image-and-video-studio/learning-examples-and-other.md)

- **community-group** (repository): you want brand colors, type and spacing stored as a portable design-token file that tools and agents can read. `id:design-tokens-community-group`
- **AI animation pipeline (lyrics to video)** (example): Use as a worked example of making animation without paid tools. `id:xliuliu66x-maker-ai-animation-pipeline`
- **Awesome Opus 5.5 Videos** (repository): you want proven prompt examples for Claude-generated motion graphics and video scenes to adapt rather than starting from blank. `id:awesome-opus-5-5-videos`
- **creativly.ai-brand-video-remotion** (example): you want a full worked Remotion brand video with 17 scenes to study or adapt. `id:naveen-annam-creativly-ai-brand-video-remotion`
- **DepthFlow** (repository): you want to turn a still image into a 3D parallax video. `id:brokensource-depthflow`
- **Keyframes** (digital-product): you want a ready-made paid starting point for explainer reels and do not want to build the pipeline yourself. `id:keyframes-video-packs`
- **Sheer kit** (repository): you need a quick branded logo-reveal loop and want a single-prompt agent-driven Blender recipe to adapt. `id:sheer-kit`

