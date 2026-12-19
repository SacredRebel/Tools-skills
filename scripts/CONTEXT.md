# scripts/ - build and validation machinery

## Inputs
- `../catalog/` truth files; ICM-derived link auditing (see icm-architect catalog entry)

## Process
- `validate.mjs` schema and integrity checks; `routing.mjs` generates `../routing/`; `build.mjs` emits `dist/`; `build-pipelines.mjs` and `build-topics-json.mjs` validate and emit machine JSON; `lookup.py` task lookup; `validate.test.mjs` is the test suite

## Outputs
- `../routing/` committed files and everything under `dist/`

## Check
- The gate is `npm run validate && npm run routing && npm test && npm run build`; CI runs it on every push
