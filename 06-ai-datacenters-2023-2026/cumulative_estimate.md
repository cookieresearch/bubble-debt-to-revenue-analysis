# AI and data centres 2023–2026: cumulative debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv) (read only); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low–high outer bounds, not confidence intervals. The composite revenue rows used here are documented in [`revenue_estimate.md`](revenue_estimate.md).

## 1. Window and result

The boom starts in 2023 (report Table 34). The Federal Reserve's issuance series begins in November 2022, the month ChatGPT was released, so cumulative debt is counted from November 2022 and includes the 25.0 (20.0–35.0) issued in November–December 2022. Revenue is counted from January 2023; composite revenue for all of 2022 was 0.35 (0.14–0.74), so the two months left out are immaterial. The latest debt figure covers January–October 2026. There is no break year; 2026 is "latest".

Two series share the same debt and differ only in revenue.

1. **AI, composite calendar-year revenue (primary).** Booked calendar-year revenue from all end customers, global excluding China, from the multi-source composite in `revenue_estimate.md`. This is the right quantity to cumulate.
2. **AI, Menlo enterprise run-rate (comparison).** The report's Tables 24–25 divide by Menlo's annualised run-rate of enterprise spend. A run-rate cannot be summed over years, so calendar-year revenue on Menlo's definition is estimated here by integration (section 3.3).

**Table C6.1.** Result for 2026 (latest), central (low–high)

| Series | Cumulative gross debt issued, Nov 2022–Oct 2026 | Cumulative revenue 2023–2026 | Cumulative debt / cumulative revenue | Cumulative debt / 2026 revenue | Memo: public debt outstanding / 2026 revenue |
|---|---|---|---|---|---|
| Composite calendar revenue (primary) | 1,445 (960–1,785) | 208.3 (169.4–275.0) | **6.94 (3.49–10.53)** | 9.51 (5.36–14.17) | 7.24 (5.03–12.70) |
| Menlo-based calendar revenue (comparison) | 1,445 (960–1,785) | 163.6 (97.9–213.4) | 8.83 (4.50–18.24) | 11.1 (5.7–23.1) | 8.44 (5.35–20.67) |

The Menlo-based cumulative ratio is 1.27 times the composite one in 2026 (8.8 against 6.9), because Menlo counts enterprise spend only and the composite also counts consumers and cloud-delivered AI services. The gap is much wider in earlier years (Table C6.4): Menlo's series starts lower and grows faster.

**Table C6.2.** AI, composite calendar-year revenue, USD billion, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative gross debt issued since Nov 2022 | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 2022 | 0 (pre-boom) | n/a | 25.0 (20.0–35.0) | 0.35 (0.14–0.74) | n/a | n/a | n/a | n/a | derived from data | estimated |
| 2023 | 1 | n/a | 155.0 (135.0–195.0) | 3.05 (1.93–4.69) | 3.05 (1.93–4.69) | 50.8 (28.8–101.0) | 50.8 (28.8–101.0) | n/a | derived from data | estimated |
| 2024 | 2 | n/a | 355.0 (310.0–445.0) | 12.1 (8.7–16.3) | 15.1 (10.7–21.0) | 23.4 (14.8–41.8) | 29.3 (19.0–51.0) | n/a | derived from data | estimated |
| 2025 | 3 | n/a | 765.0 (510.0–935.0) | 41.2 (32.8–75.0) | 56.4 (43.4–96.0) | 13.6 (5.3–21.5) | 18.6 (6.8–28.5) | n/a | derived from data | estimated |
| 2026 | 4 | 1,100 (900–1,600) | 1,445 (960–1,785) | 152.0 (126.0–179.0) | 208.3 (169.4–275.0) | 6.94 (3.49–10.53) | 9.51 (5.36–14.17) | 7.24 (5.03–12.70) | derived from data | estimated |

**Table C6.3.** AI, Menlo enterprise run-rate converted to calendar-year revenue, USD billion, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative gross debt issued since Nov 2022 | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 2022 | 0 (pre-boom) | n/a | 25.0 (20.0–35.0) | 0.25 (0.06–0.62) | n/a | n/a | n/a | n/a | derived from data | estimated |
| 2023 | 1 | n/a | 155.0 (135.0–195.0) | 1.26 (0.60–1.98) | 1.26 (0.60–1.98) | 122.7 (68.3–325.2) | 122.7 (68.3–325.2) | n/a | derived from data | estimated |
| 2024 | 2 | n/a | 355.0 (310.0–445.0) | 6.23 (3.88–9.90) | 7.5 (4.5–11.9) | 47.4 (26.1–99.3) | 57.0 (31.3–114.6) | n/a | derived from data | estimated |
| 2025 | 3 | n/a | 765.0 (510.0–935.0) | 25.8 (16.0–33.3) | 33.3 (20.4–45.2) | 23.0 (11.3–45.7) | 29.7 (15.3–58.6) | n/a | derived from data | estimated |
| 2026 | 4 | 1,100 (900–1,600) | 1,445 (960–1,785) | 130.3 (77.4–168.2) | 163.6 (97.9–213.4) | 8.83 (4.50–18.24) | 11.1 (5.7–23.1) | 8.44 (5.35–20.67) | derived from data | estimated |

**Table C6.4.** The two series compared

| Year | Composite: cumulative debt / cumulative revenue | Menlo-based: same ratio | Menlo-based / composite | Composite: cumulative debt / revenue in year | Menlo-based: same ratio |
|---|---|---|---|---|---|
| 2023 | 50.8 (28.8–101.0) | 122.7 (68.3–325.2) | 2.41 | 50.8 (28.8–101.0) | 122.7 (68.3–325.2) |
| 2024 | 23.4 (14.8–41.8) | 47.4 (26.1–99.3) | 2.02 | 29.3 (19.0–51.0) | 57.0 (31.3–114.6) |
| 2025 | 13.6 (5.3–21.5) | 23.0 (11.3–45.7) | 1.69 | 18.6 (6.8–28.5) | 29.7 (15.3–58.6) |
| 2026 | 6.94 (3.49–10.53) | 8.83 (4.50–18.24) | 1.27 | 9.51 (5.36–14.17) | 11.1 (5.7–23.1) |

Notes to Tables C6.2–C6.4: "Debt basis" describes the cumulative debt figure: a sum of the Fed's yearly values, which `data.csv` records as approximate values read from a chart description ("derived from data"). The 2022 row is the pre-boom row and carries the November–December 2022 issuance. Revenue is flagged estimated in every year in both series: the composite is the author's estimate built from company reports and press figures, and the Menlo-based figures are the integration of section 3.3. Calendar 2026 revenue includes an extrapolated fourth quarter in both series, while debt stops in October; section 3.2 shows the effect.

## 2. Debt: gross issuance and debt outstanding

Unlike the earlier bubbles, no series of debt outstanding by year exists for the AI market, so cumulative debt is the **running sum of gross issuance**, not a change in a stock.

- **Cumulative gross issuance, November 2022–October 2026:** 1,445 (960–1,785) (25 + 130 + 200 + 410 + 680; Federal Reserve Financial Stability Report, November 2026, Box 2.2, Figure A).
- **Public debt outstanding, October 2026:** 1,100 (900–1,600) ("more than $1.1 trillion", same box).

The outstanding figure is lower than cumulative issuance by about 345 even though it also contains debt issued before November 2022 by the same borrowers. The Fed does not reconcile the two. The reasons that fit what the box describes are: gross issuance counts refinancing, so a loan replaced by a bond, or a construction loan replaced by a securitisation, is counted twice; short-dated loans issued and repaid inside the window are in issuance but not in the stock; and the scopes differ, since Figure A covers every channel including corporate loans, non-dollar issues and project finance, while the stock is described as public debt and as a lower bound. `notes.md` reaches the same reading (consistent if about a quarter of issuance was refinancing or short-dated, or if the stock covers a narrower set). The true cumulative **net** debt raised since November 2022 is therefore below 1,445 and, since part of the 1,100 predates the boom, also below 1,100 on the public-market definition; private credit, which neither figure captures well, works in the other direction. The cumulative ratios here use gross issuance and so are upper-side on that account. On the Fed's outstanding figure the 2026 ratio to cumulative composite revenue would be 5.28 (3.27–9.44).

The off-balance-sheet lines stay separate: the IMF's 320 (150–400) of debt taken on by investees and special-purpose vehicles is added only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`, and the seven firms' undiscounted commitments (report Table 26) are not debt and are not added at all.

## 3. What is data and what is estimated

**Table C6.5.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Debt raised, all channels | Nov 2022–Oct 2026 | Data (approximate chart values) | Fed FSR Nov 2026, Box 2.2, Fig. A |
| Debt raised | Nov–Dec 2026 | Not in data; not added (E2 shows the effect) | |
| Public debt outstanding | Oct 2026 | Data (lower bound) | Fed FSR Nov 2026, Box 2.2 |
| Composite calendar-year revenue | 2022–2026 | **Estimated** (in `data.csv`): E1 | `revenue_estimate.md` |
| Menlo annualised run-rate | 2023–2025, Sept 2026 | Data (analyst estimate) | Menlo Ventures, 2026 edition |
| Menlo-based calendar-year revenue | 2022–2026 | **Estimated**: E3–E5 | Section 3.3 |

**Table C6.6.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| Debt raised (gross issuance), all channels | 2022–2026 | `debt_raised` | Fed FSR Box 2.2 Fig A: total debt issuance for advanced computing infrastructure, all channels (securitization, HY corp, IG corp, corporate loans, ... | [Federal Reserve FSR Nov 2026 (published 13 Nov 2026), Box 2.2; underlying data BofA Global Research / Bloomberg](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a) |
| Public debt outstanding, October 2026 | 2026 | `debt_outstanding` | Fed FSR Box 2.2: outstanding PUBLIC debt related to advanced computing, as of Oct 2026 ('more than $1.1 trillion'); excludes private credit / 4(a)(... | [Federal Reserve FSR Nov 2026 (published 13 Nov 2026), Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0) |
| Series 1 revenue: composite, calendar year | 2022–2025 | `revenue` | COMPOSITE end-customer gen-AI revenue, calendar year; global ex-China; enterprises + consumers, counted once (labs + hyperscaler AI sold to non-lab... | build_revenue_estimate.py (author's composite; see revenue_estimate.md) |
| Series 1 revenue: composite, calendar year | 2026 | `revenue` | COMPOSITE end-customer gen-AI revenue, calendar year; global ex-China; enterprises + consumers, counted once (labs + hyperscaler AI sold to non-lab... | build_revenue_estimate.py (author's composite; see revenue_estimate.md) |
| Series 2 input: Menlo annualised run-rate | 2023–2026 | `revenue` | Menlo enterprise generative-AI DEPLOYMENT spend (applications + infrastructure incl. model inference), 2026-edition series; annualised run-rate; gl... | [Menlo Ventures '2026: The State of Enterprise AI', 3 Nov 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/) |

### 3.1 E1: composite calendar-year revenue

Taken unchanged from the `data.csv` rows whose scope starts "COMPOSITE end-customer gen-AI revenue, calendar year". Method, sources and error budget are in [`revenue_estimate.md`](revenue_estimate.md): a bottom-up sum of model-lab revenue, hyperscaler AI services sold to customers other than the labs, application revenue net of model costs passed through, and consumer apps, cross-checked against top-down estimates. About 30% of the 2026 figure is reported by companies; the fourth quarter of 2026 is extrapolated. Low and high are the composite's own range. What would replace it: audited calendar-year revenue of the labs and disclosed AI revenue of the hyperscalers.

### 3.2 E2: the two months of 2026 with revenue but no debt

Debt covers January–October 2026; calendar-2026 revenue covers twelve months. The central series adds no debt for November–December, which makes the 2026 ratios slightly too low. If issuance continued at the January–October pace it would add 680 x 2/10 = 136, taking cumulative debt to 1,581; Table C6.8 shows the effect. The high bound of cumulative debt in `data.csv` terms (1,785) already exceeds that figure, so the range is not widened.

### 3.3 E3–E5: calendar-year revenue on Menlo's definition

- **Why needed.** Menlo publishes an annualised run-rate at a point in time ("revenue is shown as annualized run rate"), 1.7, 8.5, 33 and 176.8 for 2023 to September 2026. With revenue multiplying about fivefold a year, revenue booked during a calendar year is well below the run-rate reached late in it.
- **Method.** The run-rate is assumed to grow at a constant exponential rate between consecutive Menlo points. Calendar-year revenue is the integral of that path from 1 January to 31 December. Before the first point the path is extended backwards at the 2023–24 rate; after September 2026 it is extended forwards at the 2025–26 rate.
- **Formula.** Between points (t0, R0) and (t1, R1): R(t) = R0 x exp[g (t − t0)], g = ln(R1 / R0) / (t1 − t0); revenue from a to b = R0 / g x (exp[g (b − t0)] − exp[g (a − t0)]).
- **Central assumptions.** E4: each point is dated end-September of its year, because Menlo's 2026 figure is stated as of September 2026 and Menlo describes it as 5.4 times the 2025 figure, a year-on-year comparison. E5: growth continues at the 2025–26 rate through December 2026.
- **Range.** The lowest and highest result over 64 combinations: each of the four run-rate values at its `data.csv` low or high (E3); the 2023–2025 points dated end-September or end-December (E4; `notes.md` took the 2025 figure as an end-2025 value); and the run-rate after September 2026 growing at the 2025–26 rate or staying flat (E5).
- **Result.**

**Table C6.7.** Menlo run-rate and estimated calendar-year revenue, with the composite for comparison

| Year | Menlo annualised run-rate (data.csv) | Estimated calendar-year revenue | Calendar / run-rate | Composite calendar-year revenue (data.csv) |
|---|---|---|---|---|
| 2022 | none (effectively zero) | 0.25 (0.06–0.62) | n/a | 0.35 (0.14–0.74) |
| 2023 | 1.70 (1.50–2.50) | 1.26 (0.60–1.98) | 0.74 | 3.05 (1.93–4.69) |
| 2024 | 8.5 (8.0–14.0) | 6.23 (3.88–9.90) | 0.73 | 12.1 (8.7–16.3) |
| 2025 | 33.0 (28.0–40.0) | 25.8 (16.0–33.3) | 0.78 | 41.2 (32.8–75.0) |
| 2026 | 176.8 (120.0–230.0) | 130.3 (77.4–168.2) | 0.74 | 152.0 (126.0–179.0) |

The central calendar-2026 figure of 130 is at the top of the 90–130 range that `notes.md` gave as a rough estimate and that the report's Table 28 uses with a midpoint of 110; the difference is the dating of the 2025 point (end-December in the notes, end-September here) and the assumption about the fourth quarter. The lower reading is inside the range given here.
- **What would replace it.** A calendar-year series from Menlo, or the composite restricted to Menlo's scope.

## 4. Sensitivity

**Table C6.8.** Effect of each estimate on the 2026 cumulative ratio (all other inputs at central values)

| Estimate | What is varied | Central | Low end | High end | Composite series, cumulative debt / cumulative revenue, 2026: central | at low end | at high end | change | Menlo-based series, same ratio: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Composite calendar revenue, all years at low / high | 0 | -1 | 1 | 6.94 | 8.53 | 5.25 | -24% to +23% | 8.83 | 8.83 | 8.83 | none |
| E2 | Debt issued in November–December 2026 added (USD bn) | 0 | 0 | 136 | 6.94 | 6.94 | 7.59 | +0% to +9% | 8.83 | 8.83 | 9.66 | +0% to +9% |
| E3 | Menlo run-rate values, all years at low / high | 0 | -1 | 1 | 6.94 | 6.94 | 6.94 | none | 8.83 | 12.05 | 6.78 | -23% to +36% |
| E4 | Date of Menlo's 2023–25 points (fraction of year) | 0.75 | 0.75 | 1 | 6.94 | 6.94 | 6.94 | none | 8.83 | 8.83 | 9.86 | +0% to +12% |
| E5 | Run-rate growth in Q4 2026 (share of 2025–26 rate) | 1 | 0 | 1 | 6.94 | 6.94 | 6.94 | none | 8.83 | 9.45 | 8.83 | +0% to +7% |

The ratio is most sensitive to the revenue series chosen (Table C6.4) and then to the revenue range within each series. The debt side moves it less, apart from the gross-versus-net question of section 2, which is not an estimate made here and is not in the table.

## 5. Limits

- Debt is gross issuance of the whole "advanced computing" market, by whole companies; revenue is AI-attributable revenue only. The scopes do not match, as in the rest of the report (section 10).
- The 2025 issuance figure has a wide range (200–490) from disagreement between sources.
- Both revenue series are estimates. Neither is booked, audited industry revenue.
- Recomputing by hand, composite series 2026: cumulative debt = 25 + 130 + 200 + 410 + 680 = 1,445; cumulative revenue = 3.05 + 12.1 + 41.2 + 152.0 = 208.35; ratio = 6.935.
