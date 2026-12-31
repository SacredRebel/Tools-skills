# Extraction log — video 27 / WIfv0R3YzkA

Compiled 2026-12-31. Working cache: `crv-out/yt-WIfv0R3YzkA/`.

## Acquisition chain

1. **Metadata probe** — pytube failed (HTTP Error 400: Bad Request); yt-dlp metadata used instead. `metadata.txt` (3,318 bytes) is the compact probe; `metadata-full.json` (577,065 bytes) is the full working player/metadata response retained in cache but not in this archive.
2. **Transcript** — youtube-transcript-api, auto-generated English captions (`auto-en`): 1,355 snippets, ~9,894 words. No manually created captions exist for this video. `transcript.json` (111,099 bytes) is the unchanged extraction; `transcript.txt` is a timestamped rendering generated locally.
3. **Tags** — yt-dlp returned an empty tag list; `tags.txt` records `(none)` (6 bytes). This is a genuine metadata fact (the uploader set no tags), not an extraction failure.
4. **Thumbnail** — maxresdefault.webp, 57,216 bytes, 1280x720.
5. **Storyboard** — sb0 spec MHTML (2,181,709 bytes) split into 32 sprites (960x540, 3x3 grids) and 283 frames at 320x180, approximately one frame every 9.95 seconds across the 2,815-second runtime. No sb1/sb2 higher-resolution storyboards were fetched; at talking-head content the extra resolution adds nothing evidentiary.
6. **Media bytes: 0.** No video or audio stream was downloaded or retained at any point.

## Artifact counts

- 20 metadata chapters (00:00-46:55), each extracted to `chapters/`
- 10 overlapping analysis chunks in `chunks/` (extraction-phase working files)
- 283 storyboard frames in cache; 18 selected frames copied to `source/frames/` plus `storyboard.json`
- 12-frame… (this montage: 15-tile) `montage.jpg` — 960x900 grid of equally spaced frames

## Confidence limits

- **Auto-caption quality is materially worse than the manual captions in most series videos.** Compressed words (wellnown, techsavvy, inhome), transposed products (chat GBT), misheard names throughout (Pesky, Synindell, Anderson, Katie, Renee Mesa, RI/real for Rilla, BFW, Zinsex, Doy, Sha, SA Spelman, CESUS Energy). 35 visible corrections are applied in the index.html transcript with original wording preserved in the correction titles; all are documented in §11 of the dossier.
- **Uncertain reconstructions** (flagged inline, not audio-verified): "telefan system" → telephony system; "happy customers in text signs" → '100% happy customer' Zintex signs; the exact Rilla sentence compression across three consecutive caption rows.
- **Left uncorrected deliberately**: the host's "everyday kind of symptoms" (00:05:59) — plausibly a mishearing of an idiom but not reconstructable with confidence; minor disfluencies and self-interruptions that are speech, not caption error.
- **Speaker-attribution limits**: auto-captions carry no speaker labels. The `>>` markers in chapter files are extraction-format artifacts, not verified speaker attribution; host/guest attribution in the dossier's analysis is by conversational context.
- **Frame legibility**: 320x180 frames render small text illegible. Wall items in the guest's office are described only at the confidence level the resolution supports; the golf-memorabilia reading is circumstantial, not certain.
- **Frame embedding**: frames are embedded in index.html as 560px-wide q65 JPEG derivatives (display-size upscales of the 320x180 evidence, per the series spec); the montage is embedded at 720px/q60 because fifteen dense tiles compress poorly at higher quality. Native-resolution originals of all embedded frames are archived in `source/frames/` — no evidentiary information is added or removed by the embedded display derivatives.
- **Storyboard timing**: frame N approximates time (N-1) x 9.95s; exact frame-to-video alignment is within one frame interval (~10s) and captions note approximate positions accordingly.

## Unresolved items

- Lead scoring agency identity — never named in the video; unresolved externally (see verification-notes.md §4).
- Exact bonus tier schedule between the $50/$5 endpoints — undisclosed.
- Whether the video's absence of tags and outbound links is deliberate distribution strategy — unknowable.
