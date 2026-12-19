# pipelines/ - machine-readable rail systems

## Inputs
- Catalog ids from `../catalog/tools.json`; stage designs from the matching prose doc in `../workflows/`

## Process
- One JSON per niche (architecture, gamedev, sound-visual): stages, slots with primary/alternative catalog ids, proven recipes as step sequences
- New tools land by adding their id to the right slot - that is how entries self-file into pipelines

## Outputs
- Validated copies in `dist/pipelines/` plus `dist/pipelines/index.json`

## Check
- `npm run build` fails if any referenced catalog id does not exist - pipelines cannot drift from catalog truth
