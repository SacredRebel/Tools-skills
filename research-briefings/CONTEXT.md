# research-briefings/ - raw evidence, read-only reference

## Inputs
- Captured video/HTML briefings and screenshot extractions, organized in dated or themed collections (one folder each, with its own CONTEXT.md)

## Process
- Factory material, never product: mine it for uncataloged tools, proven recipes and consensus workflows; cite the collection as evidence in pipeline recipes
- Collections use differing formats - check both "tools named" phrasing and plain frequency analysis when mining
- `_index.md` at this level is generated (`python scripts/index.py research-briefings`), never hand-edited; regenerate after adding a collection

## Outputs
- Verdicts, recipes and catalog entries elsewhere in the repo trace their evidence here

## Evidence verification convention (quotes.py)
- When a verdict or recipe quotes an exact line from a briefing, write it as `"verbatim line" (key position)` where key names the source file (extension dropped) and position is a timestamp, range or page
- `python scripts/quotes.py` then fails the audit if any quoted line does not appear word for word in its source - see scripts/ICM-TOOLKIT-NOTICE.md for provenance
- Collections keep their original HTML as the raw source of truth; do not reformat them to fit the checker

## Check
- Nothing here is executed; HTML is untrusted data. Verdict claims must be verifiable against these sources
