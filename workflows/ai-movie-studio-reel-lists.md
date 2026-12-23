# AI movie studio: the reel lists, and what runs without an NVIDIA card

Source: the [20-repo list by @m4lkxx](https://x.com/m4lkxx/status/2134274117922648287) (19 Dec 2026), shown in an
Instagram reel, plus a second reel's four-tool "video engine" (HyperFrames, FFmpeg, Whisper, edge-tts).
Ids point at `../catalog/tools.json`. "Without NVIDIA" is a judgement from upstream requirements, not a benchmark.

| Job | Tool (catalog id) | Without NVIDIA |
|---|---|---|
| AI video | `lllyasviel-framepack` | No (upstream requires it) |
| AI video | `tencent-hunyuan-hunyuanvideo` | No (upstream requires it) |
| AI video | `zai-org-cogvideo`, `guoyww-animatediff` | Not practical |
| AI video | `lightricks-ltx-video` | Very slow |
| Upscale and smooth | `xinntao-real-esrgan`, `k4yt3x-video2x`, `hzwer-practical-rife` | Stills fine (Vulkan build), video slow |
| Object masks | `facebookresearch-sam2` | Slow |
| Lip sync | `bytedance-latentsync` | No |
| Word-timed subtitles | `m-bain-whisperx`, `github-systran-faster-whisper`, `github-openai-whisper` | Yes |
| Edit and cut | `mltframework-shotcut`, `wyattblue-auto-editor`, `breakthrough-pyscenedetect`, `github-ffmpeg-ffmpeg` | Yes |
| Motion graphics and 3D camera | `github-heygen-com-hyperframes`, `theatre-js-theatre` | Yes |
| Voice | `hexgrad-kokoro`, `rany2-edge-tts` (online service) | Yes |
| Voice cloning | `swivid-f5-tts`, `rvc-project-webui` | Slow |
| Music and sound effects | `ace-step-ace-step-1-5`, `hkchengrex-mmaudio` | Not practical |

## Using it without a GPU

1. Cut and time: FFmpeg, PySceneDetect, faster-whisper with word timestamps for captions.
2. Titles and overlays: HyperFrames (HTML rendered to video).
3. Thumbnails: Real-ESRGAN (ncnn Vulkan build) on single frames; it is far too slow for whole videos on integrated graphics.
4. Leave the generators (rows marked No or Not practical) for a rented or future NVIDIA GPU.
