# US telecom 1996–2003 and dot-com 1995–2003: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low–high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

- **Telecom, 1996–2003.** Starts in 1996, the year of the Telecommunications Act and the boom start of the report's Table 34; the break is 2001 (defaults 2001–2002); followed to 2003, two years after. Base: end-1995.
- **Dot-com, 1995–2003.** Starts in 1995 (Table 34); the break is 2000. **Debt is zero by construction**: `data.csv` has no debt row for internet companies, which were financed by venture capital and share issues, and the report treats their debt as negligible and not quantified. The zero is an assumption, not a measurement; convertible bonds issued by a few internet companies in 1999–2000 are not captured. The series is kept so that the contrast with telecom is explicit and so that cumulative revenue is available.

**Table C4.1.** Result, central (low–high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| Telecom | 2000 (capex peak) | 322.4 (250.6–412.2) | 1,251 (1,207–1,283) | 0.26 (0.20–0.34) | 1.10 (0.84–1.47) |
| Telecom | 2001 (break; debt-stock peak) | 369.0 (287.9–470.5) | 1,552 (1,497–1,590) | 0.24 (0.18–0.31) | 1.22 (0.94–1.62) |
| Dot-com | 2000 (break) | 0 (assumed) | 64.7 (53.5–105.3) | 0 | 0 |

The telecom figures to 2002 use no estimate made here. They equal the cumulative columns of the report's Table 16, because both start in 1996.

**Table C4.2.** US telecom carriers, USD billion, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1995 | 0 (pre-boom) | 158.9 (143.0–190.7) | 0.00 | 190.1 (184.4–195.8) | n/a | n/a | n/a | 0.84 (0.73–1.03) | data | data |
| 1996 | 1 | 170.9 (153.8–205.0) | 12.0 (4.0–22.0) | 211.8 (205.4–218.1) | 211.8 (205.4–218.1) | 0.057 (0.018–0.107) | 0.057 (0.018–0.107) | 0.81 (0.71–1.00) | derived from data | data |
| 1997 | 2 | 202.0 (181.8–242.5) | 43.2 (27.2–63.2) | 231.2 (224.2–238.1) | 443.0 (429.7–456.2) | 0.097 (0.060–0.147) | 0.19 (0.11–0.28) | 0.87 (0.76–1.08) | derived from data | data |
| 1998 | 3 | 244.2 (219.8–293.1) | 85.4 (61.0–116.0) | 246.4 (239.0–253.8) | 689.3 (668.7–710.0) | 0.12 (0.09–0.17) | 0.35 (0.24–0.49) | 0.99 (0.87–1.23) | derived from data | data |
| 1999 | 4 | 356.8 (321.2–428.2) | 198.0 (151.1–256.7) | 268.5 (257.8–273.9) | 957.8 (926.4–983.9) | 0.21 (0.15–0.28) | 0.74 (0.55–1.00) | 1.33 (1.17–1.66) | derived from data | data |
| 2000 | 5 | 481.2 (433.1–577.5) | 322.4 (250.6–412.2) | 292.8 (281.1–298.6) | 1,251 (1,207–1,283) | 0.26 (0.20–0.34) | 1.10 (0.84–1.47) | 1.64 (1.45–2.05) | derived from data | data |
| 2001 | 6 | 527.9 (475.1–633.4) | 369.0 (287.9–470.5) | 301.8 (289.7–307.8) | 1,552 (1,497–1,590) | 0.24 (0.18–0.31) | 1.22 (0.94–1.62) | 1.75 (1.54–2.19) | derived from data | data |
| 2002 | 7 | 502.8 (416.6–603.4) | 343.9 (217.9–460.5) | 294.4 (282.6–300.2) | 1,847 (1,780–1,891) | 0.19 (0.12–0.26) | 1.17 (0.73–1.63) | 1.71 (1.39–2.14) | derived from data | data |
| 2003 | 8 | 389.9 (319.4–467.9) | 231.0 (82.4–375.8) | 287.1 (262.8–309.3) | 2,134 (2,043–2,200) | 0.11 (0.04–0.18) | 0.80 (0.27–1.43) | 1.36 (1.03–1.78) | derived from data | estimated |

**Table C4.3.** US internet companies, USD billion, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1994 | 0 (pre-boom) | 0.00 | 0.00 | n/a | n/a | n/a | n/a | n/a | estimated | n/a |
| 1995 | 1 | 0.00 | 0.00 | 0.27 (0.14–0.54) | 0.27 (0.14–0.54) | 0 | 0 | 0 | estimated | estimated |
| 1996 | 2 | 0.00 | 0.00 | 0.92 (0.46–1.84) | 1.19 (0.59–2.38) | 0 | 0 | 0 | estimated | estimated |
| 1997 | 3 | 0.00 | 0.00 | 3.11 (1.56–6.23) | 4.30 (2.15–8.61) | 0 | 0 | 0 | estimated | estimated |
| 1998 | 4 | 0.00 | 0.00 | 6.6 (5.6–10.5) | 10.9 (7.8–19.1) | 0 | 0 | 0 | estimated | data |
| 1999 | 5 | 0.00 | 0.00 | 18.6 (15.8–29.8) | 29.5 (23.6–48.9) | 0 | 0 | 0 | estimated | data |
| 2000 | 6 | 0.00 | 0.00 | 35.2 (30.0–56.4) | 64.7 (53.5–105.3) | 0 | 0 | 0 | estimated | data |
| 2001 | 7 | 0.00 | 0.00 | 41.3 (35.1–66.1) | 106.0 (88.6–171.4) | 0 | 0 | 0 | estimated | data |
| 2002 | 8 | 0.00 | 0.00 | 50.7 (43.1–81.2) | 156.8 (131.7–252.5) | 0 | 0 | 0 | estimated | data |
| 2003 | 9 | 0.00 | 0.00 | 63.0 (53.5–100.8) | 219.8 (185.3–353.3) | 0 | 0 | 0 | estimated | data |

Notes: "Debt basis" describes the cumulative debt figure. Telecom cumulative net debt is debt outstanding at year-end minus debt outstanding at end-1995, both from IRS corporate tax-return balance sheets ("derived from data"). Its range is the running sum of the low and high values that `data.csv` gives for each year's net change, as in the report's Table 16; subtracting the stock ranges directly would give a wider and less informative range because the stock errors are largely common to both dates. The debt includes pre-boom legacy debt in the base, so the cumulative figure is the increase only. The 2002 and 2003 stocks include cable distribution after an industry reclassification (about 35–45 too high on a like-for-like basis), and the fall in 2002–2003 includes debt cancelled in bankruptcy.

## 2. What is data and what is estimated

**Table C4.4.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Telecom debt outstanding | 1995–2003 | Data | IRS Statistics of Income, Corporation Source Book |
| Telecom revenue | 1995–2002 | Data | FCC, Trends in Telephone Service |
| Telecom revenue | 2003 | **Estimated** | E1 |
| Dot-com debt | 1995–2003 | **Assumed zero** (flag: estimated) | No debt row exists |
| Dot-com revenue proxy | 1998–2003 | Data (proxy) | Census retail e-commerce + IAB/PwC online advertising |
| Dot-com revenue proxy | 1995–1997 | **Estimated** | E2 |

**Table C4.5.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| Telecom debt outstanding (IRS) | 1995 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), SIC minor industry 4825 Telephone, telegraph and other comm... | [IRS Statistics of Income, Corporation Source Book 1995, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/1995cosbar.pdf) |
| Telecom debt outstanding (IRS) | 1996 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), SIC minor industry 4825 Telephone, telegraph and other comm... | [IRS Statistics of Income, Corporation Source Book 1996, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/1996cosbar.pdf) |
| Telecom debt outstanding (IRS) | 1997 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), SIC minor industry 4825 Telephone, telegraph and other comm... | [IRS Statistics of Income, Corporation Source Book 1997, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/1997cosbar.pdf) |
| Telecom debt outstanding (IRS) | 1998 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS minor industry 513300 Telecommunications (incl. pagin... | [IRS Statistics of Income, Corporation Source Book 1998, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/1998cosbar.pdf) |
| Telecom debt outstanding (IRS) | 1999 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS minor industry 513300 Telecommunications (incl. pagin... | [IRS Statistics of Income, Corporation Source Book 1999, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/1999cosbar.pdf) |
| Telecom debt outstanding (IRS) | 2000 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS minor industry 513300 Telecommunications; cable OUT (... | [IRS Statistics of Income, Corporation Source Book 2000, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/00sb1mn513300.xls) |
| Telecom debt outstanding (IRS) | 2001 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS minor industry 513300 Telecommunications; cable OUT (... | [IRS Statistics of Income, Corporation Source Book 2001, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/01sb1mn513300.xls) |
| Telecom debt outstanding (IRS) | 2002 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS-2002 major group 517 Telecommunications (incl. paging... | [IRS Statistics of Income, Corporation Source Book 2002, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/02sb1mj517.xls) |
| Telecom debt outstanding (IRS) | 2003 | `debt_outstanding` | US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long), NAICS-2002 major group 517 Telecommunications (incl. paging... | [IRS Statistics of Income, Corporation Source Book 2003, Table 1 (all returns with and without net income), lines 23 and 26](https://www.irs.gov/pub/irs-soi/03sb1mj517.xls) |
| Telecom net change in debt (range of the cumulative) | 1996 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 1995 and 1996 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/1996cosbar.pdf) |
| Telecom net change in debt (range of the cumulative) | 1997 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 1996 and 1997 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/1997cosbar.pdf) |
| Telecom net change in debt (range of the cumulative) | 1998 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 1997 and 1998 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/1998cosbar.pdf) |
| Telecom net change in debt (range of the cumulative) | 1999 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 1998 and 1999 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/1999cosbar.pdf) |
| Telecom net change in debt (range of the cumulative) | 2000 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 1999 and 2000 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/00sb1mn513300.xls) |
| Telecom net change in debt (range of the cumulative) | 2001 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 2000 and 2001 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/01sb1mn513300.xls) |
| Telecom net change in debt (range of the cumulative) | 2002 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 2001 and 2002 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/02sb1mj517.xls) |
| Telecom net change in debt (range of the cumulative) | 2003 | `debt_raised` | US telecom corporations, IRS SOI: NET change in notes and bonds payable during year (derived; net of repayments, NOT gross issuance) | [Derived from IRS SOI Corporation Source Book 2002 and 2003 (difference of year-end stocks)](https://www.irs.gov/pub/irs-soi/03sb1mj517.xls) |
| Telecom revenue (FCC) | 1995–2002 | `revenue` | US telecom carriers: total telecommunications revenues (local+wireless+toll, incl. carrier's-carrier revenue) | [FCC Trends in Telephone Service Aug 2003, Tables 15.2 and 15.4](https://bear.warrington.ufl.edu/centers/purc/docs/papers/telecom/une/pdf%20files/0803_trends_in_Telephone.pdf) |
| Dot-com revenue proxy (e-commerce + online advertising) | 1998–2003 | `revenue` | US internet companies (proxy): retail e-commerce sales + online advertising | [Derived from Census ARTS and IAB/PwC](https://www2.census.gov/programs-surveys/e-stats/tables/2003/2003ht5.pdf) |
| E2: online advertising revenue | 1996–1998 | `revenue` | US internet companies: online advertising revenue | [IAB/PwC Internet Advertising Revenue Report FY2004, historical table](https://www.iab.com/wp-content/uploads/2015/05/resources_adrevenue_pdf_IAB_PwC_2004full.pdf) |

## 3. The estimates

### 3.1 E1: telecom revenue in 2003

- **Why needed.** The window runs two years past the break; `data.csv` has no FCC revenue for 2003.
- **Method and formula.** revenue(2003) = revenue(2002) x [revenue(2002) / revenue(2001)] = 294.4 x 0.9754: the last observed rate of change is carried forward one year. Range: 0.93 to 1.03 times the low and high of 2002 revenue. No second observed series for 2003 is in `data.csv`.
- **Result.** 287.1 (262.8–309.3).
- **Effect.** Only the 2003 row. The break-year ratio does not use it.
- **What would replace it.** The FCC's Telecommunications Industry Revenues report for 2003.

### 3.2 E2: dot-com revenue proxy for 1995–1997

- **Why needed.** The Census retail e-commerce series starts in 1998; the boom starts in 1995.
- **Method.** Online advertising revenue, observed for 1996 and 1997 (IAB/PwC), is scaled by the 1998 ratio of the full proxy to advertising. For 1995, advertising is extrapolated backwards at the 1996–1997 growth rate.
- **Formula.** proxy(y) = ads(y) x k, with k = proxy(1998) / ads(1998) = 6.59 / 1.92 = 3.432; ads(1995) = ads(1996)^2 / ads(1997). Range: half to double, because e-commerce probably grew faster than advertising before 1998 (which would make these figures too high).
- **Result.**

**Table C4.6.** Dot-com revenue estimate for 1995–1997

| Year | Online advertising revenue, USD bn | x ratio k | Estimated revenue proxy, USD bn |
|---|---|---|---|
| 1995 | 0.079 (extrapolated) | 3.432 | 0.27 (0.14–0.54) |
| 1996 | 0.268 (observed) | 3.432 | 0.92 (0.46–1.84) |
| 1997 | 0.907 (observed) | 3.432 | 3.11 (1.56–6.23) |

- **Effect.** None on any debt ratio, since dot-com debt is zero by construction; it adds 4.3 to cumulative revenue (7% of the 1995–2000 total).
- **What would replace it.** Company revenue from filings of the listed internet companies.

## 4. Sensitivity

**Table C4.7.** Effect of each estimate on the telecom cumulative ratio (all other inputs at central values)

| Estimate | What is varied | Central | Low end | High end | Telecom, cumulative debt / cumulative revenue, 2001: central | at low end | at high end | change | Same ratio, 2003: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Telecom revenue 2003 / revenue 2002 | 0.9754 | 0.93 | 1.03 | 0.24 | 0.24 | 0.24 | none | 0.11 | 0.11 | 0.11 | -1% to +1% |
| E2 | Multiplier on estimated dot-com revenue 1995–97 | 1 | 0.5 | 2 | 0.24 | 0.24 | 0.24 | none | 0.11 | 0.11 | 0.11 | none |

Neither estimate moves the telecom break-year ratio. E2 does not move any ratio.

## 5. Limits

- The numerator (IRS filers) and denominator (FCC carriers) are different populations, and revenue includes legacy voice. Against "new" revenue only, the telecom ratio is many times higher (report Table 4).
- Net change in debt, not gross issuance.
- Vendor-financing commitments (19.9 at the end-2000 peak) are a separate off-balance-sheet line (report Table 16) and are added only in the "with off-balance-sheet line" columns of `aggregate/cumulative_by_year.csv`.
- Recomputing by hand, telecom 2001: cumulative debt = 527.864 − 158.888 = 368.976; cumulative revenue = 211.782 + 231.168 + 246.392 + 268.505 + 292.762 + 301.800 = 1552.409; ratio = 0.2377.
