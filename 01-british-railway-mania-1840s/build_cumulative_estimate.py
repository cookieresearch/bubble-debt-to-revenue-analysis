#!/usr/bin/env python3
"""British Railway Mania: cumulative net debt against cumulative revenue, 1844-1855.

Standard library only. Reads data.csv in this folder (read-only) and writes
cumulative_estimate.csv and cumulative_estimate.md next to it.

    python3 01-british-railway-mania-1840s/build_cumulative_estimate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "aggregate"))
import cumulative_lib as L  # noqa: E402

S = "UK railways"
UNIT = "GBP m"
START, END, BREAK = 1844, 1855, 1847

# Estimates: key -> (central, low, high). See cumulative_estimate.md section 3.
PARAMS = {
    # E1: loans as a share of paid-up capital at end-1843 (no split exists before end-1847)
    "share43": (0.235, 0.20, 0.27),
    # E2: shift in the fraction of the 1844-47 debt increase reached by end-1844/45/46
    "shift": (0.0, -0.10, 0.10),
}


def build(p, P=None):
    P = P or L.Picker(HERE)
    k43 = P(1843, "total_capital_outstanding", ["Mitchell series"], fs="stock", use="E1: capital at end-1843")
    s47 = P(1847, "debt_outstanding", ["paid by lenders on debentures"], fs="stock", use="Debt outstanding")
    stock = {1847: s47,
             1848: P(1848, "debt_outstanding", ["loans and debentures to 1 Jan 1849"], fs="stock", use="Debt outstanding")}
    for y in range(1849, END + 1):
        stock[y] = P(y, "debt_outstanding", ["UK railway loans and debentures raised, at 31 Dec"], fs="stock",
                     use="Debt outstanding")
    c, l, h = p["share43"]
    base = (k43[0] * c, k43[1] * l, k43[2] * h)
    weights = [(y, P(y, "total_capital_raised", ["capital raised in year, shares + loans (Mitchell series)"],
                     fs="flow", use="E2: allocation weights")[0]) for y in range(1844, 1848)]
    alloc = L.allocate(L.sub(s47, base), weights, p["shift"])
    cum, dout = {}, {}
    for y in range(1844, 1847):
        cum[y] = (alloc[y], L.EST)
        dout[y] = L.add(base, alloc[y])
    for y in range(1847, END + 1):
        cum[y] = (L.sub(stock[y], base), L.EST)
        dout[y] = stock[y]
    rev = {}
    for y in range(1844, 1849):
        rev[y] = (P(y, "revenue", ["12 months ending 30 June"], fs="flow", use="Revenue (years to 30 June)"), L.DATA)
    for y in range(1849, END + 1):
        rev[y] = (P(y, "revenue", ["UK gross receipts, calendar year"], fs="flow", use="Revenue (calendar years)"), L.DATA)
    extra = {1848: P(1848, "other", ["HALF-YEAR 1 July - 31 Dec 1848"], fs="flow",
                     use="Bridge: added to cumulative revenue in 1848")}
    rev0 = P(1843, "revenue", ["12 months ending 30 June"], fs="flow", use="Pre-boom revenue (memo)")
    rows = L.make_series(S, UNIT, START, range(START, END + 1), cum, rev, dout,
                         pre=dict(debt_out=base, cum_debt=L.iv(0), debt_basis=L.EST,
                                  revenue=rev0, revenue_basis=L.DATA),
                         cum_rev_extra=extra)
    for r in rows:   # the 1848 cumulative includes a half-year that is not in the revenue column
        if r["year"] == 1848:
            r["revenue_basis"] = L.DERIVED
    build.info = dict(base=base, k43=k43, s47=s47, weights=weights, fr=L.fractions(weights))
    return rows


def main():
    P = L.Picker(HERE)
    rows = build(PARAMS, P)
    L.write_csv(HERE, rows)
    i = build.info
    head = L.ratio_cc(rows, S, BREAK)
    head_a = L.ratio_ca(rows, S, BREAK)
    r47 = L.row_of(rows, S, 1847)
    obs_share = "; ".join("%d: %.1f%%" % (y, 100 * a / b) for y, a, b in
                          [(1847, 40.789, 166.938), (1848, 43.664, 200.173), (1849, 51.335, 229.748)])
    t_alloc = L.md_table(
        ["Year", "Capital raised in year (Mitchell), GBP m", "Cumulative fraction f",
         "Cumulative net debt = f x increase to end-1847", "Debt outstanding = base + cumulative"],
        [[y, L.f(w), "%.3f" % i["fr"][y], L.fr(L.row_of(rows, S, y)["cum_debt"]),
          L.fr(L.row_of(rows, S, y)["debt_out"])] for y, w in i["weights"]])
    sens = L.sensitivity_table(build, PARAMS, [
        ("E1", "Loan share of paid-up capital at end-1843", "share43"),
        ("E2", "Shift in the 1844\u201346 allocation fraction", "shift")],
        [("Cumulative debt / cumulative revenue, 1847", lambda r: L.ratio_cc(r, S, 1847)),
         ("Same ratio, 1846", lambda r: L.ratio_cc(r, S, 1846))])
    md = """# British railways 1844\u20131855: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are GBP million, nominal. Ranges are low\u2013high outer bounds (interval arithmetic), not confidence intervals. Nothing in `data.csv` was changed.

## 1. Window and result

The window runs from 1844, the boom start used in the report's Table 34 (the first session of large-scale authorisations, and the first year capital raised doubled), to 1855, eight years after the break of autumn 1847. The year before the boom, 1843, is the base.

At the break year 1847, cumulative net debt raised since end-1843 is **{cd}** against cumulative revenue of **{cr}**: a ratio of **{cc}**. Against the single year's revenue it is {ca}. All cumulative debt values are estimates, because the debt outstanding at end-1843 is not in any source read (section 3).

**Table C1.1.** UK railways, GBP million: cumulative net debt and cumulative revenue by year, central (low\u2013high)

{series}

Notes to Table C1.1: "Debt basis" describes the cumulative debt figure. Debt outstanding for 1847\u20131855 is reported data; the cumulative figure is flagged estimated in every year because it subtracts the estimated end-1843 base. Revenue years end 30 June for 1844\u20131848 and are calendar years from 1849; the cumulative figure for 1848 also adds the half-year July\u2013December 1848 ({extra}), so that no period is missed, which is why the 1848 revenue is flagged "derived from data". Debt is at 31 December, so in 1844\u20131848 it is measured six months later than the revenue year ends.

## 2. What is data and what is estimated

**Table C1.2.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue | 1844\u20131855 | Data | Parliamentary returns via Lardner (1844\u201348); Board of Trade (1849\u201355) |
| Debt outstanding (loans and debentures) | 1847\u20131855 | Data | Lardner (end-1847, end-1848); Board of Trade (1849\u201355) |
| Debt outstanding | end-1843 (base) | **Estimated** | E1: loan share applied to paid-up capital |
| Debt outstanding | 1844\u20131846 | **Estimated** | E2: increase to end-1847 allocated by capital raised |
| Cumulative net debt | 1844\u20131855 | **Estimated** | Debt outstanding minus the E1 base |

**Table C1.3.** `data.csv` rows used

{inputs}

## 3. The estimates

### 3.1 E1: debt outstanding at end-1843 (the base)

- **Why needed.** No return read separates loans from share capital before 1 January 1848.
- **Method.** A loan share applied to total paid-up capital at end-1843, the share taken from the nearest observed years.
- **Inputs.** Paid-up capital at end-1843, {k43} (Mitchell series). Observed loan share of paid-up capital: {obs_share} (Lardner; Board of Trade). Loan powers in the Railway Acts of 1844: 3.672 of 14.793 authorised, 24.8%. Acts normally limited borrowing to one third of share capital, which is 25% of shares plus loans.
- **Formula.** base = capital(1843) x share; central share 23.5% (the midpoint of the 22\u201325% already used in `aggregate/compute_ratios.py`), low 20%, high 27%. The range is wider than the three observed years (21.8\u201324.4%) because established companies may have been closer to or further from their borrowing limit before the Mania than after it.
- **Result.** {base}.
- **What would replace it.** Loans and debentures outstanding for 1843\u201346 from the parliamentary returns (Hawke and Reed; Tooke and Newmarch), gap 7 in the report's Table 32.

### 3.2 E2: debt outstanding at end-1844, 1845 and 1846

- **Why needed.** As for E1: no split of capital into shares and loans for these years.
- **Method.** The increase in debt from the E1 base to the observed end-1847 figure ({s47}) is spread over 1844\u20131847 in proportion to total capital raised in each year (Mitchell), a second observed series. This implies that {impl:.1f}% of the capital raised in 1844\u201347 was debt, close to the statutory one-third-of-share-capital limit (25%).
- **Formula.** cumulative net debt(y) = [debt(1847) \u2212 base] x f(y), with f(y) = capital raised 1844..y / capital raised 1844..1847; debt outstanding(y) = base + cumulative net debt(y). Range: the total at its low and high value, with f moved by \u22120.10 and +0.10. The low side allows for borrowing lagging share calls (borrowing powers could normally be used only once half the share capital was paid up).
- **Result.**

**Table C1.4.** Allocation of the 1844\u20131847 debt increase

{t_alloc}

- **What would replace it.** The same returns as for E1.

## 4. Sensitivity

**Table C1.5.** Effect of each estimate on the cumulative ratio (all other inputs at central values)

{sens}

E1 is the only estimate that moves the break-year ratio. E2 changes only 1844\u20131846.

## 5. Limits

- The cumulative debt is a net figure (change in loans outstanding); gross borrowing including renewals of maturing debentures was larger and is not known.
- The uncalled liability on partly-paid shares is not debt and is kept as a separate off-balance-sheet line in the report (Table 6); it is added to this series only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`.
- The range of the cumulative debt uses worst-case subtraction (stock low minus base high, stock high minus base low).
- Recomputing by hand: 1847 cumulative debt = {s47c} \u2212 {basec} = {cdc}; cumulative revenue = 5.075 + 6.210 + 7.566 + 8.511 = {crc}; ratio = {ccc}.
""".format(
        cd=L.fr(r47["cum_debt"]), cr=L.fr(r47["cum_revenue"]), cc=L.fr(head, True), ca=L.fr(head_a, True),
        series=L.series_table(rows, S), inputs=P.inputs_table(), k43=L.fr(i["k43"]), obs_share=obs_share,
        base=L.fr(i["base"]), s47=L.fr(i["s47"]), t_alloc=t_alloc, sens=sens,
        impl=100 * L.sub(i["s47"], i["base"])[0] / sum(w for _, w in i["weights"]),
        extra="5.745", s47c="%.3f" % i["s47"][0], basec="%.3f" % i["base"][0],
        cdc="%.3f" % r47["cum_debt"][0], crc="%.3f" % r47["cum_revenue"][0], ccc="%.3f" % head[0])
    L.write_md(HERE, md)
    print("01 UK railways: 1847 cum debt / cum revenue = %s; / annual revenue = %s" % (L.fr(head, True), L.fr(head_a, True)))


if __name__ == "__main__":
    main()
