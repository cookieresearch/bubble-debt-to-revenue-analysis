#!/usr/bin/env python3
"""US railroads: cumulative net debt against cumulative revenue.

Three series: first wave 1868-1878, second wave 1879-1890, and one continuous
series 1868-1897 (Poor's basis to 1890, ICC changes spliced on for 1891-1897).

Standard library only. Reads data.csv in this folder (read-only) and writes
cumulative_estimate.csv and cumulative_estimate.md next to it.

    python3 02-us-railroads-1865-1895/build_cumulative_estimate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

S1 = "US railroads, first wave (1868-1878)"
S2 = "US railroads, second wave (1879-1890)"
S3 = "US railroads, continuous (1868-1897)"
UNIT = "USD m"
POORS = "Poor's Manual basis"
ICC = "ICC reporting roads"

PARAMS = {
    # E1: multiplier on the interpolated revenue of 1868-1870
    "rev_mult": (1.0, 0.85, 1.15),
    # E2: shift in the fraction of the 1867-1871 debt increase reached by end-1868/69/70
    "shift": (0.0, -0.10, 0.25),
}


def build(p, P=None):
    P = P or L.Picker(HERE)
    rev, stock = {}, {}
    for y in [1867] + list(range(1871, 1891)):
        rev[y] = P(y, "revenue", [POORS, "total traffic earnings"], fs="flow", use="Revenue, Poor's basis")
    for y in [1867] + list(range(1872, 1891)):
        stock[y] = P(y, "debt_outstanding", [POORS, "year); bonded debt"], fs="stock", use="Debt outstanding, Poor's basis")
    stock[1871] = P(1871, "debt_outstanding", [POORS, "ALL debt"], fs="stock", use="Debt outstanding 1871 (all debt)")
    miles = {y: P(y, "other", ["miles of road operated at Dec 31"], fs="stock", use="E1: miles operated")[0]
             for y in range(1867, 1872)}
    built = [(y, P(y, "other", ["miles of railroad built in year"], fs="flow", use="E2: miles built")[0])
             for y in range(1868, 1872)]
    cap = {y: P(y, "total_capital_outstanding", [POORS], fs="stock", use="E2 cross-check: book capital")[0]
           for y in range(1867, 1872)}

    # E1: revenue 1868-1870 = revenue per mile (log-linear between 1867 and 1871) x miles operated
    rpm67, rpm71 = rev[1867][0] / miles[1867], rev[1871][0] / miles[1871]
    c, l, h = p["rev_mult"]
    est_rev, rpm = {}, {}
    for y in (1868, 1869, 1870):
        rpm[y] = rpm67 * (rpm71 / rpm67) ** ((y - 1867) / 4.0)
        v = rpm[y] * miles[y]
        est_rev[y] = (v * c, v * l, v * h)

    # E2: debt 1868-1870 = 1867 stock + (1871 - 1867 increase) x share of miles built
    base = stock[1867]
    alloc = L.allocate(L.sub(stock[1871], base), built, p["shift"])
    est_stock = {y: L.add(base, alloc[y]) for y in (1868, 1869, 1870)}
    # cross-check method: debt share of book capital, interpolated 1867 -> 1871
    sh67, sh71 = base[0] / cap[1867], stock[1871][0] / cap[1871]
    alt = {y: (sh67 + (sh71 - sh67) * (y - 1867) / 4.0) * cap[y] for y in (1868, 1869, 1870)}

    def poors(first, last, b):
        cum, dout, rv = {}, {}, {}
        for y in range(first, last + 1):
            if y in est_stock:
                cum[y] = (alloc[y], L.EST)
                dout[y] = est_stock[y]
                rv[y] = (est_rev[y], L.EST)
            else:
                cum[y] = (L.sub(stock[y], b), L.DERIVED)
                dout[y] = stock[y]
                rv[y] = (rev[y], L.DATA)
        return cum, dout, rv

    rows = []
    cum, dout, rv = poors(1868, 1878, base)
    rows += L.make_series(S1, UNIT, 1868, range(1868, 1879), cum, rv, dout,
                          pre=dict(debt_out=base, cum_debt=L.iv(0), debt_basis=L.DATA,
                                   revenue=rev[1867], revenue_basis=L.DATA))
    cum, dout, rv = poors(1879, 1890, stock[1878])
    rows += L.make_series(S2, UNIT, 1879, range(1879, 1891), cum, rv, dout,
                          pre=dict(debt_out=stock[1878], cum_debt=L.iv(0), debt_basis=L.DATA,
                                   revenue=rev[1878], revenue_basis=L.DATA))
    cum, dout, rv = poors(1868, 1890, base)
    run = cum[1890][0]
    for y in range(1891, 1898):
        fl = P(y, "debt_raised", [ICC, "net change in funded debt"], fs="flow", use="Splice: ICC net change in funded debt")
        run = L.add(run, fl)
        cum[y] = (run, L.EST)
        dout[y] = P(y, "debt_outstanding", [ICC, "funded debt unmatured"], fs="stock", use="Debt outstanding, ICC basis")
        rv[y] = (P(y, "revenue", [ICC, "operating revenue"], fs="flow", use="Revenue, ICC basis (fiscal years)"), L.DATA)
    rows += L.make_series(S3, UNIT, 1868, range(1868, 1898), cum, rv, dout,
                          pre=dict(debt_out=base, cum_debt=L.iv(0), debt_basis=L.DATA,
                                   revenue=rev[1867], revenue_basis=L.DATA))
    build.info = dict(rpm67=rpm67, rpm71=rpm71, rpm=rpm, miles=miles, est_rev=est_rev, built=built,
                      fr=L.fractions(built), alloc=alloc, est_stock=est_stock, alt=alt, base=base,
                      s71=stock[1871], sh67=sh67, sh71=sh71, cap=cap)
    return rows


def main():
    P = L.Picker(HERE)
    rows = build(PARAMS, P)
    L.write_csv(HERE, rows)
    i = build.info
    h1, h2, h3 = L.ratio_cc(rows, S1, 1873), L.ratio_cc(rows, S2, 1884), L.ratio_cc(rows, S3, 1893)
    a1, a2, a3 = L.ratio_ca(rows, S1, 1873), L.ratio_ca(rows, S2, 1884), L.ratio_ca(rows, S3, 1893)
    r73 = L.row_of(rows, S1, 1873)
    r84 = L.row_of(rows, S2, 1884)
    t_rev = L.md_table(
        ["Year", "Miles operated at 31 Dec", "Revenue per mile, USD (interpolated)", "Estimated revenue, USD m"],
        [[1867, L.f(i["miles"][1867], 0), "%s (observed)" % L.f(i["rpm67"] * 1e6, 0), "334 (observed)"]] +
        [[y, L.f(i["miles"][y], 0), L.f(i["rpm"][y] * 1e6, 0), L.fr(i["est_rev"][y])] for y in (1868, 1869, 1870)] +
        [[1871, L.f(i["miles"][1871], 0), "%s (observed)" % L.f(i["rpm71"] * 1e6, 0), "403 (observed)"]])
    t_debt = L.md_table(
        ["Year", "Miles built in year", "Cumulative fraction f", "Cumulative net debt since end-1867",
         "Debt outstanding = 416 + cumulative", "Cross-check: debt share x book capital"],
        [[y, L.f(w, 0), "%.3f" % i["fr"][y],
          L.fr(i["alloc"][y]), L.fr(i["est_stock"][y]) if y in i["est_stock"] else L.fr(i["s71"]) + " (observed, all debt)",
          L.f(i["alt"][y], 0) if y in i["alt"] else "n/a"] for y, w in i["built"]])
    sens = L.sensitivity_table(build, PARAMS, [
        ("E1", "Multiplier on estimated revenue 1868\u201370", "rev_mult"),
        ("E2", "Shift in the 1868\u201370 debt allocation fraction", "shift")],
        [("First wave, cumulative debt / cumulative revenue, 1873", lambda r: L.ratio_cc(r, S1, 1873)),
         ("Same ratio, 1870", lambda r: L.ratio_cc(r, S1, 1870))])
    est_share = sum(i["est_rev"][y][0] for y in i["est_rev"]) / r73["cum_revenue"][0]
    md = """# US railroads 1868\u20131897: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD million, nominal. Ranges are low\u2013high outer bounds (interval arithmetic), not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

Three series are built, with the boom start years of the report's Table 34.

- **First wave, 1868\u20131878.** Starts in 1868, the first year of the post-war construction wave (miles built rose from about 2,500 a year to 7,400 in 1872), breaks with the panic of September 1873, and is followed for five years. Base: end-1867.
- **Second wave, 1879\u20131890.** Starts in 1879, when construction doubled, breaks in 1884, and is followed to 1890, where the Poor's series used here ends. Base: end-1878.
- **Continuous, 1868\u20131897.** One series from the first boom start through the 1893 panic. Poor's basis to 1890; for fiscal 1891\u20131897 the ICC's yearly net change in funded debt and ICC revenue are added on (section 3.3).

**Table C2.1.** Result at each break year, central (low\u2013high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| First wave | 1873 | {cd1} | {cr1} | {h1} | {a1} |
| Second wave | 1884 | {cd2} | {cr2} | {h2} | {a2} |
| Continuous | fiscal 1893 | {cd3} | {cr3} | {h3} | {a3} |

In the first wave {est_share:.0f}% of the cumulative revenue to 1873 comes from the three estimated years 1868\u20131870. The second wave uses no estimate.

**Table C2.2.** First wave, USD million, central (low\u2013high)

{t1}

**Table C2.3.** Second wave, USD million, central (low\u2013high)

{t2}

**Table C2.4.** Continuous series, USD million, central (low\u2013high)

{t3}

Notes to Tables C2.2\u2013C2.4: "Debt basis" describes the cumulative debt figure. Cumulative net debt is debt outstanding at year-end minus debt outstanding at the end of the base year (a difference of two reported stocks: "derived from data"), with the range from worst-case subtraction. Three definitional points in the source affect it: the 1867 figure is an isolated Poor's benchmark with probably incomplete coverage (its range is 354\u2013541), so the central cumulative figures of the first wave are more likely too high than too low; the 1871 figure is all debt, not bonded debt; and the 1872\u20131875 figures include non-bonded debt, which drops out in 1876 (the fall from 2,459 to 2,165 is a definition change, not repayment).

## 2. What is data and what is estimated

**Table C2.5.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue (gross earnings) | 1867, 1871\u20131890 | Data | Poor's Manual via HSUS series Q 351 |
| Revenue | 1868\u20131870 | **Estimated** | E1: revenue per mile interpolated, times miles operated |
| Bonded debt outstanding | 1867, 1872\u20131890 | Data | Poor's Manual via HSUS series Q 349 |
| Debt outstanding | 1871 | Derived from data | Total capital less capital stock (all debt) |
| Debt outstanding | 1868\u20131870 | **Estimated** | E2: increase 1867\u20131871 allocated by miles built |
| Revenue, funded debt and its net change | fiscal 1891\u20131897 | Data, spliced: cumulative debt flagged **estimated** | E3: ICC changes added to the Poor's 1890 level |

**Table C2.6.** `data.csv` rows used

{inputs}

A quick search for the Poor's Manual totals for 1868\u20131870 was not made; `notes.md` records that HSUS prints no earnings or debt for those years and that the original Manuals were not read.

## 3. The estimates

### 3.1 E1: revenue in 1868, 1869 and 1870

- **Why needed.** HSUS prints no gross earnings for 1868\u20131870.
- **Method.** Revenue per mile of road operated is interpolated log-linearly between the two nearest observed years, then multiplied by observed miles operated (a second observed series). This is preferred to interpolating revenue directly because mileage grew unevenly (8% in 1868, 13% in 1870).
- **Formula.** revenue(y) = miles(y) x rpm(1867) x [rpm(1871) / rpm(1867)]^((y \u2212 1867) / 4). Range: \u221215% and +15%, wider than the \u22125% to +8% carried by the observed 1870s revenue rows.
- **Result.**

**Table C2.7.** Revenue estimate for 1868\u20131870

{t_rev}

- **What would replace it.** Gross earnings for 1868\u20131870 from the original Poor's Manuals (HathiTrust, archive.org).

### 3.2 E2: debt outstanding at end-1868, 1869 and 1870

- **Why needed.** HSUS prints total book capital for these years but no split into stock and debt.
- **Method.** The increase in debt between the observed end-1867 figure ({base}) and the observed end-1871 figure ({s71}) is spread over 1868\u20131871 in proportion to miles of railroad built in each year (a second observed series).
- **Formula.** cumulative net debt(y) = [debt(1871) \u2212 debt(1867)] x f(y), with f(y) = miles built 1868..y / miles built 1868..1871. Range: the total at its low and high value, with f moved by \u22120.10 and +0.25. The high side is set to cover a cross-check method: the debt share of book capital interpolated linearly between 1867 ({sh67:.1f}%) and 1871 ({sh71:.1f}%) and applied to the reported book capital of each year. That method gives higher figures, but rests on book capital figures whose 1867\u20131868 jump of 59% is partly a change in coverage (`notes.md`), so it is not used as the central estimate.
- **Result.**

**Table C2.8.** Debt estimate for 1868\u20131870

{t_debt}

- **What would replace it.** Funded debt for 1868\u20131870 from the original Poor's Manuals.

### 3.3 E3: joining the ICC years to the Poor's series (continuous series only)

- **Why needed.** The Poor's series used here ends in 1890; the ICC series covers fiscal years to 30 June from 1890. The two differ in level (bonded debt 5,105 against funded debt 4,575 in 1890) and the report does not chain them.
- **Method.** Changes, not levels, are joined: cumulative net debt(fiscal year y) = cumulative net debt(1890, Poor's) + sum of the ICC's net change in funded debt for fiscal 1891..y. Cumulative revenue adds ICC revenue for fiscal 1891..y to the Poor's cumulative total to 1890.
- **Range.** Sum of the ranges of the parts. No further allowance is made for the six-month overlap between Poor's 1890 and ICC fiscal 1891, which double-counts roughly half a year of revenue (about 4% of the cumulative total by 1893) and makes the ratio slightly too low.
- **Flag.** The spliced cumulative debt is flagged "estimated". The debt outstanding column shows the ICC figure for these years, which is on a different basis from the Poor's figures above it.
- **What would replace it.** A single source covering 1868\u20131897 on one definition.

## 4. Sensitivity

**Table C2.9.** Effect of each estimate on the cumulative ratio (all other inputs at central values)

{sens}

Neither E1 nor E2 affects the second wave. E3 affects only fiscal 1891\u20131897 of the continuous series. The largest uncertainty in the first wave is not an estimate made here but the range on the reported 1867 base: at its high value (541) the 1873 cumulative debt is 1,295 instead of 1,420.

## 5. Limits

- Net change in debt outstanding, not gross issuance; debt cancelled in reorganisations lowers the cumulative figure (visible after 1894).
- Recomputing by hand, first wave 1873: cumulative debt = 1,836 \u2212 416 = 1,420; cumulative revenue = {e68:.1f} + {e69:.1f} + {e70:.1f} + 403 + 465 + 526 = {cr1c:.1f}; ratio = {h1c:.3f}. Second wave 1884: (3,669 \u2212 2,297) / (525 + 613 + 701 + 770 + 823 + 777) = 1,372 / 4,209 = {h2c:.3f}.
""".format(
        cd1=L.fr(r73["cum_debt"]), cr1=L.fr(r73["cum_revenue"]), h1=L.fr(h1, True), a1=L.fr(a1, True),
        cd2=L.fr(r84["cum_debt"]), cr2=L.fr(r84["cum_revenue"]), h2=L.fr(h2, True), a2=L.fr(a2, True),
        cd3=L.fr(L.row_of(rows, S3, 1893)["cum_debt"]), cr3=L.fr(L.row_of(rows, S3, 1893)["cum_revenue"]),
        h3=L.fr(h3, True), a3=L.fr(a3, True), est_share=100 * est_share,
        t1=L.series_table(rows, S1), t2=L.series_table(rows, S2), t3=L.series_table(rows, S3),
        inputs=P.inputs_table(), t_rev=t_rev, t_debt=t_debt, sens=sens,
        base=L.fr(i["base"]), s71=L.fr(i["s71"]), sh67=100 * i["sh67"], sh71=100 * i["sh71"],
        e68=i["est_rev"][1868][0], e69=i["est_rev"][1869][0], e70=i["est_rev"][1870][0],
        cr1c=r73["cum_revenue"][0], h1c=h1[0], h2c=h2[0])
    L.write_md(HERE, md)
    print("02 US railroads: 1873 %s / %s; 1884 %s / %s; FY1893 %s / %s" % (
        L.fr(h1, True), L.fr(a1, True), L.fr(h2, True), L.fr(a2, True), L.fr(h3, True), L.fr(a3, True)))


if __name__ == "__main__":
    main()
