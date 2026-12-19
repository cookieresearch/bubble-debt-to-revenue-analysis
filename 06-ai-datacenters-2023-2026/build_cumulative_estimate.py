#!/usr/bin/env python3
"""AI and data centres 2023-2026: cumulative debt against cumulative revenue.

Two series, same debt, different revenue:
  1 "AI, composite calendar-year revenue"  (primary)  - composite rows of data.csv
  2 "AI, Menlo enterprise run-rate"        (comparison) - calendar-year revenue
    estimated here by integrating an exponential path through Menlo's run-rate points

Standard library only. Reads data.csv in this folder (READ-ONLY; this script
never writes it) and writes cumulative_estimate.csv and cumulative_estimate.md.

    python3 06-ai-datacenters-2023-2026/build_cumulative_estimate.py
"""
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

SC = "AI, composite calendar-year revenue"
SM = "AI, Menlo enterprise run-rate"
UNIT = "USD bn"
YEARS = (2023, 2024, 2025, 2026)
COMP = "COMPOSITE end-customer gen-AI revenue, calendar year"
MENLO = "Menlo enterprise generative-AI DEPLOYMENT spend"
FIGA = "Fed FSR Box 2.2 Fig A: total debt issuance"
GL = "Cumulative gross debt issued since Nov 2022"

PARAMS = {
    # E1: position of the composite calendar revenue inside its data.csv range, all years together
    #     (-1 = every year at its low value, +1 = every year at its high value)
    "comp_pos": (0.0, -1.0, 1.0),
    # E2: debt issued in November-December 2026, not in the data (central: none added;
    #     high: the January-October pace continued, 680 x 2/10)
    "novdec": (0.0, 0.0, 136.0),
    # E3: position of Menlo's run-rate values inside their data.csv ranges, all years together
    "menlo_pos": (0.0, -1.0, 1.0),
    # E4: date of Menlo's 2023-2025 points as a fraction of the year (0.75 = end-September,
    #     1.0 = end-December). The 2026 point is end-September 2026 as Menlo states.
    "dating": (0.75, 0.75, 1.0),
    # E5: growth of the run-rate in October-December 2026 as a share of the 2025-26 rate
    #     (1 = continues, 0 = flat at the September level)
    "q4": (1.0, 0.0, 1.0),
}


def pos(t, x):
    """Value at position x (-1..1) inside interval t."""
    return t[0] + x * (t[0] - t[1]) if x < 0 else t[0] + x * (t[2] - t[0])


def integrate(knots, a, b, q4):
    """Integral from a to b (years) of a run-rate that grows exponentially between
    knots [(t, value)], is extrapolated backwards at the first segment's rate and
    forwards at q4 x the last segment's rate."""
    ts = [t for t, _ in knots]
    rates = [math.log(knots[k + 1][1] / knots[k][1]) / (ts[k + 1] - ts[k]) for k in range(len(knots) - 1)]

    def seg(k):   # (t0, v0, rate) valid on piece k: k = -1 before first knot, len-1 after last
        if k < 0:
            return ts[0], knots[0][1], rates[0]
        if k >= len(knots) - 1:
            return ts[-1], knots[-1][1], rates[-1] * q4
        return ts[k], knots[k][1], rates[k]

    edges = [a] + [t for t in ts if a < t < b] + [b]
    total = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        mid = (lo + hi) / 2.0
        k = sum(1 for t in ts if t <= mid) - 1
        t0, v0, g = seg(k)
        if abs(g) < 1e-12:
            total += v0 * (hi - lo)
        else:
            total += v0 / g * (math.exp(g * (hi - t0)) - math.exp(g * (lo - t0)))
    return total


def menlo_calendar(vals, dating, q4):
    """vals: run-rate values for 2023..2026 -> {year: calendar revenue}, 2022 included."""
    knots = [(2023 + dating, vals[0]), (2024 + dating, vals[1]), (2025 + dating, vals[2]), (2026.75, vals[3])]
    return {y: integrate(knots, y, y + 1.0, q4) for y in (2022,) + YEARS}


def build(p, P=None):
    P = P or L.Picker(HERE)
    fig = {y: P(y, "debt_raised", [FIGA], fs="flow", use="Debt raised (gross issuance), all channels") for y in (2022,) + YEARS}
    out26 = P(2026, "debt_outstanding", ["Fed FSR Box 2.2: outstanding PUBLIC debt"], fs="stock",
              use="Public debt outstanding, October 2026")
    comp = {y: P(y, "revenue", [], fs="flow", prefix=COMP, use="Series 1 revenue: composite, calendar year")
            for y in (2022,) + YEARS}
    menlo = {y: P(y, "revenue", [MENLO], fs="flow", use="Series 2 input: Menlo annualised run-rate") for y in YEARS}

    nd = p["novdec"]
    cum, run = {}, fig[2022]
    for y in YEARS:
        run = L.add(run, fig[y])
        if y == 2026:
            run = (run[0] + nd[0], run[1] + nd[1], run[2])   # high bound unchanged: see md section 3.2
        cum[y] = (run, L.DERIVED if nd[0] == 0 or y < 2026 else L.EST)
    dout = {2026: out26}
    pre = dict(debt_out=None, cum_debt=fig[2022], debt_basis=L.DERIVED)

    x = p["comp_pos"][0]
    rev1 = {y: ((pos(comp[y], x), comp[y][1], comp[y][2]), L.EST) for y in YEARS}
    rows = L.make_series(SC, UNIT, 2023, YEARS, cum, rev1, dout,
                         pre=dict(pre, revenue=comp[2022], revenue_basis=L.EST))

    xm = p["menlo_pos"][0]
    cen = menlo_calendar([pos(menlo[y], xm) for y in YEARS], p["dating"][0], p["q4"][0])
    scen = []
    for corner in itertools.product(*[(menlo[y][1], menlo[y][2]) for y in YEARS]):
        for d in (p["dating"][1], p["dating"][2]):
            for q in (p["q4"][1], p["q4"][2]):
                scen.append(menlo_calendar(list(corner), d, q))
    rev2 = {}
    for y in (2022,) + YEARS:
        lo, hi = min(s[y] for s in scen), max(s[y] for s in scen)
        rev2[y] = ((cen[y], min(lo, cen[y]), max(hi, cen[y])), L.EST)
    rows += L.make_series(SM, UNIT, 2023, YEARS, cum, {y: rev2[y] for y in YEARS}, dout,
                          pre=dict(pre, revenue=rev2[2022][0], revenue_basis=L.EST))
    build.info = dict(fig=fig, out26=out26, comp=comp, menlo=menlo, rev2=rev2, nscen=len(scen))
    return rows


def main():
    P = L.Picker(HERE)
    rows = build(PARAMS, P)
    i = build.info
    L.write_csv(HERE, rows)
    r1, r2 = L.row_of(rows, SC, 2026), L.row_of(rows, SM, 2026)
    h1, a1 = L.ratio_cc(rows, SC, 2026), L.ratio_ca(rows, SC, 2026)
    h2, a2 = L.ratio_cc(rows, SM, 2026), L.ratio_ca(rows, SM, 2026)
    o1, o2 = L.div(r1["debt_out"], r1["revenue"]), L.div(r2["debt_out"], r2["revenue"])
    t_cmp = L.md_table(
        ["Year", "Composite: cumulative debt / cumulative revenue", "Menlo-based: same ratio", "Menlo-based / composite",
         "Composite: cumulative debt / revenue in year", "Menlo-based: same ratio"],
        [[y, L.fr(L.ratio_cc(rows, SC, y), True), L.fr(L.ratio_cc(rows, SM, y), True),
          "%.2f" % (L.ratio_cc(rows, SM, y)[0] / L.ratio_cc(rows, SC, y)[0]),
          L.fr(L.ratio_ca(rows, SC, y), True), L.fr(L.ratio_ca(rows, SM, y), True)] for y in YEARS])
    t_menlo = L.md_table(
        ["Year", "Menlo annualised run-rate (data.csv)", "Estimated calendar-year revenue", "Calendar / run-rate",
         "Composite calendar-year revenue (data.csv)"],
        [[2022, "none (effectively zero)", L.fr(i["rev2"][2022][0]), "n/a", L.fr(i["comp"][2022])]] +
        [[y, L.fr(i["menlo"][y]), L.fr(i["rev2"][y][0]), "%.2f" % (i["rev2"][y][0][0] / i["menlo"][y][0]),
          L.fr(i["comp"][y])] for y in YEARS])
    sens = L.sensitivity_table(build, PARAMS, [
        ("E1", "Composite calendar revenue, all years at low / high", "comp_pos"),
        ("E2", "Debt issued in November\u2013December 2026 added (USD bn)", "novdec"),
        ("E3", "Menlo run-rate values, all years at low / high", "menlo_pos"),
        ("E4", "Date of Menlo's 2023\u201325 points (fraction of year)", "dating"),
        ("E5", "Run-rate growth in Q4 2026 (share of 2025\u201326 rate)", "q4")],
        [("Composite series, cumulative debt / cumulative revenue, 2026", lambda r: L.ratio_cc(r, SC, 2026)),
         ("Menlo-based series, same ratio", lambda r: L.ratio_cc(r, SM, 2026))])
    gross = r1["cum_debt"]
    md = """# AI and data centres 2023\u20132026: cumulative debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv) (read only); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low\u2013high outer bounds, not confidence intervals. The composite revenue rows used here are documented in [`revenue_estimate.md`](revenue_estimate.md).

## 1. Window and result

The boom starts in 2023 (report Table 34). The Federal Reserve's issuance series begins in November 2022, the month ChatGPT was released, so cumulative debt is counted from November 2022 and includes the {d22} issued in November\u2013December 2022. Revenue is counted from January 2023; composite revenue for all of 2022 was {c22}, so the two months left out are immaterial. The latest debt figure covers January\u2013October 2026. There is no break year; 2026 is "latest".

Two series share the same debt and differ only in revenue.

1. **AI, composite calendar-year revenue (primary).** Booked calendar-year revenue from all end customers, global excluding China, from the multi-source composite in `revenue_estimate.md`. This is the right quantity to cumulate.
2. **AI, Menlo enterprise run-rate (comparison).** The report's Tables 24\u201325 divide by Menlo's annualised run-rate of enterprise spend. A run-rate cannot be summed over years, so calendar-year revenue on Menlo's definition is estimated here by integration (section 3.3).

**Table C6.1.** Result for 2026 (latest), central (low\u2013high)

| Series | Cumulative gross debt issued, Nov 2022\u2013Oct 2026 | Cumulative revenue 2023\u20132026 | Cumulative debt / cumulative revenue | Cumulative debt / 2026 revenue | Memo: public debt outstanding / 2026 revenue |
|---|---|---|---|---|---|
| Composite calendar revenue (primary) | {cd} | {cr1} | **{h1}** | {a1} | {o1} |
| Menlo-based calendar revenue (comparison) | {cd} | {cr2} | {h2} | {a2} | {o2} |

The Menlo-based cumulative ratio is {rel:.2f} times the composite one in 2026 ({h2c:.1f} against {h1c:.1f}), because Menlo counts enterprise spend only and the composite also counts consumers and cloud-delivered AI services. The gap is much wider in earlier years (Table C6.4): Menlo's series starts lower and grows faster.

**Table C6.2.** AI, composite calendar-year revenue, USD billion, central (low\u2013high)

{t1}

**Table C6.3.** AI, Menlo enterprise run-rate converted to calendar-year revenue, USD billion, central (low\u2013high)

{t2}

**Table C6.4.** The two series compared

{t_cmp}

Notes to Tables C6.2\u2013C6.4: "Debt basis" describes the cumulative debt figure: a sum of the Fed's yearly values, which `data.csv` records as approximate values read from a chart description ("derived from data"). The 2022 row is the pre-boom row and carries the November\u2013December 2022 issuance. Revenue is flagged estimated in every year in both series: the composite is the author's estimate built from company reports and press figures, and the Menlo-based figures are the integration of section 3.3. Calendar 2026 revenue includes an extrapolated fourth quarter in both series, while debt stops in October; section 3.2 shows the effect.

## 2. Debt: gross issuance and debt outstanding

Unlike the earlier bubbles, no series of debt outstanding by year exists for the AI market, so cumulative debt is the **running sum of gross issuance**, not a change in a stock.

- **Cumulative gross issuance, November 2022\u2013October 2026:** {cd} (25 + 130 + 200 + 410 + 680; Federal Reserve Financial Stability Report, November 2026, Box 2.2, Figure A).
- **Public debt outstanding, October 2026:** {out} ("more than $1.1 trillion", same box).

The outstanding figure is lower than cumulative issuance by about {gap:.0f} even though it also contains debt issued before November 2022 by the same borrowers. The Fed does not reconcile the two. The reasons that fit what the box describes are: gross issuance counts refinancing, so a loan replaced by a bond, or a construction loan replaced by a securitisation, is counted twice; short-dated loans issued and repaid inside the window are in issuance but not in the stock; and the scopes differ, since Figure A covers every channel including corporate loans, non-dollar issues and project finance, while the stock is described as public debt and as a lower bound. `notes.md` reaches the same reading (consistent if about a quarter of issuance was refinancing or short-dated, or if the stock covers a narrower set). The true cumulative **net** debt raised since November 2022 is therefore below {cdc:,.0f} and, since part of the 1,100 predates the boom, also below 1,100 on the public-market definition; private credit, which neither figure captures well, works in the other direction. The cumulative ratios here use gross issuance and so are upper-side on that account. On the Fed's outstanding figure the 2026 ratio to cumulative composite revenue would be {out_cc}.

The off-balance-sheet lines stay separate: the IMF's 320 (150\u2013400) of debt taken on by investees and special-purpose vehicles is added only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`, and the seven firms' undiscounted commitments (report Table 26) are not debt and are not added at all.

## 3. What is data and what is estimated

**Table C6.5.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Debt raised, all channels | Nov 2022\u2013Oct 2026 | Data (approximate chart values) | Fed FSR Nov 2026, Box 2.2, Fig. A |
| Debt raised | Nov\u2013Dec 2026 | Not in data; not added (E2 shows the effect) | |
| Public debt outstanding | Oct 2026 | Data (lower bound) | Fed FSR Nov 2026, Box 2.2 |
| Composite calendar-year revenue | 2022\u20132026 | **Estimated** (in `data.csv`): E1 | `revenue_estimate.md` |
| Menlo annualised run-rate | 2023\u20132025, Sept 2026 | Data (analyst estimate) | Menlo Ventures, 2026 edition |
| Menlo-based calendar-year revenue | 2022\u20132026 | **Estimated**: E3\u2013E5 | Section 3.3 |

**Table C6.6.** `data.csv` rows used

{inputs}

### 3.1 E1: composite calendar-year revenue

Taken unchanged from the `data.csv` rows whose scope starts "{comp}". Method, sources and error budget are in [`revenue_estimate.md`](revenue_estimate.md): a bottom-up sum of model-lab revenue, hyperscaler AI services sold to customers other than the labs, application revenue net of model costs passed through, and consumer apps, cross-checked against top-down estimates. About 30% of the 2026 figure is reported by companies; the fourth quarter of 2026 is extrapolated. Low and high are the composite's own range. What would replace it: audited calendar-year revenue of the labs and disclosed AI revenue of the hyperscalers.

### 3.2 E2: the two months of 2026 with revenue but no debt

Debt covers January\u2013October 2026; calendar-2026 revenue covers twelve months. The central series adds no debt for November\u2013December, which makes the 2026 ratios slightly too low. If issuance continued at the January\u2013October pace it would add 680 x 2/10 = 136, taking cumulative debt to 1,581; Table C6.8 shows the effect. The high bound of cumulative debt in `data.csv` terms (1,785) already exceeds that figure, so the range is not widened.

### 3.3 E3\u2013E5: calendar-year revenue on Menlo's definition

- **Why needed.** Menlo publishes an annualised run-rate at a point in time ("revenue is shown as annualized run rate"), 1.7, 8.5, 33 and 176.8 for 2023 to September 2026. With revenue multiplying about fivefold a year, revenue booked during a calendar year is well below the run-rate reached late in it.
- **Method.** The run-rate is assumed to grow at a constant exponential rate between consecutive Menlo points. Calendar-year revenue is the integral of that path from 1 January to 31 December. Before the first point the path is extended backwards at the 2023\u201324 rate; after September 2026 it is extended forwards at the 2025\u201326 rate.
- **Formula.** Between points (t0, R0) and (t1, R1): R(t) = R0 x exp[g (t \u2212 t0)], g = ln(R1 / R0) / (t1 \u2212 t0); revenue from a to b = R0 / g x (exp[g (b \u2212 t0)] \u2212 exp[g (a \u2212 t0)]).
- **Central assumptions.** E4: each point is dated end-September of its year, because Menlo's 2026 figure is stated as of September 2026 and Menlo describes it as 5.4 times the 2025 figure, a year-on-year comparison. E5: growth continues at the 2025\u201326 rate through December 2026.
- **Range.** The lowest and highest result over {nscen} combinations: each of the four run-rate values at its `data.csv` low or high (E3); the 2023\u20132025 points dated end-September or end-December (E4; `notes.md` took the 2025 figure as an end-2025 value); and the run-rate after September 2026 growing at the 2025\u201326 rate or staying flat (E5).
- **Result.**

**Table C6.7.** Menlo run-rate and estimated calendar-year revenue, with the composite for comparison

{t_menlo}

The central calendar-2026 figure of {m26:.0f} is at the top of the 90\u2013130 range that `notes.md` gave as a rough estimate and that the report's Table 28 uses with a midpoint of 110; the difference is the dating of the 2025 point (end-December in the notes, end-September here) and the assumption about the fourth quarter. The lower reading is inside the range given here.
- **What would replace it.** A calendar-year series from Menlo, or the composite restricted to Menlo's scope.

## 4. Sensitivity

**Table C6.8.** Effect of each estimate on the 2026 cumulative ratio (all other inputs at central values)

{sens}

The ratio is most sensitive to the revenue series chosen (Table C6.4) and then to the revenue range within each series. The debt side moves it less, apart from the gross-versus-net question of section 2, which is not an estimate made here and is not in the table.

## 5. Limits

- Debt is gross issuance of the whole "advanced computing" market, by whole companies; revenue is AI-attributable revenue only. The scopes do not match, as in the rest of the report (section 10).
- The 2025 issuance figure has a wide range (200\u2013490) from disagreement between sources.
- Both revenue series are estimates. Neither is booked, audited industry revenue.
- Recomputing by hand, composite series 2026: cumulative debt = 25 + 130 + 200 + 410 + 680 = {cdc:,.0f}; cumulative revenue = {c23} + {c24} + {c25} + {c26} = {cr1c:.2f}; ratio = {h1cc:.3f}.
""".format(
        d22=L.fr(i["fig"][2022]), c22=L.fr(i["comp"][2022]), cd=L.fr(gross), cr1=L.fr(r1["cum_revenue"]),
        cr2=L.fr(r2["cum_revenue"]), h1=L.fr(h1, True), a1=L.fr(a1, True), o1=L.fr(o1, True),
        h2=L.fr(h2, True), a2=L.fr(a2, True), o2=L.fr(o2, True), rel=h2[0] / h1[0], h2c=h2[0], h1c=h1[0],
        t1=L.series_table(rows, SC, GL), t2=L.series_table(rows, SM, GL), t_cmp=t_cmp, out=L.fr(i["out26"]),
        gap=gross[0] - i["out26"][0], cdc=gross[0], out_cc=L.fr(L.div(i["out26"], r1["cum_revenue"]), True),
        inputs=P.inputs_table(), comp=COMP, nscen=i["nscen"], t_menlo=t_menlo, m26=i["rev2"][2026][0][0],
        sens=sens, c23=i["comp"][2023][0], c24=i["comp"][2024][0], c25=i["comp"][2025][0], c26=i["comp"][2026][0],
        cr1c=r1["cum_revenue"][0], h1cc=h1[0])
    L.write_md(HERE, md)
    print("06 AI: composite 2026 %s / %s; Menlo-based %s / %s" % (L.fr(h1, True), L.fr(a1, True), L.fr(h2, True), L.fr(a2, True)))


if __name__ == "__main__":
    main()
