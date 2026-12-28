#!/usr/bin/env python3
"""Turn moves.json into index.html (a move lab) and MOVES.md (plain text).

    python playbooks/movement-db/build.py           write both files
    python playbooks/movement-db/build.py --check   exit 1 if the data is wrong or a file is stale

moves.json is the only source of truth. Page layout follows the HTML Anything "teaching" style
(move rail, object stage, inspector): https://github.com/clockless-org/html-anything
"""
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DB = json.loads((HERE / "moves.json").read_text(encoding="utf-8"))
CATALOG = {e["id"]: e for e in json.loads((REPO / "catalog" / "tools.json").read_text(encoding="utf-8"))}


def validate():
    ids = [m["id"] for m in DB["moves"]]
    assert len(ids) == len(set(ids)), "duplicate move id"
    for source in DB["clip_sources"].values():
        assert source["tool"] in CATALOG, f"unknown tool {source['tool']}"
    for m in DB["moves"]:
        for start, end in m["seen"]:
            assert 0 <= start < end <= DB["reference"]["length_s"], f"{m['id']}: bad time"
        for pose in m["poses"]:
            assert len(pose) == len(DB["pose_format"]["fields"]), f"{m['id']}: bad pose"
        for clip in m["clips"]:
            assert clip["source"] in DB["clip_sources"], f"{m['id']}: unknown source"
        for target in m["leads_to"]:
            assert target in ids, f"{m['id']}: leads to unknown move {target}"


def clip_text(clip):
    src = DB["clip_sources"][clip["source"]]
    return f"{CATALOG[src['tool']]['name']} ({src['license']}; {src['access']}): {', '.join(clip['names'])}"


def times(m):
    return ", ".join(f"{a:g} to {b:g} s" for a, b in m["seen"]) or "not in the reel"


def values(m):
    return ", ".join(f"{k} = {v}" for k, v in m["starting_values"].items()) or "none set"


def rows(m):
    names = {x["id"]: x["name"] for x in DB["moves"]}
    return [("Seen at", times(m)), ("How sure", m["certainty"]), ("On screen", m["observed"]),
            ("Phases", ", ".join(m["phases"])), ("Why it works", m["theory"]), ("Player input", m["input"]),
            ("Starts when", m["enter_when"]), ("Leads to", ", ".join(names[i] for i in m["leads_to"])),
            ("Starting values (tune by play)", values(m)), ("Camera", m["camera"])]


def markdown():
    r = DB["reference"]
    out = ["# Character movement database", "",
           "Generated from moves.json by build.py. Do not edit by hand.", "",
           f"Reference: [{r['title']}]({r['url']}) by {r['developer']}. Sampling: {r['sampling']}. {r['note']}", ""]
    for m in DB["moves"]:
        out += [f"## {m['name']} (`{m['id']}`)", ""] + [f"- {k}: {v}" for k, v in rows(m)]
        out += [f"- Clips: {clip_text(c)}" for c in m["clips"]] + [""]
    out += ["## Clip sources", ""]
    for s in DB["clip_sources"].values():
        out.append(f"- [{CATALOG[s['tool']]['name']}]({CATALOG[s['tool']]['url']}): {s['license']}; {s['access']}; {s['checked']}.")
    return "\n".join(out) + "\n"


def page():
    e = html.escape
    cards = []
    for m in DB["moves"]:
        body = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in rows(m))
        clips = "".join(f"<li>{e(clip_text(c))}</li>" for c in m["clips"])
        cards.append(f'<article class="move" id="m-{m["id"]}" data-id="{m["id"]}"><h2>{e(m["name"])}</h2>'
                     f"<dl>{body}<dt>Ready-made clips</dt><dd><ul>{clips}</ul></dd></dl></article>")
    sources = "".join(
        f'<li><a href="{e(CATALOG[s["tool"]]["url"])}" rel="noopener">{e(CATALOG[s["tool"]]["name"])}</a>: '
        f'{e(s["license"])}; {e(s["access"])}; {e(s["checked"])}.</li>' for s in DB["clip_sources"].values())
    data = json.dumps(DB, separators=(",", ":")).replace("<", "\\u003c")
    r = DB["reference"]
    template = (HERE / "template.html").read_text(encoding="utf-8")
    for key, value in {
        "%CARDS%": "\n".join(cards), "%SOURCES%": sources, "%DATA%": data,
        "%REF%": f'<a href="{e(r["url"])}" rel="noopener">{e(r["title"])}</a> by {e(r["developer"])}',
        "%NOTE%": e(r["note"]), "%SAMPLING%": e(r["sampling"]), "%POSE%": e(DB["pose_format"]["units"]),
    }.items():
        template = template.replace(key, value)
    return template


def main():
    validate()
    outputs = {HERE / "index.html": page(), HERE / "MOVES.md": markdown()}
    if "--check" in sys.argv:
        stale = [p.name for p, text in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            sys.exit(f"stale: {', '.join(stale)}; run python playbooks/movement-db/build.py")
        print(f"movement-db ok: {len(DB['moves'])} moves")
        return
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
    print(f"wrote {len(DB['moves'])} moves")


if __name__ == "__main__":
    main()
