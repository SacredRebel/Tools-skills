"""Rank development or conversion options. python feasibility.py site.json options.json"""
import itertools, json, sys

def evaluate(option, site):
    noi = sum(s["area"] * s["rent"] * s["occupancy"] * (1 - s["expense_share"]) for s in option["spaces"])
    build = sum(s["area"] * s["cost"] for s in option["spaces"])
    cost = build * (1 + site["soft_share"] + site["financing_share"] + site["contingency_share"])
    value = noi / site["cap_rate"]
    return {"name": option["name"], "noi": noi, "cost": cost, "value": value,
            "profit": value - cost - site["land_price"], "max_land_price": value - cost - site["target_profit"]}

def rank(options, site):
    return sorted((evaluate(o, site) for o in options), key=lambda r: -r["profit"])

def floor_mixes(floors, uses):
    """Every use on every floor. floors: list of areas. uses: {name: {rent, cost, occupancy, expense_share}}."""
    for combo in itertools.product(uses, repeat=len(floors)):
        yield {"name": " / ".join(combo), "spaces": [dict(uses[u], use=u, area=a) for u, a in zip(combo, floors)]}

def screen(parcels):
    """Least used first. CSV rows: id, lot_sqft, allowed_far, built_sqft, ask."""
    rows = []
    for p in parcels:
        allowed = float(p["lot_sqft"]) * float(p["allowed_far"])
        rows.append({"id": p["id"], "used": float(p["built_sqft"]) / allowed, "unused_sqft": allowed - float(p["built_sqft"]),
                     "ask_per_unused_sqft": float(p["ask"]) / max(allowed - float(p["built_sqft"]), 1)})
    return sorted(rows, key=lambda r: r["used"])

if __name__ == "__main__":
    site, options = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3])
    for r in rank(options, site):
        print(f"{r['name']}: profit {r['profit']:,.0f} | value {r['value']:,.0f} | cost {r['cost']:,.0f} | most for land {r['max_land_price']:,.0f}")
