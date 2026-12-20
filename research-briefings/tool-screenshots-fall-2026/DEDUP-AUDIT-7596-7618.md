# PNG batch audit — IMG_7596–7599, 7602, 7603, 7605–7618

Dedup against source-of-truth `catalog/tools.json` plus existing briefing collections. Batch was interrupted by a rate limit before writing its own audit; this file records its determinations (compiled by the orchestrating agent from the worker's final report; the 7607 frame-embed defect it flagged has been fixed).

| IMG | determination | notes |
|---|---|---|
| 7596–7599 | duplicate (series) | Featured repos cataloged; several appear in prior briefings. 7599 names DeepSeek and Kimi as model pairings (catalog-mining leads; only `deepseek-harness` exists). |
| 7602 | briefed | `shot7602-dangerous-github-projects.html` |
| 7603 | duplicate | Launchpad and Claude Code cataloged |
| 7605 | duplicate | All five named repos cataloged |
| 7606 | duplicate | Security checklist content already covered in `research-briefings/instagram-tools-captures/asset-legal-security-checklists.html` |
| 7607 | briefed | `shot7607-nine-github-replacement-repos.html` — @levi.aicreator 3×3 grid: Open Generative AI, VoiceStudio, OpenSEO, AppFlowy, OpenWhispr, OpenProject, Cal.com, Chatwoot, Cap. 8/9 cataloged; OpenSEO (`every-app/open-seo`) new — identity is high-confidence inference (no owner/repo path in frame). |
| 7608 | briefed | `shot7608-real-estate-claude-animations.html` |
| 7609–7611 | duplicate | Skiper UI, Magic UI, Cult UI cataloged |
| 7612–7618 | duplicate (series) | Seven-part video-tooling series, all seven repos cataloged; MiniMax H3 referenced inside FreeVideo entry, no standalone entry. |

Personal-content exclusions: none.

## New catalog-mining leads
- OpenSEO — https://github.com/every-app/open-seo (verified upstream, MIT)
- Leadify — printed as `run-llm/leadify`; GitHub 404 → unverifiable, do not catalog
- OpenStreetMap (visible in 7608), Kimi, DeepSeek, MiniMax H3 — generic platforms/models, no exact standalone entries
