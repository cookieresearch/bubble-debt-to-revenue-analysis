#!/usr/bin/env python3
"""Size of each buildout relative to the economy: financing, debt and revenue as % of GDP.

Standard library only. Run after compute_ratios.py:

    python3 aggregate/compute_scale.py

Reads   aggregate/ratios_by_year.csv      (yearly capex, capital raised, debt raised, debt outstanding, revenue)
        aggregate/cumulative_by_year.csv  (cumulative debt raised since each boom's start, break year)
        each bubble folder's data.csv     (metric = nominal_gdp)
Writes  aggregate/scale_by_year.csv       (every series and year, each share with low/high)
        aggregate/scale_tables.md         (the same numbers as Markdown tables for the report)

Ranges: share_low = numerator_low / gdp_high, share_high = numerator_high / gdp_low
(conservative interval arithmetic, not a statistical confidence interval).
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# label, folder, substring of the series in ratios_by_year.csv, exact series in cumulative_by_year.csv,
# which column is "investment in the year", how to describe it, scope caveat
SERIES = [
    ("British railways", "01-british-railway-mania-1840s", "UK railways", "UK railways",
     "capex", "railway investment (Mitchell)", "UK railways over UK GDP"),
    ("US railroads, first wave", "02-us-railroads-1865-1895", "Poor's", "US railroads, first wave (1868-1878)",
     "cap_raised", "debt + equity raised at par value (upper bound: includes watered stock)", "US railroads over US GDP"),
    ("US railroads, second wave", "02-us-railroads-1865-1895", "Poor's", "US railroads, second wave (1879-1890)",
     "cap_raised", "debt + equity raised at par value (upper bound: includes watered stock)", "US railroads over US GDP"),
    ("US electric utilities", "03-us-1920s-radio-and-electric-utilities", "US electric utilities", "US electric utilities",
     "cap_raised", "new capital of ALL public utilities (broader than electric)", "US public utilities over US GNP"),
    ("Radio (RCA)", "03-us-1920s-radio-and-electric-utilities", "RCA", "RCA (radio)",
     None, "no investment series", "one company over US GNP"),
    ("US telecom", "04-dotcom-telecom-1996-2002", "US telecom carriers", "US telecom carriers",
     "capex", "carrier capital spending (Census)", "US telecom carriers over US GDP"),
    ("US dot-com", "04-dotcom-telecom-1996-2002", "US internet companies", "US dot-com (internet companies)",
     "cap_raised", "venture capital + IPO proceeds", "US internet companies over US GDP"),
    ("US shale", "05-us-shale-2010-2016", "S29", "US shale, 29 public producers",
     "capex", "capital spending of 29 public producers (understates the sector)", "29 producers over US GDP"),
    ("AI and data centres", "06-ai-datacenters-2023-2026", "AI market: Fed Fig. A", "AI, composite calendar-year revenue",
     "capex", "capital spending of five hyperscalers (worldwide; excludes other builders)", "worldwide spending over US GDP"),
]


def num(row, key):
    try:
        return float(row.get(key, ""))
    except (TypeError, ValueError):
        return None


def triple(row, key):
    v = num(row, key)
    if v is None:
        return None
    lo, hi = num(row, key + "_low"), num(row, key + "_high")
    return (v, lo if lo is not None else v, hi if hi is not None else v)


def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def gdp_by_year(folder):
    out = {}
    for r in load(os.path.join(ROOT, folder, "data.csv")):
        if r["metric"] == "nominal_gdp":
            out[int(r["year"])] = (float(r["value"]), float(r["value_low"]), float(r["value_high"]), r["scope"], r["quality_note"])
    return out


def share(t, g):
    """t = (value, low, high) numerator; g = (value, low, high) GDP -> percent of GDP with range."""
    if t is None or g is None:
        return None
    return (100.0 * t[0] / g[0], 100.0 * min(t[1], t[0]) / g[2], 100.0 * max(t[2], t[0]) / g[1])


def f(t, digits=2):
    if t is None:
        return "n/a"
    fmt = "%%.%df" % digits
    return (fmt + "%% (" + fmt + "–" + fmt + ")") % t


def amount(t):
    if t is None:
        return "n/a"
    v = t[0]
    if abs(v) >= 1000:
        return "{:,.0f}".format(v)
    return "%.1f" % v


def main():
    ratios = load(os.path.join(HERE, "ratios_by_year.csv"))
    cum = load(os.path.join(HERE, "cumulative_by_year.csv"))
    rows, summary, per_bubble = [], [], []
    for label, folder, sub, cname, inv_key, inv_desc, scope in SERIES:
        gdp = gdp_by_year(folder)
        crows = sorted([r for r in cum if r["series"] == cname], key=lambda r: int(r["year"]))
        ry = {}
        for r in ratios:
            if sub in r["series"] and "ICC basis" not in r["series"]:
                ry[int(r["year"])] = r
        unit = crows[0]["label"].split("(")[-1].rstrip(")") if crows else ""
        brk = next((int(r["year"]) for r in crows if r["role"]), None)
        series_rows = []
        for c in crows:
            y = int(c["year"])
            g = gdp.get(y)
            gt = (g[0], g[1], g[2]) if g else None
            r = ry.get(y, {})
            inv = triple(r, inv_key) if inv_key else None
            d = {
                "series": label, "unit": unit, "year": y, "boom_year": c["boom_year"], "role": c["role"],
                "gdp": gt, "gdp_note": (g[4] if g else ""),
                "invest": inv, "invest_basis": inv_desc,
                "debt_raised": triple(r, "debt_raised"),
                "debt_out": triple(c, "debt_out") or triple(r, "debt_out"),
                "cum_debt": triple(c, "cum_debt"),
                "revenue": triple(c, "revenue") or triple(r, "revenue"),
                "debt_basis": c["debt_basis"], "scope": scope,
            }
            for k in ("invest", "debt_raised", "debt_out", "cum_debt", "revenue"):
                d[k + "_pct"] = share(d[k], gt)
            series_rows.append(d)
        rows.extend(series_rows)
        with_inv = [d for d in series_rows if d["invest_pct"] is not None]
        peak = max(with_inv, key=lambda d: d["invest_pct"][0]) if with_inv else None
        at = next((d for d in series_rows if d["year"] == brk), series_rows[-1])
        summary.append((label, peak, at, inv_desc, scope))
        per_bubble.append((label, unit, inv_desc, scope, series_rows))

    # ---- csv
    cols = ["series", "unit", "year", "boom_year", "role", "invest_basis", "debt_basis", "scope"]
    keys = ["gdp", "invest", "debt_raised", "debt_out", "cum_debt", "revenue",
            "invest_pct", "debt_raised_pct", "debt_out_pct", "cum_debt_pct", "revenue_pct"]
    with open(os.path.join(HERE, "scale_by_year.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols + [k + s for k in keys for s in ("", "_low", "_high")] + ["gdp_note"])
        for d in rows:
            line = [d[c] for c in cols]
            for k in keys:
                t = d[k]
                line += ["", "", ""] if t is None else ["%.4f" % x for x in t]
            w.writerow(line + [d["gdp_note"]])

    # ---- markdown tables
    md = []
    md.append("SUMMARY")
    md.append("| Buildout | Peak year of investment | Investment in that year, % of GDP | Break year (AI: latest) | Debt raised in the boom to that year, % of GDP | Debt outstanding, % of GDP | Industry revenue, % of GDP | What \"investment\" is |")
    md.append("|---|---|---|---|---|---|---|---|")
    for label, peak, at, inv_desc, scope in summary:
        md.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            label, peak["year"] if peak else "n/a", f(peak["invest_pct"]) if peak else "n/a", at["year"],
            f(at["cum_debt_pct"]), f(at["debt_out_pct"]), f(at["revenue_pct"]), inv_desc))
    for label, unit, inv_desc, scope, srows in per_bubble:
        md.append("")
        md.append("SERIES %s | %s | %s | %s" % (label, unit, inv_desc, scope))
        md.append("| Year | Year of boom | GDP | Investment in year | Investment, % of GDP | Debt raised in year, % of GDP | Cumulative debt raised in boom | Cumulative debt, % of GDP | Debt outstanding, % of GDP | Revenue, % of GDP |")
        md.append("|---|---|---|---|---|---|---|---|---|---|")
        for d in srows:
            md.append("| %s%s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                d["year"], " (%s)" % d["role"].split(" ")[0] if d["role"] else "", d["boom_year"], amount(d["gdp"]),
                amount(d["invest"]), f(d["invest_pct"]), f(d["debt_raised_pct"]), amount(d["cum_debt"]),
                f(d["cum_debt_pct"]), f(d["debt_out_pct"]), f(d["revenue_pct"])))
    with open(os.path.join(HERE, "scale_tables.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("wrote scale_by_year.csv (%d rows) and scale_tables.md" % len(rows))
    for label, peak, at, _, _ in summary:
        print("%-28s peak invest %s %s | at %s cum debt %s | debt out %s | revenue %s" % (
            label, peak["year"] if peak else "-", f(peak["invest_pct"]) if peak else "n/a", at["year"],
            f(at["cum_debt_pct"]), f(at["debt_out_pct"]), f(at["revenue_pct"])))


if __name__ == "__main__":
    main()
