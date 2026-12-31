# Topic: Voice, speech and AI calling agents

Speech-to-text, text-to-speech, voice cloning, real-time voice agent frameworks and AI phone agents.

- Entries: 79 across 9 categories
- Categories to also check: [`Voice & Speech`](../categories/voice-and-speech.md), [`Business Operations`](../categories/business-operations.md), [`Audio & Music`](../categories/audio-and-music.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **LiveKit Agents** (framework, Apache-2.0) Framework for building realtime voice, video and multimodal AI agents that join LiveKit rooms, with STT, LLM and TTS pipelines, turn detection and telephony/SIP support. _Use when:_ you want to build your own phone-capable voice agent with full control of the models. <https://github.com/livekit/agents> `id:livekit-agents`
- **Pipecat** (framework, BSD-2-Clause) Open-source Python framework for voice agents, multimodal apps and realtime AI, with pluggable STT, LLM and TTS services and telephony transports. _Use when:_ you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. <https://github.com/pipecat-ai/pipecat> `id:pipecat-ai-pipecat`
- **faster-whisper** (library, MIT) Local Whisper transcription on the CTranslate2 runtime — transcribes video, podcast or phone-recorded audio offline on CPU with word timestamps; no API key or cloud call. _Use when:_ Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. <https://github.com/SYSTRAN/faster-whisper> `id:github-systran-faster-whisper`
- **whisper.cpp** (library, MIT) C/C++ port of OpenAI Whisper for fast local speech-to-text on CPU and many devices without Python. _Use when:_ you want fast local speech-to-text without Python. <https://github.com/ggml-org/whisper.cpp> `id:ggml-org-whisper-cpp`
- **ElevenLabs** (platform) Leading AI voice platform for text-to-speech, voice agents and dubbing with an API. Clone voices only with consent. _Use when:_ you need high-quality synthetic voices or voice agents. <https://elevenlabs.io/> `id:elevenlabs`

Step-by-step guide: [`workflows/ai-calling-agents.md`](../../workflows/ai-calling-agents.md)

**Cautions:** Never cold-call, record or text without consent; check TCPA and local law; clone voices only with consent.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

Large list (79 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Agent skills and collections (6) - full detail: [voice-and-calling-agents/agent-skills-and-collections.md](voice-and-calling-agents/agent-skills-and-collections.md)

- **agent-video-kit** (agent-skill): Use for narrated 9:16 explainers from a brief or script. `id:runesleo-agent-video-kit`
- **Auto Captions Skill** (agent-skill): an agent should caption a batch of videos locally. `id:social-media-skills-auto-captions-skill`
- **awesome-ai-voice** (collection): surveying open-source voice and music generation models. `id:wildminder-awesome-ai-voice`
- **clipper-skill** (agent-skill): Claude Code should clip podcasts or broadcasts into short posts. `id:realadii-clipper-skill`
- **ecommerce-video-skills** (agent-skill): an agent should make short e-commerce product videos (3-second hook, selling-point storyboard, image-to-video prompts, edge-tts voice, captions, ffmpe `id:xianyu110-ecommerce-video-skills`
- **youtube-to-agent** (agent-skill): you want to train an agent for a role from YouTube teachers you trust; upstream targets macOS or Linux. `id:jensheitmann-youtube-to-agent`

### MCP servers and agent tools (4) - full detail: [voice-and-calling-agents/mcp-servers-and-agent-tools.md](voice-and-calling-agents/mcp-servers-and-agent-tools.md)

- **ElevenLabs MCP** (agent-tool): Claude should manage ElevenLabs voices and conversational agents. `id:elevenlabs-elevenlabs-mcp`
- **Retell AI MCP server** (agent-tool): Claude should create Retell agents and calls; check against Retell's own hosted MCP. `id:abhaybabbar-retellai-mcp-server`
- **Vapi MCP server** (agent-tool): Claude should create assistants and place or schedule real outbound calls through Vapi. `id:vapiai-mcp-server`
- **YouTube Automation Agent** (agent-tool): Faceless AI-generated channels only. Not for real gameplay channels: mass AI content risks YouTube monetization (inauthentic content) rules. `id:github-darkzogx-youtube-automation-agent`

### Frameworks, libraries and SDKs (17) - full detail: [voice-and-calling-agents/frameworks-libraries-and-sdks.md](voice-and-calling-agents/frameworks-libraries-and-sdks.md)

- **edge-tts** (library): you want free neural text-to-speech from Python or CLI. `id:rany2-edge-tts`
- **faster-whisper** (library): Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. `id:github-systran-faster-whisper`
- **Kokoro** (library): you need small, fast, local text-to-speech for voice-overs or apps without a paid TTS service. `id:hexgrad-kokoro`
- **LiveKit Agents** (framework): you want to build your own phone-capable voice agent with full control of the models. `id:livekit-agents`
- **Pipecat** (framework): you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. `id:pipecat-ai-pipecat`
- **Vocode** (framework): you want a modular Python library for phone agents. `id:vocodedev-vocode-core`
- **whisper.cpp** (library): you want fast local speech-to-text without Python. `id:ggml-org-whisper-cpp`
- **WhisperX** (library): you need accurate word timing for captions or speaker-based clipping. `id:m-bain-whisperx`
- **basic-pitch** (library): converting audio into MIDI notes. `id:spotify-basic-pitch`
- **Bolna** (framework): you want an open-source agent framework aimed at phone call campaigns. `id:bolna-ai-bolna`
- **ElevenLabs Python SDK** (sdk): scripting ElevenLabs agents and voices from Python. `id:elevenlabs-elevenlabs-python`
- **Faceless Video Pipeline** (framework): an agent should produce repeatable faceless videos from scripts. `id:deady456-faceless-video-pipeline`
- **FunASR** (library): you need a full speech recognition toolkit including streaming. `id:modelscope-funasr`
- **HeadTTS** (library): characters need to speak with matching mouths. `id:met4citizen-headtts`
- **sherpa-onnx** (library): you need offline speech recognition, synthesis and diarization on many platforms. `id:k2-fsa-sherpa-onnx`
- **storyteller-ml** (library): you want the team's early Tacotron training code. `id:storytold-storyteller-ml`
- **VITS Finetuning** (library): you want to fine-tune a VITS text-to-speech voice on modest hardware. `id:storytold-vits-finetuning`

### Apps, platforms, APIs and websites (37) - full detail: [voice-and-calling-agents/apps-platforms-apis-and-websites.md](voice-and-calling-agents/apps-platforms-apis-and-websites.md)

- **AI YouTube Shorts Generator** (app): an agent should turn many long YouTube videos into ranked vertical shorts in bulk. `id:anil-matcha-ai-youtube-shorts-generator`
- **Dograh** (platform): you want a self-hosted calling-agent platform instead of paying per minute to a hosted one. `id:dograh-hq-dograh`
- **ElevenLabs** (platform): you need high-quality synthetic voices or voice agents. `id:elevenlabs`
- **Kokoro-FastAPI** (utility): you want a local OpenAI-compatible text-to-speech server. `id:remsky-kokoro-fastapi`
- **Answerline** (app): the receptionist needs to answer from a client's own documents. `id:khantseithu-answerline`
- **Aplisay** (platform): you want one API in front of several open voice-agent stacks. `id:aplisay-aplisay`
- **AssemblyAI** (platform): you need a hosted transcription API. `id:assemblyai`
- **clipforge** (app): you want an open-source app that takes one product image and produces a short-form sales video (selling points, script, voiceover); the interface and  `id:xixihhhh-clipforge`
- **Deepgram** (platform): building real-time voice agents and transcription. `id:deepgram`
- **Descript** (app): editing talking-head or podcast content where text-based editing is faster than a timeline, especially repurposing long-form into clips. `id:descript`
- **discord-vocodes** (app): you want a historical example of a Discord bot calling a TTS service. `id:storytold-discord-vocodes`
- **fakeyou-recast** (app): studying how FakeYou served voice models from Rust with libtorch. `id:storytold-fakeyou-recast`
- **Fireflies** (platform): meeting notes should flow into CRM and task tools. `id:fireflies`
- **Fonoster** (platform): you want an open-source stack that handles real phone numbers and SIP for AI agents. `id:fonoster-fonoster`
- **Linedesk** (app): Use to offer a client call answering and booking on a server you control. `id:linedesk-linedesk`
- **LobbyStack** (app): you want a ready receptionist agent for calls and texts. `id:lobbystack-lobbystack`
- **MacWhisper** (platform): you want private on-device transcription on a Mac. `id:macwhisper`
- **MiniMax** (platform): you need speech or video generation through one API, as an alternative to ElevenLabs for voice. `id:minimax`
- **MoneyPrinterTurbo Extended** (app): you want automated short videos with karaoke-style word highlighting. `id:asad-ismail-moneyprinterturbo-extended`
- **Murf** (platform): you want studio-style voiceovers from text. `id:murf`
- **NeuralNote** (app): you want an audio-to-MIDI plugin built on Basic Pitch, to record a guitar and get notes. `id:damrsn-neuralnote`
- **oh-sheet** (app): you want an example of turning audio into playable sheet music. `id:oh-sheet-team-oh-sheet`
- **open-receptionist** (app): Use as a small, readable starting point for a phone receptionist. `id:andriidrok1-open-receptionist`
- **OpenWhispr** (app): Dictate into desktop applications and transcribe audio with local models or optional cloud services. `id:openwhispr-openwhispr`
- **Otter** (platform): you need searchable meeting transcripts. `id:otter`
- **Parrot AI** (app): Use only for clearly labelled personal novelty clips; using a real person's voice commercially or deceptively carries likeness-rights and deepfake ris `id:parrot-ai`
- **Phosphene** (app): you want a free local Mac app for AI video, images, speech and music. `id:mrbizarro-phosphene`
- **Speechify** (platform): you want documents read aloud. `id:speechify`
- **Tactiq** (platform): you want meeting transcripts without a bot joining. `id:tactiq`
- **Unpod** (platform): you want an open-source contact-center layer to run AI callers beside humans. `id:unpod-ai-unpod`
- **VideoGraphAI** (app): exploring an LLM-driven YouTube Shorts generator with research and voiceover. `id:mikeoller82-videographai`
- **voder-proxy** (utility): studying how a TTS backend was fronted by a proxy. `id:storytold-voder-proxy`
- **voice-pro** (app): creators want a local web UI for TTS and voice cloning. Clone only with consent. `id:abus-aikorea-voice-pro`
- **Voicebox** (app): Use for voiceovers on your own machine; clone only voices you have permission for. `id:jamiepine-voicebox`
- **VoiceStudio** (app): Create synthetic voiceovers, transcribe speech or dub videos on local hardware; check model requirements and consent. `id:debpalash-voicestudio`
- **voicesummary** (utility): you want to score and analyze what your calling agents said. `id:drdroidlab-voicesummary`
- **Wispr Flow** (platform): you want to write by voice everywhere. `id:wispr-flow`

### Models, research and datasets (11) - full detail: [voice-and-calling-agents/models-research-and-datasets.md](voice-and-calling-agents/models-research-and-datasets.md)

- **CosyVoice** (model): generating multilingual speech with an open model. `id:qwenaudio-cosyvoice`
- **dia** (model): generating realistic multi-speaker dialogue audio. `id:nari-labs-dia`
- **Whisper (OpenAI)** (model): When you need the reference Whisper model itself — research, fine-tuning, or an environment where faster-whisper isn't installed. `id:github-openai-whisper`
- **bark** (model): generating speech, music-like audio and effects with a transformer model. `id:suno-ai-bark`
- **dettato** (model): you want multi-instrument audio-to-MIDI transcription. `id:kobimusic-dettato`
- **DiffSinger** (model): you want singing voice synthesis research code. `id:moonintheriver-diffsinger`
- **F5-TTS** (model): you need local narration or dubbing in a specific voice from a few seconds of reference audio. `id:swivid-f5-tts`
- **Kokoro-82M model** (model): you want the Kokoro model weights and samples, rather than the Python inference library. `id:hexgrad-kokoro-82m`
- **mt3** (model): you want multitrack music transcription research code. `id:magenta-mt3`
- **Orpheus TTS** (model): you want to follow or reproduce open speech-synthesis research for natural-sounding text-to-speech. `id:orpheus-tts`
- **Ultravox** (model): you want a speech-native model so a phone agent responds with less delay. `id:fixie-ai-ultravox`

### Learning, examples and other (4) - full detail: [voice-and-calling-agents/learning-examples-and-other.md](voice-and-calling-agents/learning-examples-and-other.md)

- **LiveKit agent starter (Node.js)** (example): your team works in Node and wants a voice agent starter. `id:livekit-examples-agent-starter-node`
- **LiveKit agent starter (Python)** (example): you want a working Python voice agent to modify into a caller. `id:livekit-examples-agent-starter-python`
- **Pipecat examples** (example): you want a working Pipecat phone agent pattern to start from. `id:pipecat-ai-pipecat-examples`
- **Voice agent starter kit (multilingual)** (example): your callers speak Indic languages. `id:dinakar-s-voice-agent-starter-kit`

