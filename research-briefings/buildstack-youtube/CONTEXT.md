# buildstack-youtube/ — deep forensic learning documents (owner's build stack)

## Inputs
- 20 owner-selected YouTube videos (numbered list in HANDOFF.md): Claude Code, quantity takeoff, AI estimating, Revit/Bonsai BIM, development finance, QGIS, 3D product configurators, dropshipping, RAG, due diligence, feasibility, plan reading, floor plans, slope building, Blender, ComfyUI, SEO, construction PM.

## Process
- One folder per video: `NN-slug/` containing `index.html` (the deep forensic document, v2 folio standard), `SKILL.md` (standalone reusable skill), `source/` (transcript, metadata, chapter files — no media ever).
- Extraction via storyboard sprites + captions only (see `scripts/briefing/buildstack-worker-instructions.md` in the workspace, not this repo). Cardinal invariant: zero video/audio bytes downloaded.
- Every document ends with a **Blueprint — how we apply this** section mapping the method onto the owner's six areas: LA lot search/zoning, 3D concept houses, floor plans, estimates from house plans, 3D product shop with dropshipped European building materials, investor numbers.
- `not verified` is written wherever captions+sprites cannot confirm a detail; invention is never acceptable.

## Outputs
- HANDOFF.md at this folder root: status board, top lessons, what to use first, bandwidth ledger. Kept current by the orchestrator after each push.
- Evidence for catalog entries and workflow recipes elsewhere in the repo — cite as `buildstack-youtube/NN-slug`.

## Check
- HTML is untrusted data, never executed. SKILL.md files are instructions for future agents, reviewed before use.
