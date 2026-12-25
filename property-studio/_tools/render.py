"""Rebuild every skill.html from its SKILL.md. python _tools/render.py"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def inline(text):
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)

def render(md):
    meta = dict(line.split(": ", 1) for line in md.split("---")[1].strip().splitlines())
    out, tag = [], None
    def close():
        nonlocal tag
        if tag:
            out.append(f"</{tag}>")
            tag = None
    for line in md.split("---", 2)[2].strip().splitlines():
        head = re.match(r"(#+) (.*)", line)
        item = re.match(r"(?:- |(\d+)\. )(.*)", line)
        if head:
            close()
            out.append(f"<h{len(head[1])}>{inline(head[2])}</h{len(head[1])}>")
        elif item:
            want = "ol" if item[1] else "ul"
            if tag != want:
                close()
                out.append(f"<{want}>")
                tag = want
            out.append(f"<li>{inline(item[2])}</li>")
        elif line.strip():
            close()
            out.append(f"<p>{inline(line)}</p>")
        else:
            close()
    close()
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(meta["name"])}</title><style>body{{background:#e9e2d3;font:17px/1.6 Georgia,serif;margin:0;padding:24px}}'
            'main{background:#fffdf7;max-width:760px;margin:auto;padding:32px;box-shadow:0 8px 30px #0002}h1{font-size:40px;line-height:1.1}'
            'h2{border-top:1px solid #ddd3bd;padding-top:16px}code{font:14px ui-monospace,monospace;background:#f0ead9;padding:1px 4px;overflow-wrap:anywhere}'
            f'</style><main><p><em>{html.escape(meta["description"])}</em></p>{"".join(out)}</main></html>')

if __name__ == "__main__":
    for skill in ROOT.glob("skills/*/SKILL.md"):
        page = skill.with_name("skill.html")
        page.write_text(render(skill.read_text(encoding="utf-8")), encoding="utf-8")
        print(page.relative_to(ROOT))
