# Provenance — yt-NAARYMenrBU extraction

**Video:** The Follow-Up System Every Home Service Business Needs in 2026
**Channel:** Steve Hunsaker | Home Service Accelerator
**Video ID:** NAARYMenrBU · **Duration:** 732 s (12:12) · **Uploaded:** 2026-02-05
**Extracted:** 2026-12-31 · Devin marketing deep-dive worker, pipeline v2 + marketing delta spec

## Acquisition inventory (retained artifacts)

| Artifact | Bytes | Notes |
|---|---|---|
| metadata.txt | 1,920 | yt-dlp metadata summary; pytube failed HTTP 400, yt-dlp used |
| transcript.json | 35,376 | 437 English auto-caption snippets via youtube-transcript-api |
| transcript.txt | 21,977 | generated locally from transcript.json — derivative, not extra network bytes |
| tags.txt | 476 | 21 video tags |
| thumb.webp | 74,620 | maxresdefault thumbnail 1280×720 |
| sb.mhtml | 593,872 | YouTube storyboard bundle; tier sb0 (320×180) used, 17 sprites → 148 frames ≈ 4.95 s/frame |
| metadata-extra.json | 3,443 | retained subset of yt-dlp player response (engagement, chapters, urls) |

**Ledger methodology (matches series practice):** retained acquisition artifacts =
metadata.txt + transcript.json + tags.txt + thumb.webp + sb.mhtml + metadata-extra.json
= **709,707 bytes**. transcript.txt (21,977) is derived locally and excluded.

**Non-retained acquisition overhead:** the full yt-dlp player response (881,245 bytes)
was fetched once for metadata/chapter/engagement extraction and is not retained in this
archive; only the 3,443-byte subset is kept. Counting it, true network acquisition was
1,590,952 bytes. Web-search/research fetches during verification are not byte-metered
by the acquisition ledger, consistent with prior docs in this series.

**Media bytes: 0.** No .mp4, .webm, .m4a or any video/audio stream was downloaded.
Frames derive from the storyboard image bundle only.

## Chapter files

`chapters/01..06-*.txt` — caption text regrouped by the video's own six chapters with
[hh:mm:ss] timestamps. `chunks/chunk-01.txt`, `chunks/chunk-02.txt` — the two extraction
chunks. `transcript.txt` — full timestamped captions.

## Known extraction limits

1. Auto-captions carry no punctuation; quoted scripts in the briefing reconstruct
   punctuation and are marked as such where uncertain.
2. Caption garble at ~7:15: "you're no longer interested from now. not the case" —
   context strongly indicates "for now. If that's not the case" — labeled inference.
3. Caption variants for the CRM: "Snipe-It Leads", "Snipe Leads", "Snipe Lead",
   "Sniply Lead". Verified product name is **SnipeyLead** (snipeylead.com), confirmed
   visually by the on-screen logo overlay in multiple frames.
4. Storyboard source cells are 320×180. Small text in the Manus AI output screens is
   below legibility; structure labels (message names, timing, tone) are readable,
   message body copy for messages 2–4 is not. This is stated wherever relied on.
5. Engagement counts (3,368 views · 117 likes · 18 comments · 11,000 channel
   subscribers) are point-in-time at extraction and will drift.

## Verification research notes

Key external sources consulted (not archived here, links in index.html §7/§8/§11):

- HBR, *The Short Life of Online Sales Leads* (March 2011, Oldroyd/McElheran/Elkington):
  the real HBR findings are 1-hour response ≈ 7× qualification odds vs +1 hour and
  60×+ vs 24h+, plus the 2,241-firm response-time audit. HBR published no "391% within
  one minute" figure. hbr.org was in maintenance/security-incident downtime at research
  time; contents verified via archived copies and the authors' published summaries.
- Leads360/Velocify *Speed-To-Call / Ultimate Contact Strategy* vendor research
  (~3.5M internet-generated leads): conversion uplift vs 24h+ baseline — <1 min +391%,
  <2 min +160%, <3 min +98%, <30 min +62%, <1 hr +36%, <24 hr +17%. This is the true
  source family of the video's chart values.
- InsideSales/MIT Lead Response Management Study: 100× contact odds, 21× qualification
  odds at 5 min vs 30 min — measures contact/qualification, not close rates.
- SMEI trace of the "2%/3%/5%/10%/80% of sales" persistence ladder to a 1942 Long
  Island NSEA chapter survey with <40 respondents; SMEI itself warns the percentages
  describe closed deals only and cannot prove persistence causes sales.
- 47 CFR §64.1200 (via Cornell LII/govinfo): prior express written consent definition;
  8am–9pm telephone-solicitation window; revocation rules. The stricter 2023
  one-to-one consent revision was vacated by the Eleventh Circuit; FCC reinstated the
  prior wording (2025 conformance).
- FCC consumer guide: autodialed/prerecorded texts require consent; telemarketing texts
  require prior express written consent.
- FTC CAN-SPAM compliance guide: covers commercial B2B email; truthful headers/subjects,
  postal address, opt-out honored within 10 business days; penalties cited up to
  $53,088 per violating email.
- Twilio A2P 10DLC documentation: US application-to-person 10DLC traffic requires
  brand + campaign registration with opt-in/opt-out/help description and sample
  messages — operational carrier-layer requirement regardless of CRM vendor.
- Official product sites: getjobber.com, gohighlevel.com, housecallpro.com,
  servicetitan.com, manus.im, zapier.com, snipeylead.com, homeserviceaccelerator.com,
  startvirtual.com.
- Jobber community forum evidence that SnipeyLead is distributed as a prebuilt
  GoHighLevel snapshot/mod integrated with Jobber via Zapier.
- HSA application flow asks whether the applicant can invest at least $300/week in ads.
