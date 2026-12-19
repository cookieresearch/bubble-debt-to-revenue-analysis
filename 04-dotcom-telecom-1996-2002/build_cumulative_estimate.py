#!/usr/bin/env python3
"""US telecom 1996-2003 and dot-com 1995-2003: cumulative net debt against
cumulative revenue.

Standard library only. Reads data.csv in this folder (read-only) and writes
cumulative_estimate.csv and cumulative_estimate.md next to it.

    python3 04-dotcom-telecom-1996-2002/build_cumulative_estimate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

ST = "US telecom carriers"
SD = "US dot-com (internet companies)"
UNIT = "USD bn"
IRS = "US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long)"

PARAMS = {
    # E1: telecom revenue 2003 / revenue 2002. Central None = the observed 2002 / 2001 ratio.
    "g2003": (None, 0.93, 1.03),
    # E2: multiplier on the estimated dot-com revenue of 1995-1997
    "dot_mult": (1.0, 0.5, 2.0),
}


def build(p, P=None):
    P = P or L.Picker(HERE)
    stock = {y: P(y, "debt_outstanding", [IRS], fs="stock", use="Telecom debt outstanding (IRS)") for y in range(1995, 2004)}
    flow = {y: P(y, "debt_raised", ["US telecom corporations, IRS SOI: NET change in notes and bonds payable during year"],
                 fs="flow", use="Telecom net change in debt (range of the cumulative)") for y in range(1996, 2004)}
    rev = {y: P(y, "revenue", ["US telecom carriers: total telecommunications revenues"], fs="flow",
                use="Telecom revenue (FCC)") for y in range(1995, 2003)}
    c, l, h = p["g2003"]
    g = rev[2002][0] / rev[2001][0]
    c = g if c is None else c
    rev03 = (rev[2002][0] * c, rev[2002][1] * l, rev[2002][2] * h)
    cum, rv, run = {}, {}, None
    for y in range(1996, 2004):
        run = flow[y] if run is None else L.add(run, flow[y])
        cen = stock[y][0] - stock[1995][0]
        cum[y] = ((cen, min(run[1], cen), max(run[2], cen)), L.DERIVED)
        rv[y] = (rev[y], L.DATA) if y < 2003 else (rev03, L.EST)
    rows = L.make_series(ST, UNIT, 1996, range(1996, 2004), cum, rv, stock,
                         pre=dict(debt_out=stock[1995], cum_debt=L.iv(0), debt_basis=L.DATA,
                                  revenue=rev[1995], revenue_basis=L.DATA))

    # ---- dot-com: no debt row exists; revenue proxy observed from 1998
    proxy = {y: P(y, "revenue", ["US internet companies (proxy): retail e-commerce sales + online advertising"],
                  fs="flow", use="Dot-com revenue proxy (e-commerce + online advertising)") for y in range(1998, 2004)}
    ads = {y: P(y, "revenue", ["US internet companies: online advertising revenue"], fs="flow",
                use="E2: online advertising revenue")[0] for y in (1996, 1997, 1998)}
    k = proxy[1998][0] / ads[1998]
    ads[1995] = ads[1996] * ads[1996] / ads[1997]
    m, ml, mh = p["dot_mult"]
    drev, dcum = {}, {}
    for y in range(1995, 2004):
        if y < 1998:
            v = ads[y] * k
            drev[y] = ((v * m, v * ml, v * mh), L.EST)
        else:
            drev[y] = (proxy[y], L.DATA)
        dcum[y] = (L.iv(0), L.EST)
    rows += L.make_series(SD, UNIT, 1995, range(1995, 2004), dcum, drev, {y: L.iv(0) for y in range(1995, 2004)},
                          pre=dict(debt_out=L.iv(0), cum_debt=L.iv(0), debt_basis=L.EST))
    build.info = dict(g=g, rev03=rev03, k=k, ads=ads, stock=stock, rev=rev, drev=drev)
    return rows


def main():
    P = L.Picker(HERE)
    build(PARAMS)
    PARAMS["g2003"] = (build.info["g"], 0.93, 1.03)
    rows = build(PARAMS, P)
    i = build.info
    L.write_csv(HERE, rows)
    ht, at = L.ratio_cc(rows, ST, 2001), L.ratio_ca(rows, ST, 2001)
    hp, ap = L.ratio_cc(rows, ST, 2000), L.ratio_ca(rows, ST, 2000)
    r01, r03 = L.row_of(rows, ST, 2001), L.row_of(rows, ST, 2003)
    sens = L.sensitivity_table(build, PARAMS, [
        ("E1", "Telecom revenue 2003 / revenue 2002", "g2003"),
        ("E2", "Multiplier on estimated dot-com revenue 1995\u201397", "dot_mult")],
        [("Telecom, cumulative debt / cumulative revenue, 2001", lambda r: L.ratio_cc(r, ST, 2001)),
         ("Same ratio, 2003", lambda r: L.ratio_cc(r, ST, 2003))])
    t_dot = L.md_table(["Year", "Online advertising revenue, USD bn", "x ratio k", "Estimated revenue proxy, USD bn"],
                       [[y, "%.3f%s" % (i["ads"][y], " (extrapolated)" if y == 1995 else " (observed)"),
                         "%.3f" % i["k"], L.fr(i["drev"][y][0])] for y in (1995, 1996, 1997)])
    md = """# US telecom 1996\u20132003 and dot-com 1995\u20132003: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low\u2013high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

- **Telecom, 1996\u20132003.** Starts in 1996, the year of the Telecommunications Act and the boom start of the report's Table 34; the break is 2001 (defaults 2001\u20132002); followed to 2003, two years after. Base: end-1995.
- **Dot-com, 1995\u20132003.** Starts in 1995 (Table 34); the break is 2000. **Debt is zero by construction**: `data.csv` has no debt row for internet companies, which were financed by venture capital and share issues, and the report treats their debt as negligible and not quantified. The zero is an assumption, not a measurement; convertible bonds issued by a few internet companies in 1999\u20132000 are not captured. The series is kept so that the contrast with telecom is explicit and so that cumulative revenue is available.

**Table C4.1.** Result, central (low\u2013high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| Telecom | 2000 (capex peak) | {cdp} | {crp} | {hp} | {ap} |
| Telecom | 2001 (break; debt-stock peak) | {cd} | {cr} | {ht} | {at} |
| Dot-com | 2000 (break) | 0 (assumed) | {crd} | 0 | 0 |

The telecom figures to 2002 use no estimate made here. They equal the cumulative columns of the report's Table 16, because both start in 1996.

**Table C4.2.** US telecom carriers, USD billion, central (low\u2013high)

{tt}

**Table C4.3.** US internet companies, USD billion, central (low\u2013high)

{td}

Notes: "Debt basis" describes the cumulative debt figure. Telecom cumulative net debt is debt outstanding at year-end minus debt outstanding at end-1995, both from IRS corporate tax-return balance sheets ("derived from data"). Its range is the running sum of the low and high values that `data.csv` gives for each year's net change, as in the report's Table 16; subtracting the stock ranges directly would give a wider and less informative range because the stock errors are largely common to both dates. The debt includes pre-boom legacy debt in the base, so the cumulative figure is the increase only. The 2002 and 2003 stocks include cable distribution after an industry reclassification (about 35\u201345 too high on a like-for-like basis), and the fall in 2002\u20132003 includes debt cancelled in bankruptcy.

## 2. What is data and what is estimated

**Table C4.4.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Telecom debt outstanding | 1995\u20132003 | Data | IRS Statistics of Income, Corporation Source Book |
| Telecom revenue | 1995\u20132002 | Data | FCC, Trends in Telephone Service |
| Telecom revenue | 2003 | **Estimated** | E1 |
| Dot-com debt | 1995\u20132003 | **Assumed zero** (flag: estimated) | No debt row exists |
| Dot-com revenue proxy | 1998\u20132003 | Data (proxy) | Census retail e-commerce + IAB/PwC online advertising |
| Dot-com revenue proxy | 1995\u20131997 | **Estimated** | E2 |

**Table C4.5.** `data.csv` rows used

{inputs}

## 3. The estimates

### 3.1 E1: telecom revenue in 2003

- **Why needed.** The window runs two years past the break; `data.csv` has no FCC revenue for 2003.
- **Method and formula.** revenue(2003) = revenue(2002) x [revenue(2002) / revenue(2001)] = {r02:.1f} x {g:.4f}: the last observed rate of change is carried forward one year. Range: 0.93 to 1.03 times the low and high of 2002 revenue. No second observed series for 2003 is in `data.csv`.
- **Result.** {rev03}.
- **Effect.** Only the 2003 row. The break-year ratio does not use it.
- **What would replace it.** The FCC's Telecommunications Industry Revenues report for 2003.

### 3.2 E2: dot-com revenue proxy for 1995\u20131997

- **Why needed.** The Census retail e-commerce series starts in 1998; the boom starts in 1995.
- **Method.** Online advertising revenue, observed for 1996 and 1997 (IAB/PwC), is scaled by the 1998 ratio of the full proxy to advertising. For 1995, advertising is extrapolated backwards at the 1996\u20131997 growth rate.
- **Formula.** proxy(y) = ads(y) x k, with k = proxy(1998) / ads(1998) = 6.59 / 1.92 = {k:.3f}; ads(1995) = ads(1996)^2 / ads(1997). Range: half to double, because e-commerce probably grew faster than advertising before 1998 (which would make these figures too high).
- **Result.**

**Table C4.6.** Dot-com revenue estimate for 1995\u20131997

{t_dot}

- **Effect.** None on any debt ratio, since dot-com debt is zero by construction; it adds {dsum:.1f} to cumulative revenue ({dshare:.0f}% of the 1995\u20132000 total).
- **What would replace it.** Company revenue from filings of the listed internet companies.

## 4. Sensitivity

**Table C4.7.** Effect of each estimate on the telecom cumulative ratio (all other inputs at central values)

{sens}

Neither estimate moves the telecom break-year ratio. E2 does not move any ratio.

## 5. Limits

- The numerator (IRS filers) and denominator (FCC carriers) are different populations, and revenue includes legacy voice. Against "new" revenue only, the telecom ratio is many times higher (report Table 4).
- Net change in debt, not gross issuance.
- Vendor-financing commitments (19.9 at the end-2000 peak) are a separate off-balance-sheet line (report Table 16) and are added only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`.
- Recomputing by hand, telecom 2001: cumulative debt = 527.864 \u2212 158.888 = {cdc:.3f}; cumulative revenue = 211.782 + 231.168 + 246.392 + 268.505 + 292.762 + 301.800 = {crc:.3f}; ratio = {htc:.4f}.
""".format(
        cdp=L.fr(L.row_of(rows, ST, 2000)["cum_debt"]), crp=L.fr(L.row_of(rows, ST, 2000)["cum_revenue"]),
        hp=L.fr(hp, True), ap=L.fr(ap, True), cd=L.fr(r01["cum_debt"]), cr=L.fr(r01["cum_revenue"]),
        ht=L.fr(ht, True), at=L.fr(at, True), crd=L.fr(L.row_of(rows, SD, 2000)["cum_revenue"]),
        tt=L.series_table(rows, ST), td=L.series_table(rows, SD), inputs=P.inputs_table(),
        r02=i["rev"][2002][0], g=i["g"], rev03=L.fr(i["rev03"]), k=i["k"], t_dot=t_dot,
        dsum=sum(i["drev"][y][0][0] for y in (1995, 1996, 1997)),
        dshare=100 * sum(i["drev"][y][0][0] for y in (1995, 1996, 1997)) / L.row_of(rows, SD, 2000)["cum_revenue"][0],
        sens=sens, cdc=r01["cum_debt"][0], crc=r01["cum_revenue"][0], htc=ht[0])
    L.write_md(HERE, md)
    print("04 telecom: 2001 %s / %s; dot-com: zero debt by construction" % (L.fr(ht, True), L.fr(at, True)))


if __name__ == "__main__":
    main()
