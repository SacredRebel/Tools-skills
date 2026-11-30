# Guide: starting affiliate marketing, with tools and AI agents

For the owner and agents. Everything named here is in `catalog/tools.json` (search tags: affiliate, tracking-links, url-shortener, seo, price-tracker, mcp). Facts come from the linked guides and vendor docs; none of the tools were run here. No income is promised: affiliate results depend on audience, trust, niche and time, and most sites earn little at first.

## What it is
You recommend products, readers click your tracked link, and you earn a commission when they buy. Income follows attention, so the real work is helpful content and traffic.

## Steps to start (from Ahrefs, systeme.io and Shopify's beginner guides)
1. Pick a narrow niche you can be useful in (not "fitness" but "strength training for beginners over 40").
2. Choose an owned platform: a website or blog, a YouTube channel, or an email list. Do not rely only on rented social reach.
3. Join a few programs. Amazon Associates is the easiest first one for physical goods (approval requires qualifying sales soon after signup). Networks: Awin, CJ, impact.com, Rakuten, ClickBank (vet quality), plus brand programs that often pay more. Pick by relevance and product quality, not only the highest commission.
4. Make content that helps a decision: honest reviews, comparisons, best-of guides, how-tos. Recommend only what you would vouch for.
5. Get traffic: search (SEO), email, video. Build an email list early so a platform change does not wipe you out.
6. Disclose (see below).
7. Track, then double down on what converts and drop what does not.

## Rules you must follow
- FTC (US): disclose the affiliate relationship clearly and conspicuously, near each recommendation, in videos and in descriptions. "Affiliate link" alone or a "buy now" button is not adequate. Other countries have their own rules. This is general information, not legal advice (see the FTC FAQ entry).
- Google asks you to mark affiliate links `rel="sponsored"` or `rel="nofollow"` (see the entry for Google's outbound link guidance).
- Follow each program's terms. Amazon Associates has rules on link use, pricing display and where links may appear; breaking them can end the account.
- Do not spam social platforms, fake reviews or auto-post at scale without checking platform rules.

## Tools by job
- Find and join programs: Amazon Associates, Awin docs, impact.com hub; Hi Energy and Sovrn MCP docs for discovery.
- Create links and read earnings with Claude: impact.com MCP (OAuth, partner accounts can create tracking links), `bobberrisford/affiliatemcp` (many networks, experimental), Sovrn Commerce MCP, comparison of eight MCP servers (vendor-written). Awin has no MCP of its own.
- Link management and click stats: `shlinkio/shlink`, `YOURLS/YOURLS`, `thedevs-network/kutt`, `dubinc/dub`. Open-source trackers and programs: `kumatrk/initialrelease`, `dvygolov/YellowTDS`, `amicalhq/refref`, `Refferq/Refferq`.
- Product data and deals: `jorgerosal/amazon-paapi`, `thewirecutter/paapi5-php-sdk`, `rdegges/python-amazonify`, price trackers `Cybrarist/Discount-Bandit`, `clucraft/PriceGhost`, deals feed `luobinger/PerkRadar`. Check Amazon's current API availability and terms first.
- SEO research: Google Search Console MCP, Semrush MCP, DataForSEO MCP, `agamm/pseo-next` for programmatic pages (only with genuinely useful content).
- Content and brand: `blader/humanizer` (natural writing), marketing skills in the catalog (`coreyhaines31/marketingskills`), video and design tools from the other workflow pages.
- Social deal channels: Telegram bots (`sulasoft/Amacapy-Bot-Telegram-Amazon-Affiliates`, `LucaTNT/telegram-bot-amazon`) and `nerin81-netizen/threads-affiliate-automation`; read platform and program rules before automating.

## A sensible agent workflow
1. Agent proposes 5 niches with search demand and program options; owner picks one.
2. Agent drafts a keyword plan, then articles or videos that are comparison-based and honest, with disclosure near links.
3. Agent builds links with your own tags or IDs through the network's tool, shortens them, adds `rel="sponsored"`.
4. Agent reports clicks, conversions and top pages weekly from Search Console and the network.
5. Owner reviews every claim and every page before publishing.

## Pitfalls
- Links that carry someone else's ID pay someone else; use tools that show your own ID.
- Thin AI content tends to rank poorly and can hurt a site; add real experience, photos, tests and sources.
- Check payout thresholds, cookie lengths and return/chargeback rules before choosing programs.
