# Clip, cut and publish videos in bulk (YouTube channel automation)

For an agent that clips long videos into shorts, edits in bulk, and publishes to YouTube. Every tool below is in `catalog/tools.json` (category "Video & Motion", "AI Agents & Skills", "Voice & Speech"). Nothing here was run end to end; test one video first.

## Rules first
- Only clip content you own, have a licence for, or have written permission to reuse. Clipping other people's videos can break copyright and YouTube's "reused content" and spam policies, and can get a channel demonetised or removed.
- Disclose paid promotions and affiliate links. Keep a human approval step before anything is uploaded or scheduled.
- Automating logins, likes, follows or comments on social platforms can breach their terms. Use official APIs (YouTube Data API, platform schedulers) instead.
- Use your own API keys and OAuth apps; never put keys in the repo or in chat.

## The pipeline
1. **Get the source (yours or licensed):** `yt-dlp` for your own uploads and permitted sources; `gallery-dl` for permitted image or media collections.
2. **Transcribe with word timing:** `faster-whisper`, `WhisperX` (word timestamps and speaker diarization), or `openai/whisper`.
3. **Find the moments:**
   - AI clippers that rank highlights: `Anil-matcha/AI-Youtube-Shorts-Generator` (has a Claude skill, batch URL lists), `zhouxiaoka/autoclip` (MCP built in), `kleZ799/clipmint`, `fralapo/clippyme` (watches channels and streams), `JeremySNR/cutawan`, `ColinGPT9/clips-studio`, `GrepCut/OpenClipper`, `tass055/igedits` (self-hosted), `atherion005-byte/agent-opus`, `RealAdii/clipper-skill`, `xixihhhh/hotclip` (live-stream replays).
   - Plain scene or silence detection: `PySceneDetect`, `auto-editor` (silence and motion cuts, ships an agent skill).
4. **Cut, caption, reframe to 9:16 (agent-driven):**
   - MCP servers: `maowiz/video-studio-editor` (watch, cut, remove silence, captions, reframe, loudness; local), `KinoPipe MCP` (hosted FFmpeg, find_highlights, split by scenes), `yubraaj11/ffmpeg-mcp`, `video-creator/ffmpeg-mcp`, `kevinwatt/ffmpeg-mcp-lite`, `diffusionstudio/editor`.
   - Skills: `social-media-skills/auto-captions-skill`, `argus-metis/hermes-video-editing`, `kajisho5/ffmpeg-skill`, `browser-use/video-use`.
   - Programmatic video: `remotion`, `hyperframes`, `editly` for templated edits.
5. **Faceless videos from scripts:** `Deady456/faceless-video-pipeline`, `MoneyPrinterV2`, `MoneyPrinterTurbo-Extended`, `claude-youtube`, `youtube-skills`.
6. **Publish and track:**
   - Upload and schedule: `anwerj/youtube-uploader-mcp` (needs your own Google OAuth app; unverified API projects may be limited to private uploads), `WoopSocial MCP` (multi-platform scheduling).
   - Research and analytics: `ZubeidHendricks/youtube-mcp-server`, `pauling-ai/youtube-mcp-server`, `kirbah/mcp-youtube`, `coyaSONG/youtube-mcp-server`.
7. **Hosted clippers to benchmark against:** Opus Clip, Vizard, Klap, Submagic (paid; check pricing and API access).

## Suggested first test
Pick one of your own 20-minute videos. Run `AI-YouTube-Shorts-Generator` in `--mode local` for 3 clips. Caption with `auto-captions-skill`, check the result with `video-studio-editor`, then upload one clip as private through `youtube-uploader-mcp`. Report what failed before scaling to a batch.

## Bulk pattern
List source files or URLs in a text file, loop one job per line, write outputs to a per-video folder with a JSON manifest (title, hook, score, timestamps), and have a human approve the manifest before upload.
