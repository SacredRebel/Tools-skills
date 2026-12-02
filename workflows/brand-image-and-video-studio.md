# Brand image and video studio: from brief to website-ready assets

For anyone (and any AI agent) making professional images and videos for a brand and website, especially when ChatGPT alone gives inconsistent or amateur results. Start from `routing/topics/brand-image-and-video-studio.md`. Every tool named here is in `catalog/tools.json`. Nothing was run end to end; test each stage on one asset first.

## Why ChatGPT alone struggles, and what to add
| Problem | Fix | Where in this guide |
|---|---|---|
| Every image looks different (no brand consistency) | A written brand kit, design tokens, reference images, a style anchor prompt, optional LoRA | Stage 0 and 1 |
| Vague prompts give generic results | A prompt formula plus official prompt guides and prompt libraries | Stage 1 |
| Fixing details costs endless regenerations | Edit passes, cutouts, upscaling, inpainting, a node pipeline (ComfyUI) | Stage 1 |
| Stills cannot move | Image-to-video, motion graphics from code (Remotion, HyperFrames), Lottie | Stage 2 and 3 |
| Editing existing videos by hand is slow | Agent-driven edit tools (ffmpeg skills, editor MCPs, auto-editor, captions) | Stage 3 |
| Files are too heavy or wrong format for the site | Delivery checklist | Stage 5 |

## Stage 0: brand kit (do this once, reuse everywhere)
1. Write a one-page brand brief: audience, tone words, 3 mood references, do and do-not list, logo rules.
2. Store colors, type and spacing as design tokens (`design-tokens/community-group` format) so tools and agents read the same values; `AnxForever/stylekit`, `marvkr/better-design`, `hamen/material-3-skill` and `edisonmbli/refactoring-ui-skill` help with consistent UI looks; `nutlope/hallmark` and logo skills (`op7418/logo-generator-skill`, `Nutlope/logocreator`) for marks.
3. Make a **style anchor**: one paragraph that every image prompt starts with (lighting, palette, lens, texture, composition rules). Keep it in the brand brief.
4. Collect approved reference images: product shots, hero crops, logo files.

## Stage 1: images
**Prompt formula** (works across models): subject, setting, composition and camera (shot size, angle, lens), lighting, color palette, style or medium, texture and materials, text to render (in quotes), and what to avoid expressed as positives. Add your style anchor. Change one variable per iteration.
- Official guidance: OpenAI image prompting guide (for ChatGPT and the API), `black-forest-labs/skills` for FLUX.
- Prompt libraries to adapt: `freestylefly/awesome-gpt-image-2`, `YouMind-OpenLab/awesome-gpt-image-2`, `awesome-nano-banana-pro-prompts`, `Evolink-AI/awesome-gpt-image-2-API-Prompts`.
- Agent-driven image generation: `Wangnov/gpt-image-2-skill` (Claude Code and Codex), `zhongweili/nanobanana-mcp-server` (Gemini images through MCP), `Anil-matcha/Open-AI-UGC` for UGC-style ads (disclose AI people).
- Keep a series consistent: reuse the same reference images and style anchor, ask for variations of one approved image, or train a LoRA on your product or style (`cocktailpeanut/fluxgym`, captions with `fpgaminer/joycaption`).
- More control: ComfyUI (`Comfy-Org/ComfyUI`, `ComfyUI_examples`, `LingyiChen-AI/comfyui-workflow-skill`, `pydn/ComfyUI-to-Python-Extension` for batch scripts, `gokayfem/ComfyUI-fal-API`).
- Fix and finish: cutouts (`BiRefNet`, `rembg`, `bg-remove`), upscaling (`Upscayl`, `Real-ESRGAN`, `clarity-upscaler`), segmentation (`Segment Anything`), vectorizing logos and icons (`vtracer`, see `workflows/concept-to-print.md`), mockups (mockup generators in the catalog), stock photos through `unsplash/unsplash-js` (check licences).
- Rule: approve one **keyframe** image per scene before moving to video.

## Stage 2: AI video generation (stills to motion)
**Video prompt formula**: one subject action and one camera move per shot. Pattern: [shot size and angle] of [subject] [action] in [setting], [camera move], [lighting and mood], [audio if the model supports it]. For image-to-video, describe only the motion; the image supplies the look. Plan shots first with a storyboard skill.
- Official prompt guides (differences matter): Google Veo and Gemini Omni Flash guides, Runway (intro, text-to-video, image-to-video, camera terms), Kling 4.0, Luma, LTX. Vinc's comparison shows where vendors disagree (negative prompts, quotes around dialogue, prompt shape). Note: OpenAI's Sora 2 API was reported shut down in September 2026, so check model availability before planning around any model.
- Storyboard and shot planning: `aicontentskills/ai-video-storyboard-skill`, `liangdabiao/Seedance2-Storyboard-Generator`, `whystrohm/shotkit`; prompt libraries `awesome-seedance-2-prompts`, `awesome-minimax-h3-prompts`, `robonuggets/seedance-skill`.
- Hosted tools in the catalog: Runway, Kling, Google Flow, HeyGen, Synthesia, Krea, Midjourney, Higgsfield.
- Open models you can run: `CogVideo`, `HunyuanVideo-I2V`, `InfiniteTalk` (talking video; get consent for real likenesses), `Phosphene` (Mac app).
- Smooth and upscale clips: `video2x`, `ComfyUI-SeedVR2_VideoUpscaler`, frame interpolation (`Practical-RIFE`, `ComfyUI-Frame-Interpolation`).
- Generate short clips (4-8 s), then edit them together; long single generations drift.

## Stage 3: motion graphics and editing (the fast, controllable part)
- **Motion from code**: Remotion (`remotion-dev/remotion` and its skills, `haidrrrry/claude-remotion-skill`, `ali-abassi/remotion-templates`, `naveen-annam/creativly.ai-brand-video-remotion` as a full brand-video example), HyperFrames, Motion Canvas and Revideo, Manim for diagrams. Load a motion-principles skill first (`LottieFiles/motion-design-skill`, `iart-ai/motion-skills`, `bangtutorial/bang-motion`, `leonxlnx/cinetic` for launch films). Details: `workflows/motion-design-toolkit.md`.
- **Web-ready motion**: Lottie and dotLottie, Rive, GSAP skills, Motion for JavaScript and Vue.
- **Editing existing videos**: agent skills and MCPs (`browser-use/video-use`, `kajisho5/ffmpeg-skill`, `ychoi-kr/claude-ffmpeg-skill`, `maowiz/video-studio-editor`, `KyaniteLabs/kinocut`, `ronak-create/FableCut`, `burningion/video-editing-mcp`, `znyupup/ai-video-editing-skill`, `Shaitrish/37studio` for on-brand videos), silence and filler cuts (`WyattBlue/auto-editor`), captions (`auto-captions-skill`, WhisperX), clipping long videos (`workflows/youtube-clipping-and-video-automation.md`).
- **Hand finishing**: OpenCut, OpenReel, Kdenlive, Shotcut, DaVinci Resolve and Premiere MCPs (need the apps), `diffusionstudio/editor`.
- **In the browser**: `ffmpegwasm/ffmpeg.wasm`, `openvideodev/react-video-editor`.
- Pattern: generate or collect clips, put them on a Remotion or editor timeline with brand fonts and colors from your tokens, add captions and lower thirds, render variants (16:9, 9:16, 1:1) from one project.

## Stage 4: sound
Sound effects from plain words with `Leonxlnx/earshot`; music (`ACE-Step`, `audiocraft`; check licences before commercial use); voiceover with TTS (`Kokoro`, ElevenLabs; get consent for cloned voices); free sound effects and images with licence info on Openverse.

## Stage 5: QA and delivery for a website
- Images: WebP or AVIF for photos, SVG (cleaned with `svgo`) for logos and icons, responsive sizes, descriptive alt text, set width and height to avoid layout shift.
- Video: MP4 (H.264) plus WebM, poster image, muted autoplay loops only when short, compress with ffmpeg, keep hero videos small (a few MB), provide captions, respect `prefers-reduced-motion`.
- Test: Lighthouse for performance, `axe-core` for accessibility, check on mobile.
- Brand check: colors from tokens, logo clear space, no garbled text in images, no extra fingers or warped products, product shown accurately.

## Safety and rights
- Check each model's and tool's commercial-use terms. Keep a log of prompts, models and source files for every asset.
- Disclose AI-generated people or synthetic media where platforms or law require it; never imitate a real person or brand without permission.
- Use only licensed or owned stock, footage and music. Do not upload private customer data to hosted tools.

## Copy-paste prompt for your friend's AI agent
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/brand-image-and-video-studio.md and workflows/brand-image-and-video-studio.md from https://github.com/SacredRebel/Tools-skills. Our brand brief and reference images are attached. Follow the reading protocol, then give me a TOOL PLAN for: (1) a brand style anchor and design tokens, (2) a consistent image set for the website, (3) a short hero video made by animating approved keyframes, (4) edits of our existing videos. For every need name the chosen tool, why, how to use it, a fallback, and a "Considered and rejected" line. Do not install, pay for or publish anything without my approval. Disclose AI-generated people and keep a prompt and source log.
```
