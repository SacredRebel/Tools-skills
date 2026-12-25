# property-studio: how the pieces fit

## Layers
- `_shared/`: data sources and honesty rules. Same for every property.
- `_templates/property/`: copied once per property.
- `properties/<name>/`: that property's inputs, sources and outputs.
- `skills/`: independent skills. Each has `SKILL.md` (the source of truth), `skill.html` (the same page for people, generated) and a script.
- `_tools/render.py`: rebuilds every `skill.html` from its `SKILL.md`.

## Order for a property
growth hotspots (where), zoning envelope (what is allowed), feasibility (what to build and what to pay), plan to permit (can it be built), stress test (what can go wrong), missing-business map (which tenant), showcase tour (sell or lease it). Each can run alone.

## Check
`python _tools/selftest.py` passes before a script's result is trusted.
