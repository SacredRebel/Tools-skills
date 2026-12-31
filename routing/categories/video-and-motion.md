# Category: Video & Motion

Video editing and clipping, programmatic video, motion design and animation skills.

- Entries: 253 | Featured: 19
- Related topics (cross-category, read these too when they match): [`brand-image-and-video-studio`](../topics/brand-image-and-video-studio.md), [`motion`](../topics/motion.md), [`video-editing-and-clipping`](../topics/video-editing-and-clipping.md), [`creator-economy-and-clipping-income`](../topics/creator-economy-and-clipping-income.md), [`storytelling-and-visualization`](../topics/storytelling-and-visualization.md), [`product-listing-and-ad-creative`](../topics/product-listing-and-ad-creative.md), [`website-polish-ui-ux-and-motion`](../topics/website-polish-ui-ux-and-motion.md), [`sacred-geometry-and-spatial-motion`](../topics/sacred-geometry-and-spatial-motion.md), [`social-algorithms-and-growth`](../topics/social-algorithms-and-growth.md), [`episodic-content-studio`](../topics/episodic-content-studio.md)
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

- **AI YouTube Shorts Generator** (app, MIT) Open-source Opus Clip alternative: YouTube URL in, ranked 9:16 shorts out via LLM highlight scoring, Whisper and auto-crop. Local mode uses yt-dlp, faster-whisper and ffmpeg; API mode uses MuAPI. Includes a Claude skill and batch URL lists. _Use when:_ an agent should turn many long YouTube videos into ranked vertical shorts in bulk. <https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator> `id:anil-matcha-ai-youtube-shorts-generator`
- **auto-editor** (utility, Unlicense) Command-line tool that automatically cuts silence and motionless sections from video and audio, exports to Premiere, Resolve and Final Cut, and ships an agent skill via npx skills. _Use when:_ you need a fast first-pass cut of many raw videos in bulk. <https://github.com/WyattBlue/auto-editor> `id:wyattblue-auto-editor`
- **AutoClip** (app, MIT) Local-first open-source desktop AI clipper: finds best moments, tracks the speaker, burns captions, makes covers and titles, with a built-in MCP server for agents. Can run offline with Ollama and Whisper. _Use when:_ you want an agent-drivable clipper that runs on your own machine. <https://github.com/zhouxiaoka/autoclip> `id:zhouxiaoka-autoclip`
- **ClipMint** (app, MIT) Free open-source clip generator: local Whisper, LLM ranking, speaker-tracking 9:16 crop, word-by-word captions, dead-air cutting, titles and hashtags, plus scheduled YouTube upload. _Use when:_ you want clip finding, captions and YouTube upload in one local tool. <https://github.com/kleZ799/clipmint> `id:klez799-clipmint`
- **ClippyMe** (platform, MIT) Self-hosted web app that turns long videos into captioned vertical shorts with Gemini-ranked moments and speaker reframing, and can watch Kick, Twitch and YouTube channels and auto-publish through Zernio. Includes AGENTS.md. _Use when:_ you want unattended clipping of channels or streams with scheduled posting. <https://github.com/fralapo/clippyme> `id:fralapo-clippyme`
- **Editly** (library, MIT) Declarative non-linear video editing with Node.js and ffmpeg: build a video from clips, images and titles with a CLI or JavaScript API. _Use when:_ you want to assemble videos from clips and images through code or a JSON spec, for example in an automated pipeline. <https://github.com/mifi/editly> `id:mifi-editly`
- **FFmpeg** (utility, LGPL-2.1) The standard command-line toolkit to cut, crop, scale, overlay, encode and extract frames from video and audio. _Use when:_ Exact cuts, 9:16 crops, watermarks, joining parts and frame stills for Shorts and clips. <https://github.com/FFmpeg/FFmpeg> `id:github-ffmpeg-ffmpeg`
- **ffmpeg-skill** (agent-skill) Skill and MCP server giving agents 42 local FFmpeg video tools (cut, captions, reframe and more) with a review page; no cloud and no API keys. _Use when:_ an agent should edit footage locally with FFmpeg and check its own output. <https://github.com/kajisho5/ffmpeg-skill> `id:kajisho5-ffmpeg-skill`
- **GSAP** (repository, unknown) GSAP (GreenSock Animation Platform), a JavaScript animation library for the modern web _Use when:_ you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. <https://github.com/greensock/GSAP> `id:greensock-gsap`
- **hyperframes** (app, Apache-2.0) AI video you can actually edit. HyperFrames is a free, open-source AI video editor. Describe any video and get a real project you can change down to the frame. _Use when:_ Generate and refine code-editable videos and motion designs using the HyperFrames editor. <https://github.com/heygen-com/hyperframes> `id:github-heygen-com-hyperframes`
- **iart-ai/motion-skills** (collection, MIT) About 50 open-source skills in installable packs that teach coding agents motion graphics: kinetic typography, data-viz, explainers, WebGL/Three.js, Manim math animation and Remotion video. MIT licensed. _Use when:_ you want one install that gives an agent motion-design, animation and programmatic-video know-how across Remotion, Manim and WebGL. <https://github.com/iart-ai/motion-skills> `id:iart-ai-motion-skills`
- **kinocut** (agent-tool, Apache-2.0) Guardrailed video editing MCP server for AI agents. FFmpeg, Hyperframes, repurposing tools, Python client, and CLI. Local, fast, free. _Use when:_ an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. <https://github.com/KyaniteLabs/kinocut> `id:kyanitelabs-kinocut`
- **Lottie Web** (library, MIT) Renders Adobe After Effects animations exported as JSON with Bodymovin natively on the web, so designers can ship animations without recreating them in code. _Use when:_ you need lightweight vector animations from After Effects playing in a web page instead of video files. <https://github.com/airbnb/lottie-web> `id:airbnb-lottie-web`
- **OpenFilm** (agent-tool) Open-source AI video agent with editable results. _Use when:_ you want an open-source AI video agent whose output stays editable. <https://github.com/openfilm/openfilm> `id:openfilm`
- **PySceneDetect** (library, BSD-3-Clause) Python and OpenCV scene and shot-change detection that can split a video into scenes with ffmpeg, via CLI or API. _Use when:_ you need to split footage into scenes or find cut points automatically. <https://github.com/Breakthrough/PySceneDetect> `id:breakthrough-pyscenedetect`
- **remotion** (framework) 🎥 Make videos programmatically with React _Use when:_ Programmatically render editable video compositions and motion graphics using React. <https://github.com/remotion-dev/remotion> `id:github-remotion-dev-remotion`
- **shotkit** (framework, Apache-2.0) Ship on-brand video at scale. Plan every shot on a board, check every frame, render every size. A Claude Code plugin and Canvas for Mac. _Use when:_ you want on-brand video at scale with shots planned on a board and every frame checked. <https://github.com/whystrohm/shotkit> `id:whystrohm-shotkit`
- **Video Studio Editor** (agent-tool) MCP server plus skill pack that lets Claude Code or Codex watch videos as contact sheets and transcripts, then cut, remove silences, reframe to 9:16, caption, grade and export with FFmpeg, locally and with no cloud keys. _Use when:_ Claude should cut, caption and reformat videos by itself and check its own output. <https://github.com/maowiz/video-studio-editor> `id:maowiz-video-studio-editor`
- **yt-dlp** (utility, Unlicense) Command-line downloader and metadata extractor for YouTube and many sites; also fetches captions, chapters, tags, playlist listings and storyboard preview sprites (-f sb0) without downloading media (--skip-download). _Use when:_ Read a video's captions, chapters, tags, storyboard sprites or a playlist's view counts as text/images without pulling the media; download media only with permission. <https://github.com/yt-dlp/yt-dlp> `id:github-yt-dlp-yt-dlp`

## Full list by group (every entry in this category)

Large list (253 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (96) - full detail: [video-and-motion/agent-skills-and-collections.md](video-and-motion/agent-skills-and-collections.md)

- **ffmpeg-skill** (agent-skill): an agent should edit footage locally with FFmpeg and check its own output. `id:kajisho5-ffmpeg-skill`
- **iart-ai/motion-skills** (collection): you want one install that gives an agent motion-design, animation and programmatic-video know-how across Remotion, Manim and WebGL. `id:iart-ai-motion-skills`
- **/stickman skill (michxlai)** (agent-skill): you want a one-zip stickman video skill for the Claude app without a terminal. `id:michxlai-stickman-skill`
- **/stickman skill with free voiceover** (agent-skill): you want stickman films with narration and no paid voice service. `id:krishnagoswami52-stickman-skill`
- **37studio** (agent-skill): Claude Code should make on-brand videos and posts from your brand assets. `id:shaitrish-37studio`
- **add-zooms** (agent-skill): a flat talking-head clip needs automatic punch-ins timed to the transcript. `id:github-louisedesadeleer-add-zooms`
- **agent-opus** (agent-skill): an agent should clip locally on a GPU without a subscription. `id:atherion005-byte-agent-opus`
- **agent-video-editor** (agent-skill): raw takes need a clean cut. `id:rahadexe-agent-video-editor`
- **agent-video-kit** (agent-skill): Use for narrated 9:16 explainers from a brief or script. `id:runesleo-agent-video-kit`
- **agent-video-toolkit** (agent-skill): one set of skills should carry a video from script to file. `id:digitalsamba-agent-video-toolkit`
- **ai-promo-video-maker** (agent-skill): you want a promo video built from your own website. `id:liyupi-ai-promo-video-maker`
- **ai-video-editing-skill** (agent-skill): an agent should turn raw footage into a finished edit. `id:znyupup-ai-video-editing-skill`
- **ai-video-storyboard-skill** (agent-skill): an agent should turn a brief into a multi-shot video storyboard. `id:aicontentskills-ai-video-storyboard-skill`
- **anidoodle** (agent-skill): an agent should draw illustrations and looping animations in code. `id:alexgreensh-anidoodle`
- **animaciones (30 animation styles)** (agent-skill): you want to name an animation look and have Claude redraw a scene in it as a 1080x1920 video. `id:remonkevin99-collab-animaciones`
- **anything2explainer** (agent-skill): you want an agent to produce a full explainer video from just a topic. `id:vincentwei1021-anything2explainer`
- **awesome-ai-video-editing** (collection): Use to find further editing tools. `id:supersynergy-awesome-ai-video-editing`
- **awesome-minimax-h3-prompts** (collection): you want example prompts for MiniMax video models. `id:beatapi-awesome-minimax-h3-prompts`
- **awesome-motion-design-agent-skills** (collection): Use to find further motion skills. `id:frankxai-awesome-motion-design-agent-skills`
- **awesome-seedance-2-prompts** (collection): you want a large library of Seedance 2.0 video prompts to adapt. `id:youmind-openlab-awesome-seedance-2-prompts`
- **b-roll-finder** (agent-skill): an edit needs contextually matching b-roll selected from the transcript rather than manual stock searching. `id:github-louisedesadeleer-b-roll-finder`
- **Bang Motion** (agent-skill): you want an agent to produce motion-designed openers, promos or explainers instead of slide-like output. `id:bangtutorial-bang-motion`
- **BB-Video** (agent-skill): you want explainer videos rendered from code without filming. `id:bubblebrainbb-bb-video`
- **brief2mp4** (agent-skill): a short brief should come back as a verified file. `id:qualixar-brief2mp4`
- **C++ 3D Styles** (agent-skill): you want a 3D film rendered from code without a 3D program. `id:petergpt-cpp-3d-styles`
- **charles-video-maker** (agent-skill): you want a script turned into a complete, publish-ready video by a repeatable agent pipeline. `id:anneheartrecord-charles-video-maker`
- **Cinecode** (agent-skill): Use for short explainers or story films built in code; the guide is in Turkish. `id:sarpstar-cinecode`
- **cinetic** (agent-skill): an agent should make polished product launch videos from code. `id:leonxlnx-cinetic`
- **Claude Animated Shorts** (agent-skill): you want an agent to produce a stylised animated short end to end on your own PC. `id:mromidev-claude-animated-shorts`
- **Claude animation skills** (collection): Use for quick code-made reels; do not imitate brands or their characters. `id:artemnovitckii-claude-animation-skills`
- **Claude Video** (agent-skill): you want a coding agent to direct a styled short film, or to wrap a presenter's video in an animated explainer. `id:zhgarylu-claude-video`
- **Claude Video Skills (Neel Shah)** (collection): Use for launch films, explainers and product walkthroughs made from plain requests. `id:neelshah1810-claude-video-skills`
- **claude-video-2** (agent-skill): Use for motion graphics with a look picked from examples. `id:itsssssjack-claude-video-2`
- **claude-youtube-editor** (agent-skill): you record talking-head footage and want Claude Code to perform the edit rather than cutting manually. `id:github-hassancs91-claude-youtube-editor`
- **clipper-skill** (agent-skill): Claude Code should clip podcasts or broadcasts into short posts. `id:realadii-clipper-skill`
- **color-grade-ai** (agent-skill): you want a generated LUT file for a look instead of hand-grading in Resolve or Premiere. `id:github-isaacrowntree-color-grade-ai`
- **ecommerce-video-skills** (agent-skill): an agent should make short e-commerce product videos (3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voice, captions, ffmpe `id:xianyu110-ecommerce-video-skills`
- **eva-video-style** (agent-skill): editing talking-head videos with ready templates through an agent. `id:rovereva-eva-video-style`
- **every-frame-is-code** (agent-skill): Use as a light skill for animated sequences. `id:kiselas-every-frame-is-code`
- **explainer-video** (agent-skill): Use for explainer episodes; borrow a style, never another channel's content or branding. `id:doorlessai-explainer-video`
- **favstash-ai-video-editing-skills** (agent-skill): an agent should create Reels, TikToks and Shorts with captions and adaptive editing. `id:alisadiq-ai-favstash-ai-video-editing-skills`
- **framesmith** (agent-skill): Use as an alternative brief-to-video skill set. `id:ar9av-framesmith`
- **Ghost Editor** (agent-skill): you want Claude to edit raw talking-head footage into a finished video. `id:kurbaitaev-ghost-editor`
- **history-video-studio** (agent-skill): Use for documentary episodes; check every fact. `id:muffoai-history-video-studio`
- **Huashu Art Motion** (agent-skill): you want an agent to animate in a named art style (Monet-like, ink, pixel and others) or build a narrated explainer. `id:alchaincyf-huashu-art-motion`
- **huashu-design** (agent-skill): Use for brand graphics and animated cards around episodes. `id:alchaincyf-huashu-design`
- **huashu-motion** (agent-skill): you want a launch video generated and then revised by pointing at frames. `id:alchaincyf-huashu-motion`
- **iart-ai/web-animation-skills** (collection): you want web-motion skills installed as a Claude Code plugin rather than copied by hand. `id:iart-ai-web-animation-skills`
- **kinetic-skill** (agent-skill): producing narrated motion graphics for YouTube or shorts. `id:kineticvideo-kinetic-skill`
- **kinetic-typography-skills** (agent-skill): Use for lyric, quote and title sequences. `id:iart-ai-kinetic-typography-skills`
- **Lemo Opuscar** (agent-skill): you want stylised short films made with Claude Code and code-rendered animation instead of video-generation models. `id:lemomo-lemo-opuscar`
- **manim-skill** (agent-skill): Use for diagrams, maths and concept explanations. `id:yusuke710-manim-skill`
- **Marketing videos with a coding agent** (agent-skill): Use for product and campaign videos around a series. `id:sub-level-marketing-videos`
- **mg-styles-15** (collection): you want proven style prompts for motion graphics. `id:vincentwei1021-mg-styles-15`
- **Motion Video Kit** (agent-skill): an agent should make a polished product commercial and have its own cut critiqued before delivery. `id:echris6-motion-video-kit`
- **motion-educator** (agent-skill): Use to explain how something is built. `id:zeative-motion-educator`
- **motion-graphics-skills** (collection): Use for titles, lower thirds, intros and launch clips. `id:charlie947-motion-graphics-skills`
- **motion-video-skill** (agent-skill): Use for short character or promo pieces. `id:unclejobs-ai-motion-video-skill`
- **motion2code** (agent-skill): Use to learn how a motion you are allowed to copy is built. `id:lovisdotio-motion2code`
- **motionmaxxing** (agent-skill): an AI-generated video looks flat and you want an agent to raise it to motion-design quality. `id:tejashmakwana-motionmaxxing`
- **onetake** (agent-skill): Use for continuous cinematic title or promo sequences. `id:feitangyuan-onetake`
- **open-edits** (agent-skill): you want a Claude-driven editing pipeline or want to reverse-engineer the structure of an existing video edit. `id:github-kevinbadi-open-edits`
- **OpenVideo** (agent-skill): one skill should direct a video across code rendering and generators; some need paid keys. `id:bomx-openvideo`
- **Popost** (agent-skill): Use for your own organisation's posts; a commercial licence is needed to sell it or offer it to others. `id:popostai-popost`
- **product-launch-motion** (agent-skill): Use for trailers and launch films of a product or season. `id:abubakrchan-product-launch-motion`
- **rea-video** (agent-skill): you want to study why a reference video works before making your own. `id:juneyaooo-rea-video`
- **reanimate** (agent-skill): you want to rebuild an animation you like in your own code and prove it moves the same. `id:niazmorshed2007-reanimate`
- **REM (Reverse Engineer Motion)** (agent-skill): you need measured timing and ease numbers from a video animation before rebuilding it. `id:sidart10-rem`
- **Remotion Agent Skills for Claude Code** (agent-skill): generating or editing Remotion video code with Claude Code; pair with github-remotion-dev-remotion itself. `id:github-remotion-dev-claude-code-plugin`
- **Remotion Skills** (agent-skill): an agent keeps writing outdated or wrong Remotion code and you want the maintainers' guidance loaded. `id:remotion-dev-skills`
- **Remotion Superpowers** (agent-skill): episodes or promos are built as code with Remotion. `id:dojocodinglabs-remotion-superpowers`
- **Remotion templates** (collection): starting a Remotion project from ready effects. `id:reactvideoeditor-remotion-templates`
- **remotion-cuongit-template** (agent-skill): making vertical explainer or comparison videos in Remotion. `id:cuongyd196-remotion-cuongit-template`
- **remotion-templates** (collection): an AI coding agent needs curated Remotion templates for captions and visuals. `id:ali-abassi-remotion-templates`
- **rossark motion skill** (agent-skill): Use to bring a brand illustration or mascot of your own to life on a page. `id:rossark0-motion-skill`
- **Seedance-Product-Video** (agent-skill): an agent should make product videos with Seedance, using ready skills and prompts. `id:op7418-seedance-product-video`
- **seedance-skill** (agent-skill): Claude Code should prompt Seedance 2.0 for motion-graphics-style video through fal. `id:robonuggets-seedance-skill`
- **Seedance2-Storyboard-Generator** (agent-skill): you want a skill that writes scripts and storyboard prompts for Seedance 2.0. `id:liangdabiao-seedance2-storyboard-generator`
- **Shorts Studio Skills** (agent-skill): you want vertical animated shorts with captions rendered on your own PC without an AI video generator. `id:fahniazz-shorts-studio-skills`
- **skills** (agent-skill): you want 83 AI video skills (UGC ads, product videos, music videos) for Claude Code, Codex, Grok, Cursor and Gemini CLI. `id:varghq-skills`
- **stick-scene** (agent-skill): a landing page or portfolio needs a light, hand-drawn animation that explains one feature. `id:stick-scene`
- **Stickman Shorts** (agent-skill): you want an agent to produce interactive-style stick-figure story shorts end to end. `id:syedbahjat-claude-stickman-shorts`
- **Stickman Video Director** (agent-skill): you want an agent to produce a finished narrated stickman video from one message. `id:kaomei-stickman-video-director`
- **stickman-video-director (Muse edition)** (agent-skill): you run the Muse agent and want a stickman video director skill with many visual styles. `id:cryptoyuyyy02-stickman-video-director`
- **Stikman Cerita** (agent-skill): you want Indonesian-language stickman stories with ready characters and camera recipes. `id:ridwantamami-stickman-animation-skill`
- **video-editor-skills** (agent-skill): Use for long talking or documentary cuts if you use Resolve. `id:appariciojunior-video-editor-skills`
- **video-factory** (agent-skill): your coding agent should run an AI video studio for UGC ads, launch films and other short videos. `id:lordvayron-video-factory`
- **video-podcast-maker** (agent-skill): a product or process topic should become a narrated video. `id:agents365-ai-video-podcast-maker`
- **video-shotcraft** (agent-skill): you want an agent to turn your real product pages into a cinematic, editable promo video. `id:vincentwei1021-video-shotcraft`
- **video-talkcraft** (agent-skill): a script and finished voiceover should become a video whose visuals sync word by word. `id:vincentwei1021-video-talkcraft`
- **video-use** (agent-skill): you want Claude Code to cut raw footage into a finished video without presets or an editing app. `id:browser-use-video-use`
- **viral-hook-launch** (agent-skill): a short opening or launch clip should match your site's brand. `id:atharvamhaske-viral-hook-launch`
- **vn-design** (agent-skill): the last edits happen by hand on a phone. `id:cawcut-vn-design`
- **Vox Director** (agent-skill): you need a collage-style explainer or ad video produced end to end from a topic, and you can use the Atlas Cloud API. `id:alisa0808-vox-director`
- **xilo-opus-video** (agent-skill): you want to choose a direction before rendering. `id:kianzzz-xilo-opus-video`
- **YouTube AI Motion Graphics** (collection): making animated explainer visuals for YouTube. `id:sirioberati-youtube-ai-motion-graphics`

### MCP servers and agent tools (10) - full detail: [video-and-motion/mcp-servers-and-agent-tools.md](video-and-motion/mcp-servers-and-agent-tools.md)

- **kinocut** (agent-tool): an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. `id:kyanitelabs-kinocut`
- **OpenFilm** (agent-tool): you want an open-source AI video agent whose output stays editable. `id:openfilm`
- **Video Studio Editor** (agent-tool): Claude should cut, caption and reformat videos by itself and check its own output. `id:maowiz-video-studio-editor`
- **adal-cli** (agent-tool): you want a command-line AI agent for video (launch films, product demos, UGC ads). `id:sylphai-inc-adal-cli`
- **Bernard Studio** (agent-tool): you are on a Mac and want guided social posts from your own footage. `id:jensheitmann-bernard-studio`
- **FableCut** (agent-tool): an AI agent should drive a zero-dependency browser video editor through a JSON timeline and MCP. `id:ronak-create-fablecut`
- **Orkas VideoStudio** (agent-tool): an agent should cut episodes from files on this machine. `id:orkas-ai-orkas-videostudio`
- **ReelMimic** (agent-tool): a series look should be derived from a reference you are allowed to learn from. `id:edenfunf-reelmimic`
- **video-editing-mcp** (agent-tool): an agent should search and edit videos through the Video Jungle MCP. `id:burningion-video-editing-mcp`
- **YouTube Automation Agent** (agent-tool): Faceless AI-generated channels only. Not for real gameplay channels: mass AI content risks YouTube monetization (inauthentic content) rules. `id:github-darkzogx-youtube-automation-agent`

### Frameworks, libraries and SDKs (42) - full detail: [video-and-motion/frameworks-libraries-and-sdks.md](video-and-motion/frameworks-libraries-and-sdks.md)

- **Editly** (library): you want to assemble videos from clips and images through code or a JSON spec, for example in an automated pipeline. `id:mifi-editly`
- **Lottie Web** (library): you need lightweight vector animations from After Effects playing in a web page instead of video files. `id:airbnb-lottie-web`
- **PySceneDetect** (library): you need to split footage into scenes or find cut points automatically. `id:breakthrough-pyscenedetect`
- **remotion** (framework): Programmatically render editable video compositions and motion graphics using React. `id:github-remotion-dev-remotion`
- **shotkit** (framework): you want on-brand video at scale with shots planned on a board and every frame checked. `id:whystrohm-shotkit`
- **AIEV** (framework): you want Claude to direct a full motion-graphics edit. `id:notivn-aiev`
- **Anime.js** (library): you want a small animation library for choreographed web animation with timelines and staggers. `id:juliangarnier-anime`
- **CharAI** (framework): Use for simple animated characters in code. `id:riponcm-charai`
- **dotLottie web** (library): playing compact Lottie files in the browser. `id:lottiefiles-dotlottie-web`
- **dramaclaw** (framework): you want a general AIGC video engine that takes a script to a finished film, including ads and product videos. `id:dramaclaw-dramaclaw`
- **Faceless Video Pipeline** (framework): an agent should produce repeatable faceless videos from scripts. `id:deady456-faceless-video-pipeline`
- **ffmpeg.wasm** (library): a website must process video in the user's browser without a server. `id:ffmpegwasm-ffmpeg-wasm`
- **FireRed-OpenStoryline** (framework): you want an AI agent that turns raw footage into an edited story. `id:fireredteam-firered-openstoryline`
- **givemotion** (framework): Use as another HTML-to-video engine to compare. `id:givemotion-givemotion`
- **GL Transitions** (library): you need ready-made shader transitions between clips or scenes instead of writing your own GLSL. `id:github-gl-transitions-gl-transitions`
- **helios** (framework): web animation should become video without rewriting it. `id:bintzgavin-helios`
- **html-video** (framework): Use for data-driven or templated episodes rendered locally. `id:nexu-io-html-video`
- **kinetograph** (framework): render speed matters and you can test a young project. `id:0xs4n4tg-kinetograph`
- **line-art-animation** (library): Use to show a service at work as a living line drawing on a web page. `id:jdhruv14-line-art-animation`
- **lottie-ios** (library): shipping Lottie animations in an iOS app. `id:airbnb-lottie-ios`
- **lottie-react-native** (library): shipping Lottie animations in a React Native app. `id:lottie-react-native-lottie-react-native`
- **Manim Community** (framework): you need programmatic, precise animations for math, science or algorithm explainers. `id:manimcommunity-manim`
- **ManimGL** (library): Use for maths-style explanations; the community edition is a separate project already listed. `id:3b1b-manim`
- **ManimGX** (library): an agent must make mathematical or 3D explainer animations quickly. `id:academa-labs-manimgx`
- **MLT Multimedia Framework** (framework): an agent should build a long timeline as a file and render it without a window. `id:mltframework-mlt`
- **motion anything** (library): you want an open-source, chat-driven motion engine where you describe the feel and the AI ships the animation. `id:nexu-io-motion-anything`
- **motlab** (framework): you want reviewable, frame-accurate code-driven video that an agent can write and you can export at high resolution. `id:staryone-motlab`
- **OpenTimelineIO** (library): moving cuts between editors or generating timelines in code. `id:academysoftwarefoundation-opentimelineio`
- **pixelfx** (library): a game, video or web project needs retro pixel-art effects as code rather than hand-drawn assets. `id:pixelfx`
- **Practical-RIFE** (library): adding in-between frames for smooth motion. `id:hzwer-practical-rife`
- **product_video_ads** (framework): you need to build many product video ads from a product feed at scale (a Google solution, more technical than hosted tools). `id:google-product-video-ads`
- **pyJianYingDraft** (library): an agent should prepare a draft for finishing by hand; check it works with your edition first. `id:guanyixuan-pyjianyingdraft`
- **react-video-editor** (framework): you want to build a custom online video editor with Remotion. `id:openvideodev-react-video-editor`
- **Revideo** (framework): you need code-driven video rendered via an API. `id:midrender-revideo`
- **Rive runtime** (library): embedding interactive Rive animations. `id:rive-app-rive-runtime`
- **rive-react** (library): using Rive animations in a React app. `id:rive-app-rive-react`
- **snapcn** (component-library): you want a shadcn registry of Remotion components (text reveal, device frame, terminal) for product demo videos. `id:shadcn-labs-snapcn`
- **TalkingHead** (library): a web page needs a 3D avatar with real-time lip-sync. `id:met4citizen-talkinghead`
- **Theatre.js** (library): you need detailed, editable keyframe animation for the web or Three.js scenes with a visual timeline. `id:theatre-js-theatre`
- **vawe** (framework): Use for short clips when Remotion or HyperFrames feel heavy. `id:vawe-hq-vawe`
- **vork** (framework): Use for 3D motion shots on a machine with a capable graphics card. `id:voyager-so-vork`
- **youtube-transcript-api** (library): Pull a video's transcript as text; falls back to yt-dlp when YouTube blocks the request. `id:github-jdepoix-youtube-transcript-api`

### Apps, platforms, APIs and websites (70) - full detail: [video-and-motion/apps-platforms-apis-and-websites.md](video-and-motion/apps-platforms-apis-and-websites.md)

- **AI YouTube Shorts Generator** (app): an agent should turn many long YouTube videos into ranked vertical shorts in bulk. `id:anil-matcha-ai-youtube-shorts-generator`
- **auto-editor** (utility): you need a fast first-pass cut of many raw videos in bulk. `id:wyattblue-auto-editor`
- **AutoClip** (app): you want an agent-drivable clipper that runs on your own machine. `id:zhouxiaoka-autoclip`
- **ClipMint** (app): you want clip finding, captions and YouTube upload in one local tool. `id:klez799-clipmint`
- **ClippyMe** (platform): you want unattended clipping of channels or streams with scheduled posting. `id:fralapo-clippyme`
- **FFmpeg** (utility): Exact cuts, 9:16 crops, watermarks, joining parts and frame stills for Shorts and clips. `id:github-ffmpeg-ffmpeg`
- **hyperframes** (app): Generate and refine code-editable videos and motion designs using the HyperFrames editor. `id:github-heygen-com-hyperframes`
- **yt-dlp** (utility): Read a video's captions, chapters, tags, storyboard sprites or a playlist's view counts as text/images without pulling the media; download media only  `id:github-yt-dlp-yt-dlp`
- **AI clipping ComfyUI nodes** (utility): your video pipeline already lives in ComfyUI. `id:anil-matcha-ai-clipping-comfyui`
- **atlas-marketing-studio** (app): you want a self-hostable AI video ad studio for e-commerce: UGC product ads and reference-ad remakes. `id:atlascloudai-atlas-marketing-studio`
- **Auto-Editor app** (app): you want a GUI first pass that removes dead air. `id:auto-editor-app`
- **auto-vertical-reframe** (utility): a moving subject must stay in frame in vertical exports. `id:kazkozdev-auto-vertical-reframe`
- **autoclip mvp** (app): Explore automated video highlights and clips; screenshot match to AutoClip MVP is plausible but unconfirmed. `id:github-zhouxiaoka-autoclip-mvp`
- **AutoClip MVP** (app): Windows-based open-source AI video clipping project for captioned short-form clips; separate implementation from the AutoClip highlight generator and  `id:github-farkoal2128-autoclip-mvp`
- **AutoClipper** (app): you want a local desktop app that cuts long videos into captioned shorts and schedules them to YouTube, TikTok and Facebook. `id:revanapriyandi-autoclipper`
- **Cap** (app): you need an open-source screen recorder to make shareable demos and walkthroughs. `id:cap`
- **CapCut** (app): Use to finish shorts and captions by hand. `id:capcut-editor`
- **cartcut** (app): edits need motion effects and agent control. `id:cartesiancs-cartcut`
- **Clips Kitty (clips-studio)** (app): you want a local clipper with active development. `id:colingpt9-clips-studio`
- **ComfyUI-Frame-Interpolation** (utility): you need smoother or slow-motion video from generated clips. `id:fannovel16-comfyui-frame-interpolation`
- **ComfyUI-SeedVR2_VideoUpscaler** (utility): upscaling and restoring video inside ComfyUI. `id:numz-comfyui-seedvr2-videoupscaler`
- **Creago** (platform): generating short styled videos with coding agents and you want a proven library of viral-video-derived style prompts. `id:creago`
- **Cutawan** (app): you want a polished desktop clipper that also hands off to a pro editor. `id:jeremysnr-cutawan`
- **DaVinci Resolve** (app): Use for finishing long episodes on a machine with a good graphics card. `id:blackmagic-davinci-resolve`
- **Descript** (app): editing talking-head or podcast content where text-based editing is faster than a timeline, especially repurposing long-form into clips. `id:descript`
- **Diffusion Studio editor** (app): you want an agent-driven editor you can also hand-edit. `id:diffusionstudio-editor`
- **dojo-video-agent** (app): you and an AI agent should edit the same timeline locally. `id:pansalegrand-dojo-video-agent`
- **Edits by Instagram** (app): you want a free creator editing app with captions and direct Instagram publishing. `id:instagram-edits`
- **EffectCraft** (app): you want a free layer-and-keyframe compositor for motion graphics and VFX, and can accept an early-stage project. `id:storytold-effectcraft`
- **FilmCraft** (app): you want a free non-linear video editor that runs natively or in the browser. `id:storytold-filmcraft`
- **flowboard** (app): you want an open-source infinite canvas where model, product and scene nodes are wired together to generate AI product videos. `id:crisng95-flowboard`
- **Gait Motion** (utility): you need a small, offline, editable walk or jog cycle to study or retarget, without motion-capture data or accounts. `id:na-bey-gait-motion`
- **HotClip** (app): clipping live-stream replays or posting to Douyin, Bilibili or Xiaohongshu. `id:xixihhhh-hotclip`
- **igedits** (platform): you want a self-hosted clipping service your agents can call. `id:tass055-igedits`
- **Jitter** (platform): a designer wants quick motion work without code. `id:jitter-video`
- **Klap** (platform): you want a hosted clipper to benchmark against open-source ones. `id:klap-app`
- **Loom** (app): you need quick shareable screen walkthroughs for clients or teammates; the open-source alternative is cap. `id:loom`
- **LosslessCut** (app): Use to trim or split long recordings quickly on a weak machine. `id:mifi-lossless-cut`
- **LottieFiles** (platform): you need ready Lottie animations. `id:lottiefiles-site`
- **ManimGX documentation** (website): an agent needs ManimGX's install steps and API before writing a scene. `id:manimgx-docs`
- **MoneyPrinterTurbo Extended** (app): you want automated short videos with karaoke-style word highlighting. `id:asad-ismail-moneyprinterturbo-extended`
- **Natron** (app): Use to combine layers, keys and effects that a timeline editor cannot. `id:natrongithub-natron`
- **NeonClipping** (utility): Use to cut shorts from recordings you have the rights to; check AGPL terms before building on it. `id:iamajmeena-neonclipping`
- **Olive** (app): Use only to evaluate; prefer Kdenlive or Shotcut for real work. `id:olive-editor-olive`
- **omnimux-client** (app): you want a local AI video studio and editor for e-commerce product videos and UGC ads, usable from agent workflows (macOS and Windows). `id:omnimux-ai-omnimux-client`
- **OpenChatCut** (app): chatting an edit into an editable multi-track project. `id:0xsline-openchatcut`
- **OpenClipper** (app): you want to review and edit AI-picked clips before export. `id:grepcut-openclipper`
- **OpenCut** (app): you want a free open-source video editor for hand finishing AI-made clips. `id:opencut-app-opencut`
- **OpenMontage** (app): you want an open-source AI studio that turns an idea into script, cast, storyboard, video and voice for short videos and product ads. `id:charliewwdev-openmontage`
- **OpenMotion** (app): you want to copy the editing style of a reel you like with your own assets. `id:nexu-io-openmotion`
- **openreel-video** (app): you want a professional browser-based open-source editor. `id:augani-openreel-video`
- **Opus Clip** (platform): you want a hosted clipper to compare against open-source options. `id:opus-clip`
- **pireel** (app): you want to review and adjust an agent's edit on a timeline. `id:pireel-pireel`
- **Pixelle-Video** (app): you want a fully automated short-video pipeline; review output and check rights. `id:ath-maas-pixelle-video`
- **rhubarb-lip-sync** (utility): a 2D character's mouth should follow recorded speech. `id:danielswolf-rhubarb-lip-sync`
- **Rive** (platform): you need interactive animated UI or characters. `id:rive-app-site`
- **Scarlet** (app): Use to cut retakes and pauses from talking videos. `id:forward-future-scarlet`
- **ShortsCrop-AutoVerticalVideo** (utility): you need to convert 16:9 gameplay or podcast clips to 9:16 quickly. `id:springmagecairn-shortscrop-autoverticalvideo`
- **Shorty** (app): you want an AI editor to cut short-form videos from raw footage, reference clips and a written brief. `id:shorty`
- **Submagic** (platform): you want polished animated captions without running your own pipeline. `id:submagic`
- **Timeline Studio** (app): Use for light editing in the browser; some AI features use WebGPU. `id:martindelophy-ai-video-editor`
- **Toonflow-app** (app): Use to try a full animated-drama workflow; generation needs models. `id:hbai-ltd-toonflow-app`
- **VectCutAPI** (api): trying agent-built CapCut drafts; unofficial and may break with updates. `id:sun-guannan-vectcutapi`
- **VHS** (utility): Use for code and terminal demo clips. `id:charmbracelet-vhs`
- **video2x** (utility): upscaling or smoothing video with machine learning. `id:k4yt3x-video2x`
- **videoclipper (IMG.LY)** (app): Reference for an in-browser clipping UI; no licence declared, so don't reuse its code. `id:github-imgly-videoclipper`
- **VideoGraphAI** (app): exploring an LLM-driven YouTube Shorts generator with research and voiceover. `id:mikeoller82-videographai`
- **Vizard** (platform): you want a hosted clipper with editing tools. `id:vizard-ai`
- **Voicebox** (app): Use for voiceovers on your own machine; clone only voices you have permission for. `id:jamiepine-voicebox`
- **yap-editor** (app): you record yourself talking and need a captioned vertical reel; on Windows it needs WSL2, and it is not a gameplay highlight finder. `id:jensheitmann-yap-editor`

### Models, research and datasets (12) - full detail: [video-and-motion/models-research-and-datasets.md](video-and-motion/models-research-and-datasets.md)

- **ACE Music v1 Flash** (model): Use to make background music on a machine with about 8 GB of graphics memory. `id:ace-music-v1-flash`
- **AnimateDiff** (model): you want to animate an existing Stable Diffusion style or character checkpoint. `id:guoyww-animatediff`
- **CogVideo** (model): you want an open model for text and image to video you can run yourself. `id:zai-org-cogvideo`
- **FramePack** (model): you need clips up to a minute long on your own NVIDIA card with limited video memory. `id:lllyasviel-framepack`
- **HunyuanVideo** (model): you have datacentre-class NVIDIA memory and want open-weight text-to-video; see the I2V entry for image-to-video. `id:tencent-hunyuan-hunyuanvideo`
- **HunyuanVideo-I2V** (model): animating a brand image into video with an open model. `id:tencent-hunyuan-hunyuanvideo-i2v`
- **InfiniteTalk** (model): you need unlimited-length talking video from an image and audio; get consent for real likenesses. `id:meigen-ai-infinitetalk`
- **LatentSync** (model): a character's mouth must match new or translated dialogue and you have an NVIDIA GPU. `id:bytedance-latentsync`
- **LTX-Video** (model): you need fast local video drafts to try many prompt ideas on a capable GPU. `id:lightricks-ltx-video`
- **MotionClone (Bujiazi)** (research): exploring motion-cloning research implementations. `id:bujiazi-motionclone`
- **MotionClone (LPengYang)** (research): you need to transfer motion from a reference clip to new generated video. `id:lpengyang-motionclone`
- **text to motion** (research): you want research code that generates diverse, natural 3D human motion from text (CVPR 2022). `id:ericguo5513-text-to-motion`

### Learning, examples and other (23) - full detail: [video-and-motion/learning-examples-and-other.md](video-and-motion/learning-examples-and-other.md)

- **GSAP** (repository): you need a mature, framework-agnostic JavaScript animation library, including ScrollTrigger scroll animation. `id:greensock-gsap`
- **amazon-affiliate** (example): studying an automated pipeline from Amazon products to AI voiceover videos on YouTube; disclose affiliate links. `id:profullstack-amazon-affiliate`
- **Awesome Opus 5.5 Videos** (repository): you want proven prompt examples for Claude-generated motion graphics and video scenes to adapt rather than starting from blank. `id:awesome-opus-5-5-videos`
- **claude motion design** (repository): you want Claude Code to make motion-design videos in pure code with HTML, Playwright and ffmpeg, without After Effects or Remotion. `id:howseen-ai-claude-motion-design`
- **creativly.ai-brand-video-remotion** (example): you want a full worked Remotion brand video with 17 scenes to study or adapt. `id:naveen-annam-creativly-ai-brand-video-remotion`
- **DepthFlow** (repository): you want to turn a still image into a 3D parallax video. `id:brokensource-depthflow`
- **Keyframes** (digital-product): you want a ready-made paid starting point for explainer reels and do not want to build the pipeline yourself. `id:keyframes-video-packs`
- **motion** (repository): you want a modern animation library for React or plain JavaScript (formerly Framer Motion). `id:motiondivision-motion`
- **motion** (repository): you want animation composables and directives for Vue components. `id:vueuse-motion`
- **Motion** (repository): you want animations and transitions for an iOS app. `id:cosmicmind-motion`
- **motion canvas** (repository): you want to build animated explainer visuals as code and preview them in an editor. `id:motion-canvas-motion-canvas`
- **motion graphics** (repository): you want your coding agent to produce motion-graphics work, with skills for both Claude Code and Codex. `id:barty-bart-motion-graphics`
- **n8n-youtube-to-shorts-workflow** (example): you want an n8n workflow that turns long YouTube videos into scheduled Shorts. `id:mismai-li-n8n-youtube-to-shorts-workflow`
- **oil motion** (repository): you want Claude Code or Codex to build scroll- and mouse-driven web animation. `id:oil-oil-oil-motion`
- **open-projects** (example): you want worked examples for agent-driven video editing in Diffusion Studio. `id:diffusionstudio-open-projects`
- **OpenShorts** (repository): you need to batch-cut long videos or streams into vertical shorts on your own hardware, or let an agent drive clipping through MCP. `id:mutonby-openshorts`
- **Opus 5.5 Video Prompts** (repository): looking for compact copy-ready Claude video prompts and you can read or translate Chinese documentation. `id:opus-video-prompts`
- **react motion** (repository): you want spring-based animation for React components. `id:chenglou-react-motion`
- **react native motion** (repository): you want an animation helper library for React Native. `id:xotahal-react-native-motion`
- **Sheer kit** (repository): you need a quick branded logo-reveal loop and want a single-prompt agent-driven Blender recipe to adapt. `id:sheer-kit`
- **Studio in a Folder — elasthic** (digital-product): Explore a reusable Claude + Blender/Python workflow for creating and rendering 3D motion films. Check the creator's current terms, purchase access, fi `id:elasthic-studio-in-a-folder`
- **The Wanted Engine** (digital-product): you want a ready-made production kit for 3D explainer reels and accept creator-reported results as marketing claims. `id:wanted-engine`
- **vision-video-in-a-weekend** (example): making a 2-3 minute product vision video with AI tools and no filming. `id:yuxuant2025-vision-video-in-a-weekend`

