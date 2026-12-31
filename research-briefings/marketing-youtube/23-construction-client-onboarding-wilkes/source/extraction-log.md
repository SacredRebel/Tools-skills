# Extraction log — video 23 / `k_U_uP7Oqik`

Extraction/cache completion date: 2026-12-31. The cache in `crv-out/yt-k_U_uP7Oqik/` was inspected and reused rather than re-downloading the same artifacts. This log records the verified artifact provenance and exact local counts. It does not invent command lines that were not preserved; where a method is inferred from artifact format, that is stated.

## Source video

- URL: `https://www.youtube.com/watch?v=k_U_uP7Oqik`
- Video id: `k_U_uP7Oqik`
- Title: *Don't Lose Clients After the Sale: Mastering Client Onboarding in the Construction Industry*
- Channel: Greg Wilkes - Builders Construction Coach
- Duration: 1,175 seconds / 19:35
- Upload date in metadata: 2023-08-15; timestamp `2023-08-15T05:46:04Z`
- Declared chapters in metadata: 7

## Media policy

**No audio stream was extracted. No video stream was downloaded or retained.** Media bytes: **0**. Analysis uses captions, metadata, thumbnail and YouTube storyboard images only. This satisfies the user's standing instruction for this job not to extract audio.

## Captions / transcript

Artifact files:

- `transcript.json` — 46,327 bytes; SHA256 prefix `271a871c3c641e8d`
- `transcript.txt` — 28,365 bytes; SHA256 prefix `b6c88af5aa687358`

Observed properties:

- API/path used in cache workflow: `youtube-transcript-api`, language `en` / English auto-captions
- Caption snippets: **582**
- Transcript words counted by the build script regex: **3,953**
- First caption start: 00:00:02
- Last caption start: 00:19:32
- Coverage effectively spans the full 19:35 video
- Informal speech, repeated words and grammar are retained in the forensic transcript; only dotted-underline annotations mark corrections/questions in `index.html`

Derived artifacts:

- `chapters/` — 7 text files, one per declared chapter
- `chunks/` — 2 overlapping analysis chunks created with `chunk_transcript.py`; retained for audit even though final analysis used full chapter/transcript review

## Metadata and tags

Artifact files:

- `metadata.txt` — 3,571 bytes; SHA256 prefix `26483b20cd7d7d19`
- `metadata-compact.json` — 5,460 bytes; SHA256 prefix `b95c9cb78bd02fe2`
- `tags.txt` — 451 bytes; SHA256 prefix `b80b921596784874`

Observed properties:

- yt-dlp metadata extraction completed successfully.
- A transient yt-dlp JSON/player response of **632,824 bytes** was measured during extraction and then discarded rather than retained as a multi-MB metadata archive.
- YoutubeTags extraction succeeded; `tags.txt` contains one tag per line.
- yt-dlp metadata exposed 58 views and channel count 4,760 at extraction time. It did not expose reliable like/comment counts in the retained compact metadata.

## Thumbnail and storyboard frames

Artifact files:

- `thumb.webp` — 50,642 bytes; SHA256 prefix `2a9b7e4930a38e11`
- `sb.mhtml` — 265,474 bytes, storyboard/image archive retained in cache but not duplicated into `source/` because the extracted frames are the working evidence
- `frames/` — 13 selected storyboard JPEGs plus `storyboard.json` copied into `source/frames/`
- `montage.jpg` — derivative composite copied into `source/` and embedded in HTML

Observed storyboard properties:

- Available tier used: YouTube storyboard `sb0`
- Sprite grid: the first 13 sprites are 3 columns × 3 rows, 320×180 cells; the 14th is a trimmed 640×180 partial strip with two cells, of which the second is black padding (verified in `frames/storyboard.json` and by pixel comparison)
- Sprite coverage interval: each full sprite covers 88.865 seconds, so each 3×3 cell covers approximately 9.874 seconds; the final sprite covers 19.747 seconds (two nominal cell intervals)
- 14 sprites decoded; 117 full-sprite cells + 1 final content cell = 118 usable frames after excluding the trailing black padding cell
- Thumbnail treated as first-class frame 1 because it is the only text-dense packaging frame
- 13 storyboard frames + 1 thumbnail = **14 first-class frames embedded**
- A 12-cell montage is embedded for orientation but is not counted as an additional first-class frame

Frame selection used in `index.html`:

| Embed | Source | Approximate visual moment | Reason |
|---|---|---:|---|
| thumbnail | `thumb.webp` | packaging | only legible text/packaging evidence |
| `f0001.jpg` | sprite cell | 00:00 | opening/setup |
| `f0008.jpg` | sprite cell | about 01:09 | definition boundary |
| `f0018.jpg` | sprite cell | about 02:47 | hamper anecdote |
| `f0026.jpg` | sprite cell | about 04:06 | dangers chapter |
| `f0046.jpg` | sprite cell | about 07:24 | controllable worries |
| `f0062.jpg` | sprite cell | about 10:02 | process-design chapter |
| `f0072.jpg` | sprite cell | about 11:41 | pre-start meeting |
| `f0083.jpg` | sprite cell | about 13:29 | software discussion |
| `f0091.jpg` | sprite cell | about 14:48 | expectation script |
| `f0097.jpg` | sprite cell | about 15:47 | contact boundaries |
| `f0100.jpg` | sprite cell | about 16:17 | complaints chapter |
| `f0109.jpg` | sprite cell | about 17:46 | bad-news example |
| `f0113.jpg` | sprite cell | about 18:25 | conclusion |

Because the storyboard gives sprite/cell positions rather than exact per-cell timestamps, the HTML labels the moments as approximate rather than pretending frame-accurate timing. The chosen cells sit within a few seconds of the relevant narrative transitions and are sufficient for this visually static talking-head video.

## Source folder manifest

Copied into `tools-skills/research-briefings/marketing-youtube/23-construction-client-onboarding-wilkes/source/`:

- `metadata.txt`
- `metadata-compact.json`
- `transcript.json`
- `transcript.txt`
- `tags.txt`
- `thumb.webp`
- `chapters/` — 7 chapter text files
- `chunks/` — 2 chunk text files
- `frames/` — 13 selected storyboard JPEGs plus `storyboard.json` sprite/grid provenance
- `montage.jpg` — derivative orientation composite
- `verification-notes.md`
- `extraction-log.md`

Not copied:

- transient yt-dlp/player JSON — deliberately discarded after byte measurement
- audio/video streams — never downloaded
- external verification web pages — cited in notes, not archived as source copies

## Bandwidth ledger

Exact acquisition proxy used in the HTML machine block:

| Artifact/component | Bytes |
|---|---:|
| `metadata.txt` | 3,571 |
| `transcript.json` | 46,327 |
| `tags.txt` | 451 |
| `thumb.webp` | 50,642 |
| `sb.mhtml` | 265,474 |
| retained acquisition proxy subtotal | 366,465 |
| transient yt-dlp/player response measured then discarded | 632,824 |
| **total acquisition proxy** | **999,289** |

Media bytes: **0**.

External verification pages were accessed through search/web tooling and direct checks for validation. They are not byte-metered consistently by those tools and are not included in this acquisition proxy. Their substance and observed local response lengths are recorded in `verification-notes.md`; they are not represented as part of the video-acquisition ledger.

## Build provenance

- Generator script retained in cache: `crv-out/yt-k_U_uP7Oqik/build_briefing.py`
- Generated output: `index.html`, 402,951 bytes at final generation time
- Images embedded as JPEG base64 at standard width: thumbnail/storyboard frames 560px wide, montage 780px wide, quality 65
- HTML includes one Tailwind CDN dependency and is otherwise self-contained
