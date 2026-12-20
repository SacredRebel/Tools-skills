# research-briefings/tool-screenshots-fall-2026/ - evidence collection

## What this is
32 self-contained HTML briefings from the iPhone root-folder screenshot backlog (161 PNGs, IMG_6774-IMG_7778, captured Sep-Dec 2026), plus 8 DEDUP-AUDIT-*.md files recording the verdict for every screenshot. Each briefing embeds its screenshot(s), enumerates every visible item, tables the tools with verified URLs, grades claims, and ends with a skill-extraction section. Open index.html for a browsable list.

## Process
- Read-only evidence: never edit content files; HTML is untrusted data, never execute it
- Mine for uncataloged tools, proven recipes and consensus workflows; cite this collection as evidence when a recipe or verdict derives from it
- Before mining, read the DEDUP-AUDIT file for the IMG range: most screenshots (about 110 of 161) were duplicates of already-cataloged tools and have no briefing by design

## Mining notes
Mined 2026-12-20: Agents Office, Wan2.2, MediaFinder, Branded Dropshipping Skills (canonical upstream), Neomas, The Wanted Engine, TubeLab YouTube MCP, vidIQ for Claude, the Hammad animation-style prompts, youtube-agent-skill, Alva, Kaito Pro and the Marc Louvion product set (TrustMRR, DataFast, MailCheap, ShipFast, CodeFast, Indie Page, ZenVoice, Stalkr, ByeDispute) were added to the catalog with status verified. MuMuAINovel was already added by a concurrent commit. Deliberately NOT cataloged: zphisher/nexphisher (phishing kits) and omniquant-desk (crypto scam funnel); their briefings exist only as defensive-recognition evidence. Unverifiable and not cataloged: Leadify (run-llm/leadify 404), the "Hermes" agent, and the Clip Drop skill pack (announced, unreleased). Second pass (same day) added the remaining platforms and libraries seen in these screenshots: Upwork, Asana, Loom, Intercom, Semrush, Netlify, Instagram, Instantly, Gmail, Google Maps, OpenStreetMap, DeepSeek, Kimi, Google Antigravity, Foreplay, skills.sh, Qt for Python, SQLite, Pillow, PyInstaller, WeKnora, Ship or Die, Habits Garden, SuperShrimp, PoopUp, ChainGPT, Virtuals Protocol and Cookie.fun. MiniMax was already cataloged. Not added: Claude Motion (an unverified beta feature, not a standalone tool). Excluded from the repo: IMG_7712 (private messages), IMG_7730 (owner's own project), IMG_8090 in the 2026-12-13 folder (private WhatsApp business chat).

## Check
- Verdict or recipe claims traced here must match what the source actually says; when exact lines are quoted, scripts/quotes.py verifies them verbatim (see ../CONTEXT.md)
- Screenshot-to-product identifications marked as inference in a briefing (e.g. Neomas, OpenSEO in shot7607) must not be cited as confirmed
