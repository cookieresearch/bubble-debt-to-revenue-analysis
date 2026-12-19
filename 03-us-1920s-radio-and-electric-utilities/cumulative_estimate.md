# US electric utilities 1922–1932 and RCA 1921–1933: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD million, nominal. Ranges are low–high outer bounds, not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

- **Electric utilities, 1922–1932.** Starts in 1922, the boom start of the report's Table 34 (utility security issues passed one year's electric revenue in that year), and runs through the 1929 crash and the holding-company failures of 1931–1932. Base: end-1921. The series is the debt of **operating** companies; the holding-company layer is a separate off-balance-sheet line in the report (Table 12) and is not merged here.
- **RCA, 1921–1933.** Starts in 1921, RCA's first full year of radio sales in the data. Base: end-1920.

**Table C3.1.** Result, central (low–high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| Electric utilities | 1930 (issuance peak) | 4,278 (3,568–5,106) | 13,285 (12,755–13,816) | 0.32 (0.26–0.40) | 2.15 (1.76–2.62) |
| Electric utilities | 1931 (break) | 4,592 (3,854–5,303) | 15,195 (14,579–15,812) | 0.30 (0.24–0.36) | 2.40 (1.93–2.91) |
| Electric utilities | 1932 (bust, census benchmark) | 4,698 (4,171–5,303) | 17,028 (16,375–17,681) | 0.28 (0.24–0.32) | 2.56 (2.23–2.95) |
| RCA | 1929 (peak) | 34.7 (34.4–35.0) | 560.5 (554.8–566.2) | 0.062 (0.061–0.063) | 0.19 (0.19–0.19) |

Every utilities debt figure is an estimate: the three benchmarks are themselves derived in `data.csv` from interest paid, and the years between and before them are estimated here. Of the cumulative revenue to 1931, 60% comes from years that `data.csv` marks as interpolated.

**Table C3.2.** US electric utilities (operating companies), USD million, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1921 | 0 (pre-boom) | 2,048 (1,694–2,448) | 0.00 | 780.0 (686.4–873.6) | n/a | n/a | n/a | 2.63 (1.94–3.57) | estimated | estimated |
| 1922 | 1 | 2,392 (2,184–2,644) | 344.2 (196.1–490.2) | 897.0 (870.0–925.0) | 897.0 (870.0–925.0) | 0.38 (0.21–0.56) | 0.38 (0.21–0.56) | 2.67 (2.36–3.04) | estimated | derived from data |
| 1923 | 2 | 2,792 (2,184–3,541) | 744 (196–1,387) | 1,023 (951–1,095) | 1,920 (1,821–2,020) | 0.39 (0.10–0.76) | 0.73 (0.18–1.46) | 2.73 (2.00–3.72) | estimated | estimated |
| 1924 | 3 | 3,329 (2,664–4,134) | 1,281 (676–1,980) | 1,168 (1,086–1,250) | 3,088 (2,908–3,269) | 0.41 (0.21–0.68) | 1.10 (0.54–1.82) | 2.85 (2.13–3.81) | estimated | estimated |
| 1925 | 4 | 3,849 (3,138–4,709) | 1,801 (1,151–2,555) | 1,332 (1,252–1,412) | 4,420 (4,160–4,681) | 0.41 (0.25–0.61) | 1.35 (0.81–2.04) | 2.89 (2.22–3.76) | estimated | estimated |
| 1926 | 5 | 4,410 (3,651–5,329) | 2,362 (1,663–3,175) | 1,520 (1,490–1,551) | 5,940 (5,650–6,232) | 0.40 (0.27–0.56) | 1.55 (1.07–2.13) | 2.90 (2.35–3.58) | estimated | data |
| 1927 | 6 | 5,135 (4,689–5,676) | 3,087 (2,701–3,522) | 1,687 (1,653–1,721) | 7,627 (7,303–7,953) | 0.40 (0.34–0.48) | 1.83 (1.57–2.13) | 3.04 (2.72–3.43) | estimated | data |
| 1928 | 7 | 5,469 (4,773–6,312) | 3,421 (2,785–4,159) | 1,783 (1,712–1,854) | 9,410 (9,014–9,807) | 0.36 (0.28–0.46) | 1.92 (1.50–2.43) | 3.07 (2.57–3.69) | estimated | estimated |
| 1929 | 8 | 5,676 (4,962–6,542) | 3,629 (2,974–4,388) | 1,884 (1,790–1,978) | 11,294 (10,804–11,785) | 0.32 (0.25–0.41) | 1.93 (1.50–2.45) | 3.01 (2.51–3.65) | estimated | estimated |
| 1930 | 9 | 6,326 (5,555–7,260) | 4,278 (3,568–5,106) | 1,991 (1,951–2,031) | 13,285 (12,755–13,816) | 0.32 (0.26–0.40) | 2.15 (1.76–2.62) | 3.18 (2.74–3.72) | estimated | data |
| 1931 | 10 | 6,640 (5,842–7,457) | 4,592 (3,854–5,303) | 1,910 (1,824–1,996) | 15,195 (14,579–15,812) | 0.30 (0.24–0.36) | 2.40 (1.93–2.91) | 3.48 (2.93–4.09) | estimated | estimated |
| 1932 | 11 | 6,746 (6,159–7,456) | 4,698 (4,171–5,303) | 1,833 (1,796–1,869) | 17,028 (16,375–17,681) | 0.28 (0.24–0.32) | 2.56 (2.23–2.95) | 3.68 (3.29–4.15) | estimated | data |

**Table C3.3.** RCA, USD million, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920 | 0 (pre-boom) | 0.00 | 0.00 | n/a | n/a | n/a | n/a | n/a | estimated | n/a |
| 1921 | 1 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 4.16 (4.10–4.20) | 4.16 (4.10–4.20) | 0.00 (0.00–0.17) | 0.00 (0.00–0.17) | 0.00 (0.00–0.17) | estimated | data |
| 1922 | 2 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 14.8 (14.7–15.0) | 19.0 (18.8–19.2) | 0.00 (0.00–0.04) | 0.00 (0.00–0.05) | 0.00 (0.00–0.05) | estimated | data |
| 1923 | 3 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 26.4 (26.1–26.7) | 45.4 (44.9–45.9) | 0.00 (0.00–0.02) | 0.00 (0.00–0.03) | 0.00 (0.00–0.03) | estimated | data |
| 1924 | 4 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 54.8 (54.3–55.4) | 100.2 (99.2–101.3) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | estimated | data |
| 1925 | 5 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 50.4 (49.9–50.9) | 150.6 (149.1–152.2) | 0.00 (0.00–0.00) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | estimated | data |
| 1926 | 6 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 60.8 (60.2–61.4) | 211.5 (209.3–213.6) | 0.00 (0.00–0.00) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | estimated | data |
| 1927 | 7 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 65.1 (64.4–65.7) | 276.6 (273.7–279.3) | 0.00 (0.00–0.00) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | estimated | data |
| 1928 | 8 | 0.00 (0.00–0.70) | 0.00 (0.00–0.70) | 101.9 (100.8–102.9) | 378.4 (374.5–382.2) | 0.00 (0.00–0.00) | 0.00 (0.00–0.01) | 0.00 (0.00–0.01) | estimated | data |
| 1929 | 9 | 34.7 (34.4–35.0) | 34.7 (34.4–35.0) | 182.1 (180.3–184.0) | 560.5 (554.8–566.2) | 0.062 (0.061–0.063) | 0.19 (0.19–0.19) | 0.19 (0.19–0.19) | estimated | data |
| 1930 | 10 | 11.0 (10.9–29.3) | 11.0 (10.9–29.3) | 137.0 (135.7–138.4) | 697.6 (690.5–704.6) | 0.016 (0.015–0.042) | 0.080 (0.078–0.216) | 0.080 (0.078–0.216) | estimated | data |
| 1931 | 11 | 4.6 (4.6–22.8) | 4.6 (4.6–22.8) | 102.6 (101.6–103.7) | 800.2 (792.1–808.3) | 0.006 (0.006–0.029) | 0.045 (0.044–0.225) | 0.045 (0.044–0.225) | estimated | data |
| 1932 | 12 | 9.15 (9.06–9.24) | 9.15 (9.06–9.24) | 67.4 (66.7–68.0) | 867.6 (858.8–876.3) | 0.011 (0.010–0.011) | 0.14 (0.13–0.14) | 0.14 (0.13–0.14) | estimated | data |
| 1933 | 13 | 9.14 (9.05–9.23) | 9.14 (9.05–9.23) | 62.3 (61.7–63.0) | 929.9 (920.5–939.3) | 0.010 (0.010–0.010) | 0.15 (0.14–0.15) | 0.15 (0.14–0.15) | estimated | data |

Notes: "Debt basis" describes the cumulative debt figure. RCA's 1929 debt is almost entirely a $32.0m advance from General Electric and Westinghouse for the Victor purchase, converted to stock in 1930; RCA carried no funded debt in 1921–1928.

## 2. What is data and what is estimated

**Table C3.4.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Utilities revenue from ultimate consumers | 1922, 1926, 1927, 1930, 1932 | Data or derived from data | Census of Electrical Industries; Edison Electric Institute |
| Utilities revenue | 1921, 1923–1925, 1928, 1929, 1931 | **Estimated** (already in `data.csv`) | Log-linear interpolation between the observed years, made when `data.csv` was built |
| Operating-company debt outstanding | 1922, 1927, 1932 | **Estimated** (already in `data.csv`): E0 | Interest paid (census) divided by an assumed 5.25% average rate |
| Operating-company debt outstanding | end-1921 (base) | **Estimated** | E1 |
| Operating-company debt outstanding | 1923–1926, 1928–1931 | **Estimated** | E2 |
| RCA revenue and funded debt | 1921–1933 | Data | RCA annual reports |
| RCA debt at end-1920 (base) | 1920 | **Estimated** (assumed nil) | E3 |

**Table C3.5.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| Debt benchmarks (interest paid / 5.25%) | 1922, 1927, 1932 | `debt_outstanding` | US electric light & power industry - commercial (privately owned) central electric stations; implied interest-bearing debt of OPERATING companies (... | [derived from Census of Electrical Industries via Statistical Abstract of the US 1936, Tables 400-401](https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-07.pdf) |
| E1, E2 weights: utility security issues (gross) | 1922–1924 | `total_capital_raised` | US public utilities, ALL types (electric, gas, telephone, traction, water) INCLUDING utility holding companies - broader than electric light & powe... | [Commercial & Financial Chronicle via Statistical Abstract of the US 1936, Table 331](https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-06.pdf) |
| E2 weights: utility new capital issues | 1925–1927 | `total_capital_raised` | US public utilities, ALL types (electric, gas, telephone, traction, water) INCLUDING utility holding companies - broader than electric light & powe... | [Commercial & Financial Chronicle via Statistical Abstract of the US 1933, Table 296](https://www2.census.gov/library/publications/1933/compendia/statab/55ed/1933-05.pdf) |
| E2 weights: estimated utility bonds in new capital | 1928–1932 | `debt_raised` | US public utilities, ALL types (electric, gas, telephone, traction, water) INCLUDING utility holding companies - broader than electric light & powe... | [derived from Commercial & Financial Chronicle via Statistical Abstract of the US 1936, Table 332 (public-utility new capital and all-corporate domestic new capital by class)](https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-06.pdf) |
| Revenue from ultimate consumers | 1921, 1923, 1924, 1925, 1928, 1929, 1931 | `revenue` | US electric light & power industry (commercial + municipal) - revenue from ULTIMATE consumers (no inter-utility double counting) | [INTERPOLATED by researcher between Census and EEI anchor years (anchors from Statistical Abstract 1933 and 1936)](https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-07.pdf) |
| Revenue from ultimate consumers | 1922 | `revenue` | US electric light & power industry (commercial + municipal) - revenue from ULTIMATE consumers (no inter-utility double counting) | [derived from Census of Electrical Industries 1922 via Statistical Abstract 1933 Tables 360-361](https://www2.census.gov/library/publications/1933/compendia/statab/55ed/1933-06.pdf) |
| Revenue from ultimate consumers | 1926, 1930, 1932 | `revenue` | US electric light & power industry (commercial + municipal) - revenue from ULTIMATE consumers (no inter-utility double counting) | [Edison Electric Institute via Statistical Abstract of the US 1936, Table 402](https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-07.pdf) |
| Revenue from ultimate consumers | 1927 | `revenue` | US electric light & power industry (commercial + municipal) - revenue from ULTIMATE consumers (no inter-utility double counting) | [Census of Electrical Industries 1927 via Statistical Abstract of the US 1933, Table 358](https://www2.census.gov/library/publications/1933/compendia/statab/55ed/1933-06.pdf) |
| RCA funded debt | 1921 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1921](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1921.pdf) |
| RCA gross income | 1921 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1921](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1921.pdf) |
| RCA funded debt | 1922 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1922](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1922.pdf) |
| RCA gross income | 1922 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1922](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1922.pdf) |
| RCA funded debt | 1923 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1923](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1923.pdf) |
| RCA gross income | 1923 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1923](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1923.pdf) |
| RCA funded debt | 1924 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1924](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1924.pdf) |
| RCA gross income | 1924 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1924](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1924.pdf) |
| RCA funded debt | 1925 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1925](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1925.pdf) |
| RCA gross income | 1925 | `revenue` | RCA (Radio Corporation of America) - gross income; as first reported; restated to 50.994 in the 1927 report (royalties and real estate added) | [RCA Annual Report 1925](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1925.pdf) |
| RCA funded debt | 1926 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1926](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1926.pdf) |
| RCA gross income | 1926 | `revenue` | RCA (Radio Corporation of America) - gross income; gross income from operations as restated in the 1927 report; 61.157 incl. other income | [RCA Annual Report 1926](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1927.pdf) |
| RCA funded debt | 1927 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1927](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1927.pdf) |
| RCA gross income | 1927 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1927](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1927.pdf) |
| RCA funded debt | 1928 | `debt_outstanding` | RCA - funded debt, bonds and notes outstanding at 31 Dec | [RCA Annual Report 1928](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1928.pdf) |
| RCA gross income | 1928 | `revenue` | RCA (Radio Corporation of America) - gross income; gross income incl. other income of 2.225; operations only 99.627 | [RCA Annual Report 1928](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1928.pdf) |
| RCA funded debt | 1929 | `debt_outstanding` | RCA - funded debt and other long-term liabilities at 31 Dec: funded debt and other liabilities: $32.0m ADVANCE FROM GE AND WESTINGHOUSE (related pa... | [RCA Annual Report 1929](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1929.pdf) |
| RCA gross income | 1929 | `revenue` | RCA (Radio Corporation of America) - gross income; first year consolidating Victor Talking Machine | [RCA Annual Report 1929](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1929.pdf) |
| RCA funded debt | 1930 | `debt_outstanding` | RCA - funded debt and other long-term liabilities at 31 Dec: mortgages and building loans 5.12 + serial notes 0.86 + $5.0m bank notes of a subsidia... | [RCA Annual Report 1930](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1930.pdf) |
| RCA gross income | 1930 | `revenue` | RCA (Radio Corporation of America) - gross income; first year including manufacturing taken over from GE and Westinghouse | [RCA Annual Report 1930](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1930.pdf) |
| RCA funded debt | 1931 | `debt_outstanding` | RCA - funded debt and other long-term liabilities at 31 Dec: mortgages 3.93 + serial notes 0.68; excludes 17.73 due to GE and Westinghouse on curre... | [RCA Annual Report 1931](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1931.pdf) |
| RCA gross income | 1931 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1931](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1931.pdf) |
| RCA funded debt | 1932 | `debt_outstanding` | RCA - funded debt and other long-term liabilities at 31 Dec: mortgages 3.74 + debentures 4.26 + notes 1.15 | [RCA Annual Report 1932](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1932.pdf) |
| RCA gross income | 1932 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1932](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1932.pdf) |
| RCA funded debt | 1933 | `debt_outstanding` | RCA - funded debt and other long-term liabilities at 31 Dec: mortgages 3.70 + debentures 4.26 + notes 1.18 | [RCA Annual Report 1933](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1933.pdf) |
| RCA gross income | 1933 | `revenue` | RCA (Radio Corporation of America) - gross income from operations | [RCA Annual Report 1933](https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-1933.pdf) |

## 3. The estimates

### 3.1 E0 (carried over from `data.csv`): the three debt benchmarks

Operating-company debt for 1922, 1927 and 1932 (2,392 (2,184–2,644); 5,135 (4,689–5,676); 6,746 (6,159–7,456)) is interest paid as reported by the Census of Electrical Industries divided by an assumed average interest rate of 5.25% (range 4.75–5.75%). The three figures therefore share one error: if the true rate was lower, all three are higher by the same proportion. In this file the range of a difference between two benchmarks is computed at a common rate (both at the low scale 0.913 or both at the high scale 1.105), not by subtracting one benchmark's low from the other's high, which would combine a 5.75% rate in one year with a 4.75% rate in the other.

### 3.2 E1: debt outstanding at end-1921 (the base)

- **Why needed.** The boom starts in 1922, and the first benchmark is end-1922.
- **Method.** The increase in operating debt during 1922 is estimated from 1922 utility security issues (observed), using the ratio of debt increase to security issues observed over the next five years.
- **Formula.** increase(1922) = issues(1922) x r, with r = [debt(1927) − debt(1922)] / issues(1923..1927) = 2,743 / 7,812 = 0.351; base = debt(1922) − increase(1922). Range of r: 0.20–0.50 (the issues series covers all public utilities including holding companies and, before 1925, includes refunding, so the ratio for electric operating companies alone is uncertain).
- **Result.** increase in 1922 = 344.2 (196.1–490.2); base = 2,048 (1,694–2,448).
- **What would replace it.** Funded debt from the 1917 and 1922 census volumes, or Hickman's utility bond outstandings (gap 6 in the report's Table 32).

### 3.3 E2: debt outstanding in the years between benchmarks

- **Why needed.** Benchmarks exist only for the census years 1922, 1927 and 1932.
- **Method.** The increase between two benchmarks is spread over the years between them in proportion to an observed related series: total security issues of all public utilities for 1923–1927 (gross including refunding for 1923–1924, new capital for 1925–1927), and the estimated bonds and notes within utility new capital for 1928–1932. This is preferred to a straight line because issuance was uneven (low in 1929 and 1932, high in 1927 and 1930).
- **Formula.** debt(y) = debt(A) + [debt(B) − debt(A)] x f(y), with f(y) = weights A+1..y / weights A+1..B. Range: f moved by −0.15 and +0.15, then the common rate scale of E0 applied. The ±0.15 covers the difference between this allocation and a straight line in every year (comparison column below).
- **Result.**

**Table C3.6.** Allocation between benchmarks

| Year | Weight series | Weight, USD m | Cumulative fraction f | Straight-line fraction (comparison) | Estimated debt outstanding |
|---|---|---|---|---|---|
| 1923 | utility security issues | 1,138 | 0.146 | 0.2 | 2,792 (2,184–3,541) |
| 1924 | utility security issues | 1,530 | 0.342 | 0.4 | 3,329 (2,664–4,134) |
| 1925 | utility security issues | 1,481 | 0.531 | 0.6 | 3,849 (3,138–4,709) |
| 1926 | utility security issues | 1,598 | 0.736 | 0.8 | 4,410 (3,651–5,329) |
| 1927 | utility security issues | 2,065 | 1.000 | 1.0 (benchmark) | 5,135 (4,689–5,676) |
| 1928 | estimated utility bonds | 808.3 | 0.207 | 0.2 | 5,469 (4,773–6,312) |
| 1929 | estimated utility bonds | 501.8 | 0.336 | 0.4 | 5,676 (4,962–6,542) |
| 1930 | estimated utility bonds | 1,572 | 0.739 | 0.6 | 6,326 (5,555–7,260) |
| 1931 | estimated utility bonds | 758.2 | 0.934 | 0.8 | 6,640 (5,842–7,457) |
| 1932 | estimated utility bonds | 257.4 | 1.000 | 1.0 (benchmark) | 6,746 (6,159–7,456) |

- **What would replace it.** Annual funded debt of electric operating companies (Hickman; FPC).

### 3.4 E3: RCA debt at end-1920

RCA reported no funded debt, bonds or notes in any year 1921–1928 (`data.csv`, range 0–0.7 for small unreported items). Debt at end-1920 is assumed nil, so cumulative net debt equals debt outstanding. The assumption cannot move the 1929 figure by more than 0.7 (2%). The flag is "estimated" because the 1920 balance sheet was not read.

## 4. Sensitivity

**Table C3.7.** Effect of each estimate on the utilities cumulative ratio (all other inputs at central values)

| Estimate | What is varied | Central | Low end | High end | Utilities, cumulative debt / cumulative revenue, 1931: central | at low end | at high end | change | Same ratio, 1927: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Debt increase in 1922 / 1922 security issues | 0.3511 | 0.2 | 0.5 | 0.30 | 0.29 | 0.31 | -3% to +3% | 0.40 | 0.39 | 0.42 | -5% to +5% |
| E2 | Shift in the allocation fraction between benchmarks | 0 | -0.15 | 0.15 | 0.30 | 0.29 | 0.31 | -5% to +2% | 0.40 | 0.40 | 0.40 | none |
| E0 | Common scale of the benchmarks (assumed interest rate 5.75% to 4.75%) | 1 | 0.913 | 1.105 | 0.30 | 0.28 | 0.33 | -8% to +10% | 0.40 | 0.37 | 0.44 | -8% to +9% |

E3 has no measurable effect on RCA's ratio.

## 5. Limits

- Scope: debt is that of privately owned operating companies; revenue is the whole industry including municipal plants (municipal stations earned 85 of the 897 in 1922), so the ratio is slightly too low.
- The holding-company layer, where the failures of 1931–1932 occurred, is outside this series. `data.csv` carries only an order-of-magnitude figure for it in 1932 (3,000; 1,500–5,000, debt plus preferred stock), which the aggregate file adds as a separate "with off-balance-sheet line" column for 1932 only.
- Recomputing by hand, utilities 1932: cumulative debt = increase in 1922 + debt(1932) − debt(1922) = 344.2 + 6,746 − 2,392 = 4698.2; cumulative revenue 1922–1932 = 17027.8; ratio = 0.276.
