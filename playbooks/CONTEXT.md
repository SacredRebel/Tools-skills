# playbooks/ - ideas and workflows that are not a single tool

One job: hold each idea or workflow as one markdown note and one generated HTML page that any person or LLM can learn from.

## Inputs
- A source the user shared (reel, video, article, chat) or an idea they described
- `../catalog/tools.json` for tool ids
- `_templates/playbook.md`, copied for each new note

## Process
- Follow `skills/01_log-an-idea/SKILL.md`
- A single tool goes to `../catalog/tools.json`, not here; raw captured evidence goes to `../research-briefings/`
- The note is the source of truth; `_tools/build.py` writes the HTML and `index.html`

## Outputs
- `notes/<slug>.md` and `notes/<slug>.html`, the generated `notes/_index.md`, and `index.html` (copied to `dist/playbooks/` by the build)
- Working showcases built from a note, in [demos/](demos/CONTEXT.md)
- Character moves as data with a viewer, in [movement-db/](movement-db/CONTEXT.md)

## Check
`python playbooks/_tools/build.py --check` passes (required sections, claim verdicts, tool ids, pages up to date) and the page has been looked at in a browser.
