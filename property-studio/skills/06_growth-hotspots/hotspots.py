"""Rank areas by housing demand against permitted supply. python hotspots.py areas.csv"""
import csv, sys

def rank(rows):
    out = []
    for r in rows:
        wanted = float(r["new_residents"]) / float(r["household_size"]) + float(r["new_jobs"]) * float(r["jobs_living_here_share"])
        out.append({"name": r["name"], "wanted": wanted, "gap": wanted - float(r["homes_permitted"])})
    return sorted(out, key=lambda a: -a["gap"])

def scenarios(price, years=5, rates=(0.02, 0.05, 0.08)):
    return {rate: price * (1 + rate) ** years for rate in rates}

def rate_needed(multiple, years):
    return multiple ** (1 / years) - 1

if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        for a in rank(csv.DictReader(f)):
            print(f"{a['name']}: households wanted {a['wanted']:.0f}, gap {a['gap']:.0f}")
