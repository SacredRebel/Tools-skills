---
name: agentic-engineering-workflow
description: Build software with Claude Code using the senior-engineer workflow — negative-scope scaffolding, edited project memory, deny-listed secrets, plan mode for expensive decisions, independent security triage, skills for repeated process, and subagents for context isolation. Use when starting a new project with an AI coding agent, when hardening an agent-built codebase, or when an agentic workflow keeps producing circular fixes, scope creep, or context degradation.
---

# Agentic engineering workflow — build with Claude Code like a senior engineer

Extracted verbatim-backed method from JS Mastery, "Claude Code Full Course 2026" (2h13m, 2026-09-25, youtube.com/watch?v=u2QqWkMv3Lg). Full forensic evidence: `research-briefings/buildstack-youtube/01-claude-code-full-course-jsmastery/index.html`.

## When to use this skill

- Starting a new project that an AI coding agent will build or maintain.
- An agentic workflow shows any of: circular fix loops, one-shot mega-prompts, scope creep, repeated wrong assumptions, context filling up mid-task, secrets at risk, or unreviewed security posture.
- Hardening a codebase that was largely agent-written before it touches real users/data/payments.
- NOT for: trivial one-off scripts, single-file edits, or tasks where the approach is obvious (the doctrine itself says don't add ceremony for its own sake).

## Prerequisites

- Node.js ≥ 20.9 and a package manager; git.
- Claude Code installed (`claude --version` to verify) — subscription (Pro/Max) for interactive work, Console/API billing only for automation/CI (per-token interactive sessions add up fast).
- VS Code + the official Claude Code extension recommended (same sessions/settings as terminal).
- For the database path: a free Neon account (or any Postgres). For secrets generation: openssl (macOS/Linux built-in; on Windows use Git Bash or WSL).
- Environment note: the source course is macOS/zsh — shell piping and openssl commands assume a POSIX shell.

## Operating doctrine (read first — everything below is an instance of these)

1. **Don't one-shot.** Break work into small reviewable features: let the agent build one, review it, accept or undo, move to the next.
2. **The cheapest place to fix a wrong decision is in the plan, not after the code is written.**
3. **Instructions guide; permissions enforce.** CLAUDE.md is advice the model usually follows; deny rules are hard blocks.
4. **Context is a budget, not a box.** Degradation is continuous and starts long before the window is full (rule of thumb: real degradation from ~50k tokens on a 200k window). Every loaded line competes for attention.
5. **Let the problem create the reason to use the feature.** Don't enable every capability on day one.
6. **Two independent systems with you in the middle** for security: one system finds, another verifies, the human triages.

## Procedure

### 1. Scaffold with negative scope

Multi-line prompt (Shift+Enter for newlines in the input box):

```
Set up a new [framework] app in this folder using [exact stack list].

Only create the initial project structure, dependencies,
configuration, .env example, and minimal integrations.

Do not build [features], full auth flows, schemas, UI,
payments, or deployment.
```

Expected: a verification line (typecheck/build/lint clean) within minutes, and a minimal file tree. If the agent starts building features: interrupt with **Esc**, restate scope. Never let it run to completion on a wrong trajectory — interrupting is normal workflow.

### 2. Generate project memory, then EDIT it

Run `/init` inside Claude Code. Then:

- **Delete** anything trivially rediscoverable (package.json facts, obvious structure).
- **Add** what the code can't say: product intent, design personality, house rules.
- Write every rule as a testable imperative — "use two-space indentation", "run pnpm test before finishing the task", "use drizzle for all database access" — never "write high-quality code" or "keep it clean".
- **The removal test:** if removing the instruction would probably make the agent assume the wrong thing, keep it; otherwise cut.
- Size: well under 200 lines; 30–40 is better. Never treat 200 as a target.

Verify loading with `/context` (and `/context all` for the token breakdown). Memory levels: `~/.claude/CLAUDE.md` (personal, all projects) → root `CLAUDE.md`/`AGENTS.md` (project, commit it) → `CLAUDE.local.md` (private, gitignored). Overflow goes to path-scoped rule files in `.claude/rules/*.md`, not a fatter root file. Note: since Claude Code v2.1.277, `AGENTS.md` is read when no CLAUDE.md exists — useful for cross-agent repos.

### 3. Harden permissions BEFORE secrets exist

Create `.claude/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "Bash(pnpm build)", "Bash(pnpm test)", "Bash(pnpm typecheck)",
      "Bash(git status)", "Bash(git diff:*)"
    ],
    "ask": [
      "Bash(git push:*)"
    ],
    "deny": [
      "Read(.env)",
      "Read(.env.*)",
      "Edit(.env)",
      "Edit(.env.*)"
    ]
  }
}
```

Rule types: **allow** (no prompt), **ask** (stop for approval), **deny** (hard block). Precedence: deny → ask → allow — deny always wins. Then **adversarially test**: create a dummy `.env` and ask the agent to read it. Expected: refusal citing permission settings. Inspect anytime with `/permissions`. Choose rules per project: allow only boring-safe commands you understand; keep control points (push, deploy, anything touching shared state) on ask. Do not blanket-click "don't ask again".

The four permission modes (cycle with **Shift+Tab**): manual / edit-automatically / plan / auto. Auto is a reasonable daily driver once rules exist; it still asks sometimes — that's the safety review working, not a bug.

### 4. Build features in small reviewable loops

Each feature prompt carries: (a) a grounding reference, (b) constraints and non-goals, (c) a verification demand. Shape:

```
build the [single feature] using [what already exists in the project].
Take inspiration from [reference] for [specific qualities] — without copying
text, assets, or branding. Use [sample data source] where needed.
Make it responsive and verify the result when it's done.
```

After each feature, review with:

```
show me the important changes you made and explain anything that I
should review carefully
```

plus `git diff` in a second terminal as the independent view. Watch the agent's tool stream (read/glob/grep/edit/bash), not just its final summary — the tools tell you what it actually investigated.

### 5. Plan-mode every expensive decision

Trigger: database schemas, authentication, migrations, large refactors, anything crossing several subsystems. NOT for obvious small changes.

1. `/clear` first if switching topics (dead context is a cost), then `/plan` or Shift+Tab into plan mode.
2. Planning prompt shape — bounded scope + anti-scope + forced grounding + demanded artifact:

```
Inspect the current project and plan how to [the change].

For now, we only need [minimal scope].

Study how the existing code currently uses [the data/area] before
deciding [the design].

Keep this first version simple. Don't add [adjacent feature list].

Show us the structure, relationships, files that need to change,
migration approach, and how the existing code will start using it.
```

3. Answer the interactive questions deliberately — they surface decisions before they're frozen in migrations.
4. **Ctrl+G** opens the plan as a markdown document; spend 5–10 minutes editing it. A weak plan says "add database, update storefront"; a strong plan names actual files and why they change.
5. Intervene on over-scoping IN THE PLAN: if it proposes tables/services you don't need yet, reply "that's too much for where the application is right now — keep it to what we currently need." Seconds now vs. hours of undo later.
6. Approve — remembering **approval exits plan mode** into execution. If the build drifts mid-way, re-enter plan mode and re-plan rather than cleaning up after.
7. Skip plan mode for trivial changes; for genuinely vague problems ("build proper inventory management") plan mode is the wrong layer entirely — first scope what should exist, then architect the decision, THEN plan-mode the implementation.

### 6. Secrets and env files — including the classic failure

- Paste secrets into `.env.local` yourself. Never paste them into the chat.
- Generate secrets: `openssl rand -base64 32`.
- **The failure that bites everyone:** Next.js auto-loads `.env.local` at runtime, but a standalone migration/seed script (plain node/tsx) does NOT. Failure signature: `DATABASE_URL isn't reaching my shell` / `No database connection string was provided`. Fix: make the script load the right file (`import 'dotenv/config'` with the correct path, or `node --env-file=.env.local`), don't debug the connection string.
- Validate secret strength at startup: reject unset, known-default, under-32-chars, or repeated-filler secrets — fail closed. (This was a real medium-severity finding in the course's own build: an empty `BETTER_AUTH_SECRET` fell through to a publicly-known package default — exploitable to forged auth tokens and account takeover.)

### 7. Persist durable decisions

After any architectural decision lands:

```
update the CLAUDE.md with only the [area] conventions from this decision
that Claude should remember in future sessions
```

Keep it short; don't duplicate what the codebase already shows. After big ships, re-check the file describes the project as it is NOW — stale instructions are worse than none because they're confidently wrong. Sometimes the right edit is deleting a rule. Diagnostic: if the agent keeps making the same wrong assumption, your instructions are missing or wrong — fix the file, not the prompt.

### 8. Security review: independent scan → verify → triage

Before launch and after large additions:

1. Commit and push everything (the ask-rule on `git push` should fire — confirm it does).
2. Run an independent deep scan over committed code (CodeRabbit AI Deep Scan or equivalent — full-repo reasoning, not just diff review).
3. **Triage, don't panic-fix.** For each finding, highest severity first: is it real? is it relevant? does it need fixing now?
4. Verify before fixing — hand the finding to the agent with a no-modification constraint:

```
[finding text pasted here]

Investigate whether this is accurate for our current setup and explain
the risk in the context of this application first without modifying
anything yet.
```

The verification matters: in the source course the scanner's premise was wrong for the deployment — and reality was worse than reported. Only source-tracing revealed which.
5. Fix what matters now; consciously defer what doesn't with a written note and a reason. Never silently ignore a finding. Scope discipline applies to security too: don't bolt on a whole email-sender integration mid-lesson to close a low-severity enumeration finding.
6. Classic catches to check in any agent-built app: secret-strength validation at startup; HTML forms without a `method` attribute (default GET leaks form data into URLs, browser history, server logs); user enumeration via distinct auth error responses; authorization enforced per server action, not just hidden links — layouts do not run for action POSTs.

### 9. Encode repeated process into skills

When you notice the same checklist across successive prompts:

1. Create `.claude/skills/<name>/SKILL.md` (project-level, committed) or under `~/.claude/skills/` (all projects).
2. Frontmatter — the description is the TRIGGER, not documentation. Write what it does plus an explicit use-when:

```
---
name: build-ui
description: Build or update customer-facing ecommerce UI using the
  existing design system, components, product patterns and responsive
  conventions. Use when creating or significantly changing pages,
  sections or customer-facing components.
---

Build or update the following UI:

$ARGUMENTS

- inspect the current implementation and related components
- search for reusable components before creating new ones
- [the rest of your process as numbered steps]
```

3. `$ARGUMENTS` is filled with whatever follows the command — the skill carries the process, you supply the feature. Invoke `/build-ui <feature description>`.
4. The routing rule: project fact → CLAUDE.md; repeatable process → skill; one-time task → just ask. A weak description is the #1 reason skills don't auto-trigger.
5. For side-effecting operations (deploy, commit, publish) add `disable-model-invocation: true` — manual triggering only.
6. Large skills use progressive disclosure: thin SKILL.md pointing at reference files in the skill folder, loaded only when needed.
7. Iterate from real usage: add the missing rule when the agent errs, sharpen the verification step, fix descriptions that trigger at wrong times. Don't design the perfect skill on day one.
8. Third-party skills: `npx skills@latest add <owner/repo> -a claude-code` — but READ the SKILL.md and any scripts before installing; they can carry arbitrary commands. Unused installed skills still cost metadata attention — prune them.

### 10. Delegate wide research to parallel subagents

When investigation spans many areas, don't let the main conversation read everything — those reads stay in your working context. Delegate with output shape + no-implementation constraint:

```
Before building [the feature], investigate the existing application
using separate focused sub-agents. Have them independently inspect:

1. [area one]
2. [area two]
3. [area three — include "the safest minimal way" framing for risk areas]
…

Each subagent should return the current behavior, relevant files,
important constraints, and a recommended approach.

Do not implement anything yet. Combine their findings into one concise
summary when they're done.
```

Observed in the course: five investigations in parallel, 3 minutes wall-clock vs 15+ sequential. Use findings as plan-mode input. Built-in agent types: **explore** (read-only investigation), **plan** (research during planning), **general-purpose**. CRITICAL ANTI-PATTERN: do not persona-roleplay subagents ("senior staff engineer", "elite security architect") — the model gains no knowledge from a job title. Subagents are for **context isolation**: what work can happen separately that the main conversation doesn't need to carry?

### 11. The ongoing hygiene loop

- `/clear` between unrelated tasks (the common case); `/compact` only when continuing the same work with less clutter.
- `/context` when unsure what's consuming the window.
- Interrupt with **Esc** whenever the trajectory is wrong.
- Keep CLAUDE.md honest after every ship — manually, or with a sync-style skill that reads recent commits and updates what changed.
- Re-run the deep scan as a regression gate after large feature additions.
- Session mechanics: `claude` interactive · `claude "task"` starts with a task · `claude -p "task"` one-shot print mode (pipe into it: `tail -n 200 app.log | claude -p "find anything unusual"`) · `claude -c` continue · `claude -r` resume picker · `/model` switch by task shape (fast model for small fixes, strong reasoning for architecture/cross-system work) · Ctrl+C twice exits.

## Failure modes and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Migration/seed script can't see env vars though they're in `.env.local` | standalone scripts don't auto-load Next.js env files | `dotenv/config` import or `--env-file` flag pointing at the right file |
| Agent reads a secret file despite being told not to | instructions in CLAUDE.md are guidance, not enforcement | deny rules in `.claude/settings.json` — test adversarially |
| Agent quality degrades mid-session, circular fixes | context rot — continuous degradation well before the window fills | `/clear` between tasks, `/compact` within a task, subagents for wide research |
| Plan mode produces over-scoped architecture | no anti-scope in the prompt | bound scope explicitly ("only X, don't add Y"); intervene in the plan document, not the code |
| Skill never triggers | weak description — the description IS the trigger mechanism | rewrite with explicit use-when clause; iterate from usage |
| Same wrong assumption every session | missing/stale/wrong CLAUDE.md entries | fix the file; stale instructions are worse than none |
| Security scan findings fixed blindly | no triage | verify accuracy first without modifying, fix what's real and relevant, defer the rest in writing |
| "Add email service to close a low finding" — scope creep | fixing everything the moment it appears | defer consciously with a note; match fix scope to project stage |
| Auth secret accepted but weak/empty | missing startup validation | validate at boot: unset/default/<32 chars/filler all rejected; `openssl rand -base64 32` |
| Subscriber emails in URLs/logs | form scaffolded without `method` attribute | methodless HTML forms default to GET — audit every form |
| Hidden admin link treated as authorization | UX hint mistaken for enforcement | authorize per server action; layouts don't run for action POSTs |

## Mistakes to avoid (instructor-emphasized)

1. Accepting `/init` output without editing.
2. Memorizing tool versions/commands instead of task-shaped judgment — the UI and model names change fast; verify current docs before scripting around them.
3. Clicking "don't ask again" on everything — you're removing the boring prompts, not all control.
4. Collecting skills/plugins — each costs attention; third-party ones can carry scripts.
5. Copying a reference site's assets instead of its principles (legal and design failure both).
6. Assuming "runs locally" means "stays local" — file contents are sent to the model API for reasoning.
7. Paying per-token API billing for heavy interactive learning sessions.
8. Role-play personas for subagents — delegate for context isolation only.
9. Using every feature because you learned it — the closing doctrine: good context, small tasks, review, encode repetition, subagents for separable work, expand freedom gradually.

## Blueprint — how we apply this (Sacred-Rebel six areas)

- **3D concept houses + floor plans:** skills architecture = the villa recipe system model (SKILL.md-style artifacts with trigger descriptions + `$ARGUMENTS`); progressive disclosure for the 21 interior keywords / render-technique references; plan mode for expensive structural generation decisions.
- **3D product shop (dropshipped European materials):** direct transfer — stock as quantity+derived state; one mapper between DB and UI; webhook-only fulfillment with `checkout_session_id UNIQUE` idempotency; the security baseline verbatim; build-ui skill pattern for page consistency.
- **Estimates from house plans:** the parallel-subagent fan-out as multi-trade takeoff architecture — one investigator per division returning fixed-shape quantities/constraints/assumptions; triage doctrine for estimate review.
- **Investor numbers:** verify-before-trusting loop for AI-produced financials; deny-edit rules on vetted assumption cells.
- **Cross-cutting:** CLAUDE.md discipline, env deny rules in every repo (EcoVillage-map holds API keys), plan-before-expensive, small reviewable loops. The free nine-skill chain (scope→audit→architect→develop→check→test→document→sync, /debug anytime — `npx skills@latest add jsmastery-pro/skills -a claude-code`) is worth trialing on one real project.
- **LA lot search/zoning:** no specific mapping beyond the generic operating discipline — noted honestly rather than forced.
