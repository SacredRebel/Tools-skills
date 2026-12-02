# Agent team and tools for Devin's 3D clothing pipeline (M0b onward)

Research write-up, checked **2026-12-02**. Nothing here was installed or run on the owner's PC. Devin must ask the owner before installing anything. Entries are in `catalog/tools.json`; the generated topic file is `routing/topics/agent-team-for-devin-3d-pipeline.md`. Related: `workflows/free-3d-garment-preview-to-shopify.md`, `workflows/deep-development-with-agent-orchestration.md`.

## What Devin can actually do today (from Devin's own docs)
Devin runs in two forms, and they differ:
- **Devin CLI (local, Windows supported).** Runs from PowerShell, Windows Terminal or Git Bash on the owner's PC. Has custom **subagents** (markdown files in `.devin/agents/`), **skills**, rules and `AGENTS.md`, **hooks**, **plugins**, **MCP servers** (stdio and HTTP), permission modes (normal, accept-edits, smart, bypass) with allow, ask and deny rules, `/model` switching, and a `subagent_model` setting. It can import skills, rules and MCP servers from Claude Code, Cursor, Codex and others (`read_config_from`). When checked, **Knowledge, Playbooks and Secrets from a Devin account were not yet supported in the CLI.**
- **Devin Cloud (VM).** Managed Devins (parallel child sessions, each in its own VM), the Devin MCP (create, gather and message sessions), playbooks (becoming skills), knowledge, schedules, API. Cloud VMs cannot use the owner's GPU or local Blender, so they only suit code-only jobs (docs, tests, tooling).
Devin's docs say subagents "improve overall coding performance and reduce cost" (a vendor claim) and recommend keeping rules small and putting situational instructions in skills.

## Shortlist
Verdicts: adopt, trial, watch, reject. Licence and dates come from each repo page (checked 2026-12-02); "unverified" means I could not confirm it. "Works in Devin?" is yes (built in or via skill/CLI), via MCP, or no. Risk is about third-party code and permissions.

### Devin built-ins (no install)
| name | url | what it does | step it helps | works in Devin? | licence | Windows? | effort | risk | verdict |
|---|---|---|---|---|---|---|---|---|---|
| Devin CLI custom subagents | docs.devin.ai/cli/subagents | QA, reviewer and researcher workers with own prompt, tools and model | 6 visual QA, 7 git review, context isolation | yes | proprietary | yes | low | background subagents cannot prompt, so pre-approve tools | adopt |
| Devin CLI skills + AGENTS.md | docs.devin.ai/cli/extensibility/rules | small always-on rules; skills loaded only when relevant | all | yes | proprietary | yes | low | none | adopt |
| Devin CLI hooks | docs.devin.ai/cli/extensibility | shell or LLM prompts at lifecycle events (block artwork edits, run checks before "done") | 7 git, QA | yes | proprietary | yes | low | hook scripts run with your permissions | adopt |
| Devin CLI permissions | docs.devin.ai/cli/reference/permissions | deny beats ask beats allow; per-path and per-MCP-tool rules | all | yes | proprietary | yes | low | none | adopt |
| Devin MCP / managed Devins | docs.devin.ai/work-with-devin/devin-mcp | start and gather parallel cloud sessions | docs, tests only | via MCP (not verified from the CLI) | proprietary | n/a | medium | cloud VM cannot see local GPU or files | watch |

### Skill and workflow packs
| name | url | what it does | step | works in Devin? | licence | last update | Windows? | effort | risk | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| obra/superpowers | github.com/obra/superpowers | TDD, systematic debugging, plans, verification-before-completion, subagent-driven development skills | all coding steps | yes via Claude Code skill import (not tested) | MIT | 2026-11-28 | yes (markdown) | low | skills steer the agent and can run commands; read before enabling | adopt (subset) |
| addyosmani/agent-skills | github.com/addyosmani/agent-skills | spec, plan, build, test, review, ship engineering skills; looks like the public equivalent of an "agent-protocols" style pack (name match unverified) | 7 git, review | yes via import | MIT | 2026-11-24 | yes | low | same | trial |
| forrestchang/andrej-karpathy-skills | github.com/forrestchang/andrej-karpathy-skills | short Karpathy-style coding guidelines (surgical changes, simplicity, goal-driven) | all | yes (paste into AGENTS.md) | unverified | 2026-11-25 (catalog) | yes | very low | adopt |
| github/spec-kit | github.com/github/spec-kit | spec, plan, tasks flow before code | M1 rail scene, M2 | yes via CLI import or manual | MIT | 2026-12-01 | yes | medium (ceremony) | trial for M1 |
| affaan-m/ECC | github.com/affaan-m/ECC | very large harness: skills, hooks, rules, memory, security | all | partly (Claude Code oriented) | MIT | 2026-12-01 | unverified | high (broad hooks and rules) | watch; cherry-pick |
| NoobyGains/godmode | github.com/NoobyGains/godmode | 33 skills: grounding, cheapest-capable-model routing, cross-model review, completion gate | QA, review | unverified (lists Claude Code, Codex, Cursor, Gemini CLI, OpenCode; not Devin) | MIT | see repo | unverified | medium | watch; copy the completion-gate and grounding ideas |
| eyaltoledano/claude-task-master | github.com/eyaltoledano/claude-task-master | PRD to tracked tasks, MCP server | M1 to M3 planning | via MCP (needs a model key or Claude Code) | MIT + Commons Clause (you may sell products built with it, not Task Master itself) | 2026-12-02 | yes | medium (API keys, 36 tools about 21k tokens unless trimmed) | watch |
| SuperClaude-Org/SuperClaude_Framework | github.com/SuperClaude-Org/SuperClaude_Framework | command and persona overlay for Claude Code | none | no (Claude Code specific) | MIT | 2026-11-27 | unverified | medium | reject |
| BMAD-METHOD | github.com/bmad-code-org/BMAD-METHOD | full agile agent team method | none for a solo pipeline | via import (unverified) | other (check LICENSE) | 2026-12-02 | yes | medium (ceremony) | reject for now |
| ruvnet/ruflo (claude-flow) | github.com/ruvnet/ruflo | swarm harness | none | no | MIT | 2026-12-02 | unverified | high (complexity, large claims) | reject |
| ultracode-workflows and god-mode repos | see `workflows/deep-development-with-agent-orchestration.md` | Claude Code dynamic workflows and discipline skills | none | no for ultracode (Claude Code runtime) | varies | n/a | n/a | tokens, permissions | reject for Devin |

### MCP servers and Blender automation
| name | url | what it does | step | works in Devin? | licence | last update | Windows? | effort | risk | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| kajisho5/blender-skill | github.com/kajisho5/blender-skill | headless Blender: info, convert with round-trip verify, optimize, bake AO, render turntable, compare images with PSNR and SSIM, check GLB against budgets (three.js, iOS AR, Shopify-sized), batch with content-hash cache, validate USDZ structure; also an MCP server | 4, 5, 6 | yes (skill/CLI) or via MCP | MIT | v0.31.0, 75 commits (date unverified) | Blender found at usual OS install path; scripts call `python3`, which may be `py` or `python` on Windows | low (Blender 4.2+, Python 3.9+, stdlib only) | runs Blender scripts locally | adopt |
| ifBars/blender-agent-studio | github.com/ifBars/blender-agent-studio | Blender 5.2 skills plus local MCP: asset inspect, multiview evidence renders, reference overlay and camera fit from landmarks, topology diagnosis, and a `doctor` setup check | 4, 6 | via MCP (installers for Claude Code and Codex; Devin CLI can import Claude Code config) | MIT | 2026-11-29 | yes (finds Program Files installs) | medium (needs Bun 1.3.5+) | review unfamiliar Blender scripts | adopt for doctor and reference compare; trial the rest |
| glbforge/glbforge | github.com/glbforge/glbforge | versioned budget profiles, GLB and USD inspect and diff, SSIM-checked optimize, LOD chains, own USDZ writer, MCP with 28 tools | 5, 6 | via MCP | MIT | 2026-11-13 | unverified (Node and pnpm) | medium (build from source) | 3 stars, young; verify outputs with Khronos validator | trial |
| nirholas/blender-mcp | github.com/nirholas/blender-mcp | stateless headless Blender MCP: inspect, convert, optimize, render, run bpy | 4, 5 | via MCP | Apache-2.0 | 2026-11-10 | yes | low | `blender_run_python` runs arbitrary Python (set BLENDER_MCP_ALLOW_PYTHON=0 to remove); 5 stars | watch |
| ellmos-ai/ellmos-blender-use-mcp | github.com/ellmos-ai/ellmos-blender-use-mcp | headless FBX reimport and four-view visual verification | 5, 6 | via MCP | MIT | 2026-11-26 | yes | low | 2 stars; FBX focused | watch |
| ahujasid/blender-mcp | github.com/ahujasid/blender-mcp | live link to a running Blender GUI | interactive debugging only | via MCP | MIT | 2026-11-25 (catalog) | yes | low | GUI-bound, not for batch | trial (debug only) |
| microsoft/playwright-mcp | github.com/microsoft/playwright-mcp | browser control and screenshots | 6 | via MCP | Apache-2.0 | 2026-12-01 | yes | low | browser can reach any URL | adopt |
| Playwright test (`toHaveScreenshot`) | github.com/microsoft/playwright | deterministic screenshot tests for the model-viewer page | 6 | yes (script) | Apache-2.0 | catalog | yes | low | none | adopt |
| DmitriyGolub/threejs-devtools-mcp | github.com/DmitriyGolub/threejs-devtools-mcp | inspect and tune live Three.js scenes, capture frames | M1 rail scene | via MCP | MIT | 2026-10-14 | unverified | low (npx; needs the browser tab open) | works with Three.js and React Three Fiber; not verified with `<model-viewer>` | trial for M1 |
| ChromeDevTools/chrome-devtools-mcp | github.com/ChromeDevTools/chrome-devtools-mcp | DevTools, performance and network for agents | 6, M1 | via MCP | Apache-2.0 | 2026-12-02 | yes | low | none | watch |
| github/github-mcp-server | github.com/github/github-mcp-server | GitHub API tools | 7 | via MCP | MIT | 2026-12-02 | yes | low | token in config: use the gitignored `mcp_config.local.json` | watch (the `gh` CLI covers PRs) |
| modelcontextprotocol/servers (filesystem, git) | github.com/modelcontextprotocol/servers | reference servers | none | via MCP | other | 2026-11-30 | yes | low | duplicates Devin's native file and git tools | reject |

### 3D, image and colour QA tools
| name | url | what it does | step | works in Devin? | licence | last update | Windows? | effort | risk | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gltf-transform | github.com/donmccurdy/glTF-Transform | optimize and inspect GLB (already 4.5.1) | 5 | yes (CLI) | MIT | 2026-11-30 | yes | have | none | adopt |
| gltfpack / meshoptimizer | github.com/zeux/meshoptimizer | mesh and texture compression, LODs | 5 | yes (CLI) | MIT | 2026-12-02 | yes | low | meshopt-compressed GLB cannot be re-imported into Blender | adopt |
| glTF-Validator | github.com/KhronosGroup/glTF-Validator | official GLB validation | 5 | yes | Apache-2.0 | 2026-11-24 | yes | have | none | adopt |
| KTX-Software | github.com/KhronosGroup/KTX-Software | KTX2 texture compression | 5 if budget needs | yes (CLI) | other (Apache-2.0 plus mixed; check) | 2026-11-17 | yes | medium | none | watch |
| glTF-Sample-Viewer | github.com/KhronosGroup/glTF-Sample-Viewer | Khronos reference PBR viewer | 6 | yes (browser) | Apache-2.0 | 2026-12-01 | yes | low | none | trial (cross-check model-viewer) |
| OpenUSD (usd-core) | github.com/PixarAnimationStudios/OpenUSD | read and validate USDZ in Python | 6 | yes | other (modified Apache-2.0; check) | 2026-11-25 | unverified (check the PyPI wheel for your Python) | medium | none | trial |
| OpenCV | github.com/opencv/opencv | align render to mockup, measure landmark offsets | 6 | yes (Python) | Apache-2.0 | 2026-12-02 | yes | low | none | adopt |
| scikit-image | github.com/scikit-image/scikit-image | SSIM | 6 | yes | BSD-3-Clause | 2026-12-01 | yes | low | none | adopt |
| colour-science/colour | github.com/colour-science/colour | ΔE 2000 and colour conversions | 6 | yes | BSD-3-Clause | 2026-11-30 | yes | low | none | adopt |
| pixelmatch | github.com/mapbox/pixelmatch | pixel diff for screenshots | 6 | yes | ISC | 2026-11-24 | yes | low | none | adopt |
| odiff | github.com/dmtrKovalenko/odiff | very fast image diff | 6 | yes | MIT | 2026-12-02 | unverified | low | none | watch |
| ImageMagick | github.com/ImageMagick/ImageMagick | `magick compare` metrics and conversions | 6 | yes | ImageMagick licence (permissive; check) | 2026-12-02 | yes | medium (big install) | none | watch |
| ffmpeg | github.com/FFmpeg/FFmpeg | turntable videos | 6 | yes | LGPL or GPL depending on build | catalog | yes | have | check build licence | adopt |

### Pipeline, caching and Windows
| name | url | what it does | works in Devin? | licence | last update | Windows? | effort | verdict |
|---|---|---|---|---|---|---|---|---|
| go-task/task | github.com/go-task/task | Taskfile runner that skips unchanged steps using checksums of sources and outputs; built-in shell, no make or bash needed | yes (CLI) | MIT | 2026-12-02 | yes | low | adopt |
| casey/just | github.com/casey/just | readable command runner | yes | CC0 | 2026-11-15 | yes (configure a shell) | low | trial (no built-in caching) |
| google/zx | github.com/google/zx | shell-style scripts in JavaScript | yes | Apache-2.0 | 2026-11-05 | yes | low | trial |
| astral-sh/uv | github.com/astral-sh/uv | pinned Python environments without system-Python trouble | yes | Apache-2.0 or MIT | 2026-12-02 | yes | low | adopt |
| DVC, Snakemake | not checked in depth | data and workflow engines | unverified | unverified | unverified | unverified | high | reject: heavier than Task's checksum caching for this size |

## Considered and rejected
SuperClaude (Claude Code specific, heavy overlay); BMAD-METHOD (team-method ceremony a solo pipeline does not need; licence flagged "other"); claude-flow/ruflo (swarm complexity and large claims, not needed); ultracode-workflows and other ultracode or god-mode repos (Claude Code runtime features, not available in Devin; many repos named "godmode" are unrelated console and Android tools); modelcontextprotocol filesystem and git servers (Devin has native tools); BackstopJS (CSS page regression, wrong shape); reg-suit (needs a hosted snapshot store); lost-pixel (archived April 2026); looks-same (no commits since August 2025); DVC and Snakemake (more machinery than needed); Devin managed Devins for GPU or Blender steps (cloud VMs cannot reach the local GPU); FashionCraft (GUI-bound alpha, already evaluated); `nirholas/blender-mcp`, `ellmos-ai/ellmos-blender-use-mcp` as primaries (new, tiny, overlap with blender-skill and Agent Studio).

## Top 5 recommendations and the problem each solves
1. **Task (go-task) Taskfile with `sources` and `generates`, plus a `doctor` target.** Solves long serial runs (a finished, unchanged drape is skipped, so only changed stages rerun and runs can resume), scripts living on one disk (the Taskfile and scripts are committed under `tools/studio3d/`), and Windows path trouble (no make or bash shim; keep the repo in a path without `&`, or call `node` directly rather than `.cmd` shims). A doctor check should verify Blender 5.2, Node, Python via uv, gltf-transform 4.5.1, the validator, Vulkan, disk space, path characters, git identity and branch before any run (Blender Agent Studio's `bun run doctor` is a model).
2. **blender-skill (and Agent Studio's reference tools) for headless checks.** Solves GUI-only steps and manual visual checking: headless render and turntable, bake, GLB budget checks, PSNR and SSIM compare, USDZ structure validation, batch with cache.
3. **Devin CLI subagents `qa-verifier` and `reviewer` plus a completion hook.** Solves the 150 vs 180 dpi miss and lost context: the reviewer re-derives units and sizes from the Printful spec instead of trusting the lead's assumption, and the verifier runs one command that must pass before "done".
4. **Python QA stack: OpenCV (landmark alignment), scikit-image (SSIM), colour-science (ΔE 2000), Playwright `toHaveScreenshot` or pixelmatch (model-viewer screenshots).** Solves manual checking with numbers: landmark offsets ≤ 1.5 cm, ΔE limits, visual regression.
5. **Superpowers (subset) plus a tiny Karpathy-style AGENTS.md with an "assumptions must be tested against the source of truth" rule.** Solves wrong assumptions and sprawling sessions: systematic debugging, plans, verification before completion, and a spec-assert test (for example panel pixels ÷ dpi × 2.54 must equal the Printful template size in cm). Devin's own docs advise small rules and skills for the rest.

## Proposed agent team for M0b (Devin CLI, local)
- **Lead Devin** (strongest model, plan mode first). Owns the branch, writes code, runs `task make-3d`, updates the pull request, never merges.
- **`qa-verifier` subagent** (`.devin/agents/qa-verifier.md`). Runs `task check`: measurements vs Printful, glTF-Validator, size budgets (4 MB, 1.5 MB, 300 KB), landmark offsets vs mockups (OpenCV), ΔE (colour-science), SSIM, USDZ structure, and writes the report card. Pre-approve its `Exec` rules (task, node, python, blender) because background subagents cannot ask; deny edits to artwork paths.
- **`reviewer` subagent** (a different model via `subagent_model` if available). Reads the diff before each push and checks the rules: no Shopify, Printful or theme changes, artwork untouched, commit author SacredRebel, no secrets, assumptions justified by source documents.
- **`researcher` subagent** (built-in explore). Reads docs and Printful specs, returns short notes so the lead's context stays small.
- **Colourways.** One drape serves all four colours because colour is a texture swap, not a new simulation. Run the cloth sim once (the Intel iGPU is the bottleneck, so do not run drapes in parallel); then bake and export the four colourways in parallel with `task -p` or background subagents writing to separate output folders.
- **Cloud Devin** is optional and code-only (docs, unit tests) through managed Devins; it cannot use the local GPU or Blender.
- **Hooks.** A "stop" check that refuses "done" unless the report card is green and fresh.

## Model and cost routing in Devin CLI
- Set the default in `%APPDATA%\devin\config.json` (`agent.model`), switch with `/model`, pin favourites (`pinned_models`, Alt+N), and set `agent.subagent_model` for subagents. By default a server-side router picks the subagent model; the general subagent follows the parent. Which models you can use depends on your plan (unverified for this account); Devin's docs list Claude Opus, GPT and Gemini families.
- Use the strong model for architecture, debugging and review. Make repeat asset runs deterministic scripts so they cost almost no model tokens; use a cheaper model only for log reading and small fixes.
- Do not run agent teams or loops without a stop condition and a time limit.

## Security notes
Skills, plugins, hooks and MCP servers run with Devin's permissions. Keep tokens only in gitignored local config files. Review third-party Blender scripts before running them. Prefer allow rules for named commands over bypass mode. All tools above are free; none is recommended that costs money. Non-commercial licences: none found among the adopted tools; Task Master's Commons Clause and the "other" licences flagged above should be read before use because the owner sells products.

## Ready-to-paste prompt for Devin
```
You are Devin on the LightBody Love 3D pipeline (milestone M0b). Before starting, read https://tools-skills.vercel.app/ROUTER.md, routing/topics/agent-team-for-devin-3d-pipeline.md, workflows/agent-team-for-devin-3d-pipeline.md and workflows/free-3d-garment-preview-to-shopify.md in https://github.com/SacredRebel/Tools-skills. Follow the reading protocol and give me a short TOOL PLAN first.

RULES (unchanged): no Shopify, Printful or theme changes. Never alter artwork. Commit as SacredRebel. Work on branch studio/m0-free-tee and update pull request #10. Do not merge. Stop for review. Never put secrets in files or chat.

INSTALL RULE: install nothing without asking me first. List each proposed install with its size and licence. Install nothing paid. Do not enable bypass permission mode.

TOOLS TO USE IN M0b (ask before installing each):
1. Task (go-task): create tools/studio3d/Taskfile.yml with `make-3d`, `check`, `doctor`, and `colourways` targets. Use `sources` and `generates` so unchanged stages (especially the cloth drape) are skipped and runs can resume. Commit everything under tools/studio3d/. Keep the repo in a path without "&" or call node directly instead of .cmd shims.
2. doctor: `task doctor` checks Blender 5.2, Node, Python via uv, gltf-transform 4.5.1, glTF-Validator, Vulkan, free disk, path characters, git identity, and branch. Fail loudly.
3. kajisho5/blender-skill (headless Blender: info, optimize, bake, turntable, image compare, budget checks, batch with cache). Use it for steps 4-6 where it fits; use ifBars/blender-agent-studio's reference-overlay and evidence tools for landmark comparison if I approve them.
4. QA numbers instead of eyeballing: OpenCV for landmark offsets (limit 1.5 cm), scikit-image SSIM, colour-science ΔE 2000, Playwright toHaveScreenshot or pixelmatch for model-viewer screenshots, Khronos glTF-Validator, and size budgets 4 MB / 1.5 MB / 300 KB. Put thresholds in one config file and write a report card per run.
5. Assumption tests: add a spec-assert test that panel pixels divided by dpi times 2.54 equals the Printful template size in cm (4200x5400 at 180 dpi), reading the sizes from the Printful source files, not from memory. Any assumption about units, dpi or sizes must be backed by such a test or a cited source.
6. Skills: use a small subset of obra/superpowers (systematic debugging, writing plans, verification before completion) and a short Karpathy-style AGENTS.md. Keep AGENTS.md small; put situational instructions in skills.

AGENT TEAM (Devin CLI subagents in .devin/agents/):
- Lead (you, strongest model, plan mode first): owns code, the branch and the pull request.
- qa-verifier subagent: runs `task check`, writes the report card, never edits artwork or product code. Pre-approve only the commands it needs.
- reviewer subagent (different model if available via subagent_model): before every push, reviews the diff against the rules above and challenges assumptions (units, dpi, sizes, colours) against source documents.
- researcher subagent (explore): reads docs and specs and returns short notes.
- Colourways: drape once; bake and export the four colourways in parallel (texture swaps only). Do not run cloth sims in parallel on the Intel GPU.
- Add a stop hook so you cannot say "done" unless the latest report card is green.

COST: use the strong model for architecture, debugging and review; make repeat asset runs deterministic scripts. No loops or agent teams without a stop condition and time limit.

Work in small steps, run `task doctor` first, and stop for owner review after the Taskfile and QA report card are working. Report what worked, what failed, and what you chose not to install.
```
