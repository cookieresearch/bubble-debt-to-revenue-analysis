# British railways 1844–1855: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are GBP million, nominal. Ranges are low–high outer bounds (interval arithmetic), not confidence intervals. Nothing in `data.csv` was changed.

## 1. Window and result

The window runs from 1844, the boom start used in the report's Table 34 (the first session of large-scale authorisations, and the first year capital raised doubled), to 1855, eight years after the break of autumn 1847. The year before the boom, 1843, is the base.

At the break year 1847, cumulative net debt raised since end-1843 is **24.9 (20.8–31.9)** against cumulative revenue of **27.4 (26.8–28.5)**: a ratio of **0.91 (0.73–1.19)**. Against the single year's revenue it is 2.93 (2.35–3.83). All cumulative debt values are estimates, because the debt outstanding at end-1843 is not in any source read (section 3).

**Table C1.1.** UK railways, GBP million: cumulative net debt and cumulative revenue by year, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1843 | 0 (pre-boom) | 15.9 (13.0–18.8) | 0.00 | 4.54 (4.44–4.72) | n/a | n/a | n/a | 3.50 (2.75–4.22) | estimated | data |
| 1844 | 1 | 18.4 (13.0–25.2) | 2.50 (0.00–6.39) | 5.08 (4.97–5.28) | 5.08 (4.97–5.28) | 0.49 (0.00–1.28) | 0.49 (0.00–1.28) | 3.62 (2.46–5.06) | estimated | data |
| 1845 | 2 | 21.1 (15.3–28.7) | 5.25 (2.30–9.90) | 6.21 (6.09–6.46) | 11.3 (11.1–11.7) | 0.46 (0.20–0.90) | 0.84 (0.36–1.63) | 3.40 (2.36–4.71) | estimated | data |
| 1846 | 3 | 30.5 (23.1–40.8) | 14.7 (10.2–22.0) | 7.57 (7.42–7.87) | 18.9 (18.5–19.6) | 0.78 (0.52–1.19) | 1.94 (1.29–2.97) | 4.04 (2.94–5.50) | estimated | data |
| 1847 | 4 | 40.8 (39.6–44.9) | 24.9 (20.8–31.9) | 8.51 (8.34–8.85) | 27.4 (26.8–28.5) | 0.91 (0.73–1.19) | 2.93 (2.35–3.83) | 4.79 (4.47–5.38) | estimated | data |
| 1848 | 5 | 43.7 (42.4–48.0) | 27.8 (23.6–35.1) | 9.9 (9.7–10.3) | 43.0 (42.2–44.8) | 0.65 (0.53–0.83) | 2.80 (2.28–3.60) | 4.40 (4.10–4.93) | estimated | derived from data |
| 1849 | 6 | 51.3 (49.8–56.5) | 35.5 (31.0–43.5) | 11.8 (11.2–12.0) | 54.8 (53.4–56.8) | 0.65 (0.55–0.81) | 3.00 (2.58–3.88) | 4.35 (4.14–5.03) | estimated | data |
| 1850 | 7 | 55.5 (53.8–61.1) | 39.6 (35.1–48.1) | 13.2 (12.5–13.5) | 68.1 (65.9–70.3) | 0.58 (0.50–0.73) | 3.00 (2.60–3.83) | 4.20 (4.00–4.87) | estimated | data |
| 1851 | 8 | 58.7 (56.9–64.6) | 42.8 (38.2–51.6) | 15.0 (14.2–15.3) | 83.0 (80.2–85.6) | 0.52 (0.45–0.64) | 2.86 (2.49–3.62) | 3.91 (3.72–4.53) | estimated | data |
| 1852 | 9 | 64.1 (62.1–70.5) | 48.2 (43.4–57.5) | 15.7 (14.9–16.0) | 98.8 (95.1–101.6) | 0.49 (0.43–0.60) | 3.07 (2.71–3.85) | 4.08 (3.88–4.72) | estimated | data |
| 1853 | 10 | 64.7 (62.8–71.2) | 48.9 (44.0–58.3) | 18.0 (17.1–18.4) | 116.8 (112.2–120.0) | 0.42 (0.37–0.52) | 2.71 (2.39–3.40) | 3.59 (3.41–4.16) | estimated | data |
| 1854 | 11 | 70.7 (68.5–77.7) | 54.8 (49.8–64.8) | 20.2 (19.2–20.6) | 137.0 (131.5–140.6) | 0.40 (0.35–0.49) | 2.71 (2.41–3.37) | 3.50 (3.32–4.05) | estimated | data |
| 1855 | 12 | 75.2 (72.9–82.7) | 59.3 (54.1–69.7) | 21.5 (20.4–21.9) | 158.5 (151.9–162.5) | 0.37 (0.33–0.46) | 2.76 (2.47–3.41) | 3.49 (3.32–4.05) | estimated | data |

Notes to Table C1.1: "Debt basis" describes the cumulative debt figure. Debt outstanding for 1847–1855 is reported data; the cumulative figure is flagged estimated in every year because it subtracts the estimated end-1843 base. Revenue years end 30 June for 1844–1848 and are calendar years from 1849; the cumulative figure for 1848 also adds the half-year July–December 1848 (5.745), so that no period is missed, which is why the 1848 revenue is flagged "derived from data". Debt is at 31 December, so in 1844–1848 it is measured six months later than the revenue year ends.

## 2. What is data and what is estimated

**Table C1.2.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue | 1844–1855 | Data | Parliamentary returns via Lardner (1844–48); Board of Trade (1849–55) |
| Debt outstanding (loans and debentures) | 1847–1855 | Data | Lardner (end-1847, end-1848); Board of Trade (1849–55) |
| Debt outstanding | end-1843 (base) | **Estimated** | E1: loan share applied to paid-up capital |
| Debt outstanding | 1844–1846 | **Estimated** | E2: increase to end-1847 allocated by capital raised |
| Cumulative net debt | 1844–1855 | **Estimated** | Debt outstanding minus the E1 base |

**Table C1.3.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| E1: capital at end-1843 | 1843 | `total_capital_outstanding` | cumulative paid-up capital (shares + loans), Mitchell series; 1848-53 runs GBP 4-5m above the Lardner/Board of Trade primary series | [Odlyzko, Collective hallucinations and inefficient markets (2010), Table 2, mostly from Mitchell, British Historical Statistics (1988)](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf) |
| Debt outstanding | 1847 | `debt_outstanding` | paid by lenders on debentures and other securities to 1 Jan 1848 | [D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns](https://archive.org/details/railwayeconomytr00larduoft) |
| Debt outstanding | 1848 | `debt_outstanding` | loans and debentures to 1 Jan 1849 | [D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns](https://archive.org/details/railwayeconomytr00larduoft) |
| Debt outstanding | 1849–1855 | `debt_outstanding` | UK railway loans and debentures raised, at 31 Dec | [Board of Trade Railway Department, Report for 1858 (Galton), pp. v-ix](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf) |
| E2: allocation weights | 1844–1847 | `total_capital_raised` | capital raised in year, shares + loans (Mitchell series) | [Odlyzko, Collective hallucinations and inefficient markets (2010), Table 2, mostly from Mitchell, British Historical Statistics (1988)](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf) |
| Revenue (years to 30 June) | 1844–1848 | `revenue` | UK gross traffic receipts, 12 months ending 30 June of year shown | [D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns](https://archive.org/details/railwayeconomytr00larduoft) |
| Revenue (calendar years) | 1849–1855 | `revenue` | UK gross receipts, calendar year | [Board of Trade Railway Department, Report for 1858 (Galton), pp. v-ix](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf) |
| Bridge: added to cumulative revenue in 1848 | 1848 | `other` | gross traffic receipts, HALF-YEAR 1 July - 31 Dec 1848 only | [D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns](https://archive.org/details/railwayeconomytr00larduoft) |
| Pre-boom revenue (memo) | 1843 | `revenue` | UK gross traffic receipts, 12 months ending 30 June of year shown | [D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns](https://archive.org/details/railwayeconomytr00larduoft) |

## 3. The estimates

### 3.1 E1: debt outstanding at end-1843 (the base)

- **Why needed.** No return read separates loans from share capital before 1 January 1848.
- **Method.** A loan share applied to total paid-up capital at end-1843, the share taken from the nearest observed years.
- **Inputs.** Paid-up capital at end-1843, 67.5 (64.8–69.5) (Mitchell series). Observed loan share of paid-up capital: 1847: 24.4%; 1848: 21.8%; 1849: 22.3% (Lardner; Board of Trade). Loan powers in the Railway Acts of 1844: 3.672 of 14.793 authorised, 24.8%. Acts normally limited borrowing to one third of share capital, which is 25% of shares plus loans.
- **Formula.** base = capital(1843) x share; central share 23.5% (the midpoint of the 22–25% already used in `aggregate/compute_ratios.py`), low 20%, high 27%. The range is wider than the three observed years (21.8–24.4%) because established companies may have been closer to or further from their borrowing limit before the Mania than after it.
- **Result.** 15.9 (13.0–18.8).
- **What would replace it.** Loans and debentures outstanding for 1843–46 from the parliamentary returns (Hawke and Reed; Tooke and Newmarch), gap 7 in the report's Table 32.

### 3.2 E2: debt outstanding at end-1844, 1845 and 1846

- **Why needed.** As for E1: no split of capital into shares and loans for these years.
- **Method.** The increase in debt from the E1 base to the observed end-1847 figure (40.8 (39.6–44.9)) is spread over 1844–1847 in proportion to total capital raised in each year (Mitchell), a second observed series. This implies that 25.0% of the capital raised in 1844–47 was debt, close to the statutory one-third-of-share-capital limit (25%).
- **Formula.** cumulative net debt(y) = [debt(1847) − base] x f(y), with f(y) = capital raised 1844..y / capital raised 1844..1847; debt outstanding(y) = base + cumulative net debt(y). Range: the total at its low and high value, with f moved by −0.10 and +0.10. The low side allows for borrowing lagging share calls (borrowing powers could normally be used only once half the share capital was paid up).
- **Result.**

**Table C1.4.** Allocation of the 1844–1847 debt increase

| Year | Capital raised in year (Mitchell), GBP m | Cumulative fraction f | Cumulative net debt = f x increase to end-1847 | Debt outstanding = base + cumulative |
|---|---|---|---|---|
| 1844 | 10.0 | 0.100 | 2.50 (0.00–6.39) | 18.4 (13.0–25.2) |
| 1845 | 11.0 | 0.210 | 5.25 (2.30–9.90) | 21.1 (15.3–28.7) |
| 1846 | 37.8 | 0.589 | 14.7 (10.2–22.0) | 30.5 (23.1–40.8) |
| 1847 | 41.0 | 1.000 | 24.9 (20.8–31.9) | 40.8 (39.6–44.9) |

- **What would replace it.** The same returns as for E1.

## 4. Sensitivity

**Table C1.5.** Effect of each estimate on the cumulative ratio (all other inputs at central values)

| Estimate | What is varied | Central | Low end | High end | Cumulative debt / cumulative revenue, 1847: central | at low end | at high end | change | Same ratio, 1846: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Loan share of paid-up capital at end-1843 | 0.235 | 0.2 | 0.27 | 0.91 | 1.00 | 0.82 | -9% to +9% | 0.78 | 0.85 | 0.71 | -9% to +9% |
| E2 | Shift in the 1844–46 allocation fraction | 0 | -0.1 | 0.1 | 0.91 | 0.91 | 0.91 | none | 0.78 | 0.65 | 0.91 | -17% to +17% |

E1 is the only estimate that moves the break-year ratio. E2 changes only 1844–1846.

## 5. Limits

- The cumulative debt is a net figure (change in loans outstanding); gross borrowing including renewals of maturing debentures was larger and is not known.
- The uncalled liability on partly-paid shares is not debt and is kept as a separate off-balance-sheet line in the report (Table 6); it is added to this series only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`.
- The range of the cumulative debt uses worst-case subtraction (stock low minus base high, stock high minus base low).
- Recomputing by hand: 1847 cumulative debt = 40.789 − 15.862 = 24.927; cumulative revenue = 5.075 + 6.210 + 7.566 + 8.511 = 27.362; ratio = 0.911.
