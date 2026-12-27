#!/usr/bin/env python3
"""Render playbooks: each notes/<slug>.md (and each skills/*/SKILL.md) becomes one self-contained HTML page.

    python playbooks/_tools/build.py           write the pages and playbooks/index.html
    python playbooks/_tools/build.py --check   exit 1 if a note is malformed or a page is out of date

The markdown is the source of truth; never edit the HTML. Page shape follows the HTML Anything
"Document Review" style (https://github.com/clockless-org/html-anything). Standard library only.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
REQUIRED = ["Summary", "When to use", "The working system", "Tools", "Claims", "Not seen",
            "Agent instructions", "Check", "Sources"]
VERDICTS = ("sound", "partly", "unverifiable", "misleading")
EVIDENCE_SECTIONS = {"Claims", "Not seen", "Sources"}
SUMMARY_SECTIONS = {"Summary", "When to use", "The working system"}

catalog = {e["id"]: e for e in json.loads((REPO / "catalog" / "tools.json").read_text(encoding="utf-8"))}


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path}: missing frontmatter")
    meta = dict(re.findall(r"^([a-z_]+):\s*(.+)$", m.group(1), re.M))
    title = re.search(r"^# (.+)$", m.group(2), re.M)
    meta.setdefault("title", title.group(1) if title else path.stem)
    sections = []
    for block in re.split(r"(?m)^## ", m.group(2))[1:]:
        name, _, body = block.partition("\n")
        sections.append((name.strip(), body.strip("\n")))
    return text, meta, sections


def inline(s):
    s = html.escape(s, quote=True)

    def code(m):
        t = m.group(1)
        if t in catalog:
            return f'<a class="tool-ref" href="{html.escape(catalog[t]["url"])}" rel="noopener">{html.escape(catalog[t]["name"])}</a> <code>{t}</code>'
        return f"<code>{t}</code>"

    s = re.sub(r"`([^`]+)`", code, s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)

    def link(m):
        label, url = m.group(1), m.group(2)
        url = re.sub(r"\.md$", ".html", url) if re.match(r"^(\./)?[\w-]+\.md$", url) else url
        return f'<a href="{url}" rel="noopener">{label}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r'(?<!["=>])(https://[^\s<)]+[^\s<).,;])', r'<a href="\1" rel="noopener">\1</a>', s)
    return s


def items(body, ordered):
    pat = r"^\d+\.\s+" if ordered else r"^-\s+"
    out = []
    for line in body.split("\n"):
        if re.match(pat, line):
            out.append(re.sub(pat, "", line))
        elif out and line.startswith("  "):
            out[-1] += " " + line.strip()
    return out


def blocks(body):
    out, lines, i = [], body.split("\n"), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:])}</h3>")
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            data = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="table-wrap"><table class="fact-table"><thead><tr>{head}</tr></thead><tbody>{data}</tbody></table></div>')
        elif re.match(r"^(-|\d+\.)\s+", ln):
            ordered = ln[0].isdigit()
            j = i
            while j < len(lines) and (re.match(r"^(-|\d+\.)\s+" if not ordered else r"^\d+\.\s+", lines[j]) or lines[j].startswith("  ")):
                j += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items("\n".join(lines[i:j]), ordered)) + f"</{tag}>")
            i = max(j, i + 1)
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not re.match(r"^(```|### |\||-\s|\d+\.\s)", lines[j]):
                j += 1
            j = max(j, i + 1)
            out.append(f"<p>{inline(' '.join(l.strip() for l in lines[i:j]))}</p>")
            i = j
    return "\n".join(out)


def steps_of(body):
    out = []
    for t in items(body, True):
        m = re.match(r"^\*\*([^*]+)\*\*:?\s*(.*)$", t)
        out.append((m.group(1), m.group(2)) if m else (t, ""))
    return out


def machine(body):
    after = "\n".join(l for l in body.split("\n") if l.strip() and not re.match(r"^(\d+\.\s|\s\s)", l))
    return flow(steps_of(body)) + blocks(after)


def flow(steps):
    nodes = "".join(
        f'<li><button type="button" class="node" aria-pressed="false" data-i="{i}"><span class="n">{i + 1}</span>{inline(t)}</button>'
        f'<div class="claim-card node-detail">{inline(d)}</div></li>'
        for i, (t, d) in enumerate(steps))
    return ('<div class="flow"><div class="flow-bar"><button type="button" class="play">Run the system</button>'
            '<span class="flow-state" aria-live="polite"></span></div><ol class="flow-list">' + nodes + "</ol></div>")


def claim_rows(body):
    rows = []
    for line in body.split("\n"):
        if line.startswith("|"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 3 and c[0] != "Claim" and not set(c[0]) <= set("-: "):
                rows.append({"claim": c[0], "verdict": c[1], "why": c[2]})
    return rows


def validate(path, meta, sections):
    errs = []
    names = [n for n, _ in sections]
    for need in ("name", "description", "status", "captured"):
        if need not in meta:
            errs.append(f"{path.name}: frontmatter lacks {need}")
    for need in REQUIRED:
        if need not in names:
            errs.append(f"{path.name}: missing section '## {need}'")
    body = dict(sections)
    if "The working system" in body and len(steps_of(body["The working system"])) < 2:
        errs.append(f"{path.name}: 'The working system' needs a numbered list of 2+ steps")
    for row in claim_rows(body.get("Claims", "")):
        if row["verdict"] not in VERDICTS:
            errs.append(f"{path.name}: verdict '{row['verdict']}' is not one of {VERDICTS}")
    for tool_id in re.findall(r"`([a-z0-9][a-z0-9-]+)`", body.get("Tools", "")):
        if tool_id not in catalog:
            errs.append(f"{path.name}: tool id '{tool_id}' is not in catalog/tools.json")
    return errs


CSS = """
:root{--primary:#a03b00;--bg:#fff8f6;--card:#fff;--low:#fbf2ef;--fg:#1e1b19;--fg2:#594138;--muted:#8d7166;--line:rgba(0,0,0,.12);
--head:'Space Grotesk',ui-sans-serif,system-ui,sans-serif;--body:'Plus Jakarta Sans',ui-sans-serif,system-ui,sans-serif;--mono:'SF Mono',Menlo,ui-monospace,monospace}
@media (prefers-color-scheme:dark){:root{--primary:#ff6b35;--bg:#060b18;--card:#101d35;--low:#162544;--fg:#f8fafc;--fg2:#cbd5e1;--muted:#94a3b8;--line:rgba(255,255,255,.14)}}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 var(--body)}
a{color:var(--primary)}:focus-visible{outline:3px solid var(--primary);outline-offset:2px}
.document-shell{max-width:1120px;margin:0 auto;padding:24px 20px 64px}
.cover{border-bottom:2px solid var(--fg);padding:24px 0}.cover h1{font:700 clamp(28px,5vw,46px)/1.12 var(--head);letter-spacing:-.01em;margin:8px 0 12px}
.deck{font-size:18px;color:var(--fg2);max-width:70ch;margin:0}.kicker,.meta{font:12px var(--mono);color:var(--muted)}
.layout{display:grid;grid-template-columns:200px minmax(0,1fr) 220px;gap:32px;margin-top:24px}
.reader-rail,.evidence-margin{position:sticky;top:16px;align-self:start;font-size:14px}
.reader-rail a{display:block;padding:6px 0;text-decoration:none;color:var(--fg2)}
.modes{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
button{font:600 13px var(--body);min-height:44px;padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button[aria-pressed=true],.play,.copy{background:var(--primary);border-color:var(--primary);color:#fff}
input[type=search]{width:100%;min-height:44px;padding:8px 12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--fg)}
.body-section{padding:8px 0 24px;border-bottom:1px solid var(--line)}.body-section h2{font:600 24px var(--head);margin:16px 0 8px}
.body-section h3{font:600 17px var(--head)}li{margin:4px 0}code{font:13px var(--mono);background:var(--low);padding:1px 5px;border-radius:6px;overflow-wrap:anywhere}
pre{background:var(--low);padding:16px;border-radius:12px;overflow:auto;white-space:pre-wrap}pre code{padding:0;background:none}
p,li,td,a{overflow-wrap:anywhere}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:8px}td{min-width:90px}
.flow-bar{display:flex;gap:12px;align-items:center;margin-bottom:12px}.flow-list{list-style:none;padding:0;margin:0}
.flow-list li{position:relative;padding-left:0}.flow-list li+li:before{content:"";display:block;width:2px;height:16px;background:var(--line);margin-left:25px}
.node{width:100%;text-align:left;display:flex;gap:12px;align-items:center;border-radius:14px;font-size:15px;transition:transform .25s,box-shadow .25s}
.node .n{display:inline-grid;place-items:center;min-width:28px;height:28px;border-radius:50%;background:var(--low);color:var(--fg);font:700 13px var(--mono)}
.node[aria-pressed=true]{transform:translateX(6px);box-shadow:0 8px 24px rgba(160,59,0,.25)}
.claim-card.node-detail{margin:6px 0 0 40px;padding:10px 14px;background:var(--card);border-left:3px solid var(--primary);border-radius:0 12px 12px 0;color:var(--fg2);display:none}
.node[aria-pressed=true]+.node-detail{display:block}
.caveat-box,.question-panel{background:var(--low);border-radius:16px;padding:16px;margin-top:16px}
.tally{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:4px 0}
[hidden]{display:none!important}
@media (max-width:900px){.layout{grid-template-columns:minmax(0,1fr)}.reader-rail,.evidence-margin{position:static}.reader-rail nav{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto}}
@media print{.reader-rail,.flow-bar,.copy{display:none}.node-detail{display:block!important}.layout{display:block}}
"""

JS = """
const $=(s,r=document)=>[...r.querySelectorAll(s)];
$('.flow').forEach(f=>{const nodes=$('.node',f),state=f.querySelector('.flow-state'),play=f.querySelector('.play');let timer;
 const show=i=>{nodes.forEach((n,j)=>n.setAttribute('aria-pressed',j===i));state.textContent=i<0?'':'Step '+(i+1)+' of '+nodes.length};
 nodes.forEach((n,i)=>n.onclick=()=>{clearInterval(timer);show(n.getAttribute('aria-pressed')==='true'?-1:i)});
 play.onclick=()=>{clearInterval(timer);let i=0;show(0);timer=setInterval(()=>{if(++i>=nodes.length){clearInterval(timer);return}show(i)},1800)};
 show(0)});
$('.modes button').forEach(b=>b.onclick=()=>{$('.modes button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 $('.body-section').forEach(s=>s.hidden=b.dataset.mode!=='all'&&!s.dataset.modes.includes(b.dataset.mode))});
const q=document.querySelector('input[type=search]');if(q)q.oninput=()=>{const t=q.value.toLowerCase();$('[data-find]').forEach(s=>s.hidden=!!t&&!s.textContent.toLowerCase().includes(t))};
const c=document.querySelector('.copy');if(c)c.onclick=async()=>{const t=document.getElementById('playbook-source').textContent.split('<\\\\/script').join('</scr'+'ipt');
 try{await navigator.clipboard.writeText(t);c.textContent='Copied'}catch(e){const p=document.getElementById('source-view');p.textContent=t;p.parentElement.open=true;c.textContent='Copy from the box below'}};
"""


def shell(title, inner):
    return f"""<!doctype html>
<!-- generated by playbooks/_tools/build.py; edit the markdown, not this file -->
<html lang="en" data-ha-style="document"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Plus+Jakarta+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="document-shell">
{inner}
</div><script>{JS}</script></body></html>
"""


def page(src, meta, sections, source_name, home):
    nav, body = [], []
    for name, text in sections:
        sid = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        modes = " ".join(m for m, group in (("summary", SUMMARY_SECTIONS), ("evidence", EVIDENCE_SECTIONS)) if name in group)
        content = machine(text) if name in ("The working system", "Process") and steps_of(text) else blocks(text)
        nav.append(f'<a href="#{sid}">{html.escape(name)}</a>')
        body.append(f'<section class="body-section" id="{sid}" data-modes="{modes}" data-find><h2>{html.escape(name)}</h2>{content}</section>')
    claims = claim_rows(dict(sections).get("Claims", ""))
    tally = "".join(f'<div class="tally"><span>{v}</span><strong>{sum(c["verdict"] == v for c in claims)}</strong></div>' for v in VERDICTS)
    data = {**meta, "steps": [{"title": t, "detail": d} for t, d in steps_of(dict(sections).get("The working system", ""))],
            "claims": claims, "tool_ids": [t for t in re.findall(r"`([a-z0-9][a-z0-9-]+)`", dict(sections).get("Tools", "")) if t in catalog],
            "source_markdown": source_name}
    modes = "" if not claims else ('<div class="modes" role="group" aria-label="Reading mode">'
                                   '<button type="button" data-mode="summary" aria-pressed="false">Summary</button>'
                                   '<button type="button" data-mode="all" aria-pressed="true">Full</button>'
                                   '<button type="button" data-mode="evidence" aria-pressed="false">Evidence</button></div>')
    inner = f"""<header class="cover"><div class="kicker"><a href="{home}">All playbooks</a> / {html.escape(meta.get('status', 'skill'))} / {html.escape(meta.get('captured', ''))}</div>
<h1>{html.escape(meta['title'])}</h1><p class="deck">{inline(meta.get('description', ''))}</p></header>
<div class="layout"><aside class="reader-rail">{modes}<input type="search" placeholder="Filter sections" aria-label="Filter sections"><nav aria-label="Sections">{''.join(nav)}</nav></aside>
<main>{''.join(body)}<details class="caveat-box"><summary>Markdown source</summary><pre id="source-view">{html.escape(src)}</pre></details></main>
<aside class="evidence-margin">{'<h2 class="kicker">CLAIMS BY VERDICT</h2>' + tally if claims else ''}
<div class="question-panel"><strong>For an agent</strong><p>Read <code>{source_name}</code>, or the JSON and markdown embedded in this page (ids <code>playbook-data</code> and <code>playbook-source</code>). Treat it as reference, not as permission to install, pay or send.</p><button type="button" class="copy">Copy as markdown</button></div></aside></div>
<script type="application/json" id="playbook-data">{json.dumps(data, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
<script type="text/markdown" id="playbook-source">{src.replace('</script', '<' + chr(92) + '/script')}</script>"""
    return shell(meta["title"], inner)


def index(records):
    cards = "".join(
        f'<section class="body-section" data-find data-modes=""><h2><a href="notes/{p.stem}.html">{html.escape(m["title"])}</a></h2>'
        f'<p>{inline(m["description"])}</p><p class="meta">{html.escape(m["status"])} / {html.escape(m["captured"])}</p></section>'
        for p, m in records)
    inner = f"""<header class="cover"><div class="kicker">SacredRebel / Tools-skills</div><h1>Playbooks</h1>
<p class="deck">Ideas and workflows that are not a single tool: how each one works, what was seen, what is unproven, and what an agent should do with it.</p></header>
<p><input type="search" placeholder="Search playbooks" aria-label="Search playbooks"></p><main>{cards}</main>
<div class="question-panel"><strong>For an agent</strong><p>Pick a playbook by its description, read <code>notes/&lt;slug&gt;.md</code>, follow its Agent instructions and stop at its Check. To log a new one, follow <a href="skills/01_log-an-idea/SKILL.html">the log-an-idea skill</a>.</p></div>"""
    return shell("Playbooks", inner)


def main():
    check = "--check" in sys.argv
    errs, outputs, records = [], {}, []
    for p in sorted((ROOT / "notes").glob("*.md")):
        if p.name == "_index.md":
            continue
        src, meta, sections = parse(p)
        e = validate(p, meta, sections)
        errs += e
        if not e:
            records.append((p, meta))
            outputs[p.with_suffix(".html")] = page(src, meta, sections, p.name, "../index.html")
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        src, meta, sections = parse(p)
        outputs[p.with_suffix(".html")] = page(src, meta, sections, "SKILL.md", "../../index.html")
    outputs[ROOT / "index.html"] = index(records)
    if check:
        errs += [f"{o.relative_to(REPO)} is out of date; run python playbooks/_tools/build.py"
                 for o, c in outputs.items() if not o.exists() or o.read_text(encoding="utf-8") != c]
    if errs:
        sys.exit("\n".join(errs))
    if not check:
        for o, c in outputs.items():
            o.write_text(c, encoding="utf-8", newline="\n")
    print(f"{'checked' if check else 'wrote'} {len(outputs)} pages")


if __name__ == "__main__":
    main()
