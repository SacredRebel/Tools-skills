# Topic: Episodic content studio: series, consistency and every social format

Story bible, scripts, storyboards, consistent characters, animation, editing, sound, exports and publishing for episodic series.

- Entries: 44 across 5 categories
- Categories to also check: [`Video & Motion`](../categories/video-and-motion.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md), [`AI Image & Video`](../categories/ai-image-and-video.md), [`Marketing & Launch`](../categories/marketing-and-launch.md), [`Creative Apps & Editors`](../categories/creative-apps-and-editors.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **Film Studio Skills** (agent-skill, unknown) Seven agent skills that take a script to generation-ready shot prompts, with asset passports and consistency gates. _Use when:_ characters and places must stay identical across many generated shots. <https://github.com/machina-exm/film-studio-skills> `id:machina-exm-film-studio-skills`
- **Orkas VideoStudio** (agent-tool, MIT) Video editor for coding agents: edits footage, motion graphics, narration and music; editing and captions need no API keys. _Use when:_ an agent should cut episodes from files on this machine. <https://github.com/Orkas-AI/Orkas-VideoStudio> `id:orkas-ai-orkas-videostudio`
- **ArcReel** (app, AGPL-3.0) Agent-driven workspace that turns a novel, script or idea into character-consistent short videos with editable drafts. _Use when:_ you want a ready studio from text to video; generation calls hosted models. <https://github.com/ArcReel/ArcReel> `id:arcreel-arcreel`
- **Consistency Frame** (agent-skill, Apache-2.0) Portable skills and registry for keeping the same characters and voices across scenes and episodes. _Use when:_ a series needs written rules for identity, voice and performance on any agent. <https://github.com/msujoy149/consistency-frame> `id:msujoy149-consistency-frame`

Step-by-step guide: [`workflows/episodic-content-studio.md`](../../workflows/episodic-content-studio.md)

**Cautions:** Run the setup interview first. Paid generators last, with cost quoted. Publish and install only with the owner's yes.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (11)

- **agent-video-editor** (agent-skill, MIT) Skills and local studio that remove silences, false starts and retakes from recordings. _Use when:_ raw takes need a clean cut. <https://github.com/rahadexe/agent-video-editor> `id:rahadexe-agent-video-editor`
- **agent-video-kit** (agent-skill, MIT) Skill and pipeline for narrated, captioned vertical explainers with a review step. _Use when:_ Use for narrated 9:16 explainers from a brief or script. <https://github.com/runesleo/agent-video-kit> `id:runesleo-agent-video-kit`
- **ai-video-storyboard-skill** (agent-skill) AI video storyboard skill for Claude Code, Cursor & Windsurf. Turn briefs into multi-shot production plans with cinematic prompts, visual consistency and post-production checklists. _Use when:_ an agent should turn a brief into a multi-shot video storyboard. <https://github.com/aicontentskills/ai-video-storyboard-skill> `id:aicontentskills-ai-video-storyboard-skill`
- **ARIS Movie Director** (agent-skill, MIT) Agent workflow that plans a story into frames and has a second model audit them. _Use when:_ generated frames need an independent consistency review. <https://github.com/wanshuiyin/ARIS-Movie-Director> `id:wanshuiyin-aris-movie-director`
- **awesome-ai-video-editing** (collection, CC0-1.0) Curated list of agent-friendly video editing and production tools. _Use when:_ Use to find further editing tools. <https://github.com/Supersynergy/awesome-ai-video-editing> `id:supersynergy-awesome-ai-video-editing`
- **Consistency Frame** (agent-skill, Apache-2.0) Portable skills and registry for keeping the same characters and voices across scenes and episodes. _Use when:_ a series needs written rules for identity, voice and performance on any agent. <https://github.com/msujoy149/consistency-frame> `id:msujoy149-consistency-frame`
- **ecommerce-video-skills** (agent-skill, MIT) 12 agent skills for short e-commerce videos: 3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voiceover, captions, ffmpeg assembly, multi-language dubbing and cover A/B tests. Chinese-first. _Use when:_ an agent should make short e-commerce product videos (3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voice, captions, ffmpeg assembly); docs mostly Chinese. <https://github.com/xianyu110/ecommerce-video-skills> `id:xianyu110-ecommerce-video-skills`
- **Film Studio Skills** (agent-skill, unknown) Seven agent skills that take a script to generation-ready shot prompts, with asset passports and consistency gates. _Use when:_ characters and places must stay identical across many generated shots. <https://github.com/machina-exm/film-studio-skills> `id:machina-exm-film-studio-skills`
- **Marketing videos with a coding agent** (agent-skill, MIT) Remotion and Claude Code skills for marketing videos, including an AI footage pipeline. _Use when:_ Use for product and campaign videos around a series. <https://github.com/sub-level/marketing-videos> `id:sub-level-marketing-videos`
- **Remotion Superpowers** (agent-skill, MIT) Agent plugin wiring voiceover, music, footage, captions and review into Remotion projects. _Use when:_ episodes or promos are built as code with Remotion. <https://github.com/DojoCodingLabs/remotion-superpowers> `id:dojocodinglabs-remotion-superpowers`
- **Seedance2-Storyboard-Generator** (agent-skill) Open-source skill that writes scripts and storyboards for Seedance 2.0 video generation from a one-line idea. README is largely in Chinese. _Use when:_ you want a skill that writes scripts and storyboard prompts for Seedance 2.0. <https://github.com/liangdabiao/Seedance2-Storyboard-Generator> `id:liangdabiao-seedance2-storyboard-generator`

### MCP servers and agent tools (2)

- **Orkas VideoStudio** (agent-tool, MIT) Video editor for coding agents: edits footage, motion graphics, narration and music; editing and captions need no API keys. _Use when:_ an agent should cut episodes from files on this machine. <https://github.com/Orkas-AI/Orkas-VideoStudio> `id:orkas-ai-orkas-videostudio`
- **ReelMimic** (agent-tool, MIT) Agent workflow that makes a new 2D or motion graphics video in the style of a reference video. _Use when:_ a series look should be derived from a reference you are allowed to learn from. <https://github.com/edenfunf/reelmimic> `id:edenfunf-reelmimic`

### Frameworks, libraries and SDKs (3)

- **shotkit** (framework, Apache-2.0) Ship on-brand video at scale. Plan every shot on a board, check every frame, render every size. A Claude Code plugin and Canvas for Mac. _Use when:_ you want on-brand video at scale with shots planned on a board and every frame checked. <https://github.com/whystrohm/shotkit> `id:whystrohm-shotkit`
- **MLT Multimedia Framework** (framework, LGPL-2.1) The editing engine under Kdenlive and Shotcut, able to render a timeline described in a file. _Use when:_ an agent should build a long timeline as a file and render it without a window. <https://github.com/mltframework/mlt> `id:mltframework-mlt`
- **pyJianYingDraft** (library, Apache-2.0) Unofficial Python library that writes editing drafts for Jianying, the Chinese edition of CapCut. _Use when:_ an agent should prepare a draft for finishing by hand; check it works with your edition first. <https://github.com/GuanYixuan/pyJianYingDraft> `id:guanyixuan-pyjianyingdraft`

### Apps, platforms, APIs and websites (24)

- **Anime2.5DRig** (app, MIT) Browser tool that auto-rigs a layered PSD into a moving 2.5D character. _Use when:_ a drawn character should move without manual rigging. <https://github.com/852wa/Anime2.5DRig> `id:852wa-anime2-5drig`
- **ArcReel** (app, AGPL-3.0) Agent-driven workspace that turns a novel, script or idea into character-consistent short videos with editable drafts. _Use when:_ you want a ready studio from text to video; generation calls hosted models. <https://github.com/ArcReel/ArcReel> `id:arcreel-arcreel`
- **auto-vertical-reframe** (utility, MIT) Command line tool that crops horizontal video to 9:16 while tracking the subject. _Use when:_ a moving subject must stay in frame in vertical exports. <https://github.com/KazKozDev/auto-vertical-reframe> `id:kazkozdev-auto-vertical-reframe`
- **BeatDesign** (app, Apache-2.0) Local-first canvas and editor for image and video workflows that MCP agents can work in; generation needs a provider key. _Use when:_ you want a Higgsfield-style board you control. <https://github.com/BeatAPI/BeatDesign> `id:beatapi-beatdesign`
- **BrightBean Studio** (app, AGPL-3.0) Self-hosted social media management for scheduling and publishing. _Use when:_ Use to schedule episodes across accounts without a monthly tool. <https://github.com/brightbeanxyz/brightbean-studio> `id:brightbeanxyz-brightbean-studio`
- **CapCut** (app, unknown) ByteDance video editor for desktop, mobile and web with captions and templates; some features are paid. _Use when:_ Use to finish shorts and captions by hand. <https://www.capcut.com> `id:capcut-editor`
- **cartcut** (app, MIT) Layer-based video editor with motion effects, built for AI agents. _Use when:_ edits need motion effects and agent control. <https://github.com/cartesiancs/cartcut> `id:cartesiancs-cartcut`
- **DaVinci Resolve** (app, unknown) Professional editing, colour, effects and audio application with a free edition. _Use when:_ Use for finishing long episodes on a machine with a good graphics card. <https://www.blackmagicdesign.com/products/davinciresolve> `id:blackmagic-davinci-resolve`
- **EcomGen** (app, MIT) Local-first AI e-commerce image suite generator for individual sellers. Pi Agent storyboards, 25 templates + reusable suites, product-truth pixel protection, OpenAI-compatible & Gemini image providers, AI layering (PNG/PSD), review, edit, and ZIP export. Self-hosted. _Use when:_ a seller wants a local-first AI image suite that storyboards and generates sets of e-commerce images from templates. <https://github.com/linbei0/EcomGen> `id:linbei0-ecomgen`
- **Fountain Writer Tool** (app, MIT) Free offline screenplay editor for the Fountain format, in the browser or desktop. _Use when:_ a person wants to edit episode scripts comfortably. <https://github.com/ricolandia/Fountain-Writer-Tool> `id:ricolandia-fountain-writer-tool`
- **Jellyfish** (app, Apache-2.0) Short drama workspace that splits scripts into shots, manages visual references and compares generated frames. _Use when:_ a chapter has to become a storyboard with consistent references. <https://github.com/Forget-C/Jellyfish> `id:forget-c-jellyfish`
- **LosslessCut** (app, GPL-2.0) Desktop tool that cuts and merges video and audio without re-encoding. _Use when:_ Use to trim or split long recordings quickly on a weak machine. <https://github.com/mifi/lossless-cut> `id:mifi-lossless-cut`
- **Natron** (app, GPL-2.0) Node-based video compositing software. _Use when:_ Use to combine layers, keys and effects that a timeline editor cannot. <https://github.com/NatronGitHub/Natron> `id:natrongithub-natron`
- **Olive** (app, GPL-3.0) Free node-capable non-linear video editor; its repository has had no push since December 2024. _Use when:_ Use only to evaluate; prefer Kdenlive or Shotcut for real work. <https://github.com/olive-editor/olive> `id:olive-editor-olive`
- **Open AI Micro-Drama Generator** (app, unknown) Screenwriter, storyboard, frame and video agents for short vertical dramas using hosted video models. _Use when:_ you accept paid hosted models for vertical drama clips. <https://github.com/Anil-matcha/Open-AI-Micro-Drama-Generator> `id:anil-matcha-open-ai-micro-drama-generator`
- **OpenChatCut** (app, AGPL-3.0) Local-first conversational video editor that agents can read, edit and export. _Use when:_ chatting an edit into an editable multi-track project. <https://github.com/0xsline/OpenChatCut> `id:0xsline-openchatcut`
- **OpenMontage** (app, AGPL-3.0) Open-source, self-hosted AI studio for short dramas, short videos and product ads: one-line idea to script, cast, storyboard, video, voice and edit. AGPL-3.0. _Use when:_ you want an open-source AI studio that turns an idea into script, cast, storyboard, video and voice for short videos and product ads. <https://github.com/charliewwdev/OpenMontage> `id:charliewwdev-openmontage`
- **OpenToonz** (app, unknown) Full 2D animation production software. _Use when:_ Use for hand-drawn or traditional 2D animation. <https://github.com/opentoonz/opentoonz> `id:opentoonz-opentoonz`
- **pireel** (app, AGPL-3.0) AI video editor with canvas, timeline, transcript and captions that exports video and timelines. _Use when:_ you want to review and adjust an agent's edit on a timeline. <https://github.com/pireel/pireel> `id:pireel-pireel`
- **PostSider** (app, AGPL-3.0) Self-hosted scheduler with many connectors, approval stages and an MCP server. _Use when:_ an agent should draft posts and a person approves them. <https://github.com/lumizone/postsider> `id:lumizone-postsider`
- **Tahoma2D** (app, unknown) 2D and stop-motion animation software based on OpenToonz with a simpler workflow. _Use when:_ Use for 2D or stop motion when OpenToonz feels heavy. <https://github.com/tahoma2d/tahoma2d> `id:tahoma2d-tahoma2d`
- **Timeline Studio** (app, MIT) Browser multi-track editor shared by creators and AI agents. _Use when:_ Use for light editing in the browser; some AI features use WebGPU. <https://github.com/MartinDelophy/ai-video-editor> `id:martindelophy-ai-video-editor`
- **VectCutAPI** (api, Apache-2.0) Unofficial API for building CapCut and Jianying drafts from code. _Use when:_ trying agent-built CapCut drafts; unofficial and may break with updates. <https://github.com/sun-guannan/VectCutAPI> `id:sun-guannan-vectcutapi`
- **Wind Comic** (app, MIT) Multi-agent pipeline from one line to script, cast, storyboard, voice, timeline and video, with your own model keys. _Use when:_ studying or trying a one-idea-to-episode pipeline. <https://github.com/ChrisChen667788/wind-comic> `id:chrischen667788-wind-comic`

### Models, research and datasets (3)

- **LTX-2** (model, Apache-2.0) Audio and video generation model with inference and LoRA trainer code. _Use when:_ a strong graphics card or rented GPU is available for consistent video shots. <https://github.com/Lightricks/LTX-2> `id:lightricks-ltx-2`
- **MuseTalk** (model, MIT) Lip sync model that matches a face to new audio; tested by its authors on a 4 GB Nvidia card. _Use when:_ a speaking face must match narration or dubbing. <https://github.com/TMElyralab/MuseTalk> `id:tmelyralab-musetalk`
- **Phantom** (model, Apache-2.0) Subject-consistent video generation from reference images. _Use when:_ a character from reference images must appear in generated video on a GPU. <https://github.com/Phantom-video/Phantom> `id:phantom-video-phantom`

### Learning, examples and other (1)

- **AI animation pipeline (lyrics to video)** (example, MIT) Low-cost recipe: storyboard from lyrics, locked first frames, image-to-video on free GPU tiers, frame review and FFmpeg assembly. _Use when:_ Use as a worked example of making animation without paid tools. <https://github.com/xliuliu66x-maker/ai-animation-pipeline> `id:xliuliu66x-maker-ai-animation-pipeline`

