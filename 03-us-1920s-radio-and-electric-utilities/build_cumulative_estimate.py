#!/usr/bin/env python3
"""US electric utilities 1922-1932 and RCA 1921-1933: cumulative net debt
against cumulative revenue.

Standard library only. Reads data.csv in this folder (read-only) and writes
cumulative_estimate.csv and cumulative_estimate.md next to it.

    python3 03-us-1920s-radio-and-electric-utilities/build_cumulative_estimate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

SU = "US electric utilities"
SR = "RCA (radio)"
UNIT = "USD m"
UTIL = "US public utilities, ALL types"
ELEC = "commercial (privately owned) central electric stations"
ANCH = (1922, 1927, 1932)

PARAMS = {
    # E1: increase in operating debt during 1922 as a share of 1922 utility security issues.
    # Central value None = computed from data (debt increase 1922-27 / issues 1923-27).
    "inc22_ratio": (None, 0.20, 0.50),
    # E2: shift in the allocation fraction for the years between census benchmarks
    "shift": (0.0, -0.15, 0.15),
    # E0 (in data.csv, not made here): common scale of the three debt benchmarks, which are
    # interest paid / an assumed 5.25% rate. Low and high are filled from the data.csv ranges.
    "rate_scale": (1.0, None, None),
}


def build(p, P=None):
    P = P or L.Picker(HERE)
    S = {y: P(y, "debt_outstanding", [ELEC, "implied interest-bearing debt"], fs="stock",
              use="Debt benchmarks (interest paid / 5.25%)") for y in ANCH}
    kl, kh = S[1922][1] / S[1922][0], S[1922][2] / S[1922][0]
    k = p["rate_scale"][0]
    issues = {}
    for y in range(1922, 1925):
        issues[y] = P(y, "total_capital_raised", [UTIL, "gross securities"], fs="flow",
                      use="E1, E2 weights: utility security issues (gross)")[0]
    for y in range(1925, 1928):
        issues[y] = P(y, "total_capital_raised", [UTIL, "NEW CAPITAL only"], fs="flow",
                      use="E2 weights: utility new capital issues")[0]
    bonds = {y: P(y, "debt_raised", [UTIL, "estimated bonds"], fs="flow",
                  use="E2 weights: estimated utility bonds in new capital")[0] for y in range(1928, 1933)}
    w1 = [(y, issues[y]) for y in range(1923, 1928)]
    w2 = [(y, bonds[y]) for y in range(1928, 1933)]
    ratio_c = (S[1927][0] - S[1922][0]) / sum(w for _, w in w1)
    c, l, h = p["inc22_ratio"]
    c = ratio_c if c is None else c
    inc22 = (issues[1922] * c, issues[1922] * l, issues[1922] * h)
    base = (S[1922][0] * k - inc22[0], S[1922][1] - inc22[2], S[1922][2] - inc22[1])
    f1, f2 = L.fractions(w1), L.fractions(w2)
    sc, sl, sh = p["shift"]

    def clip(x):
        return min(1.0, max(0.0, x))

    # increase over the 1922 benchmark, at central rate: (central, low-fraction, high-fraction)
    delta = {1922: (0.0, 0.0, 0.0)}
    for y in range(1923, 1933):
        a, b, fr = (1922, 1927, f1) if y <= 1927 else (1927, 1932, f2)
        d0, d1 = S[a][0] - S[1922][0], S[b][0] - S[1922][0]
        if y in ANCH:
            delta[y] = (d1, d1, d1)
        else:
            delta[y] = tuple(d0 + (d1 - d0) * clip(fr[y] + s) for s in (sc, sl, sh))
    cum, dout = {}, {}
    for y in range(1922, 1933):
        d = delta[y]
        cd = (inc22[0] + d[0] * k, inc22[1] + d[1] * kl, inc22[2] + d[2] * kh)
        cum[y] = (cd, L.EST)
        st = S[1922][0] + d[0], S[1922][0] + d[1], S[1922][0] + d[2]
        dout[y] = S[y] if y in ANCH else (st[0] * k, st[1] * kl, st[2] * kh)
    rev = {}
    for y in range(1921, 1933):
        v, r = L.pick(P.rows, y, "revenue", ["ULTIMATE consumers (no inter-utility double counting)"],
                      ["census measure, duplicate"], "flow")
        P(y, "revenue", ["ULTIMATE consumers (no inter-utility double counting)"], ["census measure, duplicate"],
          "flow", use="Revenue from ultimate consumers")
        q = r["quality_note"].lower()
        rev[y] = (v, L.EST if "interpolat" in q else L.DERIVED if q.startswith("derived") else L.DATA)
    rows = L.make_series(SU, UNIT, 1922, range(1922, 1933), cum, {y: rev[y] for y in range(1922, 1933)}, dout,
                         pre=dict(debt_out=base, cum_debt=L.iv(0), debt_basis=L.EST,
                                  revenue=rev[1921][0], revenue_basis=rev[1921][1]))

    # ---- RCA
    rd, rr, rc = {}, {}, {}
    for y in range(1921, 1934):
        rd[y] = P(y, "debt_outstanding", [], fs="stock", prefix="RCA - funded debt", use="RCA funded debt")
        rr[y] = (P(y, "revenue", ["RCA (Radio Corporation of America) - gross income"], fs="flow",
                   use="RCA gross income"), L.DATA)
        rc[y] = (rd[y], L.EST)      # base assumed nil (E3)
    rows += L.make_series(SR, UNIT, 1921, range(1921, 1934), rc, rr, rd,
                          pre=dict(debt_out=L.iv(0), cum_debt=L.iv(0), debt_basis=L.EST))
    build.info = dict(S=S, kl=kl, kh=kh, issues=issues, bonds=bonds, ratio_c=ratio_c, inc22=inc22, base=base,
                      f1=f1, f2=f2, w1=w1, w2=w2)
    return rows


def main():
    P = L.Picker(HERE)
    probe = build(PARAMS)
    i = build.info
    PARAMS["inc22_ratio"] = (i["ratio_c"], 0.20, 0.50)
    PARAMS["rate_scale"] = (1.0, i["kl"], i["kh"])
    rows = build(PARAMS, P)
    i = build.info
    L.write_csv(HERE, rows)
    hu, au = L.ratio_cc(rows, SU, 1931), L.ratio_ca(rows, SU, 1931)
    hp, ap = L.ratio_cc(rows, SU, 1930), L.ratio_ca(rows, SU, 1930)
    hb, ab = L.ratio_cc(rows, SU, 1932), L.ratio_ca(rows, SU, 1932)
    hr, ar = L.ratio_cc(rows, SR, 1929), L.ratio_ca(rows, SR, 1929)
    est_rev = sum(r["revenue"][0] for r in rows if r["series"] == SU and 1 <= r["boom_year"] <= 10
                  and r["revenue_basis"] == L.EST)
    r31 = L.row_of(rows, SU, 1931)
    lin = {y: (y - a) / 5.0 for a in (1922, 1927) for y in range(a + 1, a + 5)}
    t_alloc = L.md_table(
        ["Year", "Weight series", "Weight, USD m", "Cumulative fraction f", "Straight-line fraction (comparison)",
         "Estimated debt outstanding"],
        [[y, "utility security issues" if y <= 1927 else "estimated utility bonds", L.f(w),
          "%.3f" % (i["f1"] if y <= 1927 else i["f2"])[y], "%.1f" % lin[y] if y in lin else "1.0 (benchmark)",
          L.fr(L.row_of(rows, SU, y)["debt_out"])] for y, w in i["w1"] + i["w2"]])
    sens = L.sensitivity_table(build, PARAMS, [
        ("E1", "Debt increase in 1922 / 1922 security issues", "inc22_ratio"),
        ("E2", "Shift in the allocation fraction between benchmarks", "shift"),
        ("E0", "Common scale of the benchmarks (assumed interest rate 5.75% to 4.75%)", "rate_scale")],
        [("Utilities, cumulative debt / cumulative revenue, 1931", lambda r: L.ratio_cc(r, SU, 1931)),
         ("Same ratio, 1927", lambda r: L.ratio_cc(r, SU, 1927))])
    md = """# US electric utilities 1922\u20131932 and RCA 1921\u20131933: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD million, nominal. Ranges are low\u2013high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

- **Electric utilities, 1922\u20131932.** Starts in 1922, the boom start of the report's Table 34 (utility security issues passed one year's electric revenue in that year), and runs through the 1929 crash and the holding-company failures of 1931\u20131932. Base: end-1921. The series is the debt of **operating** companies; the holding-company layer is a separate off-balance-sheet line in the report (Table 12) and is not merged here.
- **RCA, 1921\u20131933.** Starts in 1921, RCA's first full year of radio sales in the data. Base: end-1920.

**Table C3.1.** Result, central (low\u2013high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| Electric utilities | 1930 (issuance peak) | {cdp} | {crp} | {hp} | {ap} |
| Electric utilities | 1931 (break) | {cd} | {cr} | {hu} | {au} |
| Electric utilities | 1932 (bust, census benchmark) | {cdb} | {crb} | {hb} | {ab} |
| RCA | 1929 (peak) | {cdr} | {crr} | {hr} | {ar} |

Every utilities debt figure is an estimate: the three benchmarks are themselves derived in `data.csv` from interest paid, and the years between and before them are estimated here. Of the cumulative revenue to 1931, {est_rev_share:.0f}% comes from years that `data.csv` marks as interpolated.

**Table C3.2.** US electric utilities (operating companies), USD million, central (low\u2013high)

{tu}

**Table C3.3.** RCA, USD million, central (low\u2013high)

{tr}

Notes: "Debt basis" describes the cumulative debt figure. RCA's 1929 debt is almost entirely a $32.0m advance from General Electric and Westinghouse for the Victor purchase, converted to stock in 1930; RCA carried no funded debt in 1921\u20131928.

## 2. What is data and what is estimated

**Table C3.4.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Utilities revenue from ultimate consumers | 1922, 1926, 1927, 1930, 1932 | Data or derived from data | Census of Electrical Industries; Edison Electric Institute |
| Utilities revenue | 1921, 1923\u20131925, 1928, 1929, 1931 | **Estimated** (already in `data.csv`) | Log-linear interpolation between the observed years, made when `data.csv` was built |
| Operating-company debt outstanding | 1922, 1927, 1932 | **Estimated** (already in `data.csv`): E0 | Interest paid (census) divided by an assumed 5.25% average rate |
| Operating-company debt outstanding | end-1921 (base) | **Estimated** | E1 |
| Operating-company debt outstanding | 1923\u20131926, 1928\u20131931 | **Estimated** | E2 |
| RCA revenue and funded debt | 1921\u20131933 | Data | RCA annual reports |
| RCA debt at end-1920 (base) | 1920 | **Estimated** (assumed nil) | E3 |

**Table C3.5.** `data.csv` rows used

{inputs}

## 3. The estimates

### 3.1 E0 (carried over from `data.csv`): the three debt benchmarks

Operating-company debt for 1922, 1927 and 1932 ({s22}; {s27}; {s32}) is interest paid as reported by the Census of Electrical Industries divided by an assumed average interest rate of 5.25% (range 4.75\u20135.75%). The three figures therefore share one error: if the true rate was lower, all three are higher by the same proportion. In this file the range of a difference between two benchmarks is computed at a common rate (both at the low scale {kl:.3f} or both at the high scale {kh:.3f}), not by subtracting one benchmark's low from the other's high, which would combine a 5.75% rate in one year with a 4.75% rate in the other.

### 3.2 E1: debt outstanding at end-1921 (the base)

- **Why needed.** The boom starts in 1922, and the first benchmark is end-1922.
- **Method.** The increase in operating debt during 1922 is estimated from 1922 utility security issues (observed), using the ratio of debt increase to security issues observed over the next five years.
- **Formula.** increase(1922) = issues(1922) x r, with r = [debt(1927) \u2212 debt(1922)] / issues(1923..1927) = {dd:,.0f} / {iss:,.0f} = {ratio:.3f}; base = debt(1922) \u2212 increase(1922). Range of r: 0.20\u20130.50 (the issues series covers all public utilities including holding companies and, before 1925, includes refunding, so the ratio for electric operating companies alone is uncertain).
- **Result.** increase in 1922 = {inc22}; base = {base}.
- **What would replace it.** Funded debt from the 1917 and 1922 census volumes, or Hickman's utility bond outstandings (gap 6 in the report's Table 32).

### 3.3 E2: debt outstanding in the years between benchmarks

- **Why needed.** Benchmarks exist only for the census years 1922, 1927 and 1932.
- **Method.** The increase between two benchmarks is spread over the years between them in proportion to an observed related series: total security issues of all public utilities for 1923\u20131927 (gross including refunding for 1923\u20131924, new capital for 1925\u20131927), and the estimated bonds and notes within utility new capital for 1928\u20131932. This is preferred to a straight line because issuance was uneven (low in 1929 and 1932, high in 1927 and 1930).
- **Formula.** debt(y) = debt(A) + [debt(B) \u2212 debt(A)] x f(y), with f(y) = weights A+1..y / weights A+1..B. Range: f moved by \u22120.15 and +0.15, then the common rate scale of E0 applied. The \u00b10.15 covers the difference between this allocation and a straight line in every year (comparison column below).
- **Result.**

**Table C3.6.** Allocation between benchmarks

{t_alloc}

- **What would replace it.** Annual funded debt of electric operating companies (Hickman; FPC).

### 3.4 E3: RCA debt at end-1920

RCA reported no funded debt, bonds or notes in any year 1921\u20131928 (`data.csv`, range 0\u20130.7 for small unreported items). Debt at end-1920 is assumed nil, so cumulative net debt equals debt outstanding. The assumption cannot move the 1929 figure by more than 0.7 (2%). The flag is "estimated" because the 1920 balance sheet was not read.

## 4. Sensitivity

**Table C3.7.** Effect of each estimate on the utilities cumulative ratio (all other inputs at central values)

{sens}

E3 has no measurable effect on RCA's ratio.

## 5. Limits

- Scope: debt is that of privately owned operating companies; revenue is the whole industry including municipal plants (municipal stations earned 85 of the 897 in 1922), so the ratio is slightly too low.
- The holding-company layer, where the failures of 1931\u20131932 occurred, is outside this series. `data.csv` carries only an order-of-magnitude figure for it in 1932 (3,000; 1,500\u20135,000, debt plus preferred stock), which the aggregate file adds as a separate "with off-balance-sheet line" column for 1932 only.
- Recomputing by hand, utilities 1932: cumulative debt = increase in 1922 + debt(1932) \u2212 debt(1922) = {inc22c:.1f} + 6,746 \u2212 2,392 = {cdbc:.1f}; cumulative revenue 1922\u20131932 = {crbc:.1f}; ratio = {hbc:.3f}.
""".format(
        cdp=L.fr(L.row_of(rows, SU, 1930)["cum_debt"]), crp=L.fr(L.row_of(rows, SU, 1930)["cum_revenue"]),
        hp=L.fr(hp, True), ap=L.fr(ap, True),
        cd=L.fr(r31["cum_debt"]), cr=L.fr(r31["cum_revenue"]), hu=L.fr(hu, True), au=L.fr(au, True),
        cdb=L.fr(L.row_of(rows, SU, 1932)["cum_debt"]), crb=L.fr(L.row_of(rows, SU, 1932)["cum_revenue"]),
        hb=L.fr(hb, True), ab=L.fr(ab, True),
        cdr=L.fr(L.row_of(rows, SR, 1929)["cum_debt"]), crr=L.fr(L.row_of(rows, SR, 1929)["cum_revenue"]),
        hr=L.fr(hr, True), ar=L.fr(ar, True), est_rev_share=100 * est_rev / r31["cum_revenue"][0],
        tu=L.series_table(rows, SU), tr=L.series_table(rows, SR), inputs=P.inputs_table(),
        s22=L.fr(i["S"][1922]), s27=L.fr(i["S"][1927]), s32=L.fr(i["S"][1932]), kl=i["kl"], kh=i["kh"],
        dd=i["S"][1927][0] - i["S"][1922][0], iss=sum(w for _, w in i["w1"]), ratio=i["ratio_c"],
        inc22=L.fr(i["inc22"]), base=L.fr(i["base"]), t_alloc=t_alloc, sens=sens,
        inc22c=i["inc22"][0], cdbc=L.row_of(rows, SU, 1932)["cum_debt"][0],
        crbc=L.row_of(rows, SU, 1932)["cum_revenue"][0], hbc=hb[0])
    L.write_md(HERE, md)
    print("03 utilities: 1931 %s / %s; RCA 1929 %s / %s" % (L.fr(hu, True), L.fr(au, True), L.fr(hr, True), L.fr(ar, True)))


if __name__ == "__main__":
    main()
