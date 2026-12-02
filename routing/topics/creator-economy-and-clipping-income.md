# Topic: Creator economy, clipping campaigns and UGC income

Pay-per-view clipping marketplaces and campaign finders (HopVisor, Content Rewards, Vyro, Vues), UGC marketplaces, creator analytics, social schedulers and clip-making tools used to earn from short-form video.

- Entries: 23 across 6 categories
- Categories to also check: [`Creator Economy & Monetization`](../categories/creator-economy-and-monetization.md), [`Video & Motion`](../categories/video-and-motion.md), [`Marketing & Launch`](../categories/marketing-and-launch.md)
- Router: [ROUTER.md](../ROUTER.md)

## Start here (editor's picks for this topic)

- **HopVisor** (platform) Independent Chrome extension and web tool that filters Whop Content Rewards clipping campaigns by rate per 1K views, required audience, burn rate, minimum views and days left. Free tier with limited runs; Premium is paid. Not affiliated with Whop. _Use when:_ choosing which clipping campaigns are worth your time instead of opening each listing. <https://hopvisor.com/> `id:hopvisor`
- **HopVisor MCP (Claude and ChatGPT)** (api) Remote MCP server (OAuth) that lets Claude, ChatGPT or Claude Code search live Content Rewards campaigns, explain one campaign, show market stats and, in a local agent, produce clips using yt-dlp, ffmpeg and speech-to-text. It never joins campaigns, posts or sees your Whop account. Free account has limited runs. _Use when:_ an agent should find the best clipping campaigns and prepare clips that follow each campaign's rules. <https://hopvisor.com/mcp> `id:hopvisor-mcp-claude-and-chatgpt`
- **Content Rewards** (platform) Biggest clipping and UGC campaign marketplace (formerly Whop Content Rewards): brands fund CPM, per-post, retainer or pool campaigns and creators post clips on their own accounts and are paid per 1,000 verified views. Takes a fee on payouts; rates vary widely. _Use when:_ you want the most open clipping campaigns on any given day. <https://contentrewards.com/> `id:content-rewards`
- **Vyro** (platform) Clipping and UGC marketplace launched by MrBeast, with campaigns from large creators and studios and published rates per 1,000 views. Payouts come after campaigns end and some countries are not supported; read current terms. _Use when:_ you want to clip big-creator and entertainment content for pay. <https://vyro.com/> `id:vyro`
- **ai-clipping-skill** (agent-skill, MIT) AI clipping skill for Claude Code, Codex, Cursor and OpenClaw: automated clipping for Whop and Content Rewards clipping campaigns. One disclosed clip per account, checked against the brief, posted after your yes, with a 30-minute submit sheet and proof log. _Use when:_ an agent should clip content for pay-per-view campaigns such as Content Rewards, following each campaign's rules. <https://github.com/social-media-skills/ai-clipping-skill> `id:social-media-skills-ai-clipping-skill`
- **postiz-app** (platform, AGPL-3.0) Social media management platform for scheduling, automating and analyzing posts across dozens of networks, with calendar, public API, AI features and agent tooling. Self-host (AGPL-3.0) or use the cloud. _Use when:_ you want a self-hostable scheduler for dozens of social platforms with a public API and agent support. <https://github.com/gitroomhq/postiz-app> `id:gitroomhq-postiz-app`

Step-by-step guide: [`workflows/clipping-campaigns-and-ugc-income.md`](../workflows/clipping-campaigns-and-ugc-income.md)

**Cautions:** Income varies; never buy views; follow platform, brief and country rules; use only provided footage.

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Everything tagged for this topic

### Agent skills and collections (2)

- **ai-clipping-skill** (agent-skill, MIT) AI clipping skill for Claude Code, Codex, Cursor and OpenClaw: automated clipping for Whop and Content Rewards clipping campaigns. One disclosed clip per account, checked against the brief, posted after your yes, with a 30-minute submit sheet and proof log. _Use when:_ an agent should clip content for pay-per-view campaigns such as Content Rewards, following each campaign's rules. <https://github.com/social-media-skills/ai-clipping-skill> `id:social-media-skills-ai-clipping-skill`
- **awesome-seedance-2-prompts** (collection) 2000+ curated Seedance 2.0 video generation prompts — cinematic, anime, UGC, ads, meme styles. Includes Seedance API guides, character consistency tips, and advanced video workflows. _Use when:_ you want a large library of Seedance 2.0 video prompts to adapt. <https://github.com/YouMind-OpenLab/awesome-seedance-2-prompts> `id:youmind-openlab-awesome-seedance-2-prompts`

### MCP servers and agent tools (1)

- **Instantly MCP server** (agent-tool) Hosted MCP server (mcp.instantly.ai) exposing the full Instantly V2 API: email accounts, campaigns, leads, replies and analytics. _Use when:_ Claude should load leads and run or pause email campaigns in Instantly. <https://developer.instantly.ai/mcp/introduction> `id:instantly-mcp`

### Apps, platforms, APIs and websites (19)

- **Content Rewards** (platform) Biggest clipping and UGC campaign marketplace (formerly Whop Content Rewards): brands fund CPM, per-post, retainer or pool campaigns and creators post clips on their own accounts and are paid per 1,000 verified views. Takes a fee on payouts; rates vary widely. _Use when:_ you want the most open clipping campaigns on any given day. <https://contentrewards.com/> `id:content-rewards`
- **HopVisor** (platform) Independent Chrome extension and web tool that filters Whop Content Rewards clipping campaigns by rate per 1K views, required audience, burn rate, minimum views and days left. Free tier with limited runs; Premium is paid. Not affiliated with Whop. _Use when:_ choosing which clipping campaigns are worth your time instead of opening each listing. <https://hopvisor.com/> `id:hopvisor`
- **HopVisor MCP (Claude and ChatGPT)** (api) Remote MCP server (OAuth) that lets Claude, ChatGPT or Claude Code search live Content Rewards campaigns, explain one campaign, show market stats and, in a local agent, produce clips using yt-dlp, ffmpeg and speech-to-text. It never joins campaigns, posts or sees your Whop account. Free account has limited runs. _Use when:_ an agent should find the best clipping campaigns and prepare clips that follow each campaign's rules. <https://hopvisor.com/mcp> `id:hopvisor-mcp-claude-and-chatgpt`
- **Vues** (platform) Self-serve clipping marketplace with brand-funded CPM campaigns, many from casino and prediction-market brands. Rates mostly show inside the app; check restrictions and legality in your country. _Use when:_ comparing a second clipping board for higher rates; vet the campaign category first. <https://vues.app/> `id:vues`
- **Vyro** (platform) Clipping and UGC marketplace launched by MrBeast, with campaigns from large creators and studios and published rates per 1,000 views. Payouts come after campaigns end and some countries are not supported; read current terms. _Use when:_ you want to clip big-creator and entertainment content for pay. <https://vyro.com/> `id:vyro`
- **Aspire** (platform) Influencer and creator marketing platform with a creator marketplace and creator-ad tools for brands. _Use when:_ running creator campaigns at a larger brand budget. <https://www.aspire.io/> `id:aspire`
- **Billo** (platform) Marketplace where brands order UGC-style video ads from vetted creators. _Use when:_ a brand needs UGC video ads or a creator wants to apply for briefs. <https://billo.app/> `id:billo`
- **ClipPay** (website) Directory with live lists of Content Rewards clipping campaigns (rates, budget left, platforms) plus guides on getting paid to clip and clipping with AI. _Use when:_ you want a quick public view of available clipping campaigns and basic guides. <https://getclippay.com/> `id:clippay`
- **Clipster** (platform) Clipping platform where brands and music labels pay per verified view on TikTok, Reels and Shorts, with managed campaigns and review of posts. Withdrawal fee and minimum apply. _Use when:_ you want music-label style campaigns with moderated view checks. <https://clipster.com/> `id:clipster`
- **Cohley: UGC platforms guide** (website) Brand buyer's comparison of UGC platforms with pricing, licensing and fit. Published by one of the vendors compared. _Use when:_ comparing UGC marketplaces and their licensing terms. <https://www.cohley.com/ugc-platforms> `id:cohley-ugc-platforms-guide`
- **Collabstr** (platform) Marketplace to hire influencers and UGC creators at listed prices. _Use when:_ creators list their rates for brand deals or brands browse creators. <https://collabstr.com/> `id:collabstr`
- **ElevenLabs outbound calling agents** (platform) ElevenLabs page for AI outbound calling campaigns: lead qualification, collections, follow-ups, parallel calls, voicemail detection, 90 plus languages and enterprise compliance options; low-code or API. _Use when:_ you want a managed high-volume outbound calling platform with natural voices. <https://elevenlabs.io/agents/ai-outbound-calling> `id:elevenlabs-agents-outbound`
- **Insense** (platform) Creator marketplace for DTC brands to buy UGC videos, reviews and influencer posts, with managed services and usage-rights licences. Brand plans are paid. _Use when:_ you are a brand buying UGC, or a creator looking at brand briefs. <https://insense.pro/> `id:insense`
- **JoinBrands** (platform) UGC marketplace where creators answer brand briefs and are paid per video. _Use when:_ you want to earn from UGC briefs without a big following. <https://joinbrands.com/> `id:joinbrands`
- **keila** (platform, AGPL-3.0) Open Source Newsletter Tool. _Use when:_ you want an open-source newsletter tool for your audience list. <https://github.com/pentacent/keila> `id:pentacent-keila`
- **listmonk** (platform, AGPL-3.0) High performance, self-hosted, newsletter and mailing list manager with a modern dashboard. Single binary app. _Use when:_ you want a self-hosted newsletter and mailing list manager; get consent first. <https://github.com/knadh/listmonk> `id:knadh-listmonk`
- **mailtrain** (platform, GPL-3.0) Self-hosted newsletter application for managing lists and campaigns. _Use when:_ you want a long-running self-hosted newsletter app. <https://github.com/Mailtrain-org/mailtrain> `id:mailtrain-org-mailtrain`
- **Open-AI-UGC** (app, MIT) Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI. Seedance 3.0 API & Spicy updates. _Use when:_ you want a self-hosted AI UGC video ad studio; disclose AI-generated people where required. <https://github.com/Anil-matcha/Open-AI-UGC> `id:anil-matcha-open-ai-ugc`
- **Simple Kuma** (app, AGPL-3.0) Self-hosted affiliate tracker with campaign stats and ad-platform integrations. _Use when:_ you want to track clicks, conversions and campaign stats on your own server. <https://github.com/kumatrk/initialrelease> `id:kumatrk-initialrelease`

### Learning, examples and other (1)

- **whop-nextjs-app-template** (example) Official Whop template for building a Next.js app on the Whop platform. _Use when:_ building an app on the Whop platform with Next.js. <https://github.com/whopio/whop-nextjs-app-template> `id:whopio-whop-nextjs-app-template`

