# Provenance — yt-MvdZX2Kfzs8 extraction

**Video:** How to Close 65% Sales For Home Services? Chuck Thokey | Top Rep Contractors
**Channel:** Phlash Consulting · host Phil Risher · guest Chuck Thokey, founder/CEO of Top Rep Sales Training
**Video ID:** MvdZX2Kfzs8 · **Duration:** 2,555 s (42:35) · **Uploaded:** 2024-07-29
**Extracted/compiled:** 2026-12-30 · Devin marketing deep-dive worker, pipeline v2 + marketing delta spec

## Acquisition inventory (retained artifacts)

| Artifact | Bytes | Notes |
|---|---:|---|
| metadata.txt | 2,192 | yt-dlp metadata summary; pytube path failed as usual, yt-dlp used |
| transcript.json | 87,839 | 1,068 English automatic-caption snippets, rolling-overlap de-duplicated |
| transcript.txt | 53,607 | generated locally from transcript.json — derivative, not extra network bytes |
| tags.txt | 91 | empty-tag probe result; yt-dlp metadata tags array is also empty |
| thumb.webp | 64,860 | maxresdefault thumbnail, 1280×720 |
| sb.mhtml | 1,339,768 | YouTube storyboard bundle; retained in extraction cache, not copied to source/ |
| metadata-extra.json | 4,321 | retained subset of yt-dlp player response (engagement, chapters, URLs, captions index) |

**Ledger methodology (matches series practice):** retained acquisition artifacts =
metadata.txt + transcript.json + tags.txt + thumb.webp + sb.mhtml + metadata-extra.json
= **1,499,071 bytes**. transcript.txt, chapters, chunks, contact sheets and embedded
HTML images are derived locally and excluded.

**Non-retained acquisition overhead:** the full yt-dlp player response was fetched
transiently for metadata/chapter/engagement extraction but not retained; because it was
not retained, its exact byte length is honestly reported as unknown rather than invented.
Only the 4,321-byte subset is archived. Web-search/research fetches during verification
are not byte-metered by the acquisition ledger, consistent with prior docs in this series.

**Media bytes: 0.** No .mp4, .webm, .m4a or any video/audio stream was downloaded.
Frames derive from the storyboard image bundle only.

## Chapter files and visual archive

- `chapters/01..14-*.txt` — caption text regrouped by the video's own 14 chapters with `[hh:mm:ss]` timestamps.
- `chunks/chunk-01..05.txt` — the original extraction chunks.
- `transcript.txt` — full timestamped captions before HTML paragraph grouping.
- `montage-full.jpg` — locally constructed 16-frame contact sheet from storyboard frames.
- `frames/f0001.jpg` through `frames/f0256.jpg` — 16 selected non-contiguous native storyboard frames, archived at original 320×180 resolution. The embedded briefing also contains 16 individually upscaled key frames and the thumbnail.
- The original `sb.mhtml` remains in `crv-out/yt-MvdZX2Kfzs8/` because the series practice is not to copy large storyboard bundles into every source archive.

## Transcript correction policy and count

The HTML transcript preserves automatic-caption disfluencies and marks **64** high-confidence
correction spans. Corrections repair recognition artifacts only where context/entity evidence is
strong: `Phil richer` → Phil Risher, `Chuck Toki` → Chuck Thokey, `AEL` → Able, `bathfitter` →
Bath Fitter, `enga` → Ingage, `rela/realas` → Rilla/Rillas, `Chris V/Chris boss` → Chris Voss,
`mirring` → mirroring, `pyers` → payers, `port performers` → poor performers, `we won it with
good quality` → we want it with good quality, `www.top trining docomo camp` →
www.topreptraining.com/bootcamp, plus smaller high-confidence errors. Unclear passages are left
uncorrected rather than silently guessed.

## Known extraction limits

1. Automatic captions carry unreliable punctuation and casing. Quoted scripts in the briefing
   reconstruct sentence punctuation only when the spoken sequence is clear; the underlying
   caption files remain unedited.
2. The video is visually static: a fixed two-webcam split-screen interview. No slides, software
   interface, price/value guarantee, sales dashboard, AI roleplay screen or financing document
   is ever shown. The visual record therefore cannot corroborate performance claims.
3. Storyboard cells are 320×180 and spaced about 10 seconds apart. Upscaled frames improve page
   legibility but cannot recover detail that was never present. Frame captions say “nearest”
   where alignment with a spoken passage is approximate.
4. YouTube tags are genuinely absent/empty in both the tag scrape and yt-dlp metadata. No tags
   were invented.
5. Engagement counts (11,283 views · 250 likes · 21 comments · 17,000 channel subscribers)
   are point-in-time metadata at extraction and will drift.
6. The transcript is not a sworn transcript. Proper nouns and high-confidence garbles are marked;
   ambiguous passages remain unresolved.

## Verification research notes

Key external sources consulted on 2026-12-30 (links in index.html §7/§8/§11):

- **Phlash Consulting official pages** — verified the free local-search audit positioning
  (third-party red/yellow/green local SEO report) and custom-pricing architecture. The pricing
  page gives an industry cost guide averaging $2,250–$7,400/month for fully outsourced digital
  marketing; the footer positions Phlash as adding $250K–$1M in revenue for $1M–$10M home-service
  businesses. These are host-funnel/vendor claims, not independent evidence.
- **Top Rep official site** — verified the current training funnel and pricing: Flight School
  Solo $597/month or $5,197/year; Complete Closing Course $897 one-time; team Flight School
  Elite $997+/month for 2–5 users, Elite Plus $3,397+/month, Elite Complete $7,197+/month.
  The site also claims graduates average “2.5x sales increase within their first 90 days”;
  no methodology was visible in the fetched page, so this remains a vendor claim.
- **Rilla official site** — verified that the product records in-person sales conversations
  and coaches through virtual ridealongs. Rilla's homepage carries vendor performance claims
  (+40% average close-rate increase, +17% ticket increase and customer anecdotes) without
  visible methodology in the fetched page. Its FAQ says California is one of the states where
  customers must be informed before recording.
- **California Penal Code §632 (official California Legislative Information)** — recording a
  confidential communication intentionally without consent of all parties is prohibited and
  punishable. This is a legal-risk flag, not legal advice.
- **U.S. Department of Labor / Federal Register worker-classification check** — the 2024
  FLSA independent-contractor final rule (89 Fed. Reg. 1638) uses a multifactor economic-reality
  analysis; the Federal Register full text contains no “60% of income” bright-line trigger. DOL
  enforcement posture changed again in 2025. The video's precise claim therefore remains
  unverified hearsay, not employment-law guidance.
- **Ingage official site** — verified home-improvement interactive/readiness presentation
  positioning and public price signals ($50/user/month Pro; $90/user/month Suite plus annual
  platform fee). Vendor lift claims remain vendor marketing.
- **Leap official site** — verified AI-first CRM positioning for roofers/remodelers, including
  Lead Responder, Estimate Chaser, Deal Reviver, SalesPro and financing/payments modules.
- **SumoQuote official site** — verified quote/proposal positioning and acquisition by
  JobNimbus. Homepage claims $2,078 average upgrades per signed quote and 64% average increase
  in competitive close rate; no methodology visible, treated as vendor marketing.
- **Black Swan Group official site** — verified the Tactical Empathy/negotiation-training
  ecosystem associated with Chris Voss; this does not independently verify Thokey's personal
  coaching relationship or every adaptation taught in the interview.
- **Review Harvest, Clicki, Jobber, Canva, TURNR** — checked link/product status for the
  description-funnel inventory. Review Harvest and Clicki official sites loaded (Review Harvest publishes review/website/Google-profile
  packages; Clicki publishes automated-referral positioning); Jobber bot-blocked
  direct extraction; the description's named link redirected into Jobber's ambassador-referral
  system before the final page returned 403 to direct extraction; Canva loaded and is
  the only exact product already present in the local tool catalog; getturnr.io resolved but
  returned 406/Not Acceptable to direct extraction.
- **Public self-report contradiction** — indexed public text from Chuck Thokey's LinkedIn profile
  (`https://www.linkedin.com/in/charlesthokey`) describes Able Roofing results as “28% to over 45%,” while the video corrects the host upward
  to “over 60%” within six months. LinkedIn is self-report rather than independent proof, but the
  contradiction is material: the safest evidence statement is multiple self-reports support only
  28→45+%, not the video's escalated 60% figure.
- **Local catalog check** — `tools-skills/catalog/tools.json` checked 2026-12-30. Exact product
  matches: Canva only. No exact entries for Top Rep, Rilla, Ingage, Leap, SumoQuote, Black Swan,
  TURNR, Review Harvest, Clicki or Jobber. Noisy substring matches were ignored.

## Analytical posture

This briefing treats the interview as a sales artifact, not neutral research. It extracts the
operating system (standardization, live estimate review, metric discipline, practice density and
leader reinforcement) while explicitly rejecting homeowner one-call-close pressure, assumptive
credit capture, degrading competitor framing, undefined guarantees and uncontrolled recording.
Nothing here is legal, employment, credit or privacy advice.
