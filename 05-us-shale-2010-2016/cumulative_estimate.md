# US shale 2010–2018: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD billion, nominal. Ranges are low–high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Window and result

The series is the 29 public shale producers of the Sightline/IEEFA sample (survivors only). The window starts in 2010, the boom start of the report's Table 34 and the first year in the sample, breaks with the oil-price fall from mid-2014, and is followed to 2018. Base: end-2009. The report's existing cumulative debt column (Table 20) starts in 2011 because the sample has no debt figure for end-2009; this file estimates the 2010 increase so that debt and revenue cover the same years.

**Table C5.1.** Result, central (low–high)

| Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|
| 2014 (break) | 50.2 (33.9–96.9) | 631.6 (468.6–644.2) | 0.080 (0.053–0.207) | 0.36 (0.24–0.70) |
| 2016 (revenue trough) | 52.0 (31.7–118.7) | 779.0 (613.1–794.6) | 0.067 (0.040–0.194) | 0.79 (0.47–1.83) |

**Table C5.2.** 29 public shale producers, USD billion, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 2009 | 0 (pre-boom) | 64.6 (56.5–80.2) | 0.00 | n/a | n/a | n/a | n/a | n/a | estimated | n/a |
| 2010 | 1 | 72.9 (71.4–80.2) | 8.3 (0.0–14.9) | 127.7 (70.2–130.2) | 127.7 (70.2–130.2) | 0.065 (0.000–0.213) | 0.065 (0.000–0.213) | 0.57 (0.55–1.14) | estimated | data |
| 2011 | 2 | 78.5 (76.9–86.3) | 13.8 (3.6–30.5) | 120.7 (66.4–123.1) | 248.4 (136.6–253.3) | 0.056 (0.014–0.223) | 0.11 (0.03–0.46) | 0.65 (0.62–1.30) | estimated | data |
| 2012 | 3 | 98.5 (96.5–108.4) | 33.9 (21.6–60.6) | 112.0 (89.6–114.2) | 360.4 (226.2–367.6) | 0.094 (0.059–0.268) | 0.30 (0.19–0.68) | 0.88 (0.84–1.21) | estimated | data |
| 2013 | 4 | 101.8 (99.8–112.0) | 37.2 (22.9–73.9) | 129.8 (103.8–132.4) | 490.1 (330.0–499.9) | 0.076 (0.046–0.224) | 0.29 (0.17–0.71) | 0.78 (0.75–1.08) | estimated | data |
| 2014 | 5 | 114.8 (112.5–126.3) | 50.2 (33.9–96.9) | 141.4 (138.6–144.2) | 631.6 (468.6–644.2) | 0.080 (0.053–0.207) | 0.36 (0.24–0.70) | 0.81 (0.78–0.91) | estimated | data |
| 2015 | 6 | 120.9 (118.5–133.0) | 56.3 (38.0–113.0) | 81.4 (79.8–83.1) | 713.0 (548.4–727.2) | 0.079 (0.052–0.206) | 0.69 (0.46–1.42) | 1.48 (1.43–1.67) | estimated | data |
| 2016 | 7 | 116.6 (114.3–128.3) | 52.0 (31.7–118.7) | 66.0 (64.7–67.3) | 779.0 (613.1–794.6) | 0.067 (0.040–0.194) | 0.79 (0.47–1.83) | 1.77 (1.70–1.98) | estimated | data |
| 2017 | 8 | 115.8 (113.5–127.4) | 51.2 (28.9–127.9) | 88.9 (87.1–90.6) | 867.8 (700.2–885.2) | 0.059 (0.033–0.183) | 0.58 (0.32–1.47) | 1.30 (1.25–1.46) | estimated | data |
| 2018 | 9 | 115.7 (113.4–127.2) | 51.1 (26.8–137.7) | 119.9 (117.5–122.3) | 988 (818–1,008) | 0.052 (0.027–0.168) | 0.43 (0.22–1.17) | 0.96 (0.93–1.08) | estimated | data |

Notes: "Debt basis" describes the cumulative debt figure, which is flagged estimated in every year because it includes the estimated 2010 increase (8.3 of the 50.2 at 2014). Cumulative net debt is the estimated 2010 increase plus the reported net change in long-term debt for each later year; its central value equals debt outstanding minus the estimated end-2009 base. Its range is the running sum of the yearly lows and highs in `data.csv`, whose high side (+10 a year) allows for debt of producers that went bankrupt and dropped out of the sample, so the high bound grows with every year. Revenue for 2010–2013 includes refining and international segments of two companies; the low bound in `data.csv` strips them, which is why the cumulative revenue range is wide on the low side.

The cross-universe "shale sector" series of the report (Tables 22–23) has only three unconnected years from different company sets and no flows, so no cumulative series is built for it.

## 2. What is data and what is estimated

**Table C5.3.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue | 2010–2018 | Data | Sightline/IEEFA data appendix (Morningstar) |
| Long-term debt outstanding | 2010–2018 | Data | Same |
| Net change in long-term debt | 2011–2018 | Derived from data | Difference of consecutive stocks |
| Net change in long-term debt | 2010 | **Estimated** | E1 |
| Long-term debt outstanding | end-2009 (base) | **Estimated** | Debt(2010) minus E1 |

**Table C5.4.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| Long-term debt outstanding | 2010–2018 | `debt_outstanding` | 29 US-focused public shale E&Ps (XOP constituents; excludes firms that went bankrupt 2010-18 = survivorship bias; incl. Anadarko, Apache, Chesapeak... | [Sightline Institute / IEEFA, "More Red Flags on Fracking" (Mar 2019), Data Appendix (Morningstar data)](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf) |
| Net change in long-term debt | 2011–2018 | `debt_raised` | 29 US-focused public shale E&Ps (XOP constituents; excludes firms that went bankrupt 2010-18 = survivorship bias; incl. Anadarko, Apache, Chesapeak... | [Sightline Institute / IEEFA, "More Red Flags on Fracking" (Mar 2019), Data Appendix (Morningstar data)](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf) |
| E1: capital expenditure | 2010–2014 | `capex` | 29 US-focused public shale E&Ps (XOP constituents; excludes firms that went bankrupt 2010-18 = survivorship bias; incl. Anadarko, Apache, Chesapeak... | [Sightline Institute / IEEFA, "More Red Flags on Fracking" (Mar 2019), Data Appendix (Morningstar data)](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf) |
| Revenue | 2010–2018 | `revenue` | 29 US-focused public shale E&Ps (XOP constituents; excludes firms that went bankrupt 2010-18 = survivorship bias; incl. Anadarko, Apache, Chesapeak... | [Sightline Institute / IEEFA, "More Red Flags on Fracking" (Mar 2019), Data Appendix (Morningstar data)](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf) |

## 3. The estimate

### 3.1 E1: net debt raised in 2010 (and so the end-2009 base)

- **Why needed.** The sample starts with the end-2010 balance sheet; `notes.md` records that no company-set financing data were found for 2008–2009.
- **Method.** Net debt raised in 2010 is estimated from 2010 capital expenditure (observed), using the ratio of net debt raised to capex observed for the same companies over the four boom years that follow.
- **Formula.** net debt raised(2010) = capex(2010) x r, with r = net change in long-term debt 2011..2014 / capex 2011..2014; base = debt(2010) − net debt raised(2010). Range of r: 0 to 0.22, the span of the four yearly ratios rounded outwards (low: no net borrowing in 2010, when cash flow recovered with oil prices).

**Table C5.5.** Net debt raised relative to capex, 2011–2014

| Year | Net change in long-term debt, USD bn | Capex, USD bn | Ratio |
|---|---|---|---|
| 2011 | 5.559 | 73.752 | 0.075 |
| 2012 | 20.058 | 91.065 | 0.220 |
| 2013 | 3.317 | 83.196 | 0.040 |
| 2014 | 13.015 | 96.290 | 0.135 |
| 2011–2014 | 41.949 | 344.303 | 0.122 |

- **Result.** capex(2010) 67.946 x 0.1218 = 8.3 (0.0–14.9); base (end-2009 long-term debt) = 64.6 (56.5–80.2).
- **What would replace it.** The end-2009 long-term debt of the same 29 companies from their 10-K filings.

## 4. Sensitivity

**Table C5.6.** Effect of the estimate on the cumulative ratio

| Estimate | What is varied | Central | Low end | High end | Cumulative debt / cumulative revenue, 2014: central | at low end | at high end | change | Same ratio, 2016: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Net debt raised in 2010 / 2010 capex | 0.1218 | 0 | 0.22 | 0.080 | 0.066 | 0.090 | -16% to +13% | 0.067 | 0.056 | 0.075 | -16% to +13% |

## 5. Limits

- Survivors only: firms that went bankrupt in 2015–2016 are excluded, which understates debt.
- Long-term debt only, net of repayments.
- Recomputing by hand, 2014: cumulative debt = 8.278 + 5.559 + 20.058 + 3.317 + 13.015 = 50.227 (check: 114.843 − 64.616); cumulative revenue = 127.675 + 120.684 + 112.010 + 129.767 + 141.416 = 631.552; ratio = 0.0795.
