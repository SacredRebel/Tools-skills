# Category: Voice & Speech

Speech-to-text, text-to-speech and voice agent frameworks.

- Entries: 72 | Featured: 15
- Related topics (cross-category, read these too when they match): [`video-editing-and-clipping`](../topics/video-editing-and-clipping.md), [`voice-and-calling-agents`](../topics/voice-and-calling-agents.md), [`audio-and-music`](../topics/audio-and-music.md)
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

- **CosyVoice** (model, Apache-2.0) Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. _Use when:_ generating multilingual speech with an open model. <https://github.com/QwenAudio/CosyVoice> `id:qwenaudio-cosyvoice`
- **dia** (model, Apache-2.0) A TTS model capable of generating ultra-realistic dialogue in one pass. _Use when:_ generating realistic multi-speaker dialogue audio. <https://github.com/nari-labs/dia> `id:nari-labs-dia`
- **Dograh** (platform, BSD-2-Clause) Open-source voice AI platform: self-hosted alternative to Vapi and Retell for building and running phone agents. _Use when:_ you want a self-hosted calling-agent platform instead of paying per minute to a hosted one. <https://github.com/dograh-hq/dograh> `id:dograh-hq-dograh`
- **edge-tts** (library) Python library and CLI for Microsoft Edge's online text-to-speech: neural voices, MP3 output, SRT subtitles. No Edge or API key needed. _Use when:_ you want free neural text-to-speech from Python or CLI. <https://github.com/rany2/edge-tts> `id:rany2-edge-tts`
- **ElevenLabs** (platform) Leading AI voice platform for text-to-speech, voice agents and dubbing with an API. Clone voices only with consent. _Use when:_ you need high-quality synthetic voices or voice agents. <https://elevenlabs.io/> `id:elevenlabs`
- **faster-whisper** (library, MIT) Local Whisper transcription on the CTranslate2 runtime — transcribes video, podcast or phone-recorded audio offline on CPU with word timestamps; no API key or cloud call. _Use when:_ Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. <https://github.com/SYSTRAN/faster-whisper> `id:github-systran-faster-whisper`
- **Kokoro** (library, Apache-2.0) Inference library for Kokoro-82M, an open-weight text-to-speech model with 82 million parameters, installable with pip install kokoro. _Use when:_ you need small, fast, local text-to-speech for voice-overs or apps without a paid TTS service. <https://github.com/hexgrad/kokoro> `id:hexgrad-kokoro`
- **Kokoro-FastAPI** (utility, Apache-2.0) Dockerized OpenAI-compatible wrapper for Kokoro-82M text-to-speech w/multiplatform CPU, AMD, NVIDIA GPU PyTorch; multi-speaker, clone-tuning, caption timestamps, SSML, websockets, optional readalong web UI _Use when:_ you want a local OpenAI-compatible text-to-speech server. <https://github.com/remsky/Kokoro-FastAPI> `id:remsky-kokoro-fastapi`
- **LiveKit Agents** (framework, Apache-2.0) Framework for building realtime voice, video and multimodal AI agents that join LiveKit rooms, with STT, LLM and TTS pipelines, turn detection and telephony/SIP support. _Use when:_ you want to build your own phone-capable voice agent with full control of the models. <https://github.com/livekit/agents> `id:livekit-agents`
- **Pipecat** (framework, BSD-2-Clause) Open-source Python framework for voice agents, multimodal apps and realtime AI, with pluggable STT, LLM and TTS services and telephony transports. _Use when:_ you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. <https://github.com/pipecat-ai/pipecat> `id:pipecat-ai-pipecat`
- **Vocode** (framework, MIT) Open-source library for building voice-based LLM agents, modular, with telephony integrations for inbound and outbound calls. _Use when:_ you want a modular Python library for phone agents. <https://github.com/vocodedev/vocode-core> `id:vocodedev-vocode-core`
- **Whisper (OpenAI)** (model, MIT) OpenAI's reference speech-recognition model family (tiny to large); base.en transcribes comfortably on CPU — the model faster-whisper accelerates. _Use when:_ When you need the reference Whisper model itself — research, fine-tuning, or an environment where faster-whisper isn't installed. <https://github.com/openai/whisper> `id:github-openai-whisper`
- **whisper.cpp** (library, MIT) C/C++ port of OpenAI Whisper for fast local speech-to-text on CPU and many devices without Python. _Use when:_ you want fast local speech-to-text without Python. <https://github.com/ggml-org/whisper.cpp> `id:ggml-org-whisper-cpp`
- **WhisperLiveKit** (app, Apache-2.0) Real-time, local speech-to-text with streaming ASR, speaker diarization, translation, and OpenAI/Deepgram-compatible APIs. _Use when:_ you need live local transcription with speaker labels. <https://github.com/QuentinFuxa/WhisperLiveKit> `id:quentinfuxa-whisperlivekit`
- **WhisperX** (library, BSD-2-Clause) Whisper-based speech recognition with word-level timestamps and speaker diarization, widely used to time captions and find clip boundaries. _Use when:_ you need accurate word timing for captions or speaker-based clipping. <https://github.com/m-bain/whisperX> `id:m-bain-whisperx`

## Full list by group (every entry in this category)

Large list (72 entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.

### Frameworks, libraries and SDKs (15) - full detail: [voice-and-speech/frameworks-libraries-and-sdks.md](voice-and-speech/frameworks-libraries-and-sdks.md)

- **edge-tts** (library): you want free neural text-to-speech from Python or CLI. `id:rany2-edge-tts`
- **faster-whisper** (library): Turn local audio/video into a timestamped transcript on your own machine; the fallback when a video has no captions and zero-download policy applies. `id:github-systran-faster-whisper`
- **Kokoro** (library): you need small, fast, local text-to-speech for voice-overs or apps without a paid TTS service. `id:hexgrad-kokoro`
- **LiveKit Agents** (framework): you want to build your own phone-capable voice agent with full control of the models. `id:livekit-agents`
- **Pipecat** (framework): you want a flexible open-source pipeline for a calling agent, with your choice of speech and language models. `id:pipecat-ai-pipecat`
- **Vocode** (framework): you want a modular Python library for phone agents. `id:vocodedev-vocode-core`
- **whisper.cpp** (library): you want fast local speech-to-text without Python. `id:ggml-org-whisper-cpp`
- **WhisperX** (library): you need accurate word timing for captions or speaker-based clipping. `id:m-bain-whisperx`
- **Bolna** (framework): you want an open-source agent framework aimed at phone call campaigns. `id:bolna-ai-bolna`
- **FunASR** (library): you need a full speech recognition toolkit including streaming. `id:modelscope-funasr`
- **Patter** (sdk): you want to wire your own models and phone numbers with a small SDK. `id:patterai-patter`
- **sherpa-onnx** (library): you need offline speech recognition, synthesis and diarization on many platforms. `id:k2-fsa-sherpa-onnx`
- **storyteller-ml** (library): you want the team's early Tacotron training code. `id:storytold-storyteller-ml`
- **VITS Finetuning** (library): you want to fine-tune a VITS text-to-speech voice on modest hardware. `id:storytold-vits-finetuning`
- **vosk-api** (library): speech recognition must run offline on small devices. `id:alphacep-vosk-api`

### Apps, platforms, APIs and websites (36) - full detail: [voice-and-speech/apps-platforms-apis-and-websites.md](voice-and-speech/apps-platforms-apis-and-websites.md)

- **Dograh** (platform): you want a self-hosted calling-agent platform instead of paying per minute to a hosted one. `id:dograh-hq-dograh`
- **ElevenLabs** (platform): you need high-quality synthetic voices or voice agents. `id:elevenlabs`
- **Kokoro-FastAPI** (utility): you want a local OpenAI-compatible text-to-speech server. `id:remsky-kokoro-fastapi`
- **WhisperLiveKit** (app): you need live local transcription with speaker labels. `id:quentinfuxa-whisperlivekit`
- **Agent-friendly voice AI platform comparison (Bland)** (website): choosing a voice platform and checking which ones an agent can set up by itself. `id:bland-agent-friendly-voice-ai`
- **AIReceptionist** (app): you want an AI to answer your business line and book appointments. `id:kirklandsig-aireceptionist`
- **Answerline** (app): the receptionist needs to answer from a client's own documents. `id:khantseithu-answerline`
- **Aplisay** (platform): you want one API in front of several open voice-agent stacks. `id:aplisay-aplisay`
- **AssemblyAI** (platform): you need a hosted transcription API. `id:assemblyai`
- **Bland AI Send Call API** (api): scripting calls on Bland. `id:bland-send-call-docs`
- **Deepgram** (platform): building real-time voice agents and transcription. `id:deepgram`
- **discord-vocodes** (app): you want a historical example of a Discord bot calling a TTS service. `id:storytold-discord-vocodes`
- **ElevenLabs outbound calling agents** (platform): you want a managed high-volume outbound calling platform with natural voices. `id:elevenlabs-agents-outbound`
- **ElevenLabs TCPA compliance guide** (website): planning any AI cold-calling or marketing call campaign, before dialing anyone. `id:elevenlabs-agents-tcpa`
- **fakeyou-recast** (app): studying how FakeYou served voice models from Rust with libtorch. `id:storytold-fakeyou-recast`
- **Fonoster** (platform): you want an open-source stack that handles real phone numbers and SIP for AI agents. `id:fonoster-fonoster`
- **Linedesk** (app): Use to offer a client call answering and booking on a server you control. `id:linedesk-linedesk`
- **LiveKit** (platform): your voice agents need low-latency audio transport you can self-host. `id:livekit-livekit`
- **LobbyStack** (app): you want a ready receptionist agent for calls and texts. `id:lobbystack-lobbystack`
- **MacWhisper** (platform): you want private on-device transcription on a Mac. `id:macwhisper`
- **Murf** (platform): you want studio-style voiceovers from text. `id:murf`
- **open-receptionist** (app): Use as a small, readable starting point for a phone receptionist. `id:andriidrok1-open-receptionist`
- **OpenWhispr** (app): Dictate into desktop applications and transcribe audio with local models or optional cloud services. `id:openwhispr-openwhispr`
- **Parrot AI** (app): Use only for clearly labelled personal novelty clips; using a real person's voice commercially or deceptively carries likeness-rights and deepfake ris `id:parrot-ai`
- **Realtime Voice Conversion** (utility): you want live voice conversion from mic to speaker. `id:storytold-realtime-voice-conversion`
- **redirect-vocodes** (utility): Use only as an example of a minimal Netlify domain redirect. `id:storytold-redirect-vocodes`
- **Retell outbound calls docs** (api): you want to run outbound campaigns on Retell agents. `id:retell-outbound-docs`
- **Retell Voice AI API** (platform): evaluating Retell for programmatic calling agents. `id:retell-voice-api`
- **RVC WebUI** (app): you need to change one recorded performance into another voice, keeping its timing and emotion. `id:rvc-project-webui`
- **Speechify** (platform): you want documents read aloud. `id:speechify`
- **torchscript-models** (utility): you need to export a PyTorch model for libtorch inference. `id:storytold-torchscript-models`
- **Vapi outbound calling docs** (api): you want the exact steps to launch AI outbound calls on Vapi. `id:vapi-outbound-docs`
- **voder-proxy** (utility): studying how a TTS backend was fronted by a proxy. `id:storytold-voder-proxy`
- **voice-pro** (app): creators want a local web UI for TTS and voice cloning. Clone only with consent. `id:abus-aikorea-voice-pro`
- **VoiceStudio** (app): Create synthetic voiceovers, transcribe speech or dub videos on local hardware; check model requirements and consent. `id:debpalash-voicestudio`
- **Wispr Flow** (platform): you want to write by voice everywhere. `id:wispr-flow`

### Models, research and datasets (7) - full detail: [voice-and-speech/models-research-and-datasets.md](voice-and-speech/models-research-and-datasets.md)

- **CosyVoice** (model): generating multilingual speech with an open model. `id:qwenaudio-cosyvoice`
- **dia** (model): generating realistic multi-speaker dialogue audio. `id:nari-labs-dia`
- **Whisper (OpenAI)** (model): When you need the reference Whisper model itself — research, fine-tuning, or an environment where faster-whisper isn't installed. `id:github-openai-whisper`
- **F5-TTS** (model): you need local narration or dubbing in a specific voice from a few seconds of reference audio. `id:swivid-f5-tts`
- **Kokoro-82M model** (model): you want the Kokoro model weights and samples, rather than the Python inference library. `id:hexgrad-kokoro-82m`
- **Orpheus TTS** (model): you want to follow or reproduce open speech-synthesis research for natural-sounding text-to-speech. `id:orpheus-tts`
- **Ultravox** (model): you want a speech-native model so a phone agent responds with less delay. `id:fixie-ai-ultravox`

### Learning, examples and other (14) - full detail: [voice-and-speech/learning-examples-and-other.md](voice-and-speech/learning-examples-and-other.md)

- **AI voice agent (Claude SDK + Vapi)** (example): you want to see Claude driving a Vapi phone agent. `id:codewithmuh-ai-voice-agent`
- **ai-calling-agent (Realtime)** (example): you want another end-to-end calling-agent example to compare. `id:intellwe-ai-calling-agent`
- **ai-calling-agent (Twilio, OpenAI, Pinecone)** (example): your caller needs to answer from a knowledge base. `id:revolutionarybukhari-ai-calling-agent`
- **call-gpt** (example): you want a compact example of an LLM phone agent with tools. `id:twilio-labs-call-gpt`
- **ElevenLabs + Twilio AI caller** (example): you want an outbound caller built on ElevenLabs voices and Twilio numbers. `id:barty-bart-elevenlabs-twilio-ai-caller`
- **langgraph-voice-call-agent** (example): your calling logic is a LangGraph workflow. `id:ahmad2b-langgraph-voice-call-agent`
- **LiveKit agent starter (Node.js)** (example): your team works in Node and wants a voice agent starter. `id:livekit-examples-agent-starter-node`
- **LiveKit agent starter (Python)** (example): you want a working Python voice agent to modify into a caller. `id:livekit-examples-agent-starter-python`
- **LiveKit agent starter (React)** (example): you want a browser UI to test a voice agent before putting it on phone numbers. `id:livekit-examples-agent-starter-react`
- **OpenAI Realtime + Twilio demo** (example): you want the reference pattern for putting a speech-to-speech model on a real phone line. `id:openai-openai-realtime-twilio-demo`
- **Pipecat examples** (example): you want a working Pipecat phone agent pattern to start from. `id:pipecat-ai-pipecat-examples`
- **Retell custom LLM demo** (example): you want your own model or Claude behind a Retell phone agent. `id:retellai-retell-custom-llm-node-demo`
- **Voice agent starter kit (multilingual)** (example): your callers speak Indic languages. `id:dinakar-s-voice-agent-starter-kit`
- **voice-mcp-agent** (example): you want a voice agent whose tools are MCP servers. `id:den-vasyliev-voice-mcp-agent`

