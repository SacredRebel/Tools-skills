"""python _tools/selftest.py : checks the three skill scripts and the renderer."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for d in ["skills/01_showcase-tour", "skills/02_stress-test", "skills/03_missing-business-map", "skills/04_plan-to-permit",
          "skills/05_feasibility", "skills/06_growth-hotspots", "skills/07_zoning-envelope", "_tools"]:
    sys.path.insert(0, str(ROOT / d))
import check, feasibility, gap, hotspots, render, stress, tour

cfg = json.loads((ROOT / "skills/01_showcase-tour/tour.example.json").read_text(encoding="utf-8"))
assert "House A" in tour.build(cfg)
cfg["houses"][0]["start"] = "attic"
try:
    tour.build(cfg)
    raise AssertionError("bad room accepted")
except ValueError:
    print("tour ok")

p = json.loads((ROOT / "_templates/property/inputs.json").read_text(encoding="utf-8"))
r = stress.run(p, n=2000)
assert r["p10"] < r["p50"] < r["p90"]
assert round(r["year1_cash_flow"]) == 419000  # 40000*24*0.9 - 250000 - 3,000,000*0.065
assert abs(r["breaking_occupancy"] - 445000 / 960000) < 1e-9
assert stress.run(dict(p, occupancy=0.6), n=2000)["p50"] < r["p50"]
assert stress.payment(100, 0, 10) == 10 and stress.payment(100, 0.1, 0) == 10
print("stress ok")

site = {"id": "A", "lat": "0", "lon": "0", "sqft": "5000"}
demand = [{"lat": "0", "lon": "0.001", "category": c, "annual_spend": "1000000"} for c in ("grocery", "gym")]
supply = [{"lat": "0", "lon": "0.001", "category": "gym", "sqft": "5000"}]
res = gap.rank(demand, supply, [site])
assert res[0]["use"] == "grocery" and res[0]["sales"] > res[1]["sales"]
assert "vacant A" in gap.page(res, demand, supply, [site])
print("gap ok")

page = render.render((ROOT / "skills/02_stress-test/SKILL.md").read_text(encoding="utf-8"))
assert "<h2>Inputs</h2>" in page and "<ol>" in page
print("render ok")

plan = json.loads((ROOT / "skills/04_plan-to-permit/plan.example.json").read_text(encoding="utf-8"))
assert all(ok for _, ok in check.check(plan))
plan["building"]["setbacks_m"]["north"] = 2.0
assert ("setback north", False) in check.check(plan)
print("check ok")

site = json.loads((ROOT / "skills/05_feasibility/site.example.json").read_text(encoding="utf-8"))
# the reel's own figures: value 8.2M - costs 5.0M - land 1.4M = 1.8M; with a 1.5M target, at most 1.7M for land
one = {"name": "x", "spaces": [{"use": "u", "area": 1, "rent": 492000, "cost": 5000000, "occupancy": 1, "expense_share": 0}]}
got = feasibility.evaluate(one, dict(site, soft_share=0, financing_share=0, contingency_share=0))
assert round(got["value"]) == 8200000 and round(got["profit"]) == 1800000 and round(got["max_land_price"]) == 1700000
assert len(list(feasibility.floor_mixes([100, 100], {"a": {}, "b": {}}))) == 4
assert feasibility.screen([{"id": "full", "lot_sqft": 100, "allowed_far": 1, "built_sqft": 90, "ask": 5},
                           {"id": "empty", "lot_sqft": 100, "allowed_far": 2, "built_sqft": 10, "ask": 5}])[0]["id"] == "empty"
print("feasibility ok")

areas = [{"name": n, "new_residents": "1000", "household_size": "2.5", "new_jobs": "500", "jobs_living_here_share": "0.4",
          "homes_permitted": h} for n, h in (("tight", "100"), ("built", "900"))]
assert hotspots.rank(areas)[0]["name"] == "tight" and hotspots.rank(areas)[0]["gap"] == 500
assert round(hotspots.rate_needed(2, 5), 4) == 0.1487
print("hotspots ok")

import routes
files, total = routes.build([{"name": "x", "url": "u", "description": "Zoning code reader", "tags": []}])
assert total == 1 and "Zoning code reader" in files["routes/01-zoning.md"]
print("routes ok")

import envelope
z = json.loads((ROOT / "skills/07_zoning-envelope/zone.example.json").read_text(encoding="utf-8"))
e = envelope.envelope(z)
# 20x40: inside setbacks 16x26=416, coverage 320; 3 storeys=960; FAR 1.2*800=960
assert (e["footprint_m2"], e["storeys"], e["floor_area_m2"], e["max_units_by_density"]) == (320, 3, 960, 5)
z["rules"]["max_far"] = 0.5
assert envelope.envelope(z)["floor_area_m2"] == 400 and envelope.envelope(z)["binding"] == "floor area ratio"
print("envelope ok")
