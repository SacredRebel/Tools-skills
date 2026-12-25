"""Check plan values against plot and local rules. python check.py plan.json"""
import json, sys

def check(p):
    b, r = p["building"], p["rules"]
    out = [("coverage", b["footprint_m2"] / p["plot"]["area_m2"] <= r["max_coverage"]),
           ("height", b["height_m"] <= r["max_height_m"]),
           ("storeys", b["storeys"] <= r["max_storeys"])]
    out += [(f"setback {side}", d >= r["min_setback_m"]) for side, d in b["setbacks_m"].items()]
    for s in sorted({x["storey"] for x in p["rooms"]}):
        rooms = sum(x["area_m2"] for x in p["rooms"] if x["storey"] == s)
        out.append((f"storey {s}: rooms fit inside footprint", rooms <= b["footprint_m2"]))
    return out

if __name__ == "__main__":
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    print("Rules:", plan["rules"]["source"], plan["rules"]["date"])
    for name, ok in check(plan):
        print("pass" if ok else "FAIL", name)
