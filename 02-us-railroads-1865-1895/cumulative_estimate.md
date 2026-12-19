# US railroads 1868–1897: cumulative net debt against cumulative revenue

Produced by [`build_cumulative_estimate.py`](build_cumulative_estimate.py) from [`data.csv`](data.csv); the numbers are in [`cumulative_estimate.csv`](cumulative_estimate.csv). Amounts are USD million, nominal. Ranges are low–high outer bounds (interval arithmetic), not confidence intervals. Nothing in `data.csv` was changed.

## 1. Windows and result

Three series are built, with the boom start years of the report's Table 34.

- **First wave, 1868–1878.** Starts in 1868, the first year of the post-war construction wave (miles built rose from about 2,500 a year to 7,400 in 1872), breaks with the panic of September 1873, and is followed for five years. Base: end-1867.
- **Second wave, 1879–1890.** Starts in 1879, when construction doubled, breaks in 1884, and is followed to 1890, where the Poor's series used here ends. Base: end-1878.
- **Continuous, 1868–1897.** One series from the first boom start through the 1893 panic. Poor's basis to 1890; for fiscal 1891–1897 the ICC's yearly net change in funded debt and ICC revenue are added on (section 3.3).

**Table C2.1.** Result at each break year, central (low–high)

| Series | Year | Cumulative net debt | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year |
|---|---|---|---|---|---|
| First wave | 1873 | 1,420 (965–1,538) | 2,464 (2,234–2,736) | 0.58 (0.35–0.69) | 2.70 (1.70–3.08) |
| Second wave | 1884 | 1,372 (936–1,712) | 4,209 (3,998–4,362) | 0.33 (0.21–0.43) | 1.77 (1.17–2.32) |
| Continuous | fiscal 1893 | 5,340 (4,361–5,880) | 18,244 (17,374–19,174) | 0.29 (0.23–0.34) | 4.37 (3.47–4.87) |

In the first wave 43% of the cumulative revenue to 1873 comes from the three estimated years 1868–1870. The second wave uses no estimate.

**Table C2.2.** First wave, USD million, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1867 | 0 (pre-boom) | 416.0 (353.6–540.8) | 0.00 | 334.0 (283.9–400.8) | n/a | n/a | n/a | 1.25 (0.88–1.90) | data | data |
| 1868 | 1 | 516.2 (364.6–882.0) | 100.2 (11.0–341.2) | 339.6 (288.6–390.5) | 339.6 (288.6–390.5) | 0.30 (0.03–1.18) | 0.30 (0.03–1.18) | 1.52 (0.93–3.06) | estimated | estimated |
| 1869 | 2 | 683 (443–1,077) | 266.8 (89.0–535.9) | 354.2 (301.0–407.3) | 693.8 (589.7–797.8) | 0.38 (0.11–0.91) | 0.75 (0.22–1.78) | 1.93 (1.09–3.58) | estimated | estimated |
| 1870 | 3 | 913 (550–1,345) | 496.6 (196.6–804.4) | 376.2 (319.8–432.6) | 1,070 (909–1,230) | 0.46 (0.16–0.88) | 1.32 (0.45–2.52) | 2.43 (1.27–4.21) | estimated | estimated |
| 1871 | 4 | 1,183 (900–1,250) | 767.0 (359.2–896.4) | 403.0 (382.8–435.2) | 1,473 (1,292–1,666) | 0.52 (0.22–0.69) | 1.90 (0.83–2.34) | 2.94 (2.07–3.27) | derived from data | data |
| 1872 | 5 | 1,511 (1,239–1,556) | 1,095 (698–1,203) | 465.0 (441.8–502.2) | 1,938 (1,734–2,168) | 0.57 (0.32–0.69) | 2.35 (1.39–2.72) | 3.25 (2.47–3.52) | derived from data | data |
| 1873 | 6 | 1,836 (1,506–1,891) | 1,420 (965–1,538) | 526.0 (499.7–568.1) | 2,464 (2,234–2,736) | 0.58 (0.35–0.69) | 2.70 (1.70–3.08) | 3.49 (2.65–3.78) | derived from data | data |
| 1874 | 7 | 2,230 (1,829–2,297) | 1,814 (1,288–1,943) | 520.0 (494.0–561.6) | 2,984 (2,728–3,298) | 0.61 (0.39–0.71) | 3.49 (2.29–3.93) | 4.29 (3.26–4.65) | derived from data | data |
| 1875 | 8 | 2,459 (2,000–2,533) | 2,043 (1,459–2,179) | 503.0 (477.8–543.2) | 3,487 (3,206–3,841) | 0.59 (0.38–0.68) | 4.06 (2.69–4.56) | 4.89 (3.68–5.30) | derived from data | data |
| 1876 | 9 | 2,165 (1,948–2,230) | 1,749 (1,408–1,876) | 497.0 (472.1–536.8) | 3,984 (3,678–4,378) | 0.44 (0.32–0.51) | 3.52 (2.62–3.97) | 4.36 (3.63–4.72) | derived from data | data |
| 1877 | 10 | 2,255 (2,030–2,323) | 1,839 (1,489–1,969) | 472.0 (448.4–509.8) | 4,456 (4,126–4,887) | 0.41 (0.30–0.48) | 3.90 (2.92–4.39) | 4.78 (3.98–5.18) | derived from data | data |
| 1878 | 11 | 2,297 (2,067–2,366) | 1,881 (1,527–2,012) | 490.0 (465.5–529.2) | 4,946 (4,592–5,417) | 0.38 (0.28–0.44) | 3.84 (2.88–4.32) | 4.69 (3.91–5.08) | derived from data | data |

**Table C2.3.** Second wave, USD million, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1878 | 0 (pre-boom) | 2,297 (2,067–2,366) | 0.00 | 490.0 (465.5–529.2) | n/a | n/a | n/a | 4.69 (3.91–5.08) | data | data |
| 1879 | 1 | 2,319 (2,087–2,389) | 22.0 (-278.8 to 321.3) | 525.0 (498.8–567.0) | 525.0 (498.8–567.0) | 0.042 (-0.559 to 0.644) | 0.042 (-0.559 to 0.644) | 4.42 (3.68–4.79) | derived from data | data |
| 1880 | 2 | 2,530 (2,277–2,606) | 233.0 (-88.9 to 538.6) | 613.0 (582.4–631.4) | 1,138 (1,081–1,198) | 0.20 (-0.08 to 0.50) | 0.38 (-0.15 to 0.92) | 4.13 (3.61–4.47) | derived from data | data |
| 1881 | 3 | 2,878 (2,590–2,964) | 581.0 (224.3–897.0) | 701.0 (665.9–722.0) | 1,839 (1,747–1,920) | 0.32 (0.12–0.51) | 0.83 (0.31–1.35) | 4.11 (3.59–4.45) | derived from data | data |
| 1882 | 4 | 3,235 (2,912–3,332) | 938 (546–1,265) | 770.0 (731.5–793.1) | 2,609 (2,479–2,714) | 0.36 (0.20–0.51) | 1.22 (0.69–1.73) | 4.20 (3.67–4.56) | derived from data | data |
| 1883 | 5 | 3,500 (3,150–3,605) | 1,203 (784–1,538) | 823.0 (781.8–847.7) | 3,432 (3,260–3,561) | 0.35 (0.22–0.47) | 1.46 (0.92–1.97) | 4.25 (3.72–4.61) | derived from data | data |
| 1884 | 6 | 3,669 (3,302–3,779) | 1,372 (936–1,712) | 777.0 (738.1–800.3) | 4,209 (3,998–4,362) | 0.33 (0.21–0.43) | 1.77 (1.17–2.32) | 4.72 (4.13–5.12) | derived from data | data |
| 1885 | 7 | 3,765 (3,388–3,878) | 1,468 (1,023–1,811) | 772.0 (733.4–795.2) | 4,981 (4,732–5,157) | 0.29 (0.20–0.38) | 1.90 (1.29–2.47) | 4.88 (4.26–5.29) | derived from data | data |
| 1886 | 8 | 3,882 (3,494–3,998) | 1,585 (1,128–1,931) | 829.0 (787.5–853.9) | 5,810 (5,519–6,011) | 0.27 (0.19–0.35) | 1.91 (1.32–2.45) | 4.68 (4.09–5.08) | derived from data | data |
| 1887 | 9 | 4,186 (3,767–4,312) | 1,889 (1,402–2,244) | 940.0 (893.0–968.2) | 6,750 (6,412–6,979) | 0.28 (0.20–0.35) | 2.01 (1.45–2.51) | 4.45 (3.89–4.83) | derived from data | data |
| 1888 | 10 | 4,624 (4,162–4,763) | 2,327 (1,796–2,695) | 960.0 (912.0–988.8) | 7,710 (7,324–7,968) | 0.30 (0.23–0.37) | 2.42 (1.82–2.96) | 4.82 (4.21–5.22) | derived from data | data |
| 1889 | 11 | 4,828 (4,345–4,973) | 2,531 (1,979–2,906) | 1,002 (952–1,032) | 8,712 (8,276–9,000) | 0.29 (0.22–0.35) | 2.53 (1.92–3.05) | 4.82 (4.21–5.22) | derived from data | data |
| 1890 | 12 | 5,105 (4,575–5,258) | 2,808 (2,209–3,191) | 1,097 (1,052–1,119) | 9,809 (9,328–10,119) | 0.29 (0.22–0.34) | 2.56 (1.97–3.03) | 4.65 (4.09–5.00) | derived from data | data |

**Table C2.4.** Continuous series, USD million, central (low–high)

| Year | Boom year | Debt outstanding | Cumulative net debt since boom start | Revenue in year | Cumulative revenue | Cumulative debt / cumulative revenue | Cumulative debt / revenue in year | Debt outstanding / revenue in year | Debt basis | Revenue basis |
|---|---|---|---|---|---|---|---|---|---|---|
| 1867 | 0 (pre-boom) | 416.0 (353.6–540.8) | 0.00 | 334.0 (283.9–400.8) | n/a | n/a | n/a | 1.25 (0.88–1.90) | data | data |
| 1868 | 1 | 516.2 (364.6–882.0) | 100.2 (11.0–341.2) | 339.6 (288.6–390.5) | 339.6 (288.6–390.5) | 0.30 (0.03–1.18) | 0.30 (0.03–1.18) | 1.52 (0.93–3.06) | estimated | estimated |
| 1869 | 2 | 683 (443–1,077) | 266.8 (89.0–535.9) | 354.2 (301.0–407.3) | 693.8 (589.7–797.8) | 0.38 (0.11–0.91) | 0.75 (0.22–1.78) | 1.93 (1.09–3.58) | estimated | estimated |
| 1870 | 3 | 913 (550–1,345) | 496.6 (196.6–804.4) | 376.2 (319.8–432.6) | 1,070 (909–1,230) | 0.46 (0.16–0.88) | 1.32 (0.45–2.52) | 2.43 (1.27–4.21) | estimated | estimated |
| 1871 | 4 | 1,183 (900–1,250) | 767.0 (359.2–896.4) | 403.0 (382.8–435.2) | 1,473 (1,292–1,666) | 0.52 (0.22–0.69) | 1.90 (0.83–2.34) | 2.94 (2.07–3.27) | derived from data | data |
| 1872 | 5 | 1,511 (1,239–1,556) | 1,095 (698–1,203) | 465.0 (441.8–502.2) | 1,938 (1,734–2,168) | 0.57 (0.32–0.69) | 2.35 (1.39–2.72) | 3.25 (2.47–3.52) | derived from data | data |
| 1873 | 6 | 1,836 (1,506–1,891) | 1,420 (965–1,538) | 526.0 (499.7–568.1) | 2,464 (2,234–2,736) | 0.58 (0.35–0.69) | 2.70 (1.70–3.08) | 3.49 (2.65–3.78) | derived from data | data |
| 1874 | 7 | 2,230 (1,829–2,297) | 1,814 (1,288–1,943) | 520.0 (494.0–561.6) | 2,984 (2,728–3,298) | 0.61 (0.39–0.71) | 3.49 (2.29–3.93) | 4.29 (3.26–4.65) | derived from data | data |
| 1875 | 8 | 2,459 (2,000–2,533) | 2,043 (1,459–2,179) | 503.0 (477.8–543.2) | 3,487 (3,206–3,841) | 0.59 (0.38–0.68) | 4.06 (2.69–4.56) | 4.89 (3.68–5.30) | derived from data | data |
| 1876 | 9 | 2,165 (1,948–2,230) | 1,749 (1,408–1,876) | 497.0 (472.1–536.8) | 3,984 (3,678–4,378) | 0.44 (0.32–0.51) | 3.52 (2.62–3.97) | 4.36 (3.63–4.72) | derived from data | data |
| 1877 | 10 | 2,255 (2,030–2,323) | 1,839 (1,489–1,969) | 472.0 (448.4–509.8) | 4,456 (4,126–4,887) | 0.41 (0.30–0.48) | 3.90 (2.92–4.39) | 4.78 (3.98–5.18) | derived from data | data |
| 1878 | 11 | 2,297 (2,067–2,366) | 1,881 (1,527–2,012) | 490.0 (465.5–529.2) | 4,946 (4,592–5,417) | 0.38 (0.28–0.44) | 3.84 (2.88–4.32) | 4.69 (3.91–5.08) | derived from data | data |
| 1879 | 12 | 2,319 (2,087–2,389) | 1,903 (1,546–2,035) | 525.0 (498.8–567.0) | 5,471 (5,090–5,984) | 0.35 (0.26–0.40) | 3.62 (2.73–4.08) | 4.42 (3.68–4.79) | derived from data | data |
| 1880 | 13 | 2,530 (2,277–2,606) | 2,114 (1,736–2,252) | 613.0 (582.4–631.4) | 6,084 (5,673–6,615) | 0.35 (0.26–0.40) | 3.45 (2.75–3.87) | 4.13 (3.61–4.47) | derived from data | data |
| 1881 | 14 | 2,878 (2,590–2,964) | 2,462 (2,049–2,611) | 701.0 (665.9–722.0) | 6,785 (6,339–7,337) | 0.36 (0.28–0.41) | 3.51 (2.84–3.92) | 4.11 (3.59–4.45) | derived from data | data |
| 1882 | 15 | 3,235 (2,912–3,332) | 2,819 (2,371–2,978) | 770.0 (731.5–793.1) | 7,555 (7,070–8,130) | 0.37 (0.29–0.42) | 3.66 (2.99–4.07) | 4.20 (3.67–4.56) | derived from data | data |
| 1883 | 16 | 3,500 (3,150–3,605) | 3,084 (2,609–3,251) | 823.0 (781.8–847.7) | 8,378 (7,852–8,978) | 0.37 (0.29–0.41) | 3.75 (3.08–4.16) | 4.25 (3.72–4.61) | derived from data | data |
| 1884 | 17 | 3,669 (3,302–3,779) | 3,253 (2,761–3,426) | 777.0 (738.1–800.3) | 9,155 (8,590–9,778) | 0.36 (0.28–0.40) | 4.19 (3.45–4.64) | 4.72 (4.13–5.12) | derived from data | data |
| 1885 | 18 | 3,765 (3,388–3,878) | 3,349 (2,848–3,524) | 772.0 (733.4–795.2) | 9,927 (9,323–10,573) | 0.34 (0.27–0.38) | 4.34 (3.58–4.81) | 4.88 (4.26–5.29) | derived from data | data |
| 1886 | 19 | 3,882 (3,494–3,998) | 3,466 (2,953–3,645) | 829.0 (787.5–853.9) | 10,756 (10,111–11,427) | 0.32 (0.26–0.36) | 4.18 (3.46–4.63) | 4.68 (4.09–5.08) | derived from data | data |
| 1887 | 20 | 4,186 (3,767–4,312) | 3,770 (3,227–3,958) | 940.0 (893.0–968.2) | 11,696 (11,004–12,395) | 0.32 (0.26–0.36) | 4.01 (3.33–4.43) | 4.45 (3.89–4.83) | derived from data | data |
| 1888 | 21 | 4,624 (4,162–4,763) | 4,208 (3,621–4,409) | 960.0 (912.0–988.8) | 12,656 (11,916–13,384) | 0.33 (0.27–0.37) | 4.38 (3.66–4.83) | 4.82 (4.21–5.22) | derived from data | data |
| 1889 | 22 | 4,828 (4,345–4,973) | 4,412 (3,804–4,619) | 1,002 (952–1,032) | 13,658 (12,868–14,416) | 0.32 (0.26–0.36) | 4.40 (3.69–4.85) | 4.82 (4.21–5.22) | derived from data | data |
| 1890 | 23 | 5,105 (4,575–5,258) | 4,689 (4,034–4,905) | 1,097 (1,052–1,119) | 14,755 (13,920–15,535) | 0.32 (0.26–0.35) | 4.27 (3.61–4.66) | 4.65 (4.09–5.00) | derived from data | data |
| 1891 | 24 | 4,840 (4,453–5,082) | 4,954 (4,187–5,282) | 1,097 (1,086–1,152) | 15,852 (15,006–16,687) | 0.31 (0.25–0.35) | 4.52 (3.64–4.86) | 4.41 (3.87–4.68) | estimated | data |
| 1892 | 25 | 5,053 (4,649–5,306) | 5,167 (4,292–5,603) | 1,171 (1,160–1,230) | 17,023 (16,165–17,917) | 0.30 (0.24–0.35) | 4.41 (3.49–4.83) | 4.31 (3.78–4.58) | estimated | data |
| 1893 | 26 | 5,226 (4,808–5,487) | 5,340 (4,361–5,880) | 1,221 (1,209–1,257) | 18,244 (17,374–19,174) | 0.29 (0.23–0.34) | 4.37 (3.47–4.87) | 4.28 (3.82–4.54) | estimated | data |
| 1894 | 27 | 5,357 (4,928–5,625) | 5,471 (4,392–6,111) | 1,073 (1,063–1,106) | 19,317 (18,437–20,280) | 0.28 (0.22–0.33) | 5.10 (3.97–5.75) | 4.99 (4.46–5.29) | estimated | data |
| 1895 | 28 | 5,385 (4,954–5,654) | 5,499 (4,335–6,224) | 1,075 (1,065–1,108) | 20,393 (19,501–21,387) | 0.27 (0.20–0.32) | 5.11 (3.91–5.85) | 5.01 (4.47–5.31) | estimated | data |
| 1896 | 29 | 5,340 (4,913–5,607) | 5,454 (4,203–6,266) | 1,150 (1,139–1,185) | 21,543 (20,640–22,572) | 0.25 (0.19–0.30) | 4.74 (3.55–5.50) | 4.64 (4.15–4.92) | estimated | data |
| 1897 | 30 | 5,270 (4,848–5,534) | 5,384 (4,043–6,285) | 1,122 (1,111–1,156) | 22,665 (21,751–23,728) | 0.24 (0.17–0.29) | 4.80 (3.50–5.66) | 4.70 (4.19–4.98) | estimated | data |

Notes to Tables C2.2–C2.4: "Debt basis" describes the cumulative debt figure. Cumulative net debt is debt outstanding at year-end minus debt outstanding at the end of the base year (a difference of two reported stocks: "derived from data"), with the range from worst-case subtraction. Three definitional points in the source affect it: the 1867 figure is an isolated Poor's benchmark with probably incomplete coverage (its range is 354–541), so the central cumulative figures of the first wave are more likely too high than too low; the 1871 figure is all debt, not bonded debt; and the 1872–1875 figures include non-bonded debt, which drops out in 1876 (the fall from 2,459 to 2,165 is a definition change, not repayment).

## 2. What is data and what is estimated

**Table C2.5.** Status of each input

| Quantity | Years | Status | Source or method |
|---|---|---|---|
| Revenue (gross earnings) | 1867, 1871–1890 | Data | Poor's Manual via HSUS series Q 351 |
| Revenue | 1868–1870 | **Estimated** | E1: revenue per mile interpolated, times miles operated |
| Bonded debt outstanding | 1867, 1872–1890 | Data | Poor's Manual via HSUS series Q 349 |
| Debt outstanding | 1871 | Derived from data | Total capital less capital stock (all debt) |
| Debt outstanding | 1868–1870 | **Estimated** | E2: increase 1867–1871 allocated by miles built |
| Revenue, funded debt and its net change | fiscal 1891–1897 | Data, spliced: cumulative debt flagged **estimated** | E3: ICC changes added to the Poor's 1890 level |

**Table C2.6.** `data.csv` rows used

| Used for | Years | data.csv metric | data.csv scope (identifies the row) | Source |
|---|---|---|---|---|
| Revenue, Poor's basis | 1867, 1871, 1872, 1873, 1874, 1875, 1876, 1877, 1878, 1879, 1880, 1881, 1882, 1883, 1884, 1885, 1886, 1887, 1888, 1889, 1890 | `revenue` | US steam railroads incl. elevated railways (Poor's Manual basis; year-end / fiscal years ending in year); total traffic earnings (gross earnings) | [HSUS Colonial Times to 1970, series Q 351 (from Poor's Manual of Railroads)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| Debt outstanding, Poor's basis | 1867, 1872, 1873, 1874, 1875, 1876, 1877, 1878, 1879, 1880, 1881, 1882, 1883, 1884, 1885, 1886, 1887, 1888, 1889, 1890 | `debt_outstanding` | US steam railroads incl. elevated railways (Poor's Manual basis; year-end / fiscal years ending in year); bonded debt | [HSUS Colonial Times to 1970, series Q 349 (from Poor's Manual of Railroads)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| Debt outstanding 1871 (all debt) | 1871 | `debt_outstanding` | US steam railroads incl. elevated railways (Poor's Manual basis; year-end / fiscal years ending in year); ALL debt (bonded + other/floating), not f... | [derived from HSUS Colonial Times to 1970, series Q 347 and Q 348 (from Poor's Manual of Railroads)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| E1: miles operated | 1867–1871 | `other` | US railroads; miles of road operated at Dec 31 | [HSUS Colonial Times to 1970, series Q 321 (from Poor's Manual of Railroads)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| E2: miles built | 1868–1871 | `other` | US railroads; miles of railroad built in year | [HSUS Colonial Times to 1970, series Q 329 (1865-1879 Tenth Census; 1893+ Railway Age)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| E2 cross-check: book capital | 1867–1871 | `total_capital_outstanding` | US steam railroads incl. elevated railways (Poor's Manual basis; year-end / fiscal years ending in year); book/par capitalisation incl. watered stock | [HSUS Colonial Times to 1970, series Q 347 (from Poor's Manual of Railroads)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| Splice: ICC net change in funded debt | 1891–1897 | `debt_raised` | US railroads, ICC reporting roads class I-III incl. lessors and switching/terminal cos; fiscal year ending June 30; net change in funded debt | [derived from HSUS Colonial Times to 1970, series Q 361 (from ICC Statistics of Railways)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| Debt outstanding, ICC basis | 1891–1897 | `debt_outstanding` | US railroads, ICC reporting roads class I-III incl. lessors and switching/terminal cos; fiscal year ending June 30; funded debt unmatured | [HSUS Colonial Times to 1970, series Q 361 (from ICC Statistics of Railways)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |
| Revenue, ICC basis (fiscal years) | 1891–1897 | `revenue` | US railroads, ICC reporting roads class I-III incl. lessors and switching/terminal cos; fiscal year ending June 30; operating revenue | [HSUS Colonial Times to 1970, series Q 367 (from ICC Statistics of Railways)](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf) |

A quick search for the Poor's Manual totals for 1868–1870 was not made; `notes.md` records that HSUS prints no earnings or debt for those years and that the original Manuals were not read.

## 3. The estimates

### 3.1 E1: revenue in 1868, 1869 and 1870

- **Why needed.** HSUS prints no gross earnings for 1868–1870.
- **Method.** Revenue per mile of road operated is interpolated log-linearly between the two nearest observed years, then multiplied by observed miles operated (a second observed series). This is preferred to interpolating revenue directly because mileage grew unevenly (8% in 1868, 13% in 1870).
- **Formula.** revenue(y) = miles(y) x rpm(1867) x [rpm(1871) / rpm(1867)]^((y − 1867) / 4). Range: −15% and +15%, wider than the −5% to +8% carried by the observed 1870s revenue rows.
- **Result.**

**Table C2.7.** Revenue estimate for 1868–1870

| Year | Miles operated at 31 Dec | Revenue per mile, USD (interpolated) | Estimated revenue, USD m |
|---|---|---|---|
| 1867 | 39,050 | 8,553 (observed) | 334 (observed) |
| 1868 | 42,229 | 8,042 | 339.6 (288.6–390.5) |
| 1869 | 46,844 | 7,561 | 354.2 (301.0–407.3) |
| 1870 | 52,922 | 7,108 | 376.2 (319.8–432.6) |
| 1871 | 60,301 | 6,683 (observed) | 403 (observed) |

- **What would replace it.** Gross earnings for 1868–1870 from the original Poor's Manuals (HathiTrust, archive.org).

### 3.2 E2: debt outstanding at end-1868, 1869 and 1870

- **Why needed.** HSUS prints total book capital for these years but no split into stock and debt.
- **Method.** The increase in debt between the observed end-1867 figure (416.0 (353.6–540.8)) and the observed end-1871 figure (1,183 (900–1,250)) is spread over 1868–1871 in proportion to miles of railroad built in each year (a second observed series).
- **Formula.** cumulative net debt(y) = [debt(1871) − debt(1867)] x f(y), with f(y) = miles built 1868..y / miles built 1868..1871. Range: the total at its low and high value, with f moved by −0.10 and +0.25. The high side is set to cover a cross-check method: the debt share of book capital interpolated linearly between 1867 (35.5%) and 1871 (44.4%) and applied to the reported book capital of each year. That method gives higher figures, but rests on book capital figures whose 1867–1868 jump of 59% is partly a change in coverage (`notes.md`), so it is not used as the central estimate.
- **Result.**

**Table C2.8.** Debt estimate for 1868–1870

| Year | Miles built in year | Cumulative fraction f | Cumulative net debt since end-1867 | Debt outstanding = 416 + cumulative | Cross-check: debt share x book capital |
|---|---|---|---|---|---|
| 1868 | 2,468 | 0.131 | 100.2 (11.0–341.2) | 516.2 (364.6–882.0) | 705 |
| 1869 | 4,103 | 0.348 | 266.8 (89.0–535.9) | 683 (443–1,077) | 815 |
| 1870 | 5,658 | 0.647 | 496.6 (196.6–804.4) | 913 (550–1,345) | 1,044 |
| 1871 | 6,660 | 1.000 | 767.0 (359.2–896.4) | 1,183 (900–1,250) (observed, all debt) | n/a |

- **What would replace it.** Funded debt for 1868–1870 from the original Poor's Manuals.

### 3.3 E3: joining the ICC years to the Poor's series (continuous series only)

- **Why needed.** The Poor's series used here ends in 1890; the ICC series covers fiscal years to 30 June from 1890. The two differ in level (bonded debt 5,105 against funded debt 4,575 in 1890) and the report does not chain them.
- **Method.** Changes, not levels, are joined: cumulative net debt(fiscal year y) = cumulative net debt(1890, Poor's) + sum of the ICC's net change in funded debt for fiscal 1891..y. Cumulative revenue adds ICC revenue for fiscal 1891..y to the Poor's cumulative total to 1890.
- **Range.** Sum of the ranges of the parts. No further allowance is made for the six-month overlap between Poor's 1890 and ICC fiscal 1891, which double-counts roughly half a year of revenue (about 4% of the cumulative total by 1893) and makes the ratio slightly too low.
- **Flag.** The spliced cumulative debt is flagged "estimated". The debt outstanding column shows the ICC figure for these years, which is on a different basis from the Poor's figures above it.
- **What would replace it.** A single source covering 1868–1897 on one definition.

## 4. Sensitivity

**Table C2.9.** Effect of each estimate on the cumulative ratio (all other inputs at central values)

| Estimate | What is varied | Central | Low end | High end | First wave, cumulative debt / cumulative revenue, 1873: central | at low end | at high end | change | Same ratio, 1870: central | at low end | at high end | change |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | Multiplier on estimated revenue 1868–70 | 1 | 0.85 | 1.15 | 0.58 | 0.62 | 0.54 | -6% to +7% | 0.46 | 0.55 | 0.40 | -13% to +18% |
| E2 | Shift in the 1868–70 debt allocation fraction | 0 | -0.1 | 0.25 | 0.58 | 0.58 | 0.58 | none | 0.46 | 0.39 | 0.64 | -15% to +39% |

Neither E1 nor E2 affects the second wave. E3 affects only fiscal 1891–1897 of the continuous series. The largest uncertainty in the first wave is not an estimate made here but the range on the reported 1867 base: at its high value (541) the 1873 cumulative debt is 1,295 instead of 1,420.

## 5. Limits

- Net change in debt outstanding, not gross issuance; debt cancelled in reorganisations lowers the cumulative figure (visible after 1894).
- Recomputing by hand, first wave 1873: cumulative debt = 1,836 − 416 = 1,420; cumulative revenue = 339.6 + 354.2 + 376.2 + 403 + 465 + 526 = 2463.9; ratio = 0.576. Second wave 1884: (3,669 − 2,297) / (525 + 613 + 701 + 770 + 823 + 777) = 1,372 / 4,209 = 0.326.
