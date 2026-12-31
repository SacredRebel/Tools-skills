# Extraction log — video 30 / sysyL5IVdog

Compiled 2026-12-31. Working cache: `crv-out/yt-sysyL5IVdog/`.

## Acquisition chain

1. **Metadata probe** — pytube failed (HTTP Error 400: Bad Request); yt-dlp metadata used instead. `metadata.txt` (2,814 bytes) is the compact probe; `metadata-full.json` (784,930 bytes) is the full working player/metadata response retained in cache but not in this archive.
2. **Transcript** — youtube-transcript-api, auto-generated English captions (`auto-en`): 1,389 snippets, ~10,230 words. No manually created captions are known for this video. `transcript.json` (114,254 bytes) is the unchanged extraction; `transcript.txt` is a timestamped rendering generated locally.
3. **Tags** — 44 tags extracted by yt-dlp into `tags.txt` (514 bytes). Heavy self-referential and discovery keywords (mike andes, free course, franchise, millionaire, 100k...), consistent with search-driven distribution.
4. **Thumbnail** — maxresdefault.webp, 136,192 bytes, 1280x720. Fully legible and evidentiary: it carries the distribution promise "47 MINUTE MARKETING MASTERCLASS" — not the title's "TOP 1%" claim.
5. **Storyboard** — sb0 spec MHTML (551,033 bytes) split into 12 sprites (800x450, 5x5 grids) and 290 frames at 160x90, approximately one frame every 9.82 seconds across the 2,849-second runtime. sb1/sb2 exist but are SMALLER tiers for this video (inverted tier ordering); sb0 is the largest available. Native frame resolution is the hard evidentiary ceiling: small text in screen shares, dashboards and whiteboards is illegible and is marked `[unclear]` rather than guessed.
6. **Media bytes: 0.** No video or audio stream was downloaded or retained at any point.

## Artifact counts

- 16 metadata chapters (00:00-47:31), each extracted to `chapters/`
- 10 overlapping analysis chunks in `chunks/` (extraction-phase working files)
- 290 storyboard frames in cache; 18 selected frames copied to `source/frames/` plus `storyboard.json`
- 15-tile `montage.jpg` — 480x450 grid of equally spaced frames

## Confidence limits

- **Auto-caption quality is rough for a solo-presenter video.** Compressed words (estim, eration, mtch, trffic), mangled proper nouns (austa/gusta for Augusta, wam County for Whatcom County, copat for Copilot, thumb Tech for Thumbtack, laar/laare/longare media.com for lawncaremedia.com, paper/payer/paer patio for paver patio), dropped currency digits (",000 to 3 or $4,000", "like5 6 700 more") and one materially dangerous decimal/number garble in the Google Ads chapter ("$428" per lead and "$8" customer acquisition cost — see the arithmetic correction in the dossier's §8b). Visible corrections are applied in the index.html transcript with original wording preserved in the correction titles; all are documented in §11.
- **Unresolved caption artifacts** (flagged, not audio-verified): "very rude ask the customer" at 00:17:54 (probable overlap/duplication artifact, not confidently reconstructable); "C people getting customers" at 00:44:19 (likely "see, people" but uncertain); "a of your traffic" at 00:45:56 (probably "a lot of your traffic").
- **The $428/$8 problem cannot be audio-verified** because no media bytes exist. The correction rests on internal arithmetic consistency: $899 ÷ 21 = $42.81 and the speaker's own whiteboard example ($40 CPL, 50% close, $80 CAC) appears moments later. Whether the speaker misspoke or the auto-captions dropped a decimal point/zero is unknowable from the retained evidence; the dossier preserves the captioned text and shows the correct math.
- **Frame legibility**: 160x90 native frames render nearly all small text illegible even at 6x display upscale. The Google Ads dashboard, LSA search results, Facebook group posts, whiteboard funnel and website forms are described only at the confidence level the resolution supports. On-screen overlay text rendered large by the editor ("NEED MOWING? 2 Minute Quote! Pull Over >>>", "#1 FIND YOU / #2 RECOGNIZE YOU / #3 BUY FROM YOU", "YARD SIGNS", the truck phone number fragment "…60-350-5500") IS legible and is transcribed.
- **Frame embedding**: frames are embedded in index.html as 560px-wide q65 JPEG derivatives (display-size upscales of the 160x90 evidence, per the series spec); the montage is embedded at 720px/q60 because fifteen dense tiles compress poorly at higher quality. Native-resolution originals of all embedded frames are archived in `source/frames/` — no evidentiary information is added or removed by the embedded display derivatives.
- **Storyboard timing**: frame N approximates time (N-1) x 9.82s; exact frame-to-video alignment is within one frame interval (~10s) and captions note approximate positions accordingly. Two frames (f0101, f0138) fall within seconds of chapter boundaries and are captioned with that caveat.

## Unresolved items

- Whether the spoken Google Ads numbers were verbal errors or caption decimal loss — unresolvable without audio.
- Exact GPS/identity of the "Augusta of Whatcom County" Bellingham mailbox address — not needed and not investigated; the eligibility question is what matters.
- Which exact Augusta location the live Google Ads account belongs to — unstated in the video.

## Completion-pass addendum (2026-12-31)

- The pre-existing dossier was audited after the original worker stopped. Its substantive extraction, evidence grading, fitness analysis, dedupe section, reject-and-name section, visual record and Blueprint were present and detailed.
- One specification gap was repaired additively in `../index.html`: section 6 now normalizes chapter ranges to `[hh:mm:ss-hh:mm:ss]` and adds direct `youtu.be?t=` timestamp links to all 49 operating-detail list items plus the principal scripts, tables, warnings and paragraph-length procedures. No method text was removed or reworded. The pre-repair file is retained in the working cache at `build/index.before-timestamp-repair.html` for auditability.
- `../SKILL.md` was authored in the completion pass as the standalone operational extraction.
- Mechanical validation output is written to `validation-detail.json` in this folder.
