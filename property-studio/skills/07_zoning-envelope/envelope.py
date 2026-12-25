"""Largest building allowed on a rectangular lot. python envelope.py zone.json"""
import json, sys

def envelope(z):
    w, d, r = z["lot"]["width_m"], z["lot"]["depth_m"], z["rules"]
    lot = w * d
    inside = max(w - 2 * r["side_m"], 0) * max(d - r["front_m"] - r["rear_m"], 0)
    footprint = min(inside, lot * r["max_coverage"]) if r.get("max_coverage") else inside
    storeys = int(r["max_height_m"] // r.get("storey_height_m", 3.2))
    by_height, by_far = footprint * storeys, lot * r["max_far"] if r.get("max_far") else None
    area = by_height if by_far is None else min(by_height, by_far)
    units = int(lot // r["lot_area_per_unit_m2"]) if r.get("lot_area_per_unit_m2") else None
    return {"footprint_m2": footprint, "storeys": storeys, "floor_area_m2": area,
            "binding": "floor area ratio" if by_far is not None and by_far < by_height else "setbacks, coverage and height",
            "max_units_by_density": units}

if __name__ == "__main__":
    z = json.load(open(sys.argv[1], encoding="utf-8"))
    missing = [k for k in z["rules"] if k not in z.get("citations", {})]
    print(json.dumps(envelope(z), indent=1))
    print("rules without a citation:", ", ".join(missing) or "none")
