---
name: log-an-idea
description: Turn a reel, video, article or spoken idea that is not a single tool into a playbook note and a self-contained HTML page an agent can follow.
status: skill
captured: 2026-12-27
---
# Log an idea

## Inputs
- The source: a link, file or the owner's description. Never download a video without asking.
- `../../_templates/playbook.md`, copied to `../../notes/<slug>.md`
- [catalog/tools.json](../../../catalog/tools.json) for tool ids

## Process
1. **Sort it**: a single tool gets a catalog entry instead (see [AGENTS.md](../../../AGENTS.md)). Raw evidence with frames and transcript gets a briefing (see [log-a-video](../../../property-studio/skills/00_log-a-video/SKILL.md)). A method, system or idea gets a playbook.
2. **Check for a twin**: search `notes/` and `workflows/`; extend or link instead of repeating.
3. **Read the whole source**: every on-screen step, not a handful of frames. Write down what was gated, blurred, unheard or skipped.
4. **Write the note**: copy the template, use your own words, keep the numbered working system to the source's steps, and put anything you added under Not seen.
5. **Grade each claim**: sound, partly, unverifiable or misleading. Search before grading a legal, health, money or current-fact claim.
6. **Link tools**: backtick the catalog id; add a missing tool to the catalog first, verified upstream.
7. **Render**: run `python playbooks/_tools/build.py`, then `python scripts/index.py playbooks/notes`.
8. **Look**: open the page on a wide and a narrow screen; run the system, switch reading modes, search.

## Outputs
`notes/<slug>.md`, `notes/<slug>.html`, refreshed `notes/_index.md` and `index.html`.

## Check
`python playbooks/_tools/build.py --check` passes. A comment-to-get prompt pack or toolkit is never described as seen.

## Related tools
- `icm-architect` for folder structure and contracts.
- `html-anything` for page styles; this builder follows its Document Review style.
- `nicobailon-visual-explainer`, `tt-a1i-archify`, `stivenkn-html-plan`, `fuller-stack-dev-make-html` and `thariqs-html-effectiveness` when a page needs richer diagrams or layouts than the builder gives.
- `backnotprop-plannotator` for marking up a page and sending notes back to the agent.
