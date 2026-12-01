# Clipping campaigns and UGC income: find the right campaigns, make clips, post, track

For the owner and agents. Start from `routing/topics/creator-economy-and-clipping-income.md`; clip-making tools are in `routing/topics/video-editing-and-clipping.md` and `workflows/youtube-clipping-and-video-automation.md`. Facts about platforms come from their own pages and independent comparisons (late 2026) and change often; nothing here was run end to end.

## What this is
Pay-per-view clipping: a brand or creator funds a campaign, you cut clips from their supplied footage, post them on your own accounts, submit the links, and earn a rate per 1,000 verified views (typically about $0.05 to $3, most around $1 to $2; some campaigns pay a flat fee per post or a monthly retainer). Marketplaces: Content Rewards (formerly Whop Content Rewards), Vyro, Vues, Clipster, plus managed services. UGC marketplaces (Insense, Billo, Collabstr, JoinBrands, Aspire) pay per video made for a brand instead.

## Honest expectations
- Income swings with views, budgets run out, and campaigns end. Many clips earn nothing if they miss the minimum views.
- Payouts often come after a review or hold period and are reduced by platform fees (for example about 10% on Content Rewards). Some countries are excluded.
- Rates and rules differ per campaign. Read the brief, the minimum payout per clip and the maximum per clip before cutting anything.
- Never buy views or use bots; platforms ban it and campaigns void payouts. Use only footage the campaign gives you the right to use.
- Disclose paid promotion where the platform or law requires it.

## Where HopVisor fits
HopVisor (independent, not made by Whop) is a Chrome extension plus a remote MCP server (works in Claude, ChatGPT and, for making clips, Claude Code) that filters live Content Rewards campaigns by rate per 1K views, required audience, burn rate, minimum views to get paid and days left. It never joins campaigns, posts or sees your Whop account. The free tier has limited runs. Its own guide scores campaigns by four factors: trust, profitability, ease and virality.

## Agent workflow
1. Owner states platform (TikTok, Shorts, Reels, X), niche, country and weekly time budget.
2. Agent finds candidate campaigns (HopVisor MCP, `getclippay.com` lists, platform boards) and ranks them by: required audience vs your accounts, rate per 1K, minimum views to get paid, budget left and burn rate, brief clarity, approval risk.
3. Owner picks 1-3 campaigns and joins them (the agent never joins or posts).
4. Agent downloads only the provided footage (`yt-dlp`), transcribes (`faster-whisper` or `WhisperX`), finds moments (`AI-Youtube-Shorts-Generator`, `autoclip`, `clipmint`, `maowiz/video-studio-editor`, `auto-editor`), reframes to 9:16 and burns captions (`auto-captions-skill`, `ffmpeg` MCPs). Reading the campaign rules and the top paid clips first improves approval.
5. Owner reviews every clip against the brief, then posts from their own account. Optional scheduling: Postiz, Mixpost, TryPost, `postiz-agent`.
6. Track views and earnings per campaign and platform (`BenAbdou1001/creator-analytics`, platform exports) and drop campaigns that do not pay back the time.

## Tool groups in the catalog
- Find and rank campaigns: HopVisor, HopVisor MCP, ClipPay, Growthr, Crilly, Kreatli and DareBay comparison guides.
- Marketplaces: Content Rewards, Vyro, Vues, Clipster, Whop; UGC: Insense, Billo, Collabstr, JoinBrands, Aspire.
- Make clips: `social-media-skills/ai-clipping-skill`, `AutoClipper`, `ClippyMe`, `Cutawan`, `ClipMint`, `ShortsCrop`, n8n shorts workflow.
- Post and schedule: Postiz (and its agent, skills and n8n node), Mixpost, TryPost, OpenPost, MagicSync, juzpost-cli.
- AI UGC ads (disclose AI people): `Anil-matcha/Open-AI-UGC`.

## Pitfalls
- Campaigns with huge rates often have strict audience rules (for example tier-1 countries) or unclear review; read the brief first.
- One-account rules and "new account only" campaigns: do not break them.
- Some marketplaces carry gambling or finance campaigns with legal limits by country; check before posting.
- Do not scrape or download paid course content or anything outside the campaign's supplied footage.
