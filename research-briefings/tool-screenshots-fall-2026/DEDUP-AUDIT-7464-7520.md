# PNG batch dedup audit — IMG_7464/7470/7494/7498/7500-7503/7505-7506/7509/7511-7516/7518-7520

Scan date: 2026-12-20. Inputs are public Instagram/social screenshots; no personal-content exclusion triggered.

Method note: the spec-named compact file `C:/AI-Work/Sacred-Rebel Ai/tools-skills/catalog/index.json` is absent in this checkout. The scan therefore used the source-of-truth `catalog/tools.json` plus the generated compact mirror `dist/catalog/index.json`, and inspected filenames/content in `research-briefings/tool-screenshots-dec-2026/` as instructed. No repository/catalog files were modified.

Interpretation applied (consistent with adjacent batch audits): a pure product/repo/list screenshot is a duplicate when every visible tool is already cataloged. A screenshot can still be briefed when its durable value is a distinct workflow, prompt schema, compliance/checklist material, growth case, or new/unverified product concept not represented by the catalog entries.

## Per-screenshot determinations

| IMG | determination | evidence / output |
|---|---|---|
| 7464 | duplicate | All five showcased Claude Code tools are already cataloged: FreeLLM API (`tashfeenahmed-freellmapi`), Lemo Opuscar (`lemomo-lemo-opuscar`), ponytail (`dietrichgebert-ponytail`), Agent Reach (`agent-reach`) and SkillSpector (`nvidia-skillspector`). |
| 7470 | briefed | `shot7470-neomas-planetary-second-brain.html` — central product/research lead Neomas is absent from catalog and prior briefings; comparison products are context. |
| 7494 | briefed | `shot7494-claude-animation-style-vocabulary.html` — distinct ten-style inventory/prompt schema. Existing `shot-7940-claude-animation-styles.html` covers a different creator and a different list (only “Storybook Watercolour” is a semantic near-neighbor of plain “Watercolor”). |
| 7498 | briefed | `shot7498-wanted-engine-3d-explainer-proof.html` — The Wanted Engine / wantedengineer.com absent from catalog and prior briefings. |
| 7500 | duplicate | Bang Motion already cataloged as `bangtutorial-bang-motion`. Part of the four-frame @thealexyorgov repo series. |
| 7501 | duplicate | Vox Director already cataloged as `alisa0808-vox-director`. Same series. |
| 7502 | duplicate | Huashu Art Motion already cataloged as `alchaincyf-huashu-art-motion`. Same series. |
| 7503 | duplicate | Claude Drawing Skill already cataloged as `cloveric-claude-drawing-skill`. Same series. |
| 7505 | duplicate | codehygiene already cataloged as `brianbell-x-codehygiene`. @thecodewurd ranks 10-6 series. |
| 7506 | duplicate | motlab already cataloged as `staryone-motlab`. Same series. |
| 7509 | duplicate | Apple Creator Studio document-format library already cataloged as `apple-creator-studio-doc-format`; screenshot display name “Creator Studio Docs” matches the same upstream repo/description. Same series. |
| 7511 | duplicate | Mixbar already cataloged as `lishuangqiang-mixbar`. Same series. |
| 7512 | duplicate | PINE already cataloged as `pmndre-pine`. @thecodewurd ranks 5-1 series. |
| 7513 | duplicate | ScanDot already cataloged as `faizwashere-scandot`. Same series. |
| 7514 | duplicate | Whiteboard AI Tutor already cataloged as `molly554-whiteboard-ai-tutor`. Same series. |
| 7515 | duplicate | fast-anything already cataloged as `el4cteo-fast-anything`. Same series. |
| 7516 | duplicate | MR Office already cataloged as `xinatian-mroffice`. Same series. |
| 7518 | briefed | Combined series briefing `shot7518-7520-claude-youtube-channel-reverse-engineering.html`. |
| 7519 | briefed | Same combined series briefing. |
| 7520 | briefed | Same combined series briefing. |

## Duplicate-series extraction notes

These details were used for the dedup decision but did not justify re-briefing because the catalog entries already carry the substantive tool information:

- IMG_7464, @theromanknox: visible engagement 110 likes, 43 comments, 5 reposts, 96 sends; caption “Your Claude Code needs these 5 free tools …”; cards FreeLLM API, Lemo Opuscar, Ponytail, Agent Reach and Skill Spector.
- IMG_7500-7503, @thealexyorgov: caption fragment “every clip in this video came out of a GitHub repo you …”; visible metrics 703 likes, 967 comments, 34 reposts, 1,078 sends. Cards: Bang Motion (`bangtutorial/bang-motion`, about 2.1K stars), Vox Director (`Alisa0808/vox-director`, about 2.8K), Huashu Art Motion (`alchaincyf/huashu-art-motion`, about 6.9K), Claude Drawing (`cloveric/claude-drawing-skill`, 224).
- IMG_7505-7511, @thecodewurd ranks 9-6: codehygiene by brianbell-x (167 stars, Python), motlab by staryone (127 stars, JavaScript, MIT), Creator Studio Docs by apple (105 stars at capture, Python, Apache-2.0), Mixbar by lishuangqiang (113 stars, Swift, MIT).
- IMG_7512-7516, @thecodewurd ranks 5-1: PINE by pmndre (37 stars, TypeScript, MIT), ScanDot by faizwashere (star count blurred/appears 0, Kotlin, MIT), Whiteboard AI Tutor by molly554 (0 stars at capture, HTML, MIT), fast-anything by EL4CTEO (388 stars, Rust, MIT), MR Office by XinaTian (134 stars, TypeScript, AGPL-3.0).

## Flags

- No personal/private content found. All processed images are public social posts or public product/repo/tool captures.
- IMG_7470: the word “Neomas” and the product URL are not visible; product identification is a strong creator-linked inference, explicitly graded in the briefing. Small graph metadata and the meaning of “Opus 5.5 Extra” are illegible/ambiguous.
- IMG_7494: the exact public Hammad prompt guide matches the ten visible styles and base scene, but authorship/copying direction relative to @tonistelk is unproven; the briefing keeps that boundary explicit.
- IMG_7498: aggregate view/client/revenue claims are creator-controlled marketing evidence, not analytics-backend proof.
- IMG_7518-7520: portions of the desktop text are occluded/perspective-blurred; uncertain words are marked rather than reconstructed. The exact truncated completion of “first video less than 3 …” is unknown.
- The 7505-7511 countdown is missing rank 10 in the supplied inputs; all visible ranks 9-6 were nevertheless exact catalog duplicates.

## New tool/resource names for later catalog mining

Directly verified or strong candidates:

1. **Neomas** — `https://neomas.app/` — verified live official product site; absent from catalog.
2. **The Wanted Engine 2.2** — `https://wantedengineer.com/` — verified live official product site; absent from catalog.
3. **TubeLab / TubeLab YouTube MCP** — `https://tubelab.net/youtube-mcp/claude`, MCP endpoint `https://public-api.tubelab.net/mcp` — verified live; absent from catalog.
4. **vidIQ Claude connector / vidIQ MCP** — `https://vidiq.com/claude/`, MCP endpoint `https://mcp.vidiq.com/mcp` — verified live; no exact catalog entry for the core connector/platform.
5. **Hammad Yousuf: 10 animation styles Claude can build** — `https://withhammad.com/resources/claude-animation-styles-prompts` — verified live prompt resource; absent from catalog. This is a resource/reference candidate rather than a software tool.

Research-inferred/context candidates, not enough for standalone entries without another verification pass:

- **Claude Motion** — mentioned by the matched animation guide as a Team/Enterprise beta MP4-export feature; not visible in the screenshot and not independently tested here.

## Generated artifacts

- `C:/tmp/vidwork/pngout/shot7470-neomas-planetary-second-brain.html`
- `C:/tmp/vidwork/pngout/shot7494-claude-animation-style-vocabulary.html`
- `C:/tmp/vidwork/pngout/shot7498-wanted-engine-3d-explainer-proof.html`
- `C:/tmp/vidwork/pngout/shot7518-7520-claude-youtube-channel-reverse-engineering.html`

Generator scripts retained beside the HTML for reproducibility (`_gen7470.py`, `_gen7494.py`, `_gen7498.py`, `_gen7518series.py`). Compressed single-source frames are in `C:/tmp/vidwork/png<NUM>/`; the combined three-frame source is in `C:/tmp/vidwork/png7518-7520/`.
