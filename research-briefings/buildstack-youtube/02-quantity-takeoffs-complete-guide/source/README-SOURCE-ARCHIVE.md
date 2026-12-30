# Source archive — construction-quantity-takeoffs-complete-guide

Archive for YouTube video `WqmoxElLuig`, assembled 2026-12-29.

## What is here

- `metadata.txt` and `metadata-selected.json` — extracted video metadata, chapters, description and engagement snapshot.
- `transcript.json` / `transcript.txt` — complete caption track. JSON preserves timed rows; TXT is chapterized text.
- `tags.txt` — tag extraction result (no public tags found).
- `thumb.webp` — creator thumbnail.
- `sb.mhtml` — YouTube storyboard sprite bundle, the canonical visual evidence source. No video or audio stream was downloaded.
- `montage.jpg` — whole-video visual montage derived locally from the storyboard.
- `chapters/` and `chunks/` — transcript decomposition produced by the extraction script.
- `evidence-frames/` — the 59 enhanced 800px frames embedded in `../index.html`.
- `analysis-notes/` — corrected MEP/temporary transcript extracts and duplicate-architecture notes used in the editorial-fault analysis.
- `MANIFEST.json` — file sizes and SHA-256 hashes.

## What is deliberately absent

- No YouTube video or audio stream.
- No full-resolution original project drawings; they were never possessed.
- The complete local frame directory is not copied because `sb.mhtml` is the canonical visual source and the extracted frames are deterministic derivatives. The selected evidence frames used by the report are included.

## Storyboard validation

`sb.mhtml` contains 142 image parts. Frames decode as 320×180 tiles. Sprites 0–140 are 960×540 (3×3 tiles), yielding 1,269 candidate cells. The final sprite is 960×360 (3×2 positions); its first five positions are real tiles and the sixth is black padding. Dropping padding gives 1,274 evidence frames.

## Integrity note

The final briefing's timestamped frame labels are approximate because the storyboard bundle does not carry per-cell timestamps in the extracted artifact. They are used as navigation aids, not exact frame-time proof.
