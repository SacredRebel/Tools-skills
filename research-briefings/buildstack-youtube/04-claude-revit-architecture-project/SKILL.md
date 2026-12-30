---
name: revit-agentic-bim-plan-set
description: Drive an AI-connected Autodesk Revit model from site/survey intake through BIM creation, planning-rule checks, hard-element workarounds, model cleanup, forensic QA and a client-facing plan set. Use when the user has a licensed Revit project, a site pack or planning brief, and wants Claude or another MCP client to model/audit/document it while preserving architect control, transaction safety, rollback evidence, compliance judgment and human visual QA.
---

# Revit agentic BIM plan set

Use an AI agent as a disciplined junior BIM operator inside Revit: it reads the brief, asks clarifying questions, models in small verifiable increments, tests risky operations in rollback sandboxes, checks the result in a fresh session, and produces a documented plan set. The architect remains responsible for design decisions, planning interpretation, visual quality and final issue.

This skill is extracted from renderdrop's video **“Claude Runs a Full ARCHITECTURE Project in REVIT”** and independently checked against the upstream `mcp-servers-for-revit` repository and Autodesk Revit API documentation.

## Non-negotiable trust boundary

The human architect/BIM lead owns:

1. Planning-rule interpretation and acceptance of deviations.
2. Design decisions that change massing, layout, structure, stairs, entrances, façades or materials.
3. Visual inspection of drawings, furniture, door swings, camera crops and presentation quality.
4. Final model audit, sheet review, export approval and client issue.
5. Any click in a Revit warning/error dialog. The agent cannot see every modal dialog and may not know why a run rolled back.

The agent may:

1. Read model, survey, room, family, schedule and warning data through controlled tools.
2. Propose clarifying questions and design options.
3. Create or modify BIM elements in small, named, reversible transactions.
4. Run rollback experiments in a copy/sandbox.
5. Generate compliance measurements, QA reports, sheet drafts, schedules and export-ready views.
6. Maintain a handover log, issue register and manual-action register.

Never let the agent silently guess ambiguous survey levels, boundary locations, planning-rule interpretations, family behavior or units. A confident wrong model is worse than no model.

## Security boundary before any installation

The exact bridge used in the video, `mcp-servers-for-revit`, is powerful and unsafe if exposed casually:

- `send_code_to_revit` compiles and executes arbitrary C# inside the Revit process.
- Source inspection of upstream `main` found the plugin hard-wiring port 8080 and listening with `new TcpListener(IPAddress.Any, 8080)`, while the TypeScript client connects to `localhost:8080`. In the inspected command path there is no authentication or TLS handshake.
- The README calls the bridge “WebSocket” architecturally, but the inspected implementation is raw TCP JSON-RPC.
- If `send_code_to_revit` or model-mutating commands are enabled and port 8080 is reachable, the bridge can become remote code execution/model-editing inside Revit.

Therefore:

1. Do not install or enable any Revit MCP bridge without the user's explicit permission.
2. Use a sacrificial copy of the model, never the only production file.
3. Bind/firewall the listener to localhost. If the bridge cannot be bound safely, block inbound port 8080 at the host firewall and verify with an external scan.
4. Enable only the commands needed. Treat `send_code_to_revit` as high risk.
5. Prefer an approval-gated bridge pattern such as `aec-model-bridge` for real client work, but do not treat it as an audited safe drop-in: its own README currently marks the project pre-release and writes/rollback/recovery plus Revit 2025–2027 as not verified live. It still has escape hatches (`revit_invoke_method`, `revit_execute_python`), so approval discipline remains necessary.
6. Never run client-confidential models through unreviewed plug-ins, SaaS or prompts.

## Inputs required

Minimum inputs:

- Windows workstation with a licensed Autodesk Revit version supported by the chosen bridge. The video used Revit 2026.
- Claude Code or another MCP-capable client. The video used Claude Code with Claude Opus 5.5; results are model/version-specific.
- Node.js 18+ if using the upstream TypeScript MCP server.
- A disposable Revit project/template with required families and titleblocks.
- Site pack: survey points/topography, parcel boundary, street, neighboring masses, north/reference data and units.
- Planning brief: zoning/setback/height/coverage rules in text or machine-readable form.
- Design brief: target use, levels, apartment/room schedule, structural/grid assumptions, material and presentation expectations.
- Named human reviewer and a manual-action log.

Useful optional inputs:

- Reference plan set or office graphic standards.
- Approved family library and view templates.
- Room data sheet, key-figure table requirements and schedule formatting rules.
- IFC export requirements or downstream quantity-takeoff requirements.
- A written definition of what counts as a manual action.

## Outputs required

Produce these artifacts in the project folder, not only inside chat:

1. `00-operating-contract.md` — rules, permissions, attempt limit, decision boundary.
2. `01-clarifications.md` — unanswered/answered ambiguity questions.
3. `02-planning-precheck.md` — constraints, calculations, uncertainties and conflicts.
4. `03-build-log.md` — timestamped actions, transactions, warnings, rollback events.
5. `04-handover.md` — model state, next actions, open risks, exact file path/version.
6. `05-blind-compliance-check.md` — fresh-session independent measurements and uncertainties.
7. `06-cleanup-inventory.md` — sheets, views, templates, families, unused elements, protection list.
8. `07-design-options.md` — options, numerical compliance, visual evidence, architect decision.
9. `08-model-qa-xray.md` — findings, false positives, fixes, known deviations.
10. `09-sheet-production-log.md` — sheets, small-call batches, style rounds, export status.
11. `10-manual-actions.csv` — every action the human did because code/API could not.
12. `11-final-plan-set.pdf` plus exported sheet/check files.
13. `12-closeout-summary.md` — capabilities, failures, residual risks, manual count, sign-off.

Manual-action schema:

```csv
action_id,timestamp,action,reason_code,api_or_tool_limit,time_spent,could_be_automated,notes
```

Use `reason_code` values such as `save`, `open_view`, `dialog_click`, `crop`, `lighting`, `schedule_row`, `legend_component`, `property_line`, `visual_judgment`, `other_explained`.

## Exact installation and connection facts verified upstream

The video used `mcp-servers-for-revit`: <https://github.com/mcp-servers-for-revit/mcp-servers-for-revit>. At extraction the exact catalog entry was `mcp-servers-for-revit-sparx-fork` and the latest npm/release version was `1.0.0` published 2026-02-26.

Upstream requirements: Node.js 18+ and Revit 2020–2026.

Release installation summary from the upstream README, plus the listener step verified in source/user evidence:

1. Download the ZIP matching the Revit version from Releases.
2. Copy its contents to `%AppData%\Autodesk\Revit\Addins\<your Revit version>\` so the folder contains `mcp-servers-for-revit.addin` and `revit_mcp_plugin/`.
3. Register the MCP server in the AI client.
4. Start Revit and choose **Always Load** if Windows/Revit asks about the unknown add-in.
5. Open the plugin **Settings**, enable only required commands, click **Save**.
6. Toggle **Revit MCP Switch**. The README quick-start omits this step, but source inspection shows it displays `Open Server` when the listener starts and `Close Server` when stopped, and user issue evidence shows the listener must be opened.

Claude Code registration command, verbatim from upstream README:

```powershell
claude mcp add mcp-server-for-revit -- cmd /c npx -y mcp-server-for-revit
```

Claude Desktop configuration fragment:

```json
{
  "mcpServers": {
    "mcp-server-for-revit": {
      "command": "cmd",
      "args": ["/c", "npx", "-y", "mcp-server-for-revit"]
    }
  }
}
```

Package-name warning: use the exact package `mcp-server-for-revit` for this repository. GitHub issue evidence shows similarly named packages (`@sparx-fire/revit-mcp`, `revit-mcp`) caused confusion. Do not mix instructions across forks.

## Critical version split: transaction ownership

Autodesk rule: only one Revit transaction can be open at a time; nested transactions are not allowed.

The video says the MCP connection always keeps a transaction open. Independent verification gives the precise version split:

- Release/npm `v1.0.0` (`1a52de93d9f4565f94d0d1541186c9cf18f3648f`) has **no** `transactionMode`; `send_code_to_revit` always wraps the whole dynamic snippet in one top-level transaction.
- Current `main` after PR #10 (`86cf7057785f2423fc0d0892c9a5d9c93deb1aa3`, merged 2026-04-05) adds optional `transactionMode`:
  - `auto` — default; preserve outer transaction.
  - `none` — skip the outer transaction so user code manages transactions.
- At extraction, npm latest was still `1.0.0`; do not assume a normal npx installation exposes `transactionMode` merely because `main` documents it.

Before relying on dynamic code, inspect the exposed tool schema in the MCP client. If `transactionMode` is absent, assume **always-auto**.

Dynamic execution ceilings verified in current source:

- `ExecuteCodeCommand` waits up to 60 seconds for dynamic code completion.
- The TypeScript socket client has a separate 120-second command timeout.
- The video does not establish which ceiling caused its sheet-generation timeout; the verified lesson is to split large sheet operations into small committed calls.

## Operating contract to give the agent

The video's exact full prompts are gated in the creator's Discord and are **not publicly verified**. Do not represent the following as verbatim. It is a reconstructed operating contract based on what the video shows:

```text
You are operating Autodesk Revit through the approved MCP connection. Read the site pack, survey and planning brief before modelling.

Rules:
1. Ask before guessing. If survey levels, boundaries, units, grid references, wall location lines, slab types, family behavior or planning-rule interpretation affect geometry/compliance, ask a specific question first.
2. Two attempts per step. After the second failure, stop and explain the failure, evidence and options. Do not keep retrying silently.
3. Work in small reversible increments. Prefer one transaction or one explicitly bounded transaction group per element/batch. Never let one modal dialog roll back an entire multi-element run.
4. Test uncertain families or risky operations in a rollback sandbox before using them in the project model.
5. Design decisions belong to the architect. Present consequences and options; do not silently change massing, entrances, wall thicknesses, stairs, roof form, façade or materials.
6. Maintain a build log, warnings log, open questions, handover file and manual-action register.
7. When context or complexity grows, write a complete handover before continuing in a fresh session.
8. Verify numerically and visually. A zero-clash report or successful API response is not proof the drawing is right.
```

Exact visible clarification example from the video, safe to quote as evidence of the desired behavior:

```text
The street on S1 is footway 2.50 m (y 0 to 2.5) plus carriageway 6.50 m (y 2.5 to 9.0), but survey points only reach y = 5. How should the street be modelled?
```

Exact visible stop-report example:

```text
Step P1 failed. Both attempts are used up, so I've stopped and haven't tried anything else.
```

Partial visible presentation-style prompt fragment — incomplete because storyboard text is not fully legible:

```text
The perspectives work, but they don't look like an office presentation yet. Rework them in a calm study style, like a client comparison sheet:

[partially legible requirements] presentation view template; soft shadows; sun 225°/35°; light neutral background if the API allows it; ground flat light grey instead of grass; neighbouring buildings light grey; trees hidden; white plaster/frames; glass slightly blue.
```

## Procedure

### 1. Isolate the job and define “manual”

1. Copy the Revit project and all support files into a working folder.
2. Confirm the model is sacrificial and recoverable.
3. Write the manual-action definition before starting. In the video, the description says “By hand” counted only steps that could not be done through code. Your project may choose a stricter definition, but write it down.
4. Start `10-manual-actions.csv` before the first agent run.
5. Record bridge name, repository URL, commit/version, npm package version, Revit version, model name and Claude/model version in `00-operating-contract.md`.

Expected output: reproducible test bench and a clean audit trail.

### 2. Connect the bridge with least privilege

1. Ask the user before installing anything.
2. Install/copy only the approved add-in version and register the exact MCP package.
3. In plugin Settings, enable read/query commands first. Enable mutation commands only when needed. Enable `send_code_to_revit` only if dynamic execution is unavoidable.
4. Toggle **Revit MCP Switch** and verify with a harmless command such as `say_hello` or current-view info.
5. Confirm firewall/localhost exposure. Do not continue if the listener is reachable from other machines.
6. Inspect whether `send_code_to_revit` exposes `transactionMode`; record the answer.

Expected output: connection established, command surface known, security posture written down.

Failure check: if Claude says it cannot connect even though the MCP server appears running, verify exact package name, Node/npx path, Revit project open, plugin listener state, port 8080 and antivirus/firewall interference. GitHub issue #1 documents exactly this class of failure.

### 3. Establish the operating contract and ingest the brief

1. Give the agent the reconstructed operating contract above.
2. Provide the survey, site plan, planning brief and design brief as files, not only chat prose.
3. Require a machine-readable extraction of constraints: units, coordinate origin, boundary, street, neighbors, height/coverage/setback rules and uncertainty fields.
4. Require the agent to ask clarifying questions before modelling.

Expected output: `01-clarifications.md` and `02-planning-precheck.md` before geometry.

Video example behavior: Claude asked which ground level neighbor heights were measured from because the survey did not reach under neighboring houses, and how to model a street when survey points stopped halfway across it [00:01:19–00:01:38].

### 4. Model existing site in small transactions

1. Model terrain, boundary, street, neighboring masses and reference levels.
2. Use one transaction per element or small bounded batches. Do not wrap the entire site build in a single transaction.
3. Watch Revit for modal dialogs. If a warning appears, do not click Cancel reflexively; export/photograph the message, assess whether it can be resolved, and record the click.
4. Validate at least one known survey point manually against the model.

Video evidence: a terrain slab initially reached only 1 m down while ground dropped to −2.1 m; two attempts failed, a hint (“a deeper base or a thicker type”) fixed it, then a warning click rolled the run back. The creator changed the approach to **one transaction per element**, after which the run survived and a hand-checked point read −2.10 [00:01:50–00:02:46].

Expected output: existing-site model plus at least one surveyed elevation verified.

### 5. Run a planning precheck before building

1. Parse zoning/planning rules into exact formulas and interpretation choices.
2. Compute site coverage, height, boundary distances and setback strips.
3. Mark every ambiguity explicitly. Do not hide interpretation inside code.
4. Stop before shell construction if the brief conflicts with itself or the requested building envelope.

Video rule example: each wall casts a ground strip `0.4 × wall height`; the strip must remain on the plot. East wall distance was 3.90 m, while the initial height interpretation required about 4.41 m. Claude flagged this before building even though it was not explicitly asked to check planning rules [00:03:05–00:03:36].

Expected output: conflict report with numerical pass/fail and interpretation notes. Architect decides whether to build as drawn, redesign or seek clarification.

### 6. Build shell with orientation and area checks

1. Ask grid/wall location-line questions before modelling: face or centerline; where grid intersections sit; which slab type/level each floor belongs to.
2. Create grid, levels, exterior walls and floors in small batches.
3. After creation, inspect wall orientation, joins, room closure and computed floor area.
4. Make the agent report self-detected errors before the human asks.

Video evidence: upper-floor walls initially faced inward; Claude reported “all six walls have their outside facing in,” flipped and checked them. Floor area was calculated as 246.16 m² and the creator verified it [00:03:41–00:04:05].

### 7. Test uncertain family behavior in a rollback sandbox

1. When a door/window/family fails, do not brute-force the project model.
2. Create a rollback test matrix varying one parameter at a time: wall thickness, family type, frame width, host, level, orientation.
3. Record which combination fails and which passes.
4. Present design consequences to the architect.

Video evidence: the same door entered a 200 mm wall but failed in a 100 mm wall even with a thinner frame; exact family cause remained unknown. The architect chose a 125 mm stud wall, not Claude [00:04:24–00:05:03].

Expected output: family-behavior note and architect decision.

### 8. Use fresh-session handovers before context exhaustion

1. At roughly 70–90% context use or before a major new phase, require a handover.
2. Handover must include file path, saved version, completed element counts, warnings, known workarounds, open questions, exact next step and validation commands.
3. Save the model. If the API cannot save, the human saves and logs it.
4. Start a fresh session and require it to read the handover, inspect the model, and restate state before acting.

Video evidence: at 90% context the creator started a fresh session; it read a handover from its own log. First floor completed on first attempt: 22 walls, 17 doors, 14 windows, 19 rooms, zero warnings [00:05:18–00:05:48].

### 9. Treat stairs, edit scopes and view switching as transaction-boundary operations

1. Do stair design math first: risers, treads, headroom, landings, openings, entrance conflicts.
2. Check whether the operation uses `StairsEditScope` or requires no active transaction.
3. If the tool schema supports it, test `transactionMode: "none"` in a sacrificial model. If it does not, do not pretend the release supports it.
4. If a custom workaround is needed, implement it as an explicit idle/external-event path reviewed by a developer. Do not hide it in arbitrary generated code.
5. Validate riser count, tread size, railings, floor opening area and headroom manually/numerically.

Video evidence: 18 risers × 167 mm and 280 mm treads; Claude found the landing blocked the street entrance and suggested moving the entrance to the garden side. Stair creation failed because the connection's transaction was open. The workaround waited for Revit to be idle outside the connection transaction; after two compile errors that never reached Revit, it built a three-floor stair with railings and a 14.18 m² floor opening on the first attempt [00:05:53–00:07:05].

Autodesk verification: `StairsEditScope` can only start when no transaction is active and therefore does not work in automatic transaction mode.

View switching is separate: `UIDocument.ActiveView` cannot be set while a transaction is open. Have the agent prepare/identify the view, then either change view outside a transaction through a reviewed implementation or ask the human to open it and log the manual action.

### 10. Build curved/curtain-wall elements through option experiments

1. State the geometric requirement and affected rooms/floors.
2. Test alternative constructions in the model using rollback: embedding/curtain system, wall openings, separate panels/mullions, adaptive families, massing or sweeps as appropriate.
3. Choose the option that preserves host behavior, room closure, schedules and later edits — not merely the first geometry that appears.
4. Measure design cost, not only success.

Video evidence: curved corner radius 3 m; first attempt placed four windows in the curve, rebuilt both floors to follow it and kept every room closed, while the studio shrank from 45.06 to 43.5 m². For the curtain wall, one dialog produced four “can't keep elements joined” errors; Cancel rolled back cleanly. Claude then rollback-tested options: embedding glass cut nothing, wall openings worked. Second attempt produced 24 panels and 58 mullions up to +10.6 [00:07:06–00:08:07].

### 11. Run a fresh-session blind compliance check

1. Start a brand-new session with no build memory/log.
2. Provide only the site pack, planning brief and model.
3. Ask for compliance measurements, uncertainties and a drawn/overlayed pass/fail site plan.
4. Compare against the architect's independent solution.
5. Require the agent to state interpretation choices and alternative readings.

Video evidence: in about three minutes the fresh session found the same failing east facade. Coverage 24.6% and height 10.85 m matched the creator's solution exactly. Shortfall differed: Claude 0.66 m versus creator 0.52 m because Claude measured to the top of roof surface rather than top of wall — a stricter reading. Under the softer reading it still failed. It listed six uncertain points and drew red/gray setback areas [00:08:51–00:10:10].

Required output table:

```csv
rule,measured_value,required_value,pass_fail,margin,interpretation,uncertainty,source
```

### 12. Clean the model with an inventory and protection list

1. Inventory before deletion: sheets, views, view templates, filters, schedules, scope boxes, families, unused elements, warnings, naming errors.
2. Propose deletion groups in small batches.
3. Maintain a protection list: anything uncertain, needed for future sheets, or design-relevant.
4. Delete/purge in small groups and re-check warnings after each.
5. Report what was kept and why.

Video evidence: inventory included 22 template sheets, 330 families and 1,287 unused elements. Cleanup reduced 330 families to 219. The report also surfaced two overlapping partitions and bathroom/hall sharing the same room — two planted mistakes found incidentally [00:10:38–00:11:35].

### 13. Generate design options with engineering margins

1. Ask for distinct options, not cosmetic variants.
2. For each option calculate compliance margin, area/yield cost, construction consequence and visual effect.
3. Reject options that technically pass by tiny tolerance unless the architect explicitly accepts the risk.
4. Use side-by-side sheet comparisons and visual checks, not just numbers.

Video evidence: Option A pulled the top floor back 2 m and gained a terrace; Option B hipped the east end of the roof; Option C pulled back 1 m and built over the side wing. Claude discarded its first Option B because it passed by only 1 cm: “1 cm is not a solution, it's a future problem” [00:11:40–00:12:19].

### 14. Produce drawings in separated layers of truth

Maintain at least three separate output types:

1. Marketing/color plans — client-facing rooms, furniture, key figures.
2. Furnished plans — layout validation and furniture coordination.
3. Technical/dimensioned plans — builder-facing dimensions, spot elevations, structural information.

Video evidence: furnished and technical plans stayed separate “like in an office”; furniture is for the client, dimensions for the builder [00:14:32–00:14:41].

When producing color plans, read room areas and names first. In the video this exposed the hidden bathroom/hall boundary error: bathroom 16.66 m² and hall 0 m²; after fixing the wall, values became 5.91 and 10.69 m² [00:12:59–00:13:26].

### 15. Split sheet generation into small committed calls

1. Generate one sheet or one batch of related views at a time.
2. Commit successful pieces before starting the next.
3. If a style check fails, fix style first; do not keep adding content.
4. If a timeout occurs, halve the batch and persist intermediate state.
5. Record which elements required manual completion.

Video evidence: first color-plan version failed its own style check, the second timed out, and the third succeeded after Claude split work into small calls [00:13:28–00:13:38].

### 16. Run clash checks, then override them with human visual QA

Minimum clash set:

- door swings against doors/walls/furniture;
- required walkways (the video used 90 cm);
- furniture against furniture and walls;
- stair/headroom/landing conflicts where applicable.

Implementation warning: simple element bounding boxes can be wrong when rotation/transforms are ignored. In the video the first check produced 75 false clashes because footprints were not rotated; after correction it reported zero real clashes and moved a fridge away from a door [00:13:50–00:14:09].

Then perform visual QA anyway. The same zero-clash model had chairs facing away from tables and a kitchen represented only by a countertop. The video's lesson is exact: **“Numbers can pass while the drawing is wrong.”** [00:14:12–00:14:24]

### 17. Perform an X-ray forensic model check before issue

1. Create a transparent/gray X-ray view with failures highlighted red.
2. Check categories that numeric schedules miss: wrong element type, missing host, floating geometry, ground intersection, door conflicts, room leakage, facade orientation, visibility/graphic overrides, view-range problems, unconnected walls/floors.
3. Triage every finding as real, false positive, fixed, accepted deviation or needs architect decision.
4. Do not fix large interconnected deviations blindly if the fix drags roof/floor/facade with it; log accepted deviations.

Video evidence: 12 findings. Examples: floor slabs were foundation types (explaining why spot elevations had nothing to click); the building floated with ground up to 1.33 m lower than walls; the entrance door was about a meter above ground with no steps; door 111 hit the apartment door — the third planted mistake. All three planted mistakes were found, two of them twice. Nine of the other ten findings were real; one was wrong because curved windows already faced outward. Claude flipped them, saw no change, flipped them back and said so [00:15:04–00:16:25].

### 18. Treat presentation as an iterative calibrated output

1. Define the desired visual in concrete terms: reference sheet, camera, crop, material palette, shadows, background, line/edge treatment, entourage, sheet hierarchy.
2. Generate a test image, measure/compare colors, adjust and repeat.
3. Do not accept default render/shaded output merely because geometry is correct.
4. Record manual API gaps such as exposure/ambient light/cropping.

Video evidence: first perspectives looked like a default render. The creator asked for a calm study style like a client comparison sheet. Shaded mode burned out in sun and lacked exposure control, so they used realistic mode with flat untextured materials. Ambient light and shadows existed only in the interface and were set by hand. Claude calibrated test images toward one warm off-white. The image crop was wrong three times; the creator cropped the street view manually [00:17:47–00:18:55].

### 19. Final plan-set closeout

Before export, require:

1. Helper-view cleanup.
2. Sheet index on cover.
3. Last check of every sheet.
4. Final small-fix log.
5. Export format/page count verification.
6. Summary of what could not be done through the API.
7. Manual-action count and categorized list.
8. Architect sign-off.

Video final set: 16 pages, A3 format; site plan with conflict in red; furnished and dimensioned floor plans; sections, elevations, street comparison, schedule, three top-floor options, perspectives. Claude found eight more small things in the final pass and fixed most. Final manual count: 15 in about 8.5 hours of recording [00:18:58–00:19:48].

Video API/manual limitation list: save, switch views, shadows, ambient light, blank rows, property lines; stair only through workaround. Important correction: Autodesk exposed a Property Line API in Revit 2027, so that limitation is Revit-2026-specific and version-dependent.

## Failure modes and fixes

| Failure mode | Symptom | Fix |
|---|---|---|
| Modal dialog rollback | Clicking Cancel makes many created elements vanish | Use one transaction/small batch per element; export dialog text; resolve warnings instead of cancelling; save before risky operations |
| Nested transaction | `Starting a new transaction is not permitted` | Do not start `Transaction` inside auto-wrapped dynamic code; use `SubTransaction` only inside the outer transaction, or use verified `transactionMode:"none"`/custom command architecture |
| Active view cannot change | View exists but cannot become active | Change view outside a transaction through reviewed implementation or ask human; log manual action |
| Stair/edit-scope failure | Nothing is built; stair command fails inside connection | Respect `StairsEditScope` no-active-transaction rule; use explicit idle/external-event workaround or verified `none` mode in sacrificial model |
| Long operation timeout | Sheet generation or large batch times out | Split into small committed calls; write checkpoints; remember source ceilings: 60 s dynamic command and 120 s socket client in inspected upstream |
| Compile errors never reach Revit | Code fails before model sees it | Return compiler diagnostics to agent; validate dynamic C# offline where possible; do not count as a Revit attempt |
| Revit dialog invisible to agent | Agent misdiagnoses its own code | Human watches UI, exports error report and feeds exact text back; update build log |
| Rotated bounding-box false clashes | Dozens/hundreds of impossible clashes | Use oriented bounding geometry or transformed solid footprints; validate on known clear case |
| Numeric pass but visual failure | Zero clashes while chairs face wrong way | Mandatory human plan review and visual QA checklist |
| Boolean cuts reset material | API says fine; model is transparent/wrong material | Visual inspect after cut/join operations; reset materials and view filters explicitly |
| Schedule formatting limits | No blank rows, no legend dimensions | Use manual steps or version-specific API/family/template redesign; record in manual register |
| Property-line limitation | Cannot create/edit property lines in Revit 2026 API | Manual in 2026 or evaluate Revit 2027 PropertyLine API; do not generalize across versions |
| Presentation API gaps | Shadows/ambient/exposure/crop not controlled | Human interface adjustment or render outside Revit; calibrate with test images |
| Package/fork confusion | MCP connects but tools absent or protocol mismatch | Use exact repo/package pair; record versions; do not mix fork instructions |
| Network exposure | Port 8080 reachable beyond localhost | Stop work, disable listener, firewall/bind localhost, rotate assumption of compromise; use an approval-gated bridge pattern after independent verification |

## Mistakes to avoid

1. Letting the agent guess survey basis, boundary geometry, units or planning interpretation.
2. Wrapping a long multi-element build in one transaction.
3. Treating a successful API response as proof the view/model/sheet visually changed.
4. Trusting a zero-clash report without inspecting the drawing.
5. Accepting a 1 cm compliance margin as a robust design solution.
6. Deleting template junk without an inventory and protection list.
7. Letting the agent “fix” a large deviation that drags roof/floors/facades without architect approval.
8. Calling every manual click equivalent; classify unavoidable API gaps versus convenience/manual judgment.
9. Assuming the video's exact prompts are public. They are gated in Discord; only fragments are visible in frames.
10. Assuming all Revit MCP forks expose the same commands, security model or transaction behavior.
11. Exposing dynamic C# execution on a network interface.
12. Treating the thumbnail's “Agent 1/2/3” imagery as evidence of multi-agent orchestration. The video demonstrates sequential sessions, not a verified multi-agent system.

## Verification checklist before relying on output

- [ ] Survey control point matches source elevation/coordinates.
- [ ] Boundary/street/neighbor geometry visually matches site pack.
- [ ] Planning table includes measurement, requirement, margin, interpretation and uncertainty.
- [ ] Fresh-session blind check ran without build memory.
- [ ] Rooms are closed; room names/areas plausible.
- [ ] Wall orientation, door swing, window orientation manually sampled.
- [ ] Stair riser/tread/headroom/opening values verified.
- [ ] X-ray findings triaged; false positives documented.
- [ ] Furnished and technical plans are separate.
- [ ] Dimension chains hit correct references.
- [ ] Schedules match reference counts.
- [ ] Every sheet visually inspected at export scale.
- [ ] PDF page count, paper format, sheet index and revision data correct.
- [ ] Manual-action register reconciles with the final count.
- [ ] Known deviations signed by architect.

## Blueprint distilled — how we apply this

1. **LA lot search and zoning maps:** use the blind-check pattern: machine-readable zoning constraints, strict/soft interpretation columns, red/gray conflict overlays and fresh-session review. Do not let a feasibility agent silently choose the favorable reading.
2. **3D concept houses:** use small transaction-like commits, rollback sandboxes and side-by-side massing options in Blender/Bonsai. Test risky geometry before modifying the truthful model.
3. **Floor plans:** separate marketing, furnished and technical plans. Use room-area closure, door-swing/walkway checks and human visual QA; numbers alone do not validate layout quality.
4. **Estimates from house plans:** treat rooms, windows, doors, materials and schedules as structured quantities only after model QA. Feed verified BIM/IFC data to IfcOpenShell/QTO Buccaneer/Bidwright/OpenConstruction ERP rather than estimating from screenshots.
5. **3D product shop:** the real lesson is product-family behavior and dimensional truth. A window/door configurator must encode host constraints, swing/orientation, dimensions and manufacturer rules; visual configuration alone is not enough.
6. **Investor numbers:** planning conflicts, coverage/height/setback margins, key-figure tables and area deltas directly affect yield. Surface them early as numeric decision tables with uncertainty, not as buried drawing annotations.
