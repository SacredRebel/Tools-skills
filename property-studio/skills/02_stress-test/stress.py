"""Monte Carlo stress test for one income property. python stress.py inputs.json report.html"""
import html, json, random, sys
from pathlib import Path

def payment(balance, rate, years):
    """Yearly debt payment; years=0 means interest only."""
    if not years or not rate:
        return balance * rate if not years else balance / years
    return balance * rate / (1 - (1 + rate) ** -years)

def path(p, rng):
    rent, costs, rate, balance, flows = p["rent_per_sqft_year"], p["fixed_costs_year"], p["loan_rate"], p["loan_amount"], []
    amort = p["amortization_years"]
    pay = payment(balance, rate, amort)
    for year in range(1, 11):
        if year > 1:
            rent *= 1 + rng.gauss(p["rent_growth"], p["rent_growth_sd"])
            costs *= 1 + rng.gauss(p["cost_growth"], p["cost_growth_sd"])
        if year == p["refi_year"]:
            rate = max(0.0, rng.gauss(p["refi_rate_mean"], p["refi_rate_sd"]))
            pay = payment(balance, rate, max(amort - year + 1, 1) if amort else 0)
        occ = rng.gauss(p["occupancy"], p["occupancy_sd"])
        if rng.random() < p["recession_chance_year"]:
            occ -= p["recession_occupancy_drop"]
        if rng.random() < p["tenant_loss_chance_year"]:
            occ -= p["tenant_loss_share"]
        surprise = p["surprise_cost"] if rng.random() < p["surprise_cost_chance_year"] else 0
        flows.append(p["area_sqft"] * rent * min(max(occ, 0.0), 1.0) - costs - pay - surprise)
        if amort:
            balance = max(balance - (pay - balance * rate), 0)
    return flows

def run(p, n=10000, seed=1):
    rng = random.Random(seed)
    paths = [path(p, rng) for _ in range(n)]
    totals = sorted(sum(f) for f in paths)
    debt = payment(p["loan_amount"], p["loan_rate"], p["amortization_years"])
    full = p["area_sqft"] * p["rent_per_sqft_year"]
    return {
        "p10": totals[n // 10], "p50": totals[n // 2], "p90": totals[n * 9 // 10],
        "share_total_loss": sum(t < 0 for t in totals) / n,
        "share_any_bad_year": sum(min(f) < 0 for f in paths) / n,
        "year1_cash_flow": full * p["occupancy"] - p["fixed_costs_year"] - debt,
        "breaking_occupancy": (p["fixed_costs_year"] + debt) / full,
        "cost_ceiling": full * p["occupancy"] - debt,
    }

def report(p, r):
    money = lambda v: f"{'-' if v < 0 else ''}${abs(v):,.0f}"
    rows = [("Downside (P10), 10-year cash flow", money(r["p10"])), ("Baseline (P50)", money(r["p50"])),
            ("Upside (P90)", money(r["p90"])), ("Paths losing money over 10 years", f"{r['share_total_loss']:.1%}"),
            ("Paths with at least one losing year", f"{r['share_any_bad_year']:.1%}"),
            ("Year-one cash flow from your inputs", money(r["year1_cash_flow"])),
            ("Occupancy where year one breaks even", f"{r['breaking_occupancy']:.0%}"),
            ("Fixed costs where year one breaks even", money(r["cost_ceiling"]))]
    table = lambda data: "".join(f"<tr><td>{html.escape(str(a))}</td><td>{html.escape(str(b))}</td></tr>" for a, b in data)
    return ('<!doctype html><meta charset="utf-8"><title>Stress test</title><style>body{font:16px system-ui;max-width:720px;'
            'margin:32px auto;padding:0 16px}td{border-bottom:1px solid #ddd;padding:8px}table{width:100%;border-collapse:collapse}</style>'
            '<h1>Property stress test</h1><p>Modeled, not a forecast. Before tax and sale value. 10,000 paths.</p>'
            f'<table>{table(rows)}</table><h2>Assumptions</h2><table>{table(p.items())}</table>')

if __name__ == "__main__":
    inputs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    result = run(inputs)
    Path(sys.argv[2]).write_text(report(inputs, result), encoding="utf-8")
    print(json.dumps({k: round(v, 3) for k, v in result.items()}, indent=1))
