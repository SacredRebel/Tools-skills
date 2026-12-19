# catalog/ - the single source of truth

## Inputs
- New or updated resource knowledge from contributing agents (verified upstream first, per `../AGENTS.md` writing protocol)

## Process
- `tools.json` holds every cataloged resource; entries are appended, never removed or reordered (multi-agent rule)
- `schema.json` is the controlled vocabulary for category, kind, status and source values
- `routing.json` defines intent routes, topics and category guides

## Outputs
- Everything downstream is generated from here: `../routing/`, `dist/catalog/by-topic/`, `dist/catalog/by-category/`, indexes

## Check
- `npm run validate` must pass; a duplicate URL or unregistered schema value fails the build for everyone
