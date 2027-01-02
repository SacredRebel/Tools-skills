# Topic: Video editing, clipping and YouTube automation

Cutting, clipping, captioning, reframing and publishing video in bulk: AI clippers, ffmpeg MCPs and skills, scene and silence tools, YouTube MCPs, faceless video pipelines and pro-editor MCPs.

- Entries: 205 across 11 categories
- Categories to also check: [`Video & Motion`](../categories/video-and-motion.md), [`AI Agents & Skills`](../categories/ai-agents-and-skills.md), [`Voice & Speech`](../categories/voice-and-speech.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **AI YouTube Shorts Generator** (app, MIT) Open-source Opus Clip alternative: YouTube URL in, ranked 9:16 shorts out via LLM highlight scoring, Whisper and auto-crop. Local mode uses yt-dlp, faster-whisper and ffmpeg; API mode uses MuAPI. Includes a Claude skill and batch URL lists. _Use when:_ an agent should turn many long YouTube videos into ranked vertical shorts in bulk. <https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator> `id:anil-matcha-ai-youtube-shorts-generator`
- **AutoClip** (app, MIT) Local-first open-source desktop AI clipper: finds best moments, tracks the speaker, burns captions, makes covers and titles, with a built-in MCP server for agents. Can run offline with Ollama and Whisper. _Use when:_ you want an agent-drivable clipper that runs on your own machine. <https://github.com/zhouxiaoka/autoclip> `id:zhouxiaoka-autoclip`
- **ClipMint** (app, MIT) Free open-source clip generator: local Whisper, LLM ranking, speaker-tracking 9:16 crop, word-by-word captions, dead-air cutting, titles and hashtags, plus scheduled YouTube upload. _Use when:_ you want clip finding, captions and YouTube upload in one local tool. <https://github.com/kleZ799/clipmint> `id:klez799-clipmint`
- **auto-editor** (utility, Unlicense) Command-line tool that automatically cuts silence and motionless sections from video and audio, exports to Premiere, Resolve and Final Cut, and ships an agent skill via npx skills. _Use when:_ you need a fast first-pass cut of many raw videos in bulk. <https://github.com/WyattBlue/auto-editor> `id:wyattblue-auto-editor`
- **Video Studio Editor** (agent-tool) MCP server plus skill pack that lets Claude Code or Codex watch videos as contact sheets and transcripts, then cut, remove silences, reframe to 9:16, caption, grade and export with FFmpeg, locally and with no cloud keys. _Use when:_ Claude should cut, caption and reformat videos by itself and check its own output. <https://github.com/maowiz/video-studio-editor> `id:maowiz-video-studio-editor`
- **yt-dlp** (utility, Unlicense) Command-line downloader and metadata extractor for YouTube and many sites; also fetches captions, chapters, tags, playlist listings and storyboard preview sprites (-f sb0) without downloading media (--skip-download). _Use when:_ Read a video's captions, chapters, tags, storyboard sprites or a playlist's view counts as text/images without pulling the media; download media only with permission. <https://github.com/yt-dlp/yt-dlp> `id:github-yt-dlp-yt-dlp`

Step-by-step guide: [`workflows/youtube-clipping-and-video-automation.md`](../../workflows/youtube-clipping-and-video-automation.md)

**Cautions:** Clip only content you own or have rights to; follow platform automation rules.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (205 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (68) - full detail: [video-editing-and-clipping/agent-skills-and-collections.md](video-editing-and-clipping/agent-skills-and-collections.md)

- **ai-clipping-skill** (agent-skill): an agent should clip content for pay-per-view campaigns such as Content Rewards, following each campaign's rules. `id:social-media-skills-ai-clipping-skill`
- **ffmpeg-skill** (agent-skill): an agent should edit footage locally with FFmpeg and check its own output. `id:kajisho5-ffmpeg-skill`
- **/stickman skill (michxlai)** (agent-skill): you want a one-zip stickman video skill for the Claude app without a terminal. `id:michxlai-stickman-skill`
- **/stickman skill with free voiceover** (agent-skill): you want stickman films with narration and no paid voice service. `id:krishnagoswami52-stickman-skill`
- **add-zooms** (agent-skill): a flat talking-head clip needs automatic punch-ins timed to the transcript. `id:github-louisedesadeleer-add-zooms`
- **agent-opus** (agent-skill): an agent should clip locally on a GPU without a subscription. `id:atherion005-byte-agent-opus`
- **agent-video-editor** (agent-skill): raw takes need a clean cut. `id:rahadexe-agent-video-editor`
- **ai-promo-video-maker** (agent-skill): you want a promo video built from your own website. `id:liyupi-ai-promo-video-maker`
- **ai-video-editing-skill** (agent-skill): an agent should turn raw footage into a finished edit. `id:znyupup-ai-video-editing-skill`
- **ai-video-storyboard-skill** (agent-skill): an agent should turn a brief into a multi-shot video storyboard. `id:aicontentskills-ai-video-storyboard-skill`
- **Auto Captions Skill** (agent-skill): an agent should caption a batch of videos locally. `id:social-media-skills-auto-captions-skill`
- **awesome-ai-video-editing** (collection): Use to find further editing tools. `id:supersynergy-awesome-ai-video-editing`
- **awesome-claude-video-skills** (collection): looking for more video and motion agent skills beyond this catalog. `id:zhuyansen-awesome-claude-video-skills`
- **awesome-minimax-h3-prompts** (collection): you want example prompts for MiniMax video models. `id:beatapi-awesome-minimax-h3-prompts`
- **awesome-seedance-2-prompts** (collection): you want a large library of Seedance 2.0 video prompts to adapt. `id:youmind-openlab-awesome-seedance-2-prompts`
- **b-roll-finder** (agent-skill): an edit needs contextually matching b-roll selected from the transcript rather than manual stock searching. `id:github-louisedesadeleer-b-roll-finder`
- **C++ 3D Styles** (agent-skill): you want a 3D film rendered from code without a 3D program. `id:petergpt-cpp-3d-styles`
- **charles-video-maker** (agent-skill): you want a script turned into a complete, publish-ready video by a repeatable agent pipeline. `id:anneheartrecord-charles-video-maker`
- **Cinecode** (agent-skill): Use for short explainers or story films built in code; the guide is in Turkish. `id:sarpstar-cinecode`
- **Claude Animated Shorts** (agent-skill): you want an agent to produce a stylised animated short end to end on your own PC. `id:mromidev-claude-animated-shorts`
- **Claude animation skills** (collection): Use for quick code-made reels; do not imitate brands or their characters. `id:artemnovitckii-claude-animation-skills`
- **Claude Video** (agent-skill): you want a coding agent to direct a styled short film, or to wrap a presenter's video in an animated explainer. `id:zhgarylu-claude-video`
- **Claude Video Skills (Neel Shah)** (collection): Use for launch films, explainers and product walkthroughs made from plain requests. `id:neelshah1810-claude-video-skills`
- **claude-ffmpeg-skill** (agent-skill): Claude should run ffmpeg jobs for you; compare with kajisho5/ffmpeg-skill. `id:ychoi-kr-claude-ffmpeg-skill`
- **claude-remotion-skill** (agent-skill): Claude should write Remotion video code. `id:haidrrrry-claude-remotion-skill`
- **claude-shorts** (agent-skill): Claude should turn long videos into short-form clips with Remotion graphics. `id:agricidaniel-claude-shorts`
- **claude-youtube** (agent-skill): Plan, package and audit a YouTube channel's videos and Shorts from inside Claude Code. Recommended for GameplayBrozz. `id:github-agricidaniel-claude-youtube`
- **claude-youtube-editor** (agent-skill): you record talking-head footage and want Claude Code to perform the edit rather than cutting manually. `id:github-hassancs91-claude-youtube-editor`
- **clipper-skill** (agent-skill): Claude Code should clip podcasts or broadcasts into short posts. `id:realadii-clipper-skill`
- **color-grade-ai** (agent-skill): you want a generated LUT file for a look instead of hand-grading in Resolve or Premiere. `id:github-isaacrowntree-color-grade-ai`
- **ecommerce-video-skills** (agent-skill): an agent should make short e-commerce product videos (3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voice, captions, ffmpe `id:xianyu110-ecommerce-video-skills`
- **eva-video-style** (agent-skill): editing talking-head videos with ready templates through an agent. `id:rovereva-eva-video-style`
- **favstash-ai-video-editing-skills** (agent-skill): an agent should create Reels, TikToks and Shorts with captions and adaptive editing. `id:alisadiq-ai-favstash-ai-video-editing-skills`
- **Generative Media Skills** (agent-skill): Use for media generation when a paid muapi account is acceptable. `id:samuraigpt-generative-media-skills`
- **Ghost Editor** (agent-skill): you want Claude to edit raw talking-head footage into a finished video. `id:kurbaitaev-ghost-editor`
- **Herk Edit Kit** (agent-skill): an agent edits short-form videos from a ready kit. `id:nateherkai-herk-edit-kit`
- **Hermes video editing skill** (agent-skill): you want a ready toolkit of video operations an agent can call. `id:argus-metis-hermes-video-editing`
- **Huashu Art Motion** (agent-skill): you want an agent to animate in a named art style (Monet-like, ink, pixel and others) or build a narrated explainer. `id:alchaincyf-huashu-art-motion`
- **Lemo Opuscar** (agent-skill): you want stylised short films made with Claude Code and code-rendered animation instead of video-generation models. `id:lemomo-lemo-opuscar`
- **Motion Video Kit** (agent-skill): an agent should make a polished product commercial and have its own cut critiqued before delivery. `id:echris6-motion-video-kit`
- **Motion-graphics-skill** (agent-skill): an agent should plan and produce motion graphics end to end. `id:mattypark-motion-graphics-skill`
- **open-edits** (agent-skill): you want a Claude-driven editing pipeline or want to reverse-engineer the structure of an existing video edit. `id:github-kevinbadi-open-edits`
- **OpenVideo** (agent-skill): one skill should direct a video across code rendering and generators; some need paid keys. `id:bomx-openvideo`
- **opus-video-skills** (agent-skill): exploring code-generated video skills. `id:tuzhechen2005-opus-video-skills`
- **Popost** (agent-skill): Use for your own organisation's posts; a commercial licence is needed to sell it or offer it to others. `id:popostai-popost`
- **postiz-content-skills** (agent-skill): Claude Code should turn one article into an SEO post and a short video script. `id:gitroomhq-postiz-content-skills`
- **rea-video** (agent-skill): you want to study why a reference video works before making your own. `id:juneyaooo-rea-video`
- **REM (Reverse Engineer Motion)** (agent-skill): you need measured timing and ease numbers from a video animation before rebuilding it. `id:sidart10-rem`
- **Remotion Agent Skills for Claude Code** (agent-skill): generating or editing Remotion video code with Claude Code; pair with github-remotion-dev-remotion itself. `id:github-remotion-dev-claude-code-plugin`
- **Remotion Skills** (agent-skill): an agent keeps writing outdated or wrong Remotion code and you want the maintainers' guidance loaded. `id:remotion-dev-skills`
- **Remotion Superpowers** (agent-skill): episodes or promos are built as code with Remotion. `id:dojocodinglabs-remotion-superpowers`
- **remotion-cuongit-template** (agent-skill): making vertical explainer or comparison videos in Remotion. `id:cuongyd196-remotion-cuongit-template`
- **remotion-templates** (collection): an AI coding agent needs curated Remotion templates for captions and visuals. `id:ali-abassi-remotion-templates`
- **Shorts Studio Skills** (agent-skill): you want vertical animated shorts with captions rendered on your own PC without an AI video generator. `id:fahniazz-shorts-studio-skills`
- **skills** (agent-skill): you want 83 AI video skills (UGC ads, product videos, music videos) for Claude Code, Codex, Grok, Cursor and Gemini CLI. `id:varghq-skills`
- **Stickman Shorts** (agent-skill): you want an agent to produce interactive-style stick-figure story shorts end to end. `id:syedbahjat-claude-stickman-shorts`
- **Stickman Video Director** (agent-skill): you want an agent to produce a finished narrated stickman video from one message. `id:kaomei-stickman-video-director`
- **video-factory** (agent-skill): your coding agent should run an AI video studio for UGC ads, launch films and other short videos. `id:lordvayron-video-factory`
- **video-use** (agent-skill): you want Claude Code to cut raw footage into a finished video without presets or an editing app. `id:browser-use-video-use`
- **viral-hook-launch** (agent-skill): a short opening or launch clip should match your site's brand. `id:atharvamhaske-viral-hook-launch`
- **Vox Director** (agent-skill): you need a collage-style explainer or ad video produced end to end from a topic, and you can use the Atlas Cloud API. `id:alisa0808-vox-director`
- **YouTube AI Motion Graphics** (collection): making animated explainer visuals for YouTube. `id:sirioberati-youtube-ai-motion-graphics`
- **YouTube Marketing Skills** (agent-skill): Tutorial or authority channels that also run a WordPress blog; needs a Google Cloud OAuth project. `id:github-adityaarsharma-youtube-marketing-skills`
- **YouTube SEO Skills (deeploy)** (agent-skill): Alternative YouTube SEO skill set; overlaps with claude-youtube. `id:github-deeployco-youtube-seo-skills`
- **YouTube Skills (Bulaev)** (agent-skill): Second opinion on titles and hooks; overlaps with claude-youtube. `id:github-sergebulaev-youtube-skills`
- **youtube-agent-skill** (agent-skill): Claude should run the scripting, title and thumbnail, and editing-plan stages of a YouTube channel with explicit quality gates. `id:jakeschincariol-youtube-agent-skill`
- **youtube-growth** (agent-skill): Portuguese-speaking creators wanting a channel-aware growth assistant. `id:github-melgarafael-youtube-growth`
- **youtube-to-agent** (agent-skill): you want to train an agent for a role from YouTube teachers you trust; upstream targets macOS or Linux. `id:jensheitmann-youtube-to-agent`

### MCP servers and agent tools (20) - full detail: [video-editing-and-clipping/mcp-servers-and-agent-tools.md](video-editing-and-clipping/mcp-servers-and-agent-tools.md)

- **kinocut** (agent-tool): an agent should edit video with FFmpeg and HyperFrames through a guardrailed MCP server. `id:kyanitelabs-kinocut`
- **Video Studio Editor** (agent-tool): Claude should cut, caption and reformat videos by itself and check its own output. `id:maowiz-video-studio-editor`
- **Adobe Premiere Pro MCP** (agent-tool): an agent should edit in Premiere Pro. `id:hetpatel-11-adobe-premiere-pro-mcp`
- **Bernard Studio** (agent-tool): you are on a Mac and want guided social posts from your own footage. `id:jensheitmann-bernard-studio`
- **DaVinci Resolve MCP** (agent-tool): an agent should drive Resolve for cuts and color. `id:samuelgursky-davinci-resolve-mcp`
- **ffmpeg-mcp (reels and shorts)** (agent-tool): an agent should format and caption vertical videos through MCP. `id:yubraaj11-ffmpeg-mcp`
- **ffmpeg-mcp (video-creator)** (agent-tool): you want a general ffmpeg MCP for cutting, joining and converting. `id:video-creator-ffmpeg-mcp`
- **ffmpeg-mcp-lite** (agent-tool): you need a small, simple ffmpeg MCP. `id:kevinwatt-ffmpeg-mcp-lite`
- **KinoPipe MCP** (agent-tool): an agent needs cloud video editing without local ffmpeg. `id:nicolascoutureau-kinopipe-mcp`
- **mcp-youtube** (agent-tool): an agent researches YouTube channels and videos cheaply. `id:kirbah-mcp-youtube`
- **Orkas VideoStudio** (agent-tool): an agent should cut episodes from files on this machine. `id:orkas-ai-orkas-videostudio`
- **premiere-pro-mcp** (agent-tool): Use as an alternative Premiere MCP to compare. `id:leancoderkavy-premiere-pro-mcp`
- **TubeLab YouTube MCP** (agent-tool): Claude needs real YouTube channel and outlier data for content research instead of guessing from training data. `id:tubelab-youtube-mcp`
- **video-editing-mcp** (agent-tool): an agent should search and edit videos through the Video Jungle MCP. `id:burningion-video-editing-mcp`
- **vidIQ for Claude** (agent-tool): you want YouTube keyword and competitor data inside Claude; the connector is free on every vidIQ plan. `id:vidiq-claude-connector`
- **YouTube Automation Agent** (agent-tool): Faceless AI-generated channels only. Not for real gameplay channels: mass AI content risks YouTube monetization (inauthentic content) rules. `id:github-darkzogx-youtube-automation-agent`
- **YouTube MCP Server (pauling-ai)** (agent-tool): Give an agent full YouTube Analytics (retention curves, reporting) when a hosted connector such as Composio is not enough; requires your own Google Cl `id:github-pauling-ai-youtube-mcp-server`
- **youtube-mcp-server** (agent-tool): an agent should read and manage YouTube channel data. `id:zubeidhendricks-youtube-mcp-server`
- **youtube-mcp-server (research)** (agent-tool): an agent must find and cite moments inside many videos. `id:coyasong-youtube-mcp-server`
- **youtube-uploader-mcp** (agent-tool): an agent should upload and schedule videos to your YouTube channel. `id:anwerj-youtube-uploader-mcp`

### Frameworks, libraries and SDKs (15) - full detail: [video-editing-and-clipping/frameworks-libraries-and-sdks.md](video-editing-and-clipping/frameworks-libraries-and-sdks.md)

- **Editly** (library): you want to assemble videos from clips and images through code or a JSON spec, for example in an automated pipeline. `id:mifi-editly`
- **PySceneDetect** (library): you need to split footage into scenes or find cut points automatically. `id:breakthrough-pyscenedetect`
- **remotion** (framework): Programmatically render editable video compositions and motion graphics using React. `id:github-remotion-dev-remotion`
- **WhisperX** (library): you need accurate word timing for captions or speaker-based clipping. `id:m-bain-whisperx`
- **AIEV** (framework): you want Claude to direct a full motion-graphics edit. `id:notivn-aiev`
- **Faceless Video Pipeline** (framework): an agent should produce repeatable faceless videos from scripts. `id:deady456-faceless-video-pipeline`
- **ffmpeg.wasm** (library): a website must process video in the user's browser without a server. `id:ffmpegwasm-ffmpeg-wasm`
- **FireRed-OpenStoryline** (framework): you want an AI agent that turns raw footage into an edited story. `id:fireredteam-firered-openstoryline`
- **Manim Community** (framework): you need programmatic, precise animations for math, science or algorithm explainers. `id:manimcommunity-manim`
- **Practical-RIFE** (library): adding in-between frames for smooth motion. `id:hzwer-practical-rife`
- **Revideo** (framework): you need code-driven video rendered via an API. `id:midrender-revideo`
- **snapcn** (component-library): you want a shadcn registry of Remotion components (text reveal, device frame, terminal) for product demo videos. `id:shadcn-labs-snapcn`
- **videojs-record** (library): you want a browser recording plugin for audio and video. `id:collab-project-videojs-record`
- **youtube-transcript-api** (library): Pull a video's transcript as text; falls back to yt-dlp when YouTube blocks the request. `id:github-jdepoix-youtube-transcript-api`
- **YoutubeTags** (library): Look up competitors' tags; yt-dlp's tags field does the same. `id:github-nuhmanpk-youtubetags`

### Apps, platforms, APIs and websites (87) - full detail: [video-editing-and-clipping/apps-platforms-apis-and-websites.md](video-editing-and-clipping/apps-platforms-apis-and-websites.md)

- **AI YouTube Shorts Generator** (app): an agent should turn many long YouTube videos into ranked vertical shorts in bulk. `id:anil-matcha-ai-youtube-shorts-generator`
- **auto-editor** (utility): you need a fast first-pass cut of many raw videos in bulk. `id:wyattblue-auto-editor`
- **AutoClip** (app): you want an agent-drivable clipper that runs on your own machine. `id:zhouxiaoka-autoclip`
- **ClipMint** (app): you want clip finding, captions and YouTube upload in one local tool. `id:klez799-clipmint`
- **ClippyMe** (platform): you want unattended clipping of channels or streams with scheduled posting. `id:fralapo-clippyme`
- **Content Rewards** (platform): you want the most open clipping campaigns on any given day. `id:content-rewards`
- **FFmpeg** (utility): Exact cuts, 9:16 crops, watermarks, joining parts and frame stills for Shorts and clips. `id:github-ffmpeg-ffmpeg`
- **HopVisor** (platform): choosing which clipping campaigns are worth your time instead of opening each listing. `id:hopvisor`
- **HopVisor MCP (Claude and ChatGPT)** (api): an agent should find the best clipping campaigns and prepare clips that follow each campaign's rules. `id:hopvisor-mcp-claude-and-chatgpt`
- **hyperframes** (app): Generate and refine code-editable videos and motion designs using the HyperFrames editor. `id:github-heygen-com-hyperframes`
- **Vues** (platform): comparing a second clipping board for higher rates; vet the campaign category first. `id:vues`
- **Vyro** (platform): you want to clip big-creator and entertainment content for pay. `id:vyro`
- **yt-dlp** (utility): Read a video's captions, chapters, tags, storyboard sprites or a playlist's view counts as text/images without pulling the media; download media only  `id:github-yt-dlp-yt-dlp`
- **Advanced YouTube SEO Generator** (utility): Use only as a reference for generating YouTube SEO text; the repository looks stale, so check it before relying on it. `id:github-avinashricky211-advanced-youtube-seo-generator`
- **AI clipping ComfyUI nodes** (utility): your video pipeline already lives in ComfyUI. `id:anil-matcha-ai-clipping-comfyui`
- **AI video prompt framework (8 layers)** (website): you want a reusable checklist for structuring video prompts. `id:ai-video-prompt-framework-8-layers`
- **Auto-Editor app** (app): you want a GUI first pass that removes dead air. `id:auto-editor-app`
- **autoclip mvp** (app): Explore automated video highlights and clips; screenshot match to AutoClip MVP is plausible but unconfirmed. `id:github-zhouxiaoka-autoclip-mvp`
- **Botika** (platform): apparel or merch needs model photos without booking models; check that prints and text stay accurate. `id:botika`
- **CapCut** (app): Use to finish shorts and captions by hand. `id:capcut-editor`
- **cartcut** (app): edits need motion effects and agent control. `id:cartesiancs-cartcut`
- **ClipPay** (website): you want a quick public view of available clipping campaigns and basic guides. `id:clippay`
- **Clips Kitty (clips-studio)** (app): you want a local clipper with active development. `id:colingpt9-clips-studio`
- **Clipster** (platform): you want music-label style campaigns with moderated view checks. `id:clipster`
- **ComfyUI-Frame-Interpolation** (utility): you need smoother or slow-motion video from generated clips. `id:fannovel16-comfyui-frame-interpolation`
- **creator-analytics** (app): you want your own database of creator analytics exports with an MCP server for agents; single-user, no auth. `id:benabdou1001-creator-analytics`
- **Crilly: best clipping platforms** (website): you need payout mechanics, minimums and fees side by side. `id:crilly-best-clipping-platforms`
- **Cutawan** (app): you want a polished desktop clipper that also hands off to a pro editor. `id:jeremysnr-cutawan`
- **DareBay: best clipping platforms** (website): your country or payout method limits which platforms you can use. `id:darebay-best-clipping-platforms`
- **Descript** (app): editing talking-head or podcast content where text-based editing is faster than a timeline, especially repurposing long-form into clips. `id:descript`
- **Diffusion Studio editor** (app): you want an agent-driven editor you can also hand-edit. `id:diffusionstudio-editor`
- **Edits by Instagram** (app): you want a free creator editing app with captions and direct Instagram publishing. `id:instagram-edits`
- **Flair.ai** (platform): you want to stage a product scene by hand with props and then let AI render it. `id:flair-ai`
- **Gemini Omni Flash prompt guide** (website): generating video with sound in Google's Gemini models. `id:gemini-omni-flash-prompt-guide`
- **Google Flow** (platform): you want scene-based AI video creation with Google's models. `id:google-flow`
- **Google video generation prompt guide (Veo)** (website): writing prompts for Veo or Gemini video generation. `id:google-video-generation-prompt-guide-veo`
- **Google: best practices for generating videos** (website): you need reliable video outputs from Veo and want the vendor's tips. `id:google-best-practices-for-generating-videos`
- **GreenOnion AI** (platform): you want a no-prompt image set per marketplace from one photo. `id:greenonion-ai`
- **Growthr: clipping sites like Whop** (website): comparing clipping platforms before choosing where to post. `id:growthr-clipping-sites-like-whop`
- **Hedra** (platform): you need a talking avatar video from a script or voice, as an alternative to HeyGen. `id:hedra`
- **HeyGen** (platform): you need avatar videos or dubbed translations. `id:heygen`
- **HotClip** (app): clipping live-stream replays or posting to Douyin, Bilibili or Xiaohongshu. `id:xixihhhh-hotclip`
- **igedits** (platform): you want a self-hosted clipping service your agents can call. `id:tass055-igedits`
- **Inkome** (platform): a creator with an existing audience wants product ideas sourced from their own comments rather than guessing what to sell. `id:inkome`
- **Instagram** (platform): planning short-form distribution or DM-based lead funnels; pair with scheduling and clipping tools from the video-editing topic. `id:instagram`
- **Jitter** (platform): a designer wants quick motion work without code. `id:jitter-video`
- **JoinBrands** (platform): you want to earn from UGC briefs without a big following. `id:joinbrands`
- **juzpost-cli** (utility): you want to schedule short-form videos from the terminal through the JuzPost service. `id:juzpost-juzpost-cli`
- **Klap** (platform): you want a hosted clipper to benchmark against open-source ones. `id:klap-app`
- **Kling 4.0 prompt guide** (website): writing structured, timed prompts for Kling. `id:kling-4-0-prompt-guide`
- **Kling AI** (platform): you need generated video clips from prompts or stills. `id:kling-ai`
- **Krea** (platform): you want fast iterative visual exploration and upscaling. `id:krea`
- **Kreatli: best clipping platforms** (website): you want clipping options beyond per-view marketplaces, such as paid editing jobs. `id:kreatli-best-clipping-platforms`
- **Krypt Marketo** (app): studying agent-run reel production and posting; check each platform's automation rules before use. `id:krypt-marketo`
- **LTX prompting guide** (website): generating video with LTX models, which differ from Kling-style prompts. `id:ltx-prompting-guide`
- **Luma: 50 AI video prompts** (website): you want prompt examples to adapt for brand videos. `id:luma-50-ai-video-prompts`
- **Luma: video generation API docs** (api): generating video through Luma's API with controlled camera moves. `id:luma-video-generation-api-docs`
- **MiniMax** (platform): you need speech or video generation through one API, as an alternative to ElevenLabs for voice. `id:minimax`
- **NeonClipping** (utility): Use to cut shorts from recordings you have the rights to; check AGPL terms before building on it. `id:iamajmeena-neonclipping`
- **oh-sheet** (app): you want an example of turning audio into playable sheet music. `id:oh-sheet-team-oh-sheet`
- **OpenChatCut** (app): chatting an edit into an editable multi-track project. `id:0xsline-openchatcut`
- **OpenClipper** (app): you want to review and edit AI-picked clips before export. `id:grepcut-openclipper`
- **OpenMontage** (app): you want an open-source AI studio that turns an idea into script, cast, storyboard, video and voice for short videos and product ads. `id:charliewwdev-openmontage`
- **OpenTube SEO** (app): Free VidIQ-style keyword and video scoring; small project, check maturity first. `id:github-bizmapper-open-tube-seo`
- **Opus Clip** (platform): you want a hosted clipper to compare against open-source options. `id:opus-clip`
- **pireel** (app): you want to review and adjust an agent's edit on a timeline. `id:pireel-pireel`
- **Predis AI** (platform): you need social content at volume. `id:predis-ai`
- **Replicate** (platform): you want to call image, video or audio models without hosting them. `id:replicate`
- **Runway** (platform): you need generative video and AI editing tools. `id:runway`
- **Runway: introduction to prompting** (website): starting with Runway and you want the vendor's prompt structure. `id:runway-introduction-to-prompting`
- **Scarlet** (app): Use to cut retakes and pauses from talking videos. `id:forward-future-scarlet`
- **ShortsCrop-AutoVerticalVideo** (utility): you need to convert 16:9 gameplay or podcast clips to 9:16 quickly. `id:springmagecairn-shortscrop-autoverticalvideo`
- **Shorty** (app): you want an AI editor to cut short-form videos from raw footage, reference clips and a written brief. `id:shorty`
- **Submagic** (platform): you want polished animated captions without running your own pipeline. `id:submagic`
- **Synthesia** (platform): you need talking-avatar videos without filming. Follow consent rules for likenesses. `id:synthesia`
- **The Coding Train: Islamic Star Patterns** (website): you want a step-by-step tutorial to build star patterns in code. `id:the-coding-train-islamic-star-patterns`
- **Timeline Studio** (app): Use for light editing in the browser; some AI features use WebGPU. `id:martindelophy-ai-video-editor`
- **TubeBuddy** (app): Use to research video topics and check competing YouTube channels. `id:tubebuddy-extension`
- **video2x** (utility): upscaling or smoothing video with machine learning. `id:k4yt3x-video2x`
- **videoclipper (IMG.LY)** (app): Reference for an in-browser clipping UI; no licence declared, so don't reuse its code. `id:github-imgly-videoclipper`
- **VideoGraphAI** (app): exploring an LLM-driven YouTube Shorts generator with research and voiceover. `id:mikeoller82-videographai`
- **Vinc: camera language for AI video prompts** (website): you need correct camera terms that AI video models understand. `id:vinc-camera-language-for-ai-video-prompts`
- **Vinc: what official AI video prompt guides say** (website): adapting one shot across several video models and you want to see where the vendors disagree. `id:vinc-what-official-ai-video-prompt-guides-say`
- **VirtualThreads** (platform): you need garment mockups or short product videos with your exact print file wrapped on moving 3D clothing - especially proofing all-over prints and co `id:virtualthreads`
- **Vizard** (platform): you want a hosted clipper with editing tools. `id:vizard-ai`
- **WoopSocial MCP for agents** (api): an agent should schedule finished clips across several platforms after your approval. `id:woopsocial-agents`
- **yap-editor** (app): you record yourself talking and need a captioned vertical reel; on Windows it needs WSL2, and it is not a gameplay highlight finder. `id:jensheitmann-yap-editor`

### Models, research and datasets (4) - full detail: [video-editing-and-clipping/models-research-and-datasets.md](video-editing-and-clipping/models-research-and-datasets.md)

- **HunyuanVideo-I2V** (model): animating a brand image into video with an open model. `id:tencent-hunyuan-hunyuanvideo-i2v`
- **LatentSync** (model): a character's mouth must match new or translated dialogue and you have an NVIDIA GPU. `id:bytedance-latentsync`
- **Magic-TryOn** (model): you need research code for video virtual try-on; check its licence before any commercial use. `id:vivocameraresearch-magic-tryon`
- **PersonaLive** (research): Study expressive portrait animation for live streaming, with consent from people whose images are processed. `id:github-gvclab-personalive`

### Learning, examples and other (11) - full detail: [video-editing-and-clipping/learning-examples-and-other.md](video-editing-and-clipping/learning-examples-and-other.md)

- **AI animation pipeline (lyrics to video)** (example): Use as a worked example of making animation without paid tools. `id:xliuliu66x-maker-ai-animation-pipeline`
- **amazon-affiliate** (example): studying an automated pipeline from Amazon products to AI voiceover videos on YouTube; disclose affiliate links. `id:profullstack-amazon-affiliate`
- **Awesome Opus 5.5 Videos** (repository): you want proven prompt examples for Claude-generated motion graphics and video scenes to adapt rather than starting from blank. `id:awesome-opus-5-5-videos`
- **claude motion design** (repository): you want Claude Code to make motion-design videos in pure code with HTML, Playwright and ffmpeg, without After Effects or Remotion. `id:howseen-ai-claude-motion-design`
- **Keyframes** (digital-product): you want a ready-made paid starting point for explainer reels and do not want to build the pipeline yourself. `id:keyframes-video-packs`
- **MapStage** (example): you want an example narrative map stage built on MapLibre for animated storytelling. `id:hopechen067-mapstage`
- **n8n-youtube-to-shorts-workflow** (example): you want an n8n workflow that turns long YouTube videos into scheduled Shorts. `id:mismai-li-n8n-youtube-to-shorts-workflow`
- **open-projects** (example): you want worked examples for agent-driven video editing in Diffusion Studio. `id:diffusionstudio-open-projects`
- **OpenShorts** (repository): you need to batch-cut long videos or streams into vertical shorts on your own hardware, or let an agent drive clipping through MCP. `id:mutonby-openshorts`
- **Opus 5.5 Video Prompts** (repository): looking for compact copy-ready Claude video prompts and you can read or translate Chinese documentation. `id:opus-video-prompts`
- **The Wanted Engine** (digital-product): you want a ready-made production kit for 3D explainer reels and accept creator-reported results as marketing claims. `id:wanted-engine`

