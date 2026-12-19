#!/usr/bin/env python3
"""US shale (29 public producers) 2010-2018: cumulative net debt against
cumulative revenue.

Standard library only. Reads data.csv in this folder (read-only) and writes
cumulative_estimate.csv and cumulative_estimate.md next to it.

    python3 05-us-shale-2010-2016/build_cumulative_estimate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

S = "US shale, 29 public producers"
UNIT = "USD bn"
S29 = "29 US-focused public shale E&Ps"

PARAMS = {
    # E1: net debt raised in 2010 as a share of 2010 capex.
    # Central None = the observed 2011-2014 ratio of net debt raised to capex.
    "ratio2010": (None, 0.0, 0.22),
}


def build(p, P=None):
    P = P or L.Picker(HERE)
    stock = {y: P(y, "debt_outstanding", [S29], fs="stock", use="Long-term debt outstanding") for y in range(2010, 2019)}
    flow = {y: P(y, "debt_raised", [S29], fs="flow", use="Net change in long-term debt") for y in range(2011, 2019)}
    capex = {y: P(y, "capex", [S29], fs="flow", use="E1: capital expenditure")[0] for y in range(2010, 2015)}
    rev = {y: (P(y, "revenue", [S29], fs="flow", use="Revenue"), L.DATA) for y in range(2010, 2019)}
    r = sum(flow[y][0] for y in range(2011, 2015)) / sum(capex[y] for y in range(2011, 2015))
    yearly = {y: flow[y][0] / capex[y] for y in range(2011, 2015)}
    c, l, h = p["ratio2010"]
    c = r if c is None else c
    f10 = (capex[2010] * c, capex[2010] * l, capex[2010] * h)
    base = (stock[2010][0] - f10[0], stock[2010][1] - f10[2], stock[2010][2] - f10[1])
    cum, run = {2010: (f10, L.EST)}, f10
    for y in range(2011, 2019):
        run = L.add(run, flow[y])
        cum[y] = (run, L.EST)
    rows = L.make_series(S, UNIT, 2010, range(2010, 2019), cum, rev, stock,
                         pre=dict(debt_out=base, cum_debt=L.iv(0), debt_basis=L.EST))
    build.info = dict(r=r, yearly=yearly, f10=f10, base=base, capex=capex, stock=stock, flow=flow)
    return rows


def main():
    P = L.Picker(HERE)
    build(PARAMS)
    PARAMS["ratio2010"] = (build.info["r"], 0.0, 0.22)
    rows = build(PARAMS, P)
    i = build.info
    L.write_csv(HERE, rows)
    h, a = L.ratio_cc(rows, S, 2014), L.ratio_ca(rows, S, 2014)
    hb, ab = L.ratio_cc(rows, S, 2016), L.ratio_ca(rows, S, 2016)
    r14, r16 = L.row_of(rows, S, 2014), L.row_of(rows, S, 2016)
    sens = L.sensitivity_table(build, PARAMS, [("E1", "Net debt raised in 2010 / 2010 capex", "ratio2010")],
                               [("Cumulative debt / cumulative revenue, 2014", lambda r: L.ratio_cc(r, S, 2014)),
                                ("Same ratio, 2016", lambda r: L.ratio_cc(r, S, 2016))])
    t_r = L.md_table(["Year", "Net change in long-term debt, USD bn", "Capex, USD bn", "Ratio"],
                     [[y, "%.3f" % i["flow"][y][0], "%.3f" % i["capex"][y], "%.3f" % i["yearly"][y]] for y in range(2011, 2015)] +
                     [["2011\u20132014", "%.3f" % sum(i["flow"][y][0] for y in range(2011, 2015)),
                       "%.3f" % sum(i["capex"][y] for y in range(2011, 2015)), "%.3f" % i["r"]]])
    md = """# US shale 2010\u20132018: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low\u2013high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Window and result

The series is the 29 public shale producers of the Sightline/IEEFA sample (survivors only). The window starts in 2010, the boom start of the report's Table 34 and the first year in the sample, breaks with the oil-price fall from mid-2014, and is followed to 2018. Base: end-2009. The report's existing cumulative debt column (Table 20) starts in 2011 because the sample has no debt figure for end-2009; this file estimates the 2010 increase so that debt and revenue cover the same years.

**Table C5.1.** Result, central (low\u2013high)

| Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|
| 2014 (break) | {cd} | {cr} | {h} | {a} |
| 2016 (revenue trough) | {cdb} | {crb} | {hb} | {ab} |

**Table C5.2.** 29 public shale producers, USD billion, central (low\u2013high)

{t}

Notes: "Debt basis" describes the cumulative debt figure, which is flagged estimated in every year because it includes the estimated 2010 increase ({f10c:.1f} of the {cdc:.1f} at 2014). Cumulative net debt is the estimated 2010 increase plus the reported net change in long-term debt for each later year; its central value equals debt outstanding minus the estimated end-2009 base. Its range is the running sum of the yearly lows and highs in `data.csv`, whose high side (+10 a year) allows for debt of producers that went bankrupt and dropped out of the sample, so the high bound grows with every year. Revenue for 2010\u20132013 includes refining and international segments of two companies; the low bound in `data.csv` strips them, which is why the cumulative revenue range is wide on the low side.

The cross-universe "shale sector" series of the report (Tables 22\u201323) has only three unconnected years from different company sets and no flows, so no cumulative series is built for it.

## 2. What is data and what is estimated

**Table C5.3.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue | 2010\u20132018 | Data | Sightline/IEEFA data appendix (Morningstar) |
| Long-term debt outstanding | 2010\u20132018 | Data | Same |
| Net change in long-term debt | 2011\u20132018 | Derived from data | Difference of consecutive stocks |
| Net change in long-term debt | 2010 | **Estimated** | E1 |
| Long-term debt outstanding | end-2009 (base) | **Estimated** | Debt(2010) minus E1 |

**Table C5.4.** `data.csv` rows used

{inputs}

## 3. The estimate

### 3.1 E1: net debt raised in 2010 (and so the end-2009 base)

- **Why needed.** The sample starts with the end-2010 balance sheet; `notes.md` records that no company-set financing data were found for 2008\u20132009.
- **Method.** Net debt raised in 2010 is estimated from 2010 capital expenditure (observed), using the ratio of net debt raised to capex observed for the same companies over the four boom years that follow.
- **Formula.** net debt raised(2010) = capex(2010) x r, with r = net change in long-term debt 2011..2014 / capex 2011..2014; base = debt(2010) \u2212 net debt raised(2010). Range of r: 0 to 0.22, the span of the four yearly ratios rounded outwards (low: no net borrowing in 2010, when cash flow recovered with oil prices).

**Table C5.5.** Net debt raised relative to capex, 2011\u20132014

{t_r}

- **Result.** capex(2010) {capex10:.3f} x {r:.4f} = {f10}; base (end-2009 long-term debt) = {base}.
- **What would replace it.** The end-2009 long-term debt of the same 29 companies from their 10-K filings.

## 4. Sensitivity

**Table C5.6.** Effect of the estimate on the cumulative ratio

{sens}

## 5. Limits

- Survivors only: firms that went bankrupt in 2015\u20132016 are excluded, which understates debt.
- Long-term debt only, net of repayments.
- Recomputing by hand, 2014: cumulative debt = {f10c:.3f} + 5.559 + 20.058 + 3.317 + 13.015 = {cdc:.3f} (check: 114.843 \u2212 {basec:.3f}); cumulative revenue = 127.675 + 120.684 + 112.010 + 129.767 + 141.416 = {crc:.3f}; ratio = {hc:.4f}.
""".format(
        cd=L.fr(r14["cum_debt"]), cr=L.fr(r14["cum_revenue"]), h=L.fr(h, True), a=L.fr(a, True),
        cdb=L.fr(r16["cum_debt"]), crb=L.fr(r16["cum_revenue"]), hb=L.fr(hb, True), ab=L.fr(ab, True),
        t=L.series_table(rows, S), inputs=P.inputs_table(), t_r=t_r, capex10=i["capex"][2010], r=i["r"],
        f10=L.fr(i["f10"]), base=L.fr(i["base"]), sens=sens, f10c=i["f10"][0], cdc=r14["cum_debt"][0],
        basec=i["base"][0], crc=r14["cum_revenue"][0], hc=h[0])
    L.write_md(HERE, md)
    print("05 shale: 2014 %s / %s" % (L.fr(h, True), L.fr(a, True)))


if __name__ == "__main__":
    main()
