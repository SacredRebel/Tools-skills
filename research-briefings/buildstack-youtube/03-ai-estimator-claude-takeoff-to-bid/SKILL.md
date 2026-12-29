---
name: estimator-agent-house-plans
description: Build and run a company-specific construction estimating agent for house plans. Use when the user wants to feed residential or commercial plans, specifications, scopes, addenda, subcontractor quotes or cost data into Claude and produce an auditable estimate, priced bid, requirements register, quote-levelling workbook, exceptions register or final reconciliation while keeping measurement, rate judgment and bid sign-off under human control.
---

# Estimator agent for house plans

Build a role-based estimating system that turns house plans and project documents into an auditable bid. The system uses AI for indexing, extraction, assembly customization, workbook population, bid levelling and reconciliation. It does **not** use AI as the unquestioned quantity surveyor or final commercial decision-maker.

## Non-negotiable trust boundary

The human estimator owns:

1. Reading the drawings and understanding scope.
2. Measuring and counting quantities, or checking quantities produced by controlled takeoff software.
3. Rate judgment where no reliable rate exists.
4. Margin, contingency, final inclusions/exclusions and the submitted number.

The agent may:

1. Index and compress documents.
2. Extract requirements with source references.
3. Customize standard assemblies from specifications and text tags.
4. Populate workbooks from approved quantities and approved rates.
5. Level subcontractor bids against a common scope.
6. Cross-check requirements, estimate and offer.
7. Call out unknowns, gaps, exclusions, TBC items and arithmetic errors.

Never let the agent invent a quantity or rate. An invented rate is a silent error.

## Inputs required

Minimum input set:

- House plans: PDF, DWG/DXF exports, or IFC/BIM model if available.
- Specifications, scope documents, client requirements, addenda and pricing schedule.
- Company cost library or base assembly library.
- Standard inclusions/exclusions and letter-of-offer or proposal template.
- Vendor register and subcontractor price history if subcontracting work.
- A named human reviewer/estimator.

Useful optional inputs:

- Past estimates for similar houses.
- Productivity rates and crew composition.
- Supplier quotes and product literature.
- Program/duration assumptions.
- Site constraints, geotech, drainage, energy and planning documents.

## Outputs required

Produce these artifacts in the project folder:

1. `project-index.md` — document inventory and reading map.
2. `requirements-register.xlsx` or `.csv` — every requirement with source, owner, status and response.
3. `clarifications.md` — questions for client/engineer, grouped by priority.
4. `assembly-library-project.xlsx` or `.csv` — project-specific assemblies customized from the base library.
5. `takeoff.csv` — human-approved quantities with source and method.
6. `estimate-workbook.xlsx` — direct costs, indirects, overhead, margin and bid summary.
7. `unknown-rates-exceptions.csv` — every missing rate or input requiring a quote/assumption.
8. `bid-levelling-<package>.xlsx` when subcontractor quotes exist.
9. `offer-reconciliation.md` — requirements → estimate → offer closure report.
10. `review-signoff.md` — human approvals, residual risks and final decision.

## Required schemas

Use these columns exactly unless the company already has a better controlled schema.

### Document index

```csv
doc_id,file_path,title,revision,date,discipline,doc_type,pages,source_hash,notes
```

### Requirements register

```csv
req_id,type,requirement,source_doc,source_section,page,status,priority,owner,priced_response,offer_response,clarification_needed
```

### Project assembly library

```csv
assembly_id,base_assembly_id,description,unit,material_spec,labour_spec,plant_spec,finish_spec,reinforcement_or_spec_detail,source_refs,productivity_rate,waste_factor,status
```

### Takeoff

```csv
takeoff_id,assembly_id,item,location_or_room,unit,quantity,scale_method,source_sheet,measured_by,checked_by,measurement_date,notes
```

`scale_method` must be one of `manual_pdf`, `pdf2takeoff`, `ifc_extract`, `cad_measure`, `hand_count`, `supplier_count`, or `other_explained`.

### Direct costs

```csv
cost_code,assembly_id,description,unit,quantity,material_rate,labour_rate,plant_rate,subcontract_rate,total,rate_source,confidence,exception_id
```

### Unknown-rate exceptions

```csv
exception_id,cost_code,description,unit,quantity,missing_input,recommended_action,owner,due_date,status
```

### Bid-levelling workbook

At minimum include the video-derived comparison fields:

```text
item, description, unit, quantity, note/source, bidder 1 price, bidder 2 price, bidder 3 price, past median rate, levelling adjustment, exclusion/TBC flag, levelled total, recommendation notes
```

The workbook header must state: project, package, pricing basis, date, allowance, currency, tax treatment and `Status: Internal — never send to bidder`.

## Procedure

### 1. Establish the project and reviewer

Ask for or infer only these missing facts, then stop asking and proceed where safe:

```text
Project name:
Location/market:
Currency and tax treatment:
Client or tender due date:
Required bid format:
Human estimator/reviewer:
Are subcontractor quotes already invited or returned?
Is the target self-perform, subcontract, or hybrid?
```

If the user cannot answer, create `tender-facts.md` with `TBC` values. Do not infer tender dates from the computer clock.

### 2. Create the working folder structure

Create or ask the user to create:

```text
AI Context/
  estimating/
    estimating-rules.md
    estimating-lessons.md
  registers/
    vendor-register.xlsx
    price-history.xlsx
  templates/
    pricing-schedule-template.xlsx
    invitation-to-tender-template.docx
    letter-of-offer-template.docx
  cost-data/
    base-assembly-library.xlsx
    cost-library.csv
  company-profile.md

Projects/<project-name>/
  tender-facts.md
  01-Source-Documents/
  02-Index-and-Requirements/
  03-Assemblies/
  04-Takeoff/
  05-Estimate/
  06-Subcontractors/
  07-Offer/
  08-Review/
```

For SharePoint or Google Drive, keep the same logical structure. The folder is the source of truth; do not hide the only copy inside a chat.

### 3. Create the minimum viable cost library

If the user has no cost library, create `cost-library.csv` with the required direct-cost schema and seed it only from user-supplied or clearly sourced data. Do not populate market rates from memory. If no rates exist, the estimate can still be structured, but every rate cell becomes an exception.

Minimum required estimating rules in `estimating-rules.md`:

```markdown
# Estimating rules

1. The estimator signs off every quantity and every price.
2. The agent never invents quantities, rates, productivity, duration, margin or subcontractor scope.
3. Every quantity must state source sheet/model, measurement method, measurer and checker.
4. Every rate must state source or be written to unknown-rates-exceptions.csv.
5. Exclusions, TBC items and deviations are never treated as compliant without a scope check.
6. Internal levelling and estimate workbooks are never sent to bidders or clients.
7. Proposed preference changes are logged as Proposed lessons until reviewed and approved.
```

### 4. Build the plugin skeleton

Create this structure:

```text
estimator-plugin/
  .claude-plugin/
    plugin.json
  README.md
  LICENSE
  CONNECTORS.md
  skills/
    estimator/SKILL.md
    project-indexer/SKILL.md
    requirements-extraction/SKILL.md
    assemblies/SKILL.md
    price-build-up/SKILL.md
    bid-levelling/SKILL.md
    reconciliation/SKILL.md
    supplier-follow-up/SKILL.md
```

Exact manifest starter:

```json
{
  "name": "estimator",
  "displayName": "Estimator",
  "version": "0.1.0",
  "description": "Company-specific construction estimating agent for document indexing, requirements, assemblies, cost population, bid levelling and reconciliation.",
  "author": { "name": "Your company" },
  "license": "Proprietary"
}
```

`CONNECTORS.md` must list required account-level connections: Microsoft 365 or Google Drive, plus any takeoff/ERP MCP server. Do not put API keys or secrets in the plugin.

### 5. Write the orchestrator skill

Write `skills/estimator/SKILL.md` using this starter, then customize paths and role names:

```markdown
---
name: estimator
description: The company's estimating agent and front door for any estimating request on a project or tender. Use for tenders, estimates, bids, house plans, takeoff, quantities, scope gaps, requirements, trade packages, RFQs, pricing, subcontractors, bid levelling, changing prices, tender summaries, offers and reconciliation.
---

# Estimator

The human estimator signs off every quantity and every price. This agent indexes, extracts, populates, levels and reconciles so the estimator is faster and every number shows where it came from.

Before working, read:

1. tender-facts.md in the project folder.
2. company-profile.md and estimating-rules.md in AI Context.
3. The relevant templates, registers, price history and cost library.
4. The project source documents needed for the task.

Route every request:

| If the request is about | Route to |
|---|---|
| indexing plans/specs/addenda or understanding the document set | project-indexer |
| requirements, clarifications, compliance or offer coverage | requirements-extraction |
| material specifications, text tags or customizing standard assemblies | assemblies |
| populating quantities, rates, directs, indirects or the estimate workbook | price-build-up |
| comparing, normalizing or levelling subcontractor quotes | bid-levelling |
| chasing quotes or drafting supplier/subcontractor follow-ups | supplier-follow-up |
| final requirements-to-estimate-to-offer checking | reconciliation |

Hard rules:

1. Never invent a quantity or rate.
2. Never treat exclusions, deviations or TBC items as compliant without a scope check.
3. If quotes are missing, list who is outstanding and stop; never rebuild a bidder's price from memory.
4. If the package or project is ambiguous, ask one clarifying question before changing commercial data. For read-only analysis, state the ambiguity and produce separate outputs rather than guessing.
5. Write outputs into the project folder and summarize what changed, what remains unknown, and what the human must review.
6. If the user says to remember a preference, write it as a Proposed lesson, not an approved rule.
```

### 6. Write worker skills

Create concise worker skills. Each must have a narrow input/output contract and must reference the schemas above.

#### `project-indexer/SKILL.md`

```markdown
---
name: project-indexer
description: Index house-plan and tender documents. Use when the user asks to understand, inventory or organize drawings, specifications, scopes, addenda, pricing schedules or project files.
---

Read the project folder and produce project-index.md plus document-index.csv. For each document record file path, title, revision, date, discipline, type, page count, source hash and notes. Identify superseded drawings, missing expected documents, unreadable scans and conflicting revisions. Do not measure quantities and do not summarize away the need for the estimator to read the drawings.
```

#### `requirements-extraction/SKILL.md`

```markdown
---
name: requirements-extraction
description: Extract project requirements and clarification questions from house plans, specifications, scopes, addenda and client documents. Use for compliance, scope, requirements registers, clarifications and offer coverage.
---

Extract every explicit requirement into requirements-register using the required schema. Cite source document, section and page. Classify type as scope, quality, program, documentation, approval, insurance, warranty, site, payment, submission, exclusion or other. Cross-check the user's clarification register and pricing schedule against the requirements. Mark each requirement priced, excluded, clarified, not addressed, or needs human decision. Never invent requirements that are not supported by a source.
```

#### `assemblies/SKILL.md`

```markdown
---
name: assemblies
description: Customize a base construction assembly library from project specifications and drawing text tags. Use when the user mentions wall types, slabs, footings, finishes, reinforcement, materials, assemblies or project-specific construction types.
---

Read the base assembly library, specifications and drawing text tags. Customize standard assemblies into project-specific assemblies with correct materials, reinforcement, finishes, productivity and waste assumptions where those inputs are known. Extract specifications and tags only; do not count or measure quantities. Every project assembly must cite its source. Unknown specifications become exceptions or clarification questions.
```

#### `price-build-up/SKILL.md`

```markdown
---
name: price-build-up
description: Populate direct and indirect estimate costs from approved quantities, cost libraries and human-approved rates. Use for pricing a package, updating an estimate, building direct costs, indirect costs, overhead, margin and bid summaries.
---

Read approved takeoff.csv, project assemblies, cost library, subcontractor prices and estimating rules. Populate direct costs using quantity x rate logic. Keep material, labour, plant and subcontract components separate. Never invent a rate; write every unknown to unknown-rates-exceptions.csv and state the recommended action. Calculate indirects from duration and recurring roles, not a flat percentage unless the human estimator explicitly instructs it. Produce an estimate workbook with assumptions, exceptions and a bid summary for human review.
```

#### `bid-levelling/SKILL.md`

```markdown
---
name: bid-levelling
description: Level and compare subcontractor bids against the same issued scope and quantities. Use when the user asks to level, compare or normalize quotes, bids, subcontractor prices or trade package returns.
---

Inputs: returned quotes with pricing schedule, cover letter, departures and covering email; issued pricing schedule and addenda; package scope/specification; estimate allowance; vendor register and price history. Normalize every bidder to the same scope and quantities. Read cover letters for validity, lead times, inclusions and exclusions. Adjust specified-product deviations, missing scope, arithmetic errors and exclusions. Mark TBC/unpriced risk. Use the required bid-levelling workbook format and set Status: Internal — never send to bidder. If no quotes are returned, list outstanding bidders and stop. Never rebuild a bidder's price from memory.
```

#### `reconciliation/SKILL.md`

```markdown
---
name: reconciliation
description: Reconcile client requirements, the estimate and the letter of offer before submission. Use for final bid review, scope-gap checks, inclusions/exclusions checks, pre-submission review and offer reconciliation.
---

In a fresh pass, compare requirements-register, estimate-workbook and the draft offer. Every requirement must be priced in the estimate, explicitly excluded in the offer, or listed as unresolved. Check scope gaps, duplicate allowances, missing indirects, unknown rates, TBC items, tax/currency treatment, program assumptions and approval status. Produce offer-reconciliation.md with pass/fail status, unresolved items and required human decisions.
```

#### `supplier-follow-up/SKILL.md`

```markdown
---
name: supplier-follow-up
description: Draft subcontractor and supplier follow-up questions or clarifications from quote gaps and scope issues. Use when chasing quotes, clarifying exclusions, resolving deviations or preparing bidder-safe questions.
---

Draft bidder-safe clarification questions from the requirements register, scope documents and bid-levelling exceptions. Do not reveal internal allowances, price history, other bidders' prices or internal levelling workbooks. Save drafts for human review. Do not send email unless the user explicitly instructs it and the connected tools permit it.
```

### 7. Package and install the plugin

From the parent folder containing `estimator-plugin`, create a zip whose internal root contains `.claude-plugin/plugin.json` and `skills/`:

```bash
python -c "import zipfile,pathlib; root=pathlib.Path('estimator-plugin'); z=zipfile.ZipFile('estimator-plugin.zip','w',zipfile.ZIP_DEFLATED); [z.write(p,p.relative_to(root)) for p in root.rglob('*') if p.is_file()]; z.close()"
```

Then install/upload it in Claude:

1. In Claude, open **Customize → Plugins** or **Customize → Skills**, depending on the current interface.
2. Upload/add the plugin zip.
3. Read the skill files before enabling them.
4. Enable the plugin or individual skills.
5. Turn on code execution/file creation if the workspace requires workbook generation.
6. Connect Microsoft 365 or Google Drive from **Connectors** and sign in with the account that can read the project folder.

Recommended first-run settings:

- Model: strongest available Claude reasoning model; the video used Opus 5.5.
- Effort: High for indexing, pricing cross-checks and reconciliation.
- Permission mode: Manual until the folder scope and outputs are trusted. Use Auto only for low-risk, reversible analysis runs.
- Connector writes: Needs approval. Do not enable unattended email sending.

### 8. Run document indexing

Use this prompt:

```text
/estimator Index the house-plan project documents for <project name>. Read 01-Source-Documents, create project-index.md and document-index.csv, identify revisions, missing expected documents, unreadable scans and conflicts. Do not measure quantities or infer quantities. Save outputs in 02-Index-and-Requirements and summarize what the human estimator must read first.
```

Review the index manually. Correct revision mistakes before continuing.

### 9. Run requirements extraction

```text
/estimator Extract every explicit client, specification, drawing-note, scope, submission and contract requirement for <project name>. Use requirements-extraction. Cite source document, section and page. Populate requirements-register.xlsx, then draft clarifications.md grouped into critical, commercial and informational questions. Do not infer requirements that are not in the documents.
```

The human then reads the original drawings/specs and edits the register. AI extraction is a cross-check, not a substitute.

### 10. Customize assemblies without measuring

```text
/estimator Customize our base assembly library for <project name> from the specifications and drawing text tags. Create project-specific assemblies for walls, slabs, footings, roofs, finishes and external works. Extract specifications and tags only. Do not count or measure quantities. Cite sources and write unknown specification inputs to unknown-rates-exceptions.csv or clarifications.md.
```

Inspect the assembly library. Confirm productivity rates and waste factors are deliberate company assumptions, not model inventions.

### 11. Measure quantities with an auditable method

Use one of these controlled routes:

1. **PDF route:** measure in pdf2takeoff, Bluebeam, Bidwright or another calibrated takeoff tool. Export CSV.
2. **IFC/BIM route:** extract quantities with IfcOpenShell, Bonsai BIM, QTO Buccaneer or OpenConstructionERP. Export quantities and element references.
3. **Manual route:** measure by hand and enter quantities in the schema.

The export must use the `takeoff.csv` schema and include source sheet/model element, method, measurer and checker. Then have a second person or the estimator spot-check high-value/high-risk quantities.

Do not paste a drawing image into chat and ask the model to estimate lengths/areas/counts. That is the prohibited failure mode.

### 12. Populate direct costs

```text
/estimator Populate direct costs for <project name> from 04-Takeoff/takeoff.csv, the project assembly library and cost-library.csv. Keep material, labour, plant and subcontract components separate. Use only rates with sources. If any rate is missing or ambiguous, do not invent it: write it to unknown-rates-exceptions.csv with recommended action, owner and due date. Save estimate-workbook.xlsx in 05-Estimate and summarize total direct cost, exceptions and high-risk assumptions.
```

Validate before accepting:

- Row count matches the approved takeoff.
- Quantities have not changed unless a change note exists.
- Every rate has `rate_source` or an `exception_id`.
- Currency/tax treatment is consistent.
- Totals recalculate correctly.

### 13. Build indirects, overhead and margin

Estimate duration first. For self-performed work use total labour hours and crew size; for subcontracted work use task durations and sequence. Then calculate recurring project-management, supervision, site, equipment and overhead costs over that duration.

Prompt:

```text
/estimator Build the indirect-cost section for <project name>. Use the duration assumptions in tender-facts.md and the company estimating rules. Separate project management, supervision, site facilities, temporary works, insurances, recurring equipment and overhead. Do not apply a flat percentage unless the human estimator explicitly instructs it. List every duration assumption and calculate a low/base/high case for review.
```

The human chooses margin, contingency and final risk posture. The agent may calculate scenarios but must not choose the submitted number.

### 14. Level subcontractor bids when quotes return

Use the exact video-style invocation when the scope is unambiguous:

```text
/estimator level the 3 subcontractor bids
```

Prefer the more explicit form for real work:

```text
/estimator Level the subcontractor bids for <package code and name> on <project name>. Use bid-levelling. Read each returned pricing schedule, cover letter, departures and covering email; use the issued pricing schedule and addenda as the row spine; compare against the package scope/specification, estimate allowance, vendor register and price history. Normalize deviations, exclusions, arithmetic errors and TBC items. Save an internal workbook in 06-Subcontractors and summarize the recommended carry plus unresolved clarification questions.
```

If both several packages have three quotes, either ask which package or produce separate clearly labelled sheets. Never merge packages into one total.

Minimum checks:

- Same quantities and units across bidders.
- Specified product/height/grade/size deviations normalized.
- Access control, shop drawings, cranage, testing, commissioning, warranty and attendance scope checked.
- Arithmetic checked.
- Exclusions and TBC values flagged.
- Validity, lead time and payment terms captured from cover letters.
- Internal workbook never sent externally.

### 15. Draft inclusions/exclusions and the offer

```text
/estimator Draft the letter of offer for <project name> from the approved template. Populate project-specific inclusions, exclusions, allowances, assumptions, program/duration statements and pricing basis. Do not hide unresolved requirements. Mark every unresolved item as either included with a price, excluded explicitly, or requiring client clarification before submission.
```

The estimator edits this document. The agent must not silently convert unknowns into exclusions.

### 16. Reconcile in a fresh pass

Run reconciliation as a separate review, ideally in a fresh chat or with a fresh context window:

```text
/estimator Perform final reconciliation for <project name>. Compare requirements-register.xlsx, estimate-workbook.xlsx and the draft offer. Every requirement must be priced in the estimate, explicitly excluded in the offer, or unresolved. Check scope gaps, duplicate allowances, missing indirects, unknown rates, TBC items, tax/currency treatment, duration assumptions and approval status. Write offer-reconciliation.md with PASS/FAIL and required decisions.
```

A `PASS` means no unresolved requirement or unknown rate remains hidden. It does not mean the price is correct; only the human estimator can decide that.

### 17. Human review and sign-off

Create `review-signoff.md`:

```markdown
# Review sign-off

Project:
Date:
Estimator/reviewer:
Quantities checked by:
Rates checked by:
Indirects/margin approved by:
Final bid number:
Residual risks accepted:
Unresolved clarifications:
Submission decision: submit / hold / decline
```

Do not submit until the named human approves. Save the final files back to the project folder.

### 18. Update memory after the estimate

After submission or decision:

1. Log lessons as `Proposed` in `estimating-lessons.md`.
2. Update vendor performance and subcontractor register after award/performance.
3. Update price history with actual quoted/accepted rates and dates.
4. Archive the final estimate, takeoff and reconciliation.
5. Review proposed lessons periodically and change status to Approved or Rejected.

Lesson schema:

```csv
lesson_id,date,workflow,lesson_or_instruction,why_or_evidence,proposed_by,status,approved_by,approved_date
```

Only `Approved` lessons may alter future estimates.

## Failure modes and fixes

| Failure | Cause | Fix |
|---|---|---|
| Skill does not trigger | Description lacks the user's vocabulary or plugin disabled | Invoke `/estimator` explicitly; enable plugin; broaden description with terms such as takeoff, bid, RFQ, quantities and levelling |
| Claude cannot see SharePoint/Drive files | Connector not connected, wrong account, permissions missing, or file attached as a stale copy | Connect correct account; test with one file; re-add edited Drive file; paste folder paths into `tender-facts.md` |
| Plugin zip rejected | Manifest not at zip root, invalid JSON, missing required fields, or forbidden top-level binary folder | Rebuild zip using the exact Python packaging command; validate `.claude-plugin/plugin.json`; remove binaries/secrets |
| Agent starts measuring from screenshots | Prompt did not enforce trust boundary | Stop the run; restate that measurement must use calibrated/IFC/manual workflow and human checking |
| Missing rates are filled with plausible numbers | Model completing blanks | Reject output; require every rate to have `rate_source` or `exception_id` |
| Quantities silently changed during pricing | Agent normalized units or edited takeoff | Compare row count and quantity hash against approved `takeoff.csv`; only accept changes with change notes |
| Scanned PDF text is garbled | Poor OCR/image scan | Use original vector PDFs where possible; manually index critical sheets; do not rely on OCR-only extraction |
| Ambiguous package selected | User said “the 3 bids” but several packages qualify | Ask one clarifying question for commercial edits; for read-only analysis produce separate labelled outputs |
| Subcontractor exclusion missed | Cover letter/departures not read | Require cover letter and departures as mandatory inputs; reconcile exclusions against scope |
| Internal workbook sent to bidder | User/agent ignored status | Block external sharing; export only bidder-safe clarification questions |
| Claude cannot email attachments | Microsoft 365 write tools do not support attachments | Save files to SharePoint/Drive and let human send or link them manually |
| Shared agent learns one person's preference immediately | Memory governance absent | Write preference as Proposed lesson; require approval before use |
| Flat indirect percentage hides duration risk | Indirects not time-based | Build duration first; calculate recurring roles/costs over duration |
| Final offer misses client requirement | No closure loop | Run fresh reconciliation; every requirement must be priced, excluded or unresolved |
| Connector write action is risky | Auto mode and broad permissions | Use Manual approval, least-privilege folders and per-tool approval settings |
| Output looks polished but wrong | Formatting masks estimating errors | Audit schemas, source citations, quantities, rates and reconciliation before presentation quality |

## Verification checklist before relying on output

- [ ] Every requirement has a source citation and closure status.
- [ ] Every quantity has source sheet/element, unit, method, measurer and checker.
- [ ] Every rate has a source or exception id.
- [ ] Direct, indirect, overhead and margin are separate.
- [ ] Exclusions, deviations and TBC items are visible.
- [ ] Currency, tax and pricing basis are consistent.
- [ ] Subcontractor comparisons use the same issued scope and quantities.
- [ ] Internal analysis is not externally shared.
- [ ] Requirements → estimate → offer reconciliation passes.
- [ ] Named human estimator signed off the final number.

## Blueprint distilled

Use this skill as the orchestration layer for house-plan estimating:

```text
plans/specs → project index → requirements register → project assemblies
→ human-controlled quantities → sourced rates → direct costs
→ duration-based indirects → human margin/risk decision → offer
→ reconciliation → human sign-off
```

The winning pattern is not “AI guesses the bid.” It is “AI makes the estimator's controlled system faster, traceable and harder to leak scope through.”
