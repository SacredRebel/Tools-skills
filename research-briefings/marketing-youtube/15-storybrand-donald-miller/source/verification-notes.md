# Verification notes — S8lH_TdQZgs

Compiled 2026-12-30. No video/audio media downloaded.

## Official/tool verification

- StoryBrand.ai — https://storybrand.ai/ — official AI messaging/asset generator. Official help says free accounts can create up to 3 taglines, 3 BrandScripts and use Website Review; Pro is $49/month or $468/year; 7-day free trial. Sources:
  - https://help.businessmadesimple.com/how-much-does-storybrand.ai-cost
  - https://help.businessmadesimple.com/what-is-the-difference-between-the-free-version-of-storybrand.ai-and-the-pro-version
  - https://app.storybrand.ai/register/free
- StoryBrand / Guide certification — https://storybrand.com/guide-certification/ — current public page says Certified Guides are independent marketers, more than 1.5 million copies sold, guide community "more than 300" marketers. It also reveals resale economics: charge "$5k or more" for a Messaging Canvas as an order form for thousands more in execution services; showcased individual outcomes include a $100K client and 10x/11x investment returns, with results-vary disclaimers. Freshness catch on 2026-12-31 UTC: the live page still said “Next Certification Day: Thursday, December 3,” although Thursday Dec. 3 was already past in 2026 and Dec. 3 is not Thursday in 2027, so event scheduling copy is stale/dynamic-page noise. Help page says initial Guide certification investment is $10K USD:
  - https://help.businessmadesimple.com/how-much-is-guide-certifiction
- Hire a Coach directory — https://hireacoach.com/ — official Donald Miller Words, LLC directory. Help says coaches are independent and set their own fees; illustrated range $500–$10K depending on project. Official help distinguishes this broader business-coach directory from the StoryBrand-specific guide registry at https://marketingmadesimple.com/ (guides trained/tested, HQ-approved, annual renewal):
  - https://help.businessmadesimple.com/i-need-help-with-my-website/marketing/messaging/brand
  - https://help.businessmadesimple.com/how-much-are-the-services-of-a-coach
  - https://help.businessmadesimple.com/how-do-i-choose-a-certified-coach
- Building a StoryBrand 2.0 — publisher page verifies author Donald Miller, on sale Jan 7 2025, list price $29.99, 304 pages, and "over one million business leaders" claim. The description-linked book funnel is official Donald Miller Words, LLC and cross-sells Messaging Intervention, custom consulting, workshops, coaching club, mastermind, keynotes and a radio-drama bonus:
  - https://www.harpercollinsleadership.com/9781400248872/building-a-storybrand-2-0/
  - https://buildingastorybrand.com/
  - Downstream page inspection exposed an Amazon URL with `tag=donaldmille0e-20` for at least one Miller book (Coach Builder). No affiliate parameters appear in the YouTube description links themselves.
- MARTA — official name is Metropolitan Atlanta Rapid Transit Authority. Official 2024 release says APTA Outstanding Public Transportation System Award and quotes "5,000 employees" (not the video slide's 4,500):
  - https://itsmarta.com/marta-receives-award-from-apta.aspx
  - https://itsmarta.com/new-breeze-mobile-app.aspx
  - https://itsmarta.com/betterbreeze.aspx

## Fact-check sources used in grading

- Brain energy: PNAS, "Appraising the brain's energy budget" — adult brain about 2% of body weight but about 20% of oxygen/calories consumed; metabolism remarkably constant. https://www.pnas.org/doi/10.1073/pnas.172399499
- Mind wandering: Harvard Gazette summary of Killingsworth & Gilbert, Science 2010 — mean 46.9% of waking hours mind-wandering; at least 30% in nearly all activities. https://news.harvard.edu/gazette/story/2010/11/wandering-mind-not-a-happy-mind/
- Advertising exposure: Ipsos "Fake Facts" — 5,000 ads/day almost impossible to verify; Media Dynamics 2014 estimate 362 ads daily across main media. https://www.ipsos.com/en/fake-facts
- Poetics authorship: Internet Encyclopedia of Philosophy / MIT Classics — Poetics is by Aristotle, not Plato. https://iep.utm.edu/aristotle-poetics/ and https://classics.mit.edu/Aristotle/poetics.html
- Nashville growth: Nashville Area Chamber, March 14 2024 — 86 people/day total population increase in 2023; roughly 66 people/day net migration. https://nashvillechamber.com/blog/press-release-chamber-announces-nashville-msa-grew-by-86-people-per-day-in-2023/
- Ramsey revenue: Dave Ramsey self-reported Ramsey Solutions revenue “a little over 300 million” in a September 2023 Alex Hormozi interview. This predates Miller's video but is still self-reported, not audited. https://www.youtube.com/watch?v=jvXOOddDg_s

## Catalog cross-reference

Catalog checked: `tools-skills/catalog/tools.json` initially had 3,800 entries at extraction time; after upstream sync it was rechecked at 3,825 entries. No exact entry for StoryBrand.ai, StoryBrand, Building a StoryBrand, HireACoach, MarketingMadeSimple, BusinessMadeSimple, Donald Miller or MARTA. The only "breeze" string hit is an unrelated GitHub username/project (`mikeOnBreeze/cc-crossbeam`), not MARTA Breeze. Catalog has adjacent copywriting collections but no canonical StoryBrand entry; treat these as new to collection.

## Extraction notes

- Metadata: yt-dlp full JSON succeeded after one bot-check retry; fields used include 104,825 views, 2,737 likes, 132 comments, 94,000 channel followers, category People & Blogs, public availability.
- Captions: 1,515 auto English snippets via youtube-transcript-api. No manual caption track used. Transcript end 01:01:44.86; container duration 01:01:52.
- Visuals: sb0 only because it is the largest storyboard tier (320x180). 42 sprites -> 374 frames. Grid 3x3 except final partial sprite. No video/audio stream downloaded.
- Description anomaly: chapter list in description includes "101:35 Outro" although actual duration is 61:52; read literally this is impossible and it is almost certainly a malformed timestamp intended as "1:01:35 Outro".
- Audience interaction: no audible audience Q&A. The interaction is viewer exercise pauses, especially three-minute writing blocks in the One-Liner exercise.
