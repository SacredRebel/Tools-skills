# Tool/source verification notes — How to Get Your First 10 Customers

Compiled 2026-12-30. These notes document the public sources actually used to verify tools and speaker/platform context. They are documentation, not copies of the third-party pages. No invented URLs are used in the briefing.

## Primary video/source artifacts

- YouTube watch URL: https://www.youtube.com/watch?v=_FBivfgOvuE
- Short timestamp base: https://youtu.be/_FBivfgOvuE
- Channel: https://www.youtube.com/@ycombinator
- Raw local artifacts archived beside this file: `metadata.txt`, `metadata-extra.json`, `tags.txt`, `transcript.json`, `transcript.txt`, `thumb.webp`, `chapters/`.
- Storyboard source was extracted from the yt-dlp player response formats and archived in the extraction cache as `crv-out/yt-_FBivfgOvuE/sb.mhtml`; no video or audio media was downloaded.

## Tools/platforms named in the video

- Apollo — https://www.apollo.io/ and pricing https://www.apollo.io/pricing
  - Official copy verifies sales intelligence/engagement positioning and the existence of a free plan. Used for the claim that Apollo exists and has a free tier, not for any performance claim.
- Clay — https://www.clay.com/ and app/marketing page https://app.clay.com/
  - `app.clay.com` publicly carries the exact headline visible in the storyboard: “Go to market with unique data — and the ability to act on it.”
- Calendly — https://calendly.com/ and pricing https://calendly.com/pricing
  - Official pages verify scheduling/event-type functionality and a free tier. The conference playbook is the speaker's use case, not a vendor claim.
- Happenstance — https://happenstance.ai/ , pricing https://happenstance.ai/pricing , and YC company page https://www.ycombinator.com/companies/happenstance
  - Official/YC pages verify AI people-search over one's own or extended network in natural language and the Winter 2024 YC company context. Pricing page copy begins “Happenstance is free. Upgrade for more” and lists a free forever plan.
- LinkedIn Premium — https://premium.linkedin.com/
  - Official page verifies Premium networking/prospecting features. It does not prove the speaker's superlative “richest source of fresh professional data.”
- Reddit — https://www.reddit.com/ and Reddit Help https://support.reddithelp.com/hc/en-us/articles/15459543791892-What-are-subreddits
  - Used only to verify the platform/community structure. No claim about subreddit rules or visibility is treated as universally true.
- Facebook Groups — https://www.facebook.com/groups/
  - Used only to verify the named platform surface. Group access and visibility vary.
- Discord — https://discord.com/servers
  - Used only to verify topic/community servers exist.
- YouTube — https://www.youtube.com/
  - Used only for the platform surface named by the speaker.
- Bookface — https://bookface.ycombinator.com/
  - Official landing page verifies a private YC founder community. The underlying founder-response thread is not publicly inspectable.
- Startup School — https://www.startupschool.org/
  - Official page verifies Startup School as a free YC resource/ecosystem container.

## Speaker/context links

- YC founder profile: https://www.ycombinator.com/founders/max-kolysh
  - Used to verify Max Kolysh's YC founder history (Dover S19 / Zinc W14). The current Visiting Partner title is visible in the video and corroborated by public profile/search evidence, including https://linkedin.com/in/maxkolysh; neither fact validates the tactical claims.
- YC application link in description: https://www.ycombinator.com/apply
- YC jobs link in description: https://www.ycombinator.com/jobs

## Local dedupe baseline files actually read

- `crv-out/founder-playbook/founder-playbook-main/four-steps/SKILL.md`
- `crv-out/founder-playbook/founder-playbook-main/four-steps/frameworks.md`
- `crv-out/founder-playbook/founder-playbook-main/100m-leads/SKILL.md`
- `crv-out/founder-playbook/founder-playbook-main/100m-leads/frameworks.md`
- Cross-reference checked: `tools-skills/research-briefings/buildstack-youtube/09-high-ticket-dropshipping-ai-course/` for prior Apollo use in supplier-contact discovery.

## Catalog status source

- `tools-skills/catalog/tools.json` was searched for Apollo, Clay and Calendly. Platform entries absent from the catalog are marked “new to collection” rather than forced into near-matches.
