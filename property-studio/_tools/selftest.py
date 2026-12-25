"""python _tools/selftest.py : checks the three skill scripts and the renderer."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for d in ["skills/01_showcase-tour", "skills/02_stress-test", "skills/03_missing-business-map", "_tools"]:
    sys.path.insert(0, str(ROOT / d))
import gap, render, stress, tour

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
