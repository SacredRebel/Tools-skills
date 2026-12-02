# Deep development: architecture, orchestration and token discipline

For the owner and agents planning large, structured software projects on a high Claude plan (or any strong coding-agent setup). Start from `routing/topics/deep-development-and-agent-orchestration.md` and `routing/topics/token-and-cost-management.md`. Every tool named is in `catalog/tools.json`. Nothing here was run end to end; try each piece on a small slice first.

## What "UltraCode" and "God Mode" actually are
- **ultracode** is a Claude Code setting (in the effort menu) that sets xhigh effort and lets Claude decide when to run a **dynamic workflow**: a script Claude writes that fans work out to tens or hundreds of parallel subagents and verifies results (Anthropic's announcement, in the catalog). Anthropic says it can use substantially more tokens than a normal session, so start on a scoped task. Repos around it: `hesreallyhim/ultracode-workflows` (shared workflow scripts, a workflow-authoring skill, a progress statusline), `YuanpingSong/ultracodex` and `just-every/plugin-ultracode` (Codex), `Suraj1235/open-dynamic-workflows`, `QuintinShaw/pi-dynamic-workflows`, plus the `OnlyTerp/ultracode-shim` and `pablonax/ultracode-skill` entries already in the catalog.
- **GodMode / god mode** repos are mostly *discipline skill packs*, not magic. `NoobyGains/godmode` (33 skills) questions the request, verifies against current docs, plans atomic tasks, builds test-first on the cheapest capable model, gets a second model family to review and demands proof before "done". `99xAgency/GodModeSkill` is a multi-model cross-review workflow. Many unrelated repos share the name (console file managers, Android tools); ignore them.

## The pipeline: vision to merged code
| Layer | Job | Catalog starting points |
|---|---|---|
| 1. Vision and architecture | Turn a big idea into a PRD, architecture and ADRs before code | `BMAD-METHOD` (analyst, PM, architect, dev roles), `github/spec-kit`, `Fission-AI/OpenSpec`, `intent-driven-template` (specs, ADRs, C4, Gherkin), `ProjectArchitect`, `agent-os`, `zhu1090093659/spec_driven_develop`, `Pimzino/spec-workflow-mcp` |
| 2. Guardrails | Keep agents consistent with the architecture | `GanyuanRan/Aegis` (baseline and drift checks), AGENTS.md and CLAUDE.md templates (`FerroxLabs/agents-md`, `claude-md-templates`), hooks (`disler/claude-code-hooks-mastery`, `karanb192/claude-code-hooks`), `trailofbits/skills-curated` |
| 3. Context and memory | Give agents the right context, no more | Context-engineering guides (Anthropic's post, `Agent-Skills-for-Context-Engineering`, `humanlayer/advanced-context-engineering-for-coding-agents`), repo maps (`Aider`, `RepoMapper`, `repomix`, `repo-context-mcp`, `codebase-memory-mcp`, `claude-context`, `semble`), handoffs (`Continuous-Claude-v3`) |
| 4. Delegation | Split work across agents safely | Subagents (`awesome-claude-code-subagents`), worktrees (Claude Code's `--worktree`, `parallel-code`, `openorchestrator`, `Archon`, `maw`, `isola` for per-worktree ports and databases), orchestration maps (`awesome-agent-orchestration`), dynamic workflows |
| 5. Long-running loops | Let an agent grind through a plan | Ralph loops (`open-ralph-wiggum`, `ralphex`, `continuous-claude`, `ralph-loop-quickstart`) with a hard budget, `anthropics/cwc-long-running-agents`, `zenith` |
| 6. Verification | Prove it works | Test-first skills (`superpowers`), cross-model review (`godmode`, `GodModeSkill`, `agent-council`), evals and security scanners (`promptfoo`, `agentshield`, `gitleaks`, `semgrep`) |
| 7. Observability and cost | See what agents do and spend | `ccusage`, `Claude-Code-Usage-Monitor`, status lines (`claude-code-usage-bar`, `ribbon`), `claude-code-hooks-multi-agent-observability`, `zoetrope`, `agent-monitor`, `TCalc` |

## Token and cost discipline (a responsible way to use a big plan)
1. **Measure first.** Install a usage monitor (`ccusage` or the Usage Monitor) and a status line before running big jobs. Check usage after each stage.
2. **Start small.** Run any workflow, team or loop on one scoped slice (one service, 10 files) before the whole repo. Anthropic recommends this for dynamic workflows.
3. **Budget every autonomous run.** Give loops and workflows a stop condition and a spend cap (`multi-agents --max-cost` style, loop iteration limits, workflow `budget`). `/workflows` shows per-agent token use and can stop a run.
4. **Pick the cheapest capable model per task.** Routine edits and test fixes on a smaller model; planning, architecture and review on the strongest. GodMode's routing skills formalize this.
5. **Agent teams are the most expensive mode.** Use them only when teammates must coordinate mid-work; otherwise subagents or separate worktrees.
6. **Keep context lean.** Short CLAUDE.md, repo maps instead of reading files, subagents for noisy searches, notes and handoff files outside the window, compact at natural breaks.
7. **Mind the prompt cache.** Long pauses can make resumed sessions much more expensive; see `cache-tax` and `claude-code-cache-fix`.
8. **Do not parallelize dependent work.** Parallel agents on overlapping files cost tokens twice and create merge conflicts; give each agent file ownership and use a conflict guard (`openorchestrator`).
9. **Review before merge.** A reviewer model family different from the author catches more; cap review rounds.

## Suggested stacks
- **Greenfield product:** BMAD or spec-kit for PRD and architecture, intent-driven-template for ADRs, AGENTS.md and hooks, `superpowers` or `godmode` for build discipline, ccusage for cost.
- **Large refactor or migration:** write the target architecture and acceptance tests first, then a dynamic workflow (start with one module), worktrees via `parallel-code` or `Archon`, cross-model review before merge.
- **Many parallel features:** worktree orchestrator (`parallel-code`, `openorchestrator`), `isola` for isolated services, subagent roles, Aegis drift checks.
- **Cost-conscious daily driver:** godmode routing, repo maps, usage status line, short context files, Ralph loop only with a cap.

## Cautions
- Skills, plugins, hooks and workflow scripts run with your permissions and can run shell commands; read them first and prefer a sandbox or a worktree.
- Dynamic workflows run in the background and cannot take input mid-run; split work into stages that each need sign-off.
- Autonomous loops can burn budget silently; always cap them.
- Never put keys or customer data in repos, specs or prompts. Commit often so any run can be reverted.
- Tool popularity is not quality: many are weeks old. Check licence, last commit and open issues.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/deep-development-and-agent-orchestration.md, routing/topics/token-and-cost-management.md and workflows/deep-development-with-agent-orchestration.md in https://github.com/SacredRebel/Tools-skills. I am about to build [project] on a high Claude plan and want structure and cost discipline. Give me a TOOL PLAN for: (1) vision to PRD, architecture and ADRs, (2) guardrails (AGENTS.md, hooks, drift checks), (3) context and memory setup, (4) delegation (subagents, worktrees, dynamic workflows) with file ownership, (5) verification and review, (6) usage monitoring and a token budget per stage. Include a "Considered and rejected" line. Start every autonomous run on a scoped slice with a stop condition and spend cap. Do not install plugins or hooks, or start autonomous loops, without my approval.
```
