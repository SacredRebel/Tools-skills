# Research notes — LdPHurNaIec / The Futur packaging workshop

Compiled 2026-12-30 UTC. These notes support `../index.html`; they are not part of the transcript evidence.

## Primary acquisition facts

- Video: https://www.youtube.com/watch?v=LdPHurNaIec
- Title: **How to Package Your Service Correctly**
- Channel: The Futur / `@thefutur` / channel id `UC-b3c7kxa5vU-bnmaROgvog`
- yt-dlp metadata at extraction: 759 seconds, upload date `20260130`, category Education, language en, public, 108,110 views, 3,228 likes, 76 comments.
- Captions: 401 auto-caption snippets in English through `youtube-transcript-api`; 2,423 whitespace-delimited words after writing `[hh:mm:ss]` lines.
- Tags: extracted successfully with YoutubeTags; matched yt-dlp metadata tags.
- Storyboard: `sb0` was the largest available tier (320x180), ahead of sb1 160x90, sb2 80x45, sb3 48x27. `sb.mhtml` split into 17 sprites and 152 frames, approximately one frame every 5 seconds. No video or audio stream was downloaded.
- Bandwidth: core acquisition-artifact ledger 1,147,472 bytes (metadata.txt 3,214 + transcript.json 30,092 + tags.txt 400 + thumb.webp 173,942 + sb.mhtml 939,824). Raw upper bound including the duplicate full metadata probe and members-gate error probe: 1,830,480 bytes. Processed derivatives/embedded base64 are not acquisition bandwidth.
- YouTube heatmap in metadata has its single highest normalized bin at approximately 11:09-11:16, within an elevated cluster beginning around 11:01 — the two-timeline / two-revision / additional-$2K passage. Heatmap is a mutable platform aggregate, not proof of educational effectiveness. Full extracted heatmap array: `heatmap.json`.

## Members-only gate verification

The description links the "full session" at https://youtu.be/5eCNrbsEwQA. A metadata-only yt-dlp probe returned:

```text
ERROR: [youtube] 5eCNrbsEwQA: This video is available to this channel's members on level: Patron Member (or any higher level). Join this channel to get access to members-only content and other exclusive perks.
```

This directly confirms that the cutdown is a free preview for a members-only full session. The probe is archived as `full-session-gate-probe.txt`.

## External verification sources consulted

1. The Futur official site — https://thefutur.com/ — says The Futur is an online school founded by Chris Do teaching designers, creatives, coaches and consultants to build a brand, price with confidence and get clients. Provenance caveat: at extraction the homepage metadata was on thefutur.com while many visible links resolved to `futurstaging.lovable.app`; treat site-copy details as mutable first-party copy.
2. Chris Do official bio — https://thefutur.com/people/chris-do — first-party biography; useful for context but its revenue/client claims remain first-party claims.
3. Content Lab landing page linked in the video description — https://learn.thefutur.com/contentlab — verified current pricing copy: monthly membership $500/month, quarterly $1,500/quarter, annual $5,000/year. Prices are mutable sales-page copy captured at extraction time.
4. Content Lab canonical page — https://thefutur.com/content-lab — verifies that it is a paid personal-branding community with live coaching, DoBot, prompts, templates and community.
5. Adobe MAX official site — https://www.adobe.com/max.html — verifies Adobe MAX as Adobe's creativity conference. Adobe's speaker page https://max.adobe.com/speakers-2026/ lists Chris Do as Founder/CEO of The Futur, but the exact workshop/session date for this cutdown was not independently verified.
6. Epidemic Sound official site — https://www.epidemicsound.com/ — verifies the music-licensing service. The video description uses `http://share.epidemicsound.com/thefutur` and explicitly discloses that purchase through affiliate links may produce a commission.
7. Choice-overload sources used only for evidence grading:
   - Iyengar & Lepper, “When choice is demotivating: Can one desire too much of a good thing?”, DOI https://doi.org/10.1037/0022-3514.79.6.995 — classic limited-choice experiments.
   - Scheibehenne, Greifeneder & Todd, “Can There Ever Be Too Many Options?”, DOI https://doi.org/10.1086/651235 — 63 conditions / N=5,036; mean effect near zero with large variance.
   - Chernev, Böckenholt & Goodman, “Choice overload: A conceptual review and meta-analysis”, DOI https://doi.org/10.1016/j.jcps.2014.08.002 — 99 observations / N=7,202; effects depend on choice-set complexity, task difficulty, preference uncertainty and decision goal.
8. Plain-language / jargon sources used only for evidence grading:
   - Shulman et al. 2020, “The Effects of Jargon on Processing Fluency, Self-Perceptions, and Scientific Engagement”, https://journals.sagepub.com/doi/10.1177/0261927X20902177 — experiment N=650.
   - “Jargon in the Workplace Reduces Processing Fluency, Self-Efficacy, and Information Seeking and Sharing”, https://journals.sagepub.com/doi/10.1177/23294884251364525 — experiment N=1,826.
9. Money-back-guarantee sources used only for evidence grading:
   - “How much do plant guarantees reduce perceived risk?”, DOI https://doi.org/10.1080/13669877.2019.1569092 — US online survey N=504; longer MBG reduced perceived risk in a live-plant retail context.
   - “Do Consumers Perceive Money-Back Guarantees as Believable?”, DOI https://doi.org/10.1287/serv.2014.0076 — believability depends on generosity, store familiarity and perceived price.
   These sources support the general mechanism in retail/e-commerce; they do not validate a custom creative-service milestone refund.

## Caption corrections and uncertainty notes

No audio was downloaded. Corrections are contextual only.

- Auto-caption at ~00:00:50 says “can package it”; grammar and meaning strongly indicate “can't package it.”
- Auto-caption at ~00:05:04 says “keeping it buck”; likely “keeping it a buck” (idiom for being frank), but not audio-verified.
- Auto-caption at ~00:05:24 says “Pretty much didn't work out”; a third-party caption mirror renders the audience answer as “Paid too much. Didn't work out,” which fits the question “How have they been screwed over before?” Treat as plausible, not certain.
- Auto-caption at ~00:11:14 says “build another 2K”; context strongly indicates “bill another 2K.”
- “That's a horrible person,” “too good for them,” and the final “logo/style alignment onboarding thing” phrasing remain uncertain and are not silently corrected.
- Important semantic correction: the video explicitly contrasts the feeling/result of “discovery” with intro/initial/kickoff as mere descriptions, but it does **not** explicitly say kickoff belongs only after the sale. Any post-sale kickoff timing in the application blueprint is an implementation convention, not a source quote.

## Catalog cross-reference

- `epidemic-sound` — Epidemic Sound — already in `tools-skills/catalog/tools.json` (exactly 3,800 entries at extraction).
- The Futur, Content Lab, Adobe MAX and YouTube channel memberships were not found as canonical catalog entries. They are business/platform/context entities rather than tools to install.
- No software is operated in the video. The only demonstrated artifacts are whiteboards, markers, spoken facilitation and audience interaction.

## Privacy note

The application blueprint uses only the approved generic description: a small California company supplying European windows, doors, floors, tiles, facades and prefab houses. No company name, owner data, lead/client names, real prices, addresses or private business-file contents are included.
