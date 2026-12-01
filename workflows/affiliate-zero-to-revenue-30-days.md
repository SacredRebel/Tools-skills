# Affiliate from zero to first revenue: a 30-day plan, then 1 to 2 to 3

For the owner and the agent working with them. Every tool named is in `catalog/tools.json`; start from `routing/topics/affiliate-programs-and-tracking.md`, `routing/topics/affiliate-content-and-seo.md` and `routing/topics/affiliate-and-marketing.md`. Facts about networks come from the linked guides and vendor pages (checked late 2026); nothing here was run end to end.

## Be honest about the goal
First revenue within 30 days is possible, but not promised. Many new affiliate sites earn nothing in month one. Search traffic usually takes months. The fastest routes are: (1) an audience you already have, (2) short video or social content with a link in bio plus an email list, (3) direct outreach and deal posts in a community you already belong to, (4) paid traffic (risky for beginners; set a hard cap). Plan for "first click, first conversion, first payout" as three separate milestones. Payouts arrive weeks after the sale (networks pay monthly or twice monthly after a minimum, and brands reverse refunded sales).

## Rules that protect the account (read first)
- Disclose clearly and conspicuously near every affiliate link, in videos and descriptions (FTC; other countries have equivalents). See `ftc-endorsement-guides-faq`.
- Tag links `rel="sponsored"` (or `nofollow`). See `google-qualify-outbound-links`.
- Follow each program's terms; Amazon Associates can close accounts for violations (`amazon-associates-operating-agreement`).
- No fake reviews, invented testing, income claims or hype. Google rewards first-hand, original review content (`google-write-high-quality-product-reviews`, `google-helpful-people-first-content`).
- Do not use deceptive cloaking, bot traffic or mass unsolicited messages. Get consent for email.
- The owner approves every publish, signup, payment and ad spend. The agent prepares; the owner decides.

## Pick the lane (Day 0)
| Lane | Fits when | Time to first result | Catalog starting points |
|---|---|---|---|
| Software and SaaS (recurring) | Audience buys tools; you can demo them | 2-8 weeks with video or outreach | PartnerStack, impact.com, HubSpot affiliate page, Open Affiliate registry |
| Physical products (Amazon, retailers) | Review or gift-guide niche | 2-8 weeks if you have traffic | Amazon Associates, Awin, CJ, Rakuten, eBay Partner Network |
| Digital products | You can vet quality and refunds | Fast but risky | ClickBank, Digistore24 (vet carefully) |
| Your own clothing and design world | You already make designs and content | Depends on audience | Print-on-demand and design-tool programs, plus `workflows/concept-to-print.md` |

Choose one lane and one narrow niche (for example "strength training for beginners over 40", not "fitness"). Use Google Trends and Search Console for demand (`akvise/trends-checker`, `google-trends`).

## Days 1-30
**Days 1-3: foundation**
1. Niche, lane, and 10 candidate products (agent drafts; owner picks).
2. Join 2-3 programs: one network (Awin or impact.com), one direct brand program, and Amazon Associates if physical goods. Use `Affitor/open-affiliate` and `openaffiliate.dev` to compare commission, cookie and terms; ask the agent to cite the source of every number.
3. Set up a home: static blog (`saicaca/fuwari`, `jktrn/astro-erudite`, Next.js blog template, Ghost) or a YouTube channel, plus an email list tool (`keila`, `BillionMail`, `listmonk`) with consent and unsubscribe.
4. Analytics: Plausible or Umami, Google Search Console.

**Days 4-7: links and tracking**
5. Pick one link layer: `dubinc/dub`, `shlinkio/shlink`, `kutt`, `netwisemedia/wiseurl` (privacy-first, source analytics), or `afftester/affeasy` (many networks). Use one sub-ID per post or page so networks report which content converts.
6. Optional agent wiring: `bobberrisford/affiliatemcp`, impact.com MCP, Sovrn MCP for links and earnings; `petrovicistefan/mcp-dealfinder` to answer product questions from your own feeds with tracked links and disclosure.
7. Add a disclosure snippet and `rel="sponsored"` by default in templates.

**Days 8-20: ship content that helps a decision (3-8 pieces, not 100)**
8. Write 1 comparison, 1 "best X for Y", 1 how-to, 1 honest review per product you tested or can demonstrate. Include screenshots or real use, pros and cons, who it is NOT for, and price date.
9. Use skills for the pipeline: `Affitor/affiliate-skills` (research, angle ranking, content, landing pages, FTC audit), `coreyhaines31/marketingskills`, SEO skills (`seranking/seo-skills`, `agricidaniel/claude-seo`, `zubair-trabzada/dataforseo-claude`), `blader/humanizer` for natural prose. Owner edits every draft for claims and tone.
10. Quality gate before publish: broken-link check (`linkinator`), SEO check, disclosure present, claims sourced. The `aech22/rakuten-affiliate-blog` repo is a worked example of an automatic gate.
11. Distribute where buyers are: short videos (see `workflows/youtube-clipping-and-video-automation.md`), a pinned link in bio, relevant communities where self-promotion is allowed, and direct answers to real questions.

**Days 21-30: measure and double down**
12. Weekly report: clicks, conversion rate, earnings per click (EPC), top pages, search queries (Search Console), unpaid vs approved commissions.
13. Fix what leaks: pages with clicks but no sales (offer mismatch), pages with impressions but no clicks (title and intent), links that go to out-of-stock items.
14. Outreach: email your list, or send a useful note to 5 relevant creators or small brands (ask for a program, an exclusive code or a review sample; never spam).
15. Milestone check (Day 30): published pieces, first clicks, first conversions, first payout date. Decide: continue, change offer, or change niche.

## From 1 to 2 (months 2-3)
- Double the winning content type, update the top pages, add internal links and a comparison hub page.
- Add email: lead magnet (checklist or buyer's guide), a 3-email welcome sequence, a weekly roundup.
- Add a second program in the same niche to cover out-of-stock and region gaps.
- Track deals with a price tracker (`jez500/pricebuddy`, `Cybrarist/Discount-Bandit`) for timely deal posts; flag affiliate links in every post.
- Programmatic pages only with real data and genuine value (`agamm/pseo-next`, `santifer/santifer-irepair` as a structure example).

## From 2 to 3 (months 4+)
- Negotiate better terms once you send steady sales; ask for exclusive codes or higher tiers.
- Diversify traffic: search, email, video, and one community channel; do not depend on one platform.
- Add a self-hosted tracker or attribution layer if you run paid traffic (`fenjo26/Orbitra.link`); cap spend and watch refunds.
- Consider your own program if you sell something (`valeriansaliou/raider`, `dfg-ar/numok`, `refearnapp`, `Rewardful`, `PartnerStack`).
- Automate reporting and link audits; keep a human review step for anything published.

## Tools by job (all in the catalog)
- Find programs and terms: Open Affiliate registry, `Affitor/open-affiliate`, `lbalceda/awesome-affiliates`, SaaS Goldmine list, Shopify networks guide, PartnerStack, Awin, CJ, Rakuten, FlexOffers, eBay Partner Network, Skimlinks.
- Links and tracking: Dub, Shlink, Kutt, WiseURL, AffEasy, `brandonhimpfen/affiliate-link-manager`, YOURLS, OpenShortLink.
- Product data: `sergioteula/python-amazon-paapi`, `Jakiboy/apaapi`, `ltoinel/amw`, python-amazonify.
- SEO and research: Search Console, Google Trends, Ahrefs Webmaster Tools, keywordpro, rankme.fast, crawlseo, SE Ranking skills, DataForSEO skills, awesome-seo lists.
- Site and email: Astro and Next.js blog templates, Ghost, Bloggrify, Keila, BillionMail, listmonk, Mailtrain, Notifuse.
- Deals and alerts: pricebuddy, Discount-Bandit, PriceGhost, AmazonMonitor, PerkRadar.
- Ads (only with a hard cap): `amekala/ads-mcp` and the Google and Meta ads MCPs.

## Pitfalls
- Links that carry someone else's ID pay someone else; verify your own ID in every tool.
- Thin AI content ranks poorly and can hurt a site; add real experience, tests, photos and sources.
- Chasing the highest commission instead of fit; check EPC, cookie length, refund rules and payout threshold.
- Network approval can take days; some brands reject brand-new sites. Apply early and reapply with content.
- Seasonality and stock: update links and prices; broken links lose commissions.
