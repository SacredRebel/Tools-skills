"""Rebuild routes/*.md and PROMPT.md from the catalog. Run from anywhere: python _tools/routes.py"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://github.com/SacredRebel/Tools-skills"

# key: (title, skill to run, words that pull older catalog entries into the stage)
STAGES = {
    "zoning": ("Zoning and building codes", "07_zoning-envelope", r"\bzoning\b|land.use|building code|setback"),
    "parcels": ("Parcels, listings and ownership", None, r"\bparcel|cadast|geocod|land registr|\bMLS\b|property (data|records|listing)"),
    "market": ("Market, demand and location", "06_growth-hotspots", r"census|isochrone|site selection|demograph|building permit|openstreetmap"),
    "finance": ("Money and feasibility", "05_feasibility", r"pro.?forma|underwrit|real.estate (invest|financ|development)|mortgage|residual land|numpy-financial"),
    "design": ("Floor plans, massing and design", "05_feasibility", r"floor.?plan|massing|architectur(al|e) (design|drawing)|interior design"),
    "bim": ("BIM, CAD and building analysis", "04_plan-to-permit", r"\bIFC\b|\bBIM\b|\bRevit\b|\bDXF\b|\bDWG\b|energy simulation"),
    "construction": ("Construction, estimating and takeoff", None, r"takeoff|cost estimat|construction (project|schedul|manage|estimat|drawing)"),
    "site": ("Site, terrain, scanning and maps", "03_missing-business-map", r"photogramm|gaussian splat|lidar|terrain|flood|geospatial|\bGIS\b"),
    "permits": ("Permits, forms and signatures", "04_plan-to-permit", r"building permit|fill.{0,10}PDF|PDF form|e-?signature|document generation"),
    "sales": ("Showing, selling, leasing and managing", "01_showcase-tour", r"virtual tour|360.{0,10}panorama|property management|real.estate (website|CRM)"),
    "skills": ("Agent skills and MCP servers for property work", None, r"real.estate.{0,30}(skill|agent|mcp)|(skill|mcp).{0,30}(architect|construction|real.estate)"),
}

def collect(catalog):
    extra = {"market": "mesa-mesa pysal-spopt pysal-access leaflet-leaflet udst-urbansim afeld-sodapy shapely-shapely geopandas-contextily overturemaps-overturemaps-py",
             "finance": "salib-salib udst-developer", "permits": "jsvine-pdfplumber pymupdf-pymupdf camelot-dev-camelot elapouya-python-docx-template kozea-weasyprint",
             "design": "furnishup-blueprint3d hypar-io-elements hypar finch3d maket-ai maket"}
    fixed = {i: stage for stage, ids in extra.items() for i in ids.split()}
    skip = set("benproj-clo-atelier drapewright opopina-fashioncraft fashioninsta fashioninsta-pattern-mcp adriendelmas-pattern-making-skill".split())
    out = {k: [] for k in STAGES}
    for e in catalog:
        if e.get("id") in skip:
            continue
        tags = e.get("tags", [])
        stage = next((t[3:] for t in tags if t.startswith("ps-")), None)
        stage = fixed.get(e.get("id"), stage)
        if stage not in STAGES:
            text = f'{e["name"]} {e.get("description", "")}'
            stage = next((k for k, s in STAGES.items() if re.search(s[2], text, re.I)), None)
        if stage:
            out[stage].append(e)
    for rows in out.values():
        rows.sort(key=lambda e: ("property-studio" not in e.get("tags", []), e["name"].lower()))
    return out

def line(e):
    return f'- [{e["name"]}]({e["url"]}): {" ".join(e.get("description", "").split())[:160]}'

def build(catalog):
    stages = collect(catalog)
    files, index, everything = {}, [], []
    for n, (key, (title, skill, _)) in enumerate(STAGES.items(), 1):
        name = f"routes/{n:02d}-{key}.md"
        use = f"Run `../skills/{skill}/SKILL.md`." if skill else "No script yet: research with these, cite source and date."
        files[name] = "\n".join([f"# {title}", "", "## Inputs", "The property's folder: `brief.md`, `sources.md`, country and city.", "",
            "## Process", f"{use} Pick by the property's country; keep the alternatives. Tools tagged for property work are listed first.", "",
            "## Outputs", "Findings in the property folder, with sources.", "", "## Check",
            "Each entry is a catalog record, not a tested tool: confirm it runs and covers this location before relying on it.", "",
            f"## Tools ({len(stages[key])})", *map(line, stages[key]), ""])
        index.append(f"| {title} | `{name}` | {len(stages[key])} |")
        everything += ["", f"## {title} ({len(stages[key])})", *map(line, stages[key])]
    files["routes/README.md"] = "\n".join(["# routes: open only the stage you are in", "", "| Stage | File | Tools |", "|---|---|---|", *index, ""])
    total = sum(map(len, stages.values()))
    files["PROMPT.md"] = "\n".join(["# Property studio: master prompt", "", "Paste this to any AI agent.", "",
        "You are my property agent. You help me find, check, design, price, permit, build, show and run properties.", "",
        f"Your workspace is `property-studio/` in {BASE}. Read `property-studio/AGENTS.md` first, then only the stage file you need.", "",
        "How to work:",
        "1. Ask which property, and its country and city, if `properties/<name>/brief.md` does not say.",
        "2. Go in this order unless told otherwise: zoning, parcels, market, feasibility, design, permits, stress test, construction, sales.",
        "3. At each stage run the skill if there is one, then use the tools below. Try two tools before saying something cannot be done.",
        "4. Every number gets a source and date, or is marked as an assumption.",
        "5. Ask me before installing, downloading, paying, publishing or sending anything. Never send anything to an authority.",
        "6. Never push my property data to a public repo.", "",
        f"## All tools and skills ({total})", *everything, ""])
    return files, total

if __name__ == "__main__":
    catalog = json.loads((ROOT.parent / "catalog/tools.json").read_text(encoding="utf-8"))
    files, total = build(catalog)
    for name, text in files.items():
        (ROOT / name).parent.mkdir(exist_ok=True)
        (ROOT / name).write_text(text, encoding="utf-8", newline="\r\n")
    print(total, "tools routed")
