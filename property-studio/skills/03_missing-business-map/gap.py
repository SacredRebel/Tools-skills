"""Huff-model site/use ranking. python gap.py demand.csv supply.csv vacant.csv map.html"""
import csv, html, math, sys
from pathlib import Path

OUTSIDE_KM, OUTSIDE_SQFT = 5.0, 20000  # shortcut: one fixed "shop elsewhere" option; calibrate with real sales data

def km(a, b):
    lat = math.radians((float(a["lat"]) + float(b["lat"])) / 2)
    return math.hypot(float(a["lat"]) - float(b["lat"]), (float(a["lon"]) - float(b["lon"])) * math.cos(lat)) * 111.32

def pull(point, shop):
    return float(shop["sqft"]) / max(km(point, shop), 0.1) ** 2

def rank(demand, supply, vacant):
    results = []
    for site in vacant:
        for cat in sorted({d["category"] for d in demand}):
            rivals = [s for s in supply if s["category"] == cat]
            sales = 0.0
            for d in (d for d in demand if d["category"] == cat):
                mine = pull(d, site)
                total = mine + sum(pull(d, s) for s in rivals) + OUTSIDE_SQFT / OUTSIDE_KM ** 2
                sales += float(d["annual_spend"]) * mine / total
            results.append({"site": site["id"], "use": cat, "sales": sales, "per_sqft": sales / float(site["sqft"])})
    return sorted(results, key=lambda r: -r["sales"])

def page(results, demand, supply, vacant):
    points = demand + supply + vacant
    lats, lons = [float(p["lat"]) for p in points], [float(p["lon"]) for p in points]
    xy = lambda p: (20 + 560 * (float(p["lon"]) - min(lons)) / (max(lons) - min(lons) or 1),
                    380 - 360 * (float(p["lat"]) - min(lats)) / (max(lats) - min(lats) or 1))
    def dots(rows, colour, size, label):
        return "".join(f'<circle cx="{xy(p)[0]:.0f}" cy="{xy(p)[1]:.0f}" r="{size}" fill="{colour}"><title>'
                       f'{html.escape(label(p))}</title></circle>' for p in rows)
    plot = (dots(demand, "#93c5fd", 4, lambda p: "demand " + p["category"]) +
            dots(supply, "#9ca3af", 5, lambda p: "existing " + p["category"]) +
            dots(vacant, "#dc2626", 8, lambda p: "vacant " + p["id"]))
    rows = "".join(f'<tr><td>{html.escape(r["site"])}</td><td>{html.escape(r["use"])}</td><td>${r["sales"]:,.0f}</td>'
                   f'<td>${r["per_sqft"]:,.0f}</td></tr>' for r in results[:30])
    return ('<!doctype html><meta charset="utf-8"><title>Missing businesses</title><style>body{font:16px system-ui;max-width:720px;'
            'margin:32px auto;padding:0 16px}td,th{border-bottom:1px solid #ddd;padding:8px;text-align:left}table{width:100%;'
            'border-collapse:collapse}svg{width:100%;background:#f6f5f0}</style><h1>Missing-business map</h1>'
            '<p>Modeled annual sales, not profit. Verify vacancy and zoning.</p>'
            f'<svg viewBox="0 0 600 400">{plot}</svg><p>Blue: demand. Grey: existing. Red: vacant.</p>'
            f'<table><tr><th>Space</th><th>Use</th><th>Sales a year</th><th>Per sq ft</th></tr>{rows}</table>')

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

if __name__ == "__main__":
    demand, supply, vacant = (load(p) for p in sys.argv[1:4])
    results = rank(demand, supply, vacant)
    Path(sys.argv[4]).write_text(page(results, demand, supply, vacant), encoding="utf-8")
    for r in results[:5]:
        print(r["site"], r["use"], round(r["sales"]))
