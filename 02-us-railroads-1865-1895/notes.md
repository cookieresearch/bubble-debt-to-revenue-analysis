# US railroads 1865-1897: debt created vs revenue created

Conventions used throughout. All money is nominal USD millions of the day. "Stock" = amount outstanding at a date; "flow" = amount during a year. Source abbreviations:

- **HSUS** = US Bureau of the Census, *Historical Statistics of the United States, Colonial Times to 1970* (Bicentennial ed., 1975), chapter Q. [PDF](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf). The PDF is an image scan with no text layer; every figure below was read from the page images (pp. 731-737) and arithmetic-checked, not taken from OCR. 1865-1890 series are HSUS reprints of **Poor's Manual of Railroads** (series Q 321-328, Q 346-355); 1890-1897 series are HSUS reprints of **ICC Statistics of Railways** (series Q 330, Q 356-377). Both are primary statistics (company-reported aggregates), not scholar estimates.
- The companion file `data.csv` (493 rows) holds every number with a low/high range. Two bases overlap in 1890 (Poor's and ICC); the `scope` column distinguishes them. They must not be mixed without a splice (see "Data quality").

## 1. Funded debt and capital stock outstanding per year, and derived annual flows

### Takeaway
Book capitalisation of US railroads rose from about $1.2bn (1867) to $3.8bn (1873), $7.5bn (1883) and $10.1bn (1890, Poor's) - roughly a nine-fold rise in 23 years - with bonded debt overtaking share capital from 1887. Debt was about 3.5x annual gross earnings at the 1873 panic, 4.3-4.9x through the 1880s and peaked near 5.0x in 1894-95; total book capital ran 7x revenue in 1873 and 9-10x from 1876 onward.

### Cited Findings
Poor's basis, including elevated railways, HSUS series Q 347 (total stock, bonds and other obligations), Q 348 (capital stock), Q 349 (bonded debt). All [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf), primary.

| Year | Total (Q347) | Capital stock (Q348) | Bonded debt (Q349) | Note |
|---|---|---|---|---|
| 1867 | 1,172 | 756 | 416 | isolated benchmark |
| 1868 | 1,869 | NA | NA | total only |
| 1869 | 2,041 | NA | NA | total only |
| 1870 | 2,476 | NA | NA | total only |
| 1871 | 2,664 | 1,481 | NA | debt derived = 1,183 (all debt) |
| 1872 | 3,159 | 1,647 | 1,511 | debt incl. other debt |
| 1873 | 3,784 | 1,947 | 1,836 | debt incl. other debt |
| 1874 | 4,221 | 1,990 | 2,230 | debt incl. other debt |
| 1875 | 4,658 | 2,198 | 2,459 | debt incl. other debt |
| 1876 | 4,468 | 2,248 | 2,165 | total = stock + bonds + $55m Pacific RR subsidy bonds |
| 1877 | 4,806 | 2,313 | 2,255 | |
| 1878 | 4,772 | 2,292 | 2,297 | |
| 1879 | 4,872 | 2,395 | 2,319 | |
| 1880 | 5,402 | 2,708 | 2,530 | |
| 1881 | 6,278 | 3,177 | 2,878 | |
| 1882 | 7,016 | 3,511 | 3,235 | |
| 1883 | 7,477 | 3,708 | 3,500 | |
| 1884 | 7,676 | 3,762 | 3,669 | |
| 1885 | 7,842 | 3,817 | 3,765 | |
| 1886 | 8,163 | 3,999 | 3,882 | |
| 1887 | 8,673 | 4,191 | 4,186 | |
| 1888 | 9,369 | 4,438 | 4,624 | |
| 1889 | 9,680 | 4,495 | 4,828 | |
| 1890 | 10,122 | 4,640 | 5,105 | |

- HSUS footnotes to this table: 1872-1875 bonded debt "includes other debt"; the 1876 total is the "sum of capital stock, bonded debt, and $55 million Pacific R.R., U.S. subsidiary bonds". From 1877 the total again exceeds stock + bonds (e.g. 1877: 4,806 vs 4,568), i.e. it includes other obligations. — [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- 1865, 1866: no capital, debt or earnings figures are published in HSUS (stock/debt NA for 1860-1866 and 1868-1870). — [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- HSUS also prints an "excluding elevated railways" variant for 1882-1890 only (1890: total 10,020; stock 4,590; bonded debt 5,055); difference under 1%. — [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)

ICC basis, fiscal years ending June 30, HSUS series Q 358 (total railroad capital outstanding), Q 359 + Q 360 (common + preferred), Q 361 (funded debt unmatured), Q 362 (net capitalization = total less securities held by other railroads). All [HSUS p. 735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf), primary.

| FY | Total (Q358) | Common | Preferred | Funded debt (Q361) | Net capitalization (Q362) |
|---|---|---|---|---|---|
| 1890 | 8,984 | 3,803 | 606 | 4,575 | 7,577 |
| 1891 | 9,291 | 3,796 | 655 | 4,840 | 8,008 |
| 1892 | 9,686 | 3,979 | 654 | 5,053 | 8,295 |
| 1893 | 9,895 | 3,982 | 687 | 5,226 | 8,332 |
| 1894 | 10,191 | 4,104 | 730 | 5,357 | 8,647 |
| 1895 | 10,347 | 4,202 | 760 | 5,385 | 8,900 |
| 1896 | 10,567 | 4,257 | 970 | 5,340 | 9,066 |
| 1897 | 10,635 | 4,367 | 998 | 5,270 | 9,168 |

- HSUS headnote: the ICC capital figures "include intercorporate duplications" and, before 1958, "securities nominally issued and nominally outstanding". — [HSUS p. 734-735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)

Derived annual flows (all are my arithmetic: level in year y minus level in y-1; labelled "derived" in data.csv). Net change at par/book, not gross issuance and not cash raised.

| Year | Debt raised (dQ349) | Equity raised (dQ348) | Total capital raised (dQ347) | Total raised / gross earnings |
|---|---|---|---|---|
| 1868 | n/a | n/a | 697 (coverage artefact, unreliable) | n/a |
| 1869 | n/a | n/a | 172 | n/a |
| 1870 | n/a | n/a | 435 | n/a |
| 1871 | n/a | n/a | 188 | 0.47 |
| 1872 | 328 (incl. other debt) | 166 | 495 | 1.06 |
| 1873 | 325 | 300 | 625 | 1.19 |
| 1874 | 394 | 43 | 437 | 0.84 |
| 1875 | 229 | 208 | 437 | 0.87 |
| 1876 | not computable (definition break) | 50 | -190 (artefact) | n/a |
| 1877 | 90 | 65 | 338 (overstated, see break) | 0.72 |
| 1878 | 42 | -21 | -34 | -0.07 |
| 1879 | 22 | 103 | 100 | 0.19 |
| 1880 | 211 | 313 | 530 | 0.86 |
| 1881 | 348 | 469 | 876 | 1.25 |
| 1882 | 357 | 334 | 738 | 0.96 |
| 1883 | 265 | 197 | 461 | 0.56 |
| 1884 | 169 | 54 | 199 | 0.26 |
| 1885 | 96 | 55 | 166 | 0.22 |
| 1886 | 117 | 182 | 321 | 0.39 |
| 1887 | 304 | 192 | 510 | 0.54 |
| 1888 | 438 | 247 | 696 | 0.72 |
| 1889 | 204 | 57 | 311 | 0.31 |
| 1890 | 277 | 145 | 442 | 0.40 |

ICC-basis derived flows (FY): debt raised 1891 +265, 1892 +213, 1893 +173, 1894 +131, 1895 +28, 1896 -45, 1897 -70; equity (common + preferred at par) 1891 +42, 1892 +182, 1893 +36, 1894 +165, 1895 +128, 1896 +265, 1897 +138; total 1891 +307, 1892 +395, 1893 +209, 1894 +296, 1895 +156, 1896 +220, 1897 +68. Derived from [HSUS p. 735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf).

### Inferences
- Stock ratios (my calculation from the tables above and section 2). Debt / gross earnings: 1867 1.25x; 1871 2.9x (all debt); 1873 3.5x; 1876 4.4x; 1879 4.4x; 1883 4.3x; 1885 4.9x; 1890 4.65x (Poor's) or 4.35x (ICC); 1893 4.3x; 1894 5.0x; 1895 5.0x; 1897 4.7x. Total capital / gross earnings: 1867 3.5x; 1871 6.6x; 1873 7.2x; 1876 9.0x; 1879 9.3x; 1883 9.1x; 1885 10.2x; 1890 9.2x (Poor's) or 8.5x (ICC); 1894 9.5x.
- Three financing waves are visible in the derived flows: 1868-1875 (book capital +$2.6bn from 1867's 1,172 to 1873's 3,784, while gross earnings rose only $192m, 334 to 526); 1880-1883 (+$2.6bn, 4,872 to 7,477, gross earnings +$298m); 1886-1890 (+$2.3bn, 7,842 to 10,122, gross earnings +$325m). In each wave roughly $7-13 of book capital was added per $1 of added annual revenue.
- In peak years new book capital issued in a single year was about equal to the whole industry's annual revenue (1872 1.06x, 1873 1.19x, 1881 1.25x); the net debt increment alone peaked at 0.6-0.8x revenue in 1872-1874 and 0.5x in 1881-82 and 1888.
- Debt kept growing after the 1873 panic (1874 +394, 1875 +229) - partly floating debt and funding of unpaid interest, since 1872-75 includes "other debt"; it is not evidence of new construction (miles built collapsed, section 2).
- After 1893 funded debt fell in absolute terms (5,385 in 1895 to 5,270 in 1897) while preferred stock rose from 687 to 998: this is the signature of reorganisations converting defaulted bonds into preferred stock, not of repayment.

### Gaps
- No stock/debt split for 1865, 1866, 1868, 1869, 1870 in HSUS; 1871 debt is derived as a residual. Original Poor's Manuals (archive.org / HathiTrust) were not read directly; nothing was interpolated.
- Gross security issuance (as opposed to net change outstanding) per year was not found. Dutta (2024) has a chart of annual railroad bond issuance 1871-1877 from the Commercial & Financial Chronicle but I did not extract values from the figure. — [Dutta 2024, Fig. B-series](https://bmphd.hkust.edu.hk/sites/default/files/2024-12/JMP_Harsha_Dutta.pdf)
- Poor's figures for 1891-1897 exist in the Manuals but HSUS stops the Poor's series at 1890; I switch to ICC rather than extend Poor's.

## 2. Gross earnings, net earnings, interest, dividends, mileage operated and built

### Takeaway
Gross earnings roughly tripled from $334m (1867) to $1,097m (1890, Poor's) and peaked at $1,221m in FY1893 (ICC) before falling 12% in FY1894. Interest on funded debt absorbed about half of net earnings in 1876-1879, 58-70% in 1883-1890, and 83% of after-tax operating income in FY1894 - the mechanical cause of the receiverships.

### Cited Findings
Poor's basis (incl. elevated railways), HSUS Q 351 total traffic earnings, Q 353 net earnings (after operating expenses, before interest), Q 354 dividends paid, Q 355 interest paid on funded debt; Q 321 miles of road operated at Dec 31. All primary, [HSUS pp. 731, 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf).

| Year | Gross earnings | Net earnings | Interest paid | Dividends paid | Miles operated |
|---|---|---|---|---|---|
| 1865 | NA | NA | NA | NA | 35,085 |
| 1866 | NA | NA | NA | NA | 36,801 |
| 1867 | 334 | 105 | NA | 32 | 39,050 |
| 1868 | NA | NA | NA | NA | 42,229 |
| 1869 | NA | NA | NA | NA | 46,844 |
| 1870 | NA | NA | NA | NA | 52,922 |
| 1871 | 403 | 141 | NA | 56 | 60,301 |
| 1872 | 465 | 165 | NA | 64 | 66,171 |
| 1873 | 526 | 183 | NA | 67 | 70,268 |
| 1874 | 520 | 189 | NA | 67 | 72,385 |
| 1875 | 503 | 185 | NA | 74 | 74,096 |
| 1876 | 497 | 186 | 93 | 68 | 76,808 |
| 1877 | 472 | 170 | 98 | 58 | 79,082 |
| 1878 | 490 | 187 | 103 | 53 | 81,747 |
| 1879 | 525 | 216 | 112 | 61 | 86,556 |
| 1880 | 613 | 255 | 107 | 77 | 93,262 |
| 1881 | 701 | 272 | 128 | 93 | 103,108 |
| 1882 | 770 | 280 | 150 | 102 | 114,677 |
| 1883 | 823 | 298 | 173 | 102 | 121,422 |
| 1884 | 777 | 270 | 178 | 94 | 125,345 |
| 1885 | 772 | 269 | 187 | 77 | 128,320 |
| 1886 | 829 | 300 | 189 | 81 | 136,338 |
| 1887 | 940 | 334 | 203 | 91 | 149,214 |
| 1888 | 960 | 301 | 207 | 80 | 156,114 |
| 1889 | 1,002 | 322 | 218 | 81 | 161,276 |
| 1890 | 1,097 | 346 | 226 | 85 | 166,703 |

- Earlier benchmarks for context: gross earnings $130m (1861), $190m (1863). — [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- Par value of stock actually paying dividends (Q 350): 937 of 2,248 in 1876 (42%); 1,673 (1882); 1,713 (1883); 1,658 (1884); 1,304 (1885); 1,675 (1886); 1,805 (1887); 1,769 (1888); 1,790 (1889); 1,721 of 4,640 in 1890 (37%). ICC (Q 363): 1,598 (1890), 1,796, 1,825, 1,809 (1893), 1,767, 1,485 (1895), 1,559, 1,603 (1897). — [HSUS pp. 734-735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)

ICC basis, FY ending June 30 (source in $ thousands, shown in $m), HSUS Q 367 operating revenue, Q 368 operating expenses, operating income after taxes (Q367 - Q368 - Q371), Q 374 net income, Q 376 dividends declared, Q 377 interest accrued on funded debt. Primary, [HSUS p. 737](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf).

| FY | Operating revenue | Operating expenses | Op. income after tax | Net income | Dividends declared | Interest accrued |
|---|---|---|---|---|---|---|
| 1890 | 1,051.9 | 692.1 | 330.0 | 106.3 | 87.1 | 221.5 |
| 1891 | 1,096.8 | 731.9 | 332.8 | 115.0 | 91.1 | 219.5 |
| 1892 | 1,171.4 | 781.0 | 357.7 | 120.1 | 97.6 | 240.1 |
| 1893 | 1,220.8 | 827.9 | 357.8 | 114.0 | 100.9 | 250.2 |
| 1894 | 1,073.4 | 731.4 | 305.4 | 60.2 | 95.5 | 252.8 |
| 1895 | 1,075.4 | 725.7 | 311.5 | 60.1 | 85.3 | 252.5 |
| 1896 | 1,150.2 | 773.0 | 339.2 | 94.8 | 87.6 | 249.6 |
| 1897 | 1,122.1 | 752.5 | 328.4 | 85.8 | 87.1 | 247.9 |

- HSUS note: Q 377 interest accrued "include[s] interest not paid during year on debt in default". — [HSUS p. 725](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)

Miles built / added:
- HSUS Q 329 miles of railroad built (Tenth Census for 1830-1879; Railway Age for 1893-1925): 1865 819; 1866 1,404; 1867 2,541; 1868 2,468; 1869 4,103; 1870 5,658; 1871 6,660; 1872 7,439; 1873 5,217; 1874 2,584; 1875 1,606; 1876 2,575; 1877 2,280; 1878 2,428; 1879 5,006; (1880-1892 not printed in this series); 1893 3,024; 1894 1,760; 1895 1,420; 1896 1,692; 1897 2,109. — [HSUS p. 732](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- NBER Macrohistory series "Increases in Railroad Mileage for United States" (miles): 1865 1,177; 1866 1,716; 1867 2,249; 1868 2,979; 1869 4,615; 1870 6,078; 1871 7,379; 1872 5,870; 1873 4,097; 1874 2,117; 1875 1,711; 1876 2,712; 1877 2,274; 1878 2,665; 1879 4,809; 1880 6,706; 1881 9,846; 1882 11,569; 1883 6,745; 1884 3,923; 1885 2,975; 1886 8,018; 1887 12,876; 1888 6,900; 1889 5,162; 1890 5,427; 1891 4,026; 1892 4,441; 1893 2,346; 1894 1,899; 1895 1,700; 1896 1,654; 1897 1,822. — [FRED A02082USA374NNBR](https://fred.stlouisfed.org/data/A02082USA374NNBR)
- Three construction waves 1868-1873, 1879-1883 and 1886-1892 (attributed to Fishlow 1965). — [Giesecke, Longstaff, Schaefer & Strebulaev 2010](https://www.anderson.ucla.edu/documents/areas/fac/finance/longstaff_corporate3.10.pdf)

### Inferences
- The NBER "increase" series for 1865-1890 equals, to the mile, the year-to-year change in HSUS Q 321 miles operated (I checked all 26 years), so it is the net change in Poor's mileage, not an independent count of construction; it differs from Q 329 "miles built" by 5-30% in individual years (e.g. 1872: 7,439 built vs 5,870 net increase). Both are in data.csv.
- Interest / net earnings (Poor's): 1876 50%; 1879 52%; 1883 58%; 1885 70%; 1890 65%. Interest accrued / operating income after tax (ICC): FY1890 67%; FY1893 70%; FY1894 83%; FY1895 81%; FY1897 75%. Dividends were maintained in FY1894 ($95.5m) even though net income fell to $60.2m, i.e. dividends exceeded aggregate net income in FY1894 and FY1895.
- Implied average coupon cost on bonded debt (interest paid / bonded debt, Poor's): 4.3% in 1876, 4.9% in 1883, 4.4% in 1890 - below typical 6-7% coupons of the period, consistent with a large block of bonds paying nothing (in default) in the 1870s; I did not find a source that states this decomposition.
- Earnings per mile operated fell from about $8,550 (1867: 334 / 39,050) and $7,490 (1873) to $6,070 (1879) and $6,580 (1890): the network was extended into thinner traffic faster than revenue grew.
- Revenue fell only modestly after 1873 (526 to a trough of 472 in 1877, -10%) and after 1893 (1,221 to 1,073, -12%); the busts were balance-sheet events (fixed charges vs. thin margins) rather than collapses of demand.

### Gaps
- No gross or net earnings in HSUS for 1865, 1866, 1868, 1869, 1870; interest paid only from 1876. Not interpolated.
- Miles built 1880-1892 on the Q 329 (construction) basis are not printed in HSUS; only the net-increase series is available for those years.
- Poor's "net earnings" is before interest, rentals and taxes treatment is unclear; a true net income for 1871-1889 was not found.

## 3. Gross capital expenditure / investment in railroads per year

### Takeaway
I could not retrieve Ulmer's annual gross capital expenditure series (NBER PDFs returned HTTP 403), so data.csv carries only a derived proxy - the annual change in book "investment in railroad and equipment" - which shows peaks of about $0.9bn (1881), $0.65bn (1883) and $0.55bn (1887, 1888). Treat capex as the weakest metric in this case.

### Cited Findings
- Poor's book investment in railroad and equipment (HSUS Q 346, incl. elevated railways), stock: 1876 4,086; 1877 4,180; 1878 4,166; 1879 4,416; 1880 4,653; 1881 5,577; 1882 6,035; 1883 6,684; 1884 6,924; 1885 7,037; 1886 7,254; 1887 7,799; 1888 8,344; 1889 8,598; 1890 8,789. Not available before 1876. — [HSUS p. 734](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- ICC investment in road and equipment, book value (HSUS Q 356), June 30: 1890 8,133; 1891 8,444; 1892 8,690; 1893 8,937; 1894 9,073; 1895 9,203; 1896 9,500; 1897 9,709. The 1890-1892 values are back-cast ("1893 investments less increases each year on account of change in classification in 1893"). — [HSUS p. 735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- HSUS warning: "Increase in investment over a period of years cannot be obtained accurately by subtraction of 1 year's investment from that of another owing to reorganization, sale or abandonment, reclassification, etc." — [HSUS p. 735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- ICC capital expenditure series proper (Q 364-366) begins only in 1921; nothing for the 19th century. — [HSUS p. 735](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- Ulmer's railroad gross capital expenditure series (annual, 1870-1950) exists in NBER Occasional Paper 43 (1954) and in Appendix C of *Capital in Transportation, Communications, and Public Utilities* (1960); search-result summaries state that Ulmer's pre-1912 values are "very rough approximations" from samples for selected years interpolated on track mileage, and that Wicker says they "cannot be regarded as a substitute" for a historical investigation of 1870-1912 investment. Seen only in search snippets; the documents themselves could not be opened. — [Ulmer 1960 appendices](https://www.nber.org/system/files/chapters/c1498/c1498.pdf); [Ulmer 1954 ch.](https://www.nber.org/chapters/c9503.pdf); [Wicker, NBER c2488](https://www.nber.org/chapters/c2488.pdf)

### Inferences
- Derived capex proxy (change in Q 346, my arithmetic): 1877 +94; 1878 -14; 1879 +250; 1880 +237; 1881 +924; 1882 +458; 1883 +649; 1884 +240; 1885 +113; 1886 +217; 1887 +545; 1888 +545; 1889 +254; 1890 +191. ICC basis (change in Q 356): FY1891 +311; 1892 +246; 1893 +247; 1894 +136; 1895 +130; 1896 +297; 1897 +209. These are book changes, mix construction with write-ups and coverage changes, and are not gross capex.
- Cumulative 1877-1890 change in book investment (4,086 to 8,789 = +4,703) is 83% of the change in total capitalisation over the same span (4,468 to 10,122 = +5,654); the remainder is capital not represented by road and equipment on the books.
- At the 1881 peak the proxy (924) was 1.3x that year's gross earnings (701) and about 7.8% of nominal GDP (11,902) - an upper-bound reading given the caveats.

### Gaps
- Ulmer's and Fishlow's annual current-dollar gross investment estimates were NOT obtained (NBER returned 403 on every chapter URL; web.archive.org is blocked by the fetch tool). This is the main hole in the dataset; a follow-up with direct access to nber.org/chapters/c1498 (Appendix C) and c9503-c9507 would fill it. No capex figure at all for 1865-1876.

## 4. US nominal GDP for scale

### Takeaway
Nominal GDP was roughly flat-to-falling in dollars from 1865 ($10.0bn) to 1878 ($8.6bn) because of post-war deflation, then rose to $15.6bn in 1890; railroad book capital went from about 14% of GDP in 1867 to 42% in 1873 and 65% in 1890, and railroad gross earnings from 3.9% to 5.9% to 7.0% of GDP.

### Cited Findings
- MeasuringWorth nominal GDP, $ millions: 1865 10,012; 1866 9,098; 1867 8,465; 1868 8,261; 1869 8,009; 1870 7,899; 1871 7,751; 1872 8,402; 1873 8,936; 1874 8,659; 1875 8,331; 1876 8,482; 1877 8,700; 1878 8,555; 1879 9,555; 1880 10,592; 1881 11,902; 1882 12,519; 1883 12,640; 1884 12,107; 1885 11,925; 1886 12,549; 1887 13,565; 1888 14,332; 1889 14,338; 1890 15,607; 1891 15,944; 1892 16,920; 1893 15,934; 1894 14,606; 1895 16,114; 1896 15,990; 1897 16,666. Scholar estimate (Johnston & Williamson, "What Was the U.S. GDP Then?"). — [MeasuringWorth](https://www.measuringworth.com/datasets/usgdp/)
- MeasuringWorth asks to be contacted before anyone publishes a table of more than five consecutive years of its data. — [MeasuringWorth](https://www.measuringworth.com/datasets/usgdp/)

### Inferences
- Total railroad book capital / GDP (my calculation): 1867 13.8%; 1871 34.4%; 1873 42.3%; 1876 52.7%; 1879 51.0%; 1883 59.2%; 1885 65.8%; 1890 64.9%. Gross earnings / GDP: 1867 3.9%; 1871 5.2%; 1873 5.9%; 1879 5.5%; 1883 6.5%; 1890 7.0%.
- Derived total capital raised / GDP at the peaks: 1872 5.9% (495 / 8,402); 1873 7.0% (625 / 8,936); 1881 7.4% (876 / 11,902); 1888 4.9% (696 / 14,332). Net debt raised / GDP: 1874 4.6%; 1881 2.9%; 1888 3.1%.

### Gaps
- No second GDP/GNP series (Balke-Gordon, Romer, Kuznets-Gallman) was pulled for a cross-check; the +/-10% range in data.csv is my judgement, not a source spread.

## 5. Aftermath: defaults after 1873, receiverships 1893-1897, watered stock

### Takeaway
About a quarter of US railroad bonds by par ($567m of $2,230m) were in default by 1875, and roughly a quarter of mileage and capitalisation was in receivers' hands in 1894 (40,819 miles); in both cases revenue fell only about 10-12%. Book capitalisation overstates cash invested - contemporaries claimed half or more of it was "water" - but I found no rigorous scholarly quantification.

### Cited Findings
1873 aftermath:
- Railroad bonds, 1875: outstanding $2,230m, in default $567m (25.4%); domestically held $1,840m with $314m in default (17.1%); foreign-held $390m with $253m in default (64.9%). Compiled from the Commercial & Financial Chronicle and Bankers' Magazine. Scholar compilation (job-market paper, Nov 2024). — [Dutta 2024, Table B4](https://bmphd.hkust.edu.hk/sites/default/files/2024-12/JMP_Harsha_Dutta.pdf)
- "nearly a quarter of all railroad companies with outstanding bonds defaulted" after the Panic. — [Dutta 2024](https://bmphd.hkust.edu.hk/sites/default/files/2024-12/JMP_Harsha_Dutta.pdf)
- Annual default rates as percent of total corporate bond par (market then almost entirely railroads): 14.3% (1873), 16.3% (1874), 5.3% (1875), 5.9% (1876); 1873-1875 sum 35.90%, the worst three-year episode in 1866-2008 (Great Depression worst three years: 12.88%). Scholar estimate from Chronicle listings. — [Giesecke, Longstaff, Schaefer & Strebulaev 2010](https://www.anderson.ucla.edu/documents/areas/fac/finance/longstaff_corporate3.10.pdf)
- Issuers with bonds listed in the Chronicle rose from 158 (1866) to 421 (1872). — [Giesecke et al. 2010](https://www.anderson.ucla.edu/documents/areas/fac/finance/longstaff_corporate3.10.pdf)
- A search-result summary of an accounting-history paper (citing Sullivan 1876) gives 134 railroads in default on $500m of bonds out of $2bn outstanding in 1876; the paper itself returned HTTP 403, so this is unverified. — [Accounting Historians Journal, egrove](https://egrove.olemiss.edu/cgi/viewcontent.cgi?article=1799&context=aah_journal)

1880s and 1893 aftermath:
- Three-year default-rate sums: 1883-1885 16.06%; 1892-1894 18.69% of corporate bond par. — [Giesecke et al. 2010](https://www.anderson.ucla.edu/documents/areas/fac/finance/longstaff_corporate3.10.pdf)
- Miles of road operated by receivers or trustees at June 30 (ICC, HSUS Q 330; series starts 1894): 1894 40,819; 1895 37,856; 1896 30,475; 1897 18,862; 1898 12,745. Primary. — [HSUS p. 732](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chQ.pdf)
- In calendar 1893 alone "more than 27,000 miles, with an aggregate capitalization of almost $2,000,000,000, were taken over by the courts"; foreclosure sales covered 10,446 miles in 1895, 12,355 in 1896 and 40,503 over 1894-1898. — [Daggett 1908, Railroad Reorganization, Preface](https://www.gutenberg.org/files/55397/55397-h/55397-h.htm)
- ICC, as summarised in a search snippet of a later ICC annual statistics report: on June 30, 1894, 192 roads were in receivers' hands, with capitalization "nearly one-fourth" of total US railway capitalization. Not opened directly. — [ICC Fourteenth Annual Report on the Statistics of Railways](https://www.forgottenbooks.com/de/download/FourteenthAnnualReportontheStatisticsofRailwaysintheUnitedStatesfortheYearEnding_11092061.pdf)
- Bradstreet's (Dec 1893), seen only as a garbled OCR snippet: 74 receiverships, 32,379 miles, $1,651m capitalization; roughly 24% of mileage, 20% of bonded debt, 22% of stock-plus-bond capitalization. Low confidence. — [Bradstreet's Dec 1893](https://s3.documentcloud.org/documents/25178492/bradstreets-dec-1893.pdf)
- Of 150 receiverships between 1870 and 1898 studied by Swain (1898), insiders were appointed receivers in 138. — [Giesecke et al. 2010](https://www.anderson.ucla.edu/documents/areas/fac/finance/longstaff_corporate3.10.pdf)

Watered stock:
- Larrabee (1893, a polemical ex-governor of Iowa) puts 1890 railroad liabilities at $63,600 per mile, says that on Poor's own estimate of about $30,000 per mile average cost "more than 50 percent" is water, prefers $25,000 per mile actual cost, and asserts "from five to six thousand millions of dollars of fictitious railroad capital" and an actual investment of about $4,250m. Contemporary opinion, not a statistical estimate. — [Larrabee, The Railroad Question](https://www.gutenberg.org/cache/epub/29294/pg29294-images.html)
- Examples in the same source: Kansas Midland built for $10,200 per mile, capitalised at $53,000 per mile; auxiliary lines costing $8,000-15,000 per mile capitalised at two to five times cost. — [Larrabee, The Railroad Question](https://www.gutenberg.org/cache/epub/29294/pg29294-images.html)
- Erie common stock rose from $24.2m to $78.0m between 1864 and 1872 (+221%) while mileage rose 53%. — [Daggett 1908, ch. II](https://www.gutenberg.org/files/55397/55397-h/55397-h.htm)

### Inferences
- Default share of bonds in 1875 (25.4%) and receivership share of mileage in mid-1894 (40,819 / about 176,000 miles, roughly 23%; denominator is my estimate from 166,703 miles in 1890 plus NBER increases 1891-1894) are of similar magnitude: each bust impaired about a quarter of the capital structure.
- Applying 25.4% to Poor's debt is consistent: Poor's 1875 debt incl. other debt 2,459 and 1876 bonded debt 2,165 bracket Dutta's 2,230, which independently validates the Poor's level to within about +/-10%.
- Dividend evidence supports the water claim without quantifying it: only 37-42% of share capital by par paid any dividend (1876 and 1890), and 1890 dividends of $85m were 1.8% of total par stock.
- A crude cash-basis bound: if stock is counted at 30% of par and bonds at 85-90% of par, 1890 cash capital would be about $5.7-6.0bn against $10.1bn book (my illustrative arithmetic: 0.3 x 4,640 + 0.875 x 5,105 = about 5,860), which sits between Larrabee's $4.25bn and Poor's book investment of $8.8bn. Ratios of "capital to revenue" on a cash basis would then be about 5-5.5x rather than 9x. The debt/revenue ratio is much less affected (bond discounts only).

### Gaps
- No scholarly estimate of aggregate watered stock was found; Poor's own 1884 Manual statement on the 1880-1883 capital increase (often cited) could not be located in an accessible source and is therefore not quoted.
- Par value and share of total capital in receivership by year 1893-1897 (as opposed to mileage) not obtained from a directly read primary source; the ICC "one-fourth" and Bradstreet's figures are snippet-level only.
- Recovery rates / losses given default for 1870s and 1890s railroad bonds were not researched.
- Year-by-year count of receiverships and foreclosures 1873-1879 (Railway Age / Swain tables) not found.

## Data quality and error estimates

Every row in data.csv has `value_low`, `value_high` and `range_basis` (approximate 90% plausible range). Only four kinds of basis are used: "source spread" (named sources), "definitional" (narrow vs broad scope), "judgement" (reason given), and none are "source-stated error" because neither Poor's nor the ICC published error margins. Ranges marked judgement are my estimates, not measured errors.

### Per metric

| Metric | Main error sources | Likely bias | Range used |
|---|---|---|---|
| debt_outstanding (Poor's, 1876-1890) | Voluntary company returns; small roads missing; bonds held by other railroads counted twice; par not issue price | Overstated vs net public debt (duplication), slightly understated for coverage | -10% / +3%. Anchor: Poor's 1890 5,105 vs ICC June 1890 4,575 (-10%) |
| debt_outstanding (1871-1875) | Includes floating / "other" debt; 1871 is a residual | Overstated as a funded-debt measure | -18% / +3% (1875: 2,000-2,533 by source spread: Poor's 2,459, Dutta/CFC 2,230, Poor's 1876 bonded-only 2,165) |
| equity_outstanding | Par value; bonus stock, stock issued to construction companies and promoters for little or no cash | As a count of par: -8% / +3%. As cash paid in: heavily overstated (possibly by half or more) | -8% / +3% on par; cash caveat stated in range_basis |
| total_capital_outstanding | All of the above, plus other obligations included in total; 1867-1870 coverage breaks; 1876 definition break | Overstated vs cash invested and vs net-of-intercorporate capital | -15% / +3% (1868-70: -25% / +10%); 1890: 7,577 (ICC net capitalization) to 10,426 |
| debt_raised (derived) | Difference of two noisy levels; net of retirements; discounts on issue; coverage creep | Net change understates gross issuance; par overstates cash | +/-15% of change plus +/-1.5% of level; not computed for 1876 |
| equity_raised (derived) | Par-value change; watered / bonus stock; post-1893 bond-to-preferred conversions | Strongly overstates cash raised | low = 30% of par change (20% for 1891-97), high = par change + noise |
| total_capital_raised (derived) | Sum of the two above; 1868, 1876, 1877 are artefacts | Overstates cash raised | low = 60% of book change (50% ICC years); artefact years flagged individually |
| capex (proxy) | Change in book investment, not expenditure; write-ups, mergers, reclassification; none before 1877 | Unknown sign year to year; cumulative probably overstates cash capex | -50% / +30% or +/-60, whichever wider |
| revenue (Poor's) | Incomplete returns in 1870s; some inter-company duplication; fiscal years differ by road | Slightly understated in 1870s; slightly overstated late 1880s vs ICC | 1871-79: -5% / +8%; 1880-90: -5% / +3%; 1867: -15% / +20% |
| revenue (ICC) | Non-reporting roads in early ICC years | Slightly understated 1890-92 | -1% / +5% (1890-92), -1% / +3% (1893-97) |
| net earnings, interest, dividends | Non-uniform accounting (maintenance charged to capital inflates net earnings); ICC interest is accrued, not paid; intercorporate dividends | Net earnings overstated; ICC interest overstates cash interest 1893-97 | +/-8% to -12% / +8% (Poor's); ICC net income -20% / +15% |
| nominal_gdp | Reconstruction from census benchmarks | No known direction | +/-10% (+/-15% for 1865-1868) |
| mileage | Physical count | None material | +/-2%; miles built: spread between HSUS Q329 and NBER series |
| default / receivership figures | Single secondary sources; 1875 default amount depends on what counts as default | Giesecke cumulative rate double counts cured defaults | 1875 default: 500-800 around 567; 1893 receivership capital 1,650-2,100 around 2,000 |

### Headline totals with ranges

- **Cumulative debt (bonded/funded debt outstanding)**: 1873 $1,836m (range 1,505-1,890; includes other debt); 1875 $2,459m (2,000-2,533); 1883 $3,500m (3,150-3,605); 1890 $5,105m Poor's (4,575-5,260), ICC $4,575m; peak FY1895 $5,385m ICC (4,955-5,655).
- **Cumulative total capital (book, stock + debt)**: 1873 $3,784m (3,215-3,900); 1883 $7,477m (6,355-7,700); 1890 $10,122m Poor's (7,577-10,426); FY1897 $10,635m ICC (9,168-11,165). On a cash-invested basis the plausible 1890 figure is roughly $4.3-8.8bn (Larrabee's polemical low to Poor's book investment), central guess about $6bn - this is judgement, not a sourced estimate.
- **Peak-year revenue**: 1873 $526m (500-568); 1883 $823m (782-848); 1890 $1,097m Poor's / $1,052m ICC (1,052-1,119); FY1893 $1,220.8m ICC (1,209-1,257).
- **Resulting ratio ranges** (dividing low by high and high by low overstates the band because errors are positively correlated; a fairer 90% band is roughly): debt / revenue 1873 about 2.9-3.7x (central 3.5x); 1890 about 4.1-4.8x (central 4.35-4.65x); FY1894 about 4.5-5.2x (central 5.0x). Total book capital / revenue 1890 about 7.0-9.5x (central 8.5-9.2x); cash-basis about 4-8x.

### Overall confidence grades

- **Debt figure: MEDIUM.** High for the ICC years 1890-1897 (official, uniform returns) and medium for Poor's 1876-1890 (independently consistent with ICC within 10% and with the Chronicle-based 1875 bond count within 10%). Low for 1867-1875 (benchmark-only data, floating debt mixed in, a derived residual for 1871, nothing for 1865-66 and 1868-70). The debt figure is far more reliable than the equity figure because bonds were sold for cash near par, whereas much stock was not.
- **Revenue figure: MEDIUM-HIGH.** High for 1890-1897 (ICC), medium-high for 1880-1890 (Poor's within 4% of ICC at the splice), medium for 1871-1879, low for 1865-1870 (only 1867 exists).
- **Total capital / equity as "money raised": LOW.** Book capitalisation is a par-value construct; treat capital/revenue ratios as upper bounds.
- **Capex: LOW.** Proxy only; no independent series obtained.

### Splice and comparability warnings

- Poor's 1890 vs ICC FY1890: total capital 10,122 vs 8,984 (-11%), bonded/funded debt 5,105 vs 4,575 (-10%), stock 4,640 vs 4,409 (-5%), gross revenue 1,097 vs 1,052 (-4%). Do not chain flows across the splice: compute 1890-on-1889 from Poor's and 1891-on-1890 from ICC.
- Breaks inside Poor's: 1867 to 1868 (coverage), 1871-1875 debt includes other debt, 1875 to 1876 (total redefined), 1876 to 1877 (total re-broadened).
- Poor's years are a mix of company fiscal years ending in the stated year; ICC years end June 30, so "1893" (to June 1893) is the pre-panic peak and "1894" is the first full bust year.
