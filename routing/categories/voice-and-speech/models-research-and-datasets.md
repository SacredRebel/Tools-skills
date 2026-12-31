# Voice & Speech: Models, research and datasets

Full detail for 7 entries. Back to the index: [../voice-and-speech.md](../voice-and-speech.md)

Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).

- **CosyVoice** (model, Apache-2.0) Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. _Use when:_ generating multilingual speech with an open model. <https://github.com/QwenAudio/CosyVoice> `id:qwenaudio-cosyvoice`
- **dia** (model, Apache-2.0) A TTS model capable of generating ultra-realistic dialogue in one pass. _Use when:_ generating realistic multi-speaker dialogue audio. <https://github.com/nari-labs/dia> `id:nari-labs-dia`
- **Whisper (OpenAI)** (model, MIT) OpenAI's reference speech-recognition model family (tiny to large); base.en transcribes comfortably on CPU — the model faster-whisper accelerates. _Use when:_ When you need the reference Whisper model itself — research, fine-tuning, or an environment where faster-whisper isn't installed. <https://github.com/openai/whisper> `id:github-openai-whisper`
- **F5-TTS** (model, MIT) Flow-matching text-to-speech that clones a voice from a short reference clip. _Use when:_ you need local narration or dubbing in a specific voice from a few seconds of reference audio. <https://github.com/SWivid/F5-TTS> `id:swivid-f5-tts`
- **Kokoro-82M model** (model, Apache-2.0) Open-weight Apache-2.0 text-to-speech model with 82 million parameters, small enough to run on a laptop, hosted on Hugging Face. _Use when:_ you want the Kokoro model weights and samples, rather than the Python inference library. <https://huggingface.co/hexgrad/Kokoro-82M> `id:hexgrad-kokoro-82m`
- **Orpheus TTS** (model) Open speech-synthesis research for natural-sounding TTS. _Use when:_ you want to follow or reproduce open speech-synthesis research for natural-sounding text-to-speech. <https://github.com/canopyai/Orpheus-TTS> `id:orpheus-tts`
- **Ultravox** (model, MIT) Fast multimodal LLM for real-time voice that takes speech input directly, used for low-latency voice agents. _Use when:_ you want a speech-native model so a phone agent responds with less delay. <https://github.com/fixie-ai/ultravox> `id:fixie-ai-ultravox`

