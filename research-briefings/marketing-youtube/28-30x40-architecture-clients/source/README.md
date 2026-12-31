# Source archive — `GfaCN0-RkP0`

Video: **How to Get Architecture Clients (for Architects + Students)** — 30X40 Design Workshop / Eric Reinholdt  
Source: https://www.youtube.com/watch?v=GfaCN0-RkP0  
Compiled: 2026-12-31

No video or audio stream was downloaded. Counted video/research acquisition artifacts total **1,072,866 bytes** under the pipeline ledger; media bytes are zero. See `acquisition-ledger.txt` for the exact formula and retention notes.

## Core acquisition artifacts

| Artifact | Bytes | Notes |
|---|---:|---|
| `metadata.txt` | 2,526 | fetch/probe metadata, description and chapters |
| `transcript.json` | 34,293 | 270 manual English caption snippets, youtube-transcript-api |
| `tags.txt` | 472 | YoutubeTags/yt-dlp tag record |
| `thumb.webp` | 38,606 | original 1280×720 maxres thumbnail |
| `sb.mhtml` | 139,666 | YouTube storyboard archive; source for all frame crops |
| `ncarb-rules.pdf` | 107,087 | NCARB Model Rules of Conduct ethics research artifact |
| cache-only `player-response.json` | 750,216 | full yt-dlp/player response retained in `crv-out`, not copied here |
| **Counted total incl. cache-only player response** | **1,072,866** | media bytes: 0 |

`metadata-compact.json` (4,692 bytes) preserves the review-relevant yt-dlp fields without copying the large multi-field player response into this public folder.

## Derived transcript/navigation artifacts

- `transcript.txt` — readable timestamped rendering of `transcript.json`
- `chapters/` — 12 chapter transcript slices
- `chunks/` — 2 time-based transcript chunks from the extraction pipeline

## Visual evidence artifacts

`frames/` contains:

- 14 original 160×90 storyboard crops used as key evidence:
  - `f0009` Referrals title
  - `f0023` Google search surface
  - `f0025` camera/lens overlay
  - `f0030` Lightroom-like edit interface
  - `f0031` Content Marketing title
  - `f0043` Know/Like/Trust title
  - `f0050` portfolio/website proof surface
  - `f0057` Make Work? title
  - `f0062` website asset grid
  - `f0074` hashtag taxonomy overlay
  - `f0086` SocialBluebook overlay
  - `f0094` Mailchimp-section monitor context
  - `f0100` leverage-question title
  - `f0111` book stack
- corresponding `key-*-560.jpg` enlarged derivatives used in the HTML
- `montage-12.jpg` — accurate 12-cell visual overview using valid temporal cells
- `storyboard.json` — local sprite layout summary

The MHTML contains five sprites from sb0, the highest available storyboard tier (160×90 cells; sb1 is 80×45 and sb2 is 48×27). Exactly 122 storyboard cells are temporal video cells for the 20:01 duration; crops `f0123` and `f0124` are black/padding and are not used as evidence. Frame timestamps in the briefing are computed cell starts inside exact sprite ranges, not frame-accurate video timecodes.

## Verification artifacts

- `tool-verification.md` — every public source/category of source used for tool, speaker, funnel and ethics verification
- `redirect-evidence.json` — HTTP status/Location header summary proving the current Teachable/Artlist/Amazon redirect destinations and affiliate parameters
- `ncarb-rules.pdf` — primary ethics artifact for the architect-supplier compensation boundary
- `ncarb-rules.txt` — local text extraction of the PDF for searchable review
- `photo-gear-snippets.txt` — extracted passages from the official 30X40 photography-gear page corroborating the Canon/Lightroom equipment-history analysis

## Extraction cache

The working cache with sprite sheets, all 124 extracted crop files, visual scan sheets, status checkpoints, validation reports, the compact metadata generator inputs and the non-archived full player response is:

```text
crv-out/yt-GfaCN0-RkP0/
```

The cache is working evidence, not the canonical public archive. This `source/` folder and the briefing `index.html` are the curated record.
