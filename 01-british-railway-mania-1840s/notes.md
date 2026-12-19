# British Railway Mania (1840s): debt created vs revenue created

Scope: UK railway companies, nominal GBP millions of the day. "Stock" = cumulative/outstanding at year-end; "flow" = raised or earned in the year. Companion dataset: `data.csv` in this folder (424 rows, each with a low/high range and source URL).

Source shorthand used below:

- **BoT 1858** = Board of Trade Railway Department, *Report ... for the year 1858* (Capt. Galton), pp. v-ix. Primary official statistics. <https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf>
- **Lardner 1850** = Dionysius Lardner, *Railway Economy* (1850), ch. IV (pp. 56-57) and ch. XIII, reproducing parliamentary returns. Primary statistics at one remove. <https://archive.org/details/railwayeconomytr00larduoft>
- **Odlyzko 2010** = A. Odlyzko, "Collective hallucinations and inefficient markets: The British Railway Mania of the 1840s", Tables 1-2, which he states are taken mostly from B.R. Mitchell, *British Historical Statistics* (1988). Scholar compilation. <https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf>
- **Odlyzko 2024** = "The railway mania of the 1860s and financial innovation". <https://www-users.cse.umn.edu/~odlyzko/doc/mania18.pdf>
- **Odlyzko RM** = "The Railway Mania: Fraud, disappointed expectations, and the modern economy". <https://www-users.cse.umn.edu/~odlyzko/doc/mania06.pdf>
- **Campbell 2010** = G. Campbell, "Bubbles and Leverage", MPRA 29839. <https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf>
- **Campbell 2014** = G. Campbell, "Government Policy during the British Railway Mania and the 1847 Commercial Crisis". <https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf>

## 1. Capital raised: debt vs equity, flow and stock, per year

### Takeaway
The Mania was overwhelmingly equity-financed: at the end of 1847 statutory debt was £40.8m of £166.9m raised (24%), and it stayed at 22-25% of capital through 1858. A year-by-year debt/equity split exists only from end-1847 onward; before that only total paid-up capital is available.

### Cited Findings

Debt/equity split, primary returns (stock at 31 Dec; flows in year):

| Year | Share capital (ord + pref) | of which preference | Loans / debentures | Total raised (stock) | Raised in year (total) | Net debt raised in year | Debt % of total |
|---|---|---|---|---|---|---|---|
| 1847 | 126.15 | n/a | 40.79 | 166.94 | n/a | n/a | 24.4 |
| 1848 | 156.51 (derived) | n/a | 43.66 (derived) | 200.17 | 33.23 (shares 30.36, loans 2.88) | 2.88 | 21.8 |
| 1849 | 178.41 | 19.85 | 51.34 | 229.75 | 29.57 | 7.67 (derived) | 22.3 |
| 1850 | 184.76 | 34.74 | 55.51 | 240.27 | 10.52 | 4.17 (derived) | 23.1 |
| 1851 | 189.55 | 34.49 | 58.69 | 248.24 | 7.97 | 3.18 (derived) | 23.6 |
| 1852 | 200.10 | 38.70 | 64.06 | 264.17 | 15.92 | 5.38 (derived) | 24.3 |
| 1853 | 208.58 | 43.53 | 64.74 | 273.32 | 9.16 | 0.68 (derived) | 23.7 |
| 1854 | 215.41 | 49.38 | 70.66 | 286.07 | 12.45 | 5.92 (derived) | 24.7 |
| 1855 | 222.42 | 52.82 | 75.16 | 297.58 | 11.51 | 4.50 (derived) | 25.3 |
| 1858 | 243.69 | 61.85 | 81.68 | 325.38 | 10.22 | 3.28 (derived) | 25.1 |

- 1847 and 1848 rows: parliamentary return dated 1 May 1848 — "Capital paid up in cash by shareholders to January 1. 1848: £126,149,476"; "paid by lenders on railway debentures and other securities: £40,788,765"; total £166,938,241; "Paid up in shares during 1848: £30,359,102"; "Paid up in loans during 1848: £2,875,715"; total to 1 Jan 1849 £200,173,058 — [Lardner 1850, pp. 56-57](https://archive.org/details/railwayeconomytr00larduoft). Primary statistic. The end-1848 share/loan stocks are my sums (derived).
- 1849-1858 rows: table "proportion which the receipts upon Railways have borne to the capital raised during the last ten years" (ordinary, preference, loans, total, at 31 Dec each year) and table of "Money raised by Shares and Loans" during each year — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf). Primary statistic. "Net debt raised" is my year-on-year difference of the loan stock (derived; net of repayments).
- BoT's own percentage split: ordinary/preference/loan = 69/9/22 (1849), 63/14/23 (1850), 57/18/25 (1855), 56/19/25 (1858) — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- 1850 and 1855 capital structure repeated in a scholar's table: common 150.0 / preference 34.7 / debenture bonds 55.5 (1850); 169.6 / 52.8 / 75.2 (1855) — [Odlyzko 2024, Table 1](https://www-users.cse.umn.edu/~odlyzko/doc/mania18.pdf).
- Legal leverage cap: railways could usually borrow up to one third of equity capital, and only after half the nominal capital was paid up; "This limitation on leverage is the main reason so few of the British railways ... went bankrupt. It was just the shareholders who suffered." Borrowing was used "primarily to slow down or lessen the calls on shareholders, when times got tough" — [Odlyzko 2010, endnote 94](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).

Total paid-up capital before the split is available (stock, Mitchell series; scholar compilation; no debt/equity split) — [Odlyzko 2010, Table 2](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf):

| Year | 1840 | 1841 | 1842 | 1843 | 1844 | 1845 | 1846 | 1847 | 1848 | 1849 | 1850 | 1851 | 1852 | 1853 | 1854 | 1855 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Capital (£m) | 48.1 | 55.3 | 62.4 | 67.5 | 77.5 | 88.5 | 126.3 | 167.3 | 204.4 | 234.4 | 245.8 | 253.0 | 268.7 | 278.4 | 286.1 | 297.6 |
| Change in year (derived) | – | 7.2 | 7.1 | 5.1 | 10.0 | 11.0 | 37.8 | 41.0 | 37.1 | 30.0 | 11.4 | 7.2 | 15.7 | 9.7 | 7.7 | 11.5 |

- Source conflict: the Mitchell series agrees with the primary return for 1847 (167.3 vs 166.9) and for 1854-55, but is £4-5m higher for 1848-53 (e.g. 1849: 234.4 vs 229.7) — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf) vs [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf). Cause not established.
- Partly-paid shares were the real leverage: new railways listed in London had nominal value £158.0m at end-1845 but only £15.6m paid up (9.9%); by end-1848 £48.5m of £79.0m was paid (61%) — [Campbell 2010, Table 4](https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf). Scholar estimate from *Railway Times* lists, London-listed new companies only.
- Contemporary snapshot Nov 1845 (Spackman, *The Times*): lines in operation had raised £71m (shares + loans); sanctioned unfinished lines had powers for £51m in shares and £16m in loans; 1,263 new projects sought £563m — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- About a third (~£80m) of the ~£240m invested by 1850 came from the 1830s mania and about two thirds (~£160m) from the 1840s Mania — [Odlyzko 2024](https://www-users.cse.umn.edu/~odlyzko/doc/mania18.pdf).

### Inferences
- Cumulative statutory debt created by the Mania build-out (to end-1850) was roughly £55m against £185m of share capital. If preference shares are treated as fixed-charge quasi-debt, prior-charge capital was £90m (38%) in 1850 and £128m (43%) in 1855.
- Debt rose steadily after the crash (£40.8m in 1847 to £75.2m in 1855) while ordinary capital barely moved after 1850 (£150.0m to £169.6m): post-crash funding shifted to loans and preference shares because ordinary shareholders would not pay more.
- For the cross-bubble study, the equivalent of "debt" here is arguably loans + uncalled share liability: investors had signed legally binding commitments (calls) many times larger than cash paid.

### Gaps
- No year-by-year loans/shares split for 1840-1846 was found. The Board of Trade did not require capital returns before 1848 (the 1 May 1848 return is the first). Do not interpolate; if needed, a labelled assumption of 22-25% debt share (the 1847-49 observed range) is the only defensible proxy.
- Annual totals of calls on shares (1845-1849) exist in Tooke & Newmarch vol. 5 and in Campbell's figures (chart only); I could not extract numeric annual values.
- Hawke & Reed (1969), "Railway capital in the United Kingdom in the nineteenth century", and Mitchell (1964) were not accessible online; their series are represented only through Odlyzko's and Campbell's citations.
- Gross debt issuance (as opposed to net change in stock) is unknown; debentures were short-dated (3-5 years) and constantly rolled over.

## 2. Capital expenditure, and Parliament-authorised capital vs actually raised

### Takeaway
Railway investment rose from about £5m a year in 1843-44 to £44m in 1847 and fell back to about £10m by 1851. Parliament authorised far more than was raised: £132.6m in the 1846 session alone and roughly £250m across the 1844-47 sessions (the 1845 total including loans is my estimate), with £143.7m of powers still unexercised at the start of 1849.

### Cited Findings
- Railway investment (flow, scholar estimate from Mitchell), £m: 1840 9.7; 1841 6.5; 1842 5.4; 1843 4.8; 1844 5.0; 1845 13.1; 1846 30.0; 1847 43.9; 1848 33.1; 1849 24.8; 1850 13.1; 1851 9.9; 1852 9.7; 1853 10.2; 1854 12.7; 1855 11.3 — [Odlyzko 2010, Table 1](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- Money raised by shares and loans (flow, primary): 1848 £33.2m; 1849 £29.6m; 1850 £10.5m; 1851 £8.0m; 1852 £15.9m; 1853 £9.2m; 1854 £12.5m; 1855 £11.5m — [Lardner 1850](https://archive.org/details/railwayeconomytr00larduoft) for 1848; [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf) for 1849-55.
- Authorised by Railway Acts per session (capital + loans, primary): 1846 £132,617,368 (270 Acts, 4,538 miles); 1847 £39,460,128 (190 Acts, 1,354 miles); 1848 £15,274,237 (85 Acts, 371 miles); 1849 £3.9m; 1850 £4.1m; 1851 £9.6m; 1852 £4.3m; 1853 £15.5m; 1854 £9.2m; 1855 £9.2m — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- 1844 Acts: equity £11.121m + loans £3.672m = £14.793m (Bankers' Magazine, Sept 1846) — [Odlyzko 2010, endnote](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- 1845 Acts: share capital £45.56m for 2,700 miles; 1846 Acts: share capital £95.46m for 4,593 miles (Return of Railway Acts 1844-47, PP 1847-48 (731) LXIII.275) — [Odlyzko 2010, endnotes 144 and 215](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf). Lardner in 1846 gave £29.17m ex-loans for 1845 Acts, which Odlyzko treats as a mistake — same source.
- Unexercised powers at 1 Jan 1849: £143,717,773 still authorised to be raised, on top of £200.2m raised; total powers £343.9m for 12,012 sanctioned miles, of which 4,845 miles not commenced and about half expected never to be built — [Lardner 1850, pp. 56-57](https://archive.org/details/railwayeconomytr00larduoft).
- Cumulative authorised vs paid up: 1850 £362.8m authorised vs £240.3m paid up; 1855 £375.0m vs £297.6m — [Odlyzko 2024, Table 2](https://www-users.cse.umn.edu/~odlyzko/doc/mania18.pdf).
- Mileage open: 2,044 (1843), 2,441 (1845), 3,945 (1847), 6,621 (1850), 8,280 (1855) — [Odlyzko 2010, Table 2](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- Cost per mile stayed at £32-36k while promoters had promised about £20k; revenue per mile fell from £3,470 (1845) to £2,080 (1850) (derived from Tooke & Newmarch vol. 5 p. 352) — [Odlyzko RM, Table 1](https://www-users.cse.umn.edu/~odlyzko/doc/mania06.pdf).
- Railways requested delays on construction of 3,650 miles — [Campbell 2014](https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf).

### Inferences
- Implied loan powers in 1846 Acts: £132.6m total minus £95.5m shares = about £37m (28% of total, consistent with the one-third-of-equity rule). Derived, and the two figures come from different returns.
- 1845 total authorisation including loans was not found in a source I could read; applying the one-third rule to £45.56m gives roughly £60m. Labelled estimate only.
- Authorised in the 1844-47 sessions: 14.8 + ~60 (1845, estimated) + 132.6 + 39.5 ≈ £247m; without the 1845 estimate the sourced total is £187m plus £45.6m of 1845 share capital. Actual capital raised 1844-1850 was about £173m (240.3 minus 67.5), so roughly 30% of Mania-era powers were never used.
- Mitchell "investment" and BoT "money raised" track closely in 1848-49 (33.1 vs 33.2; 24.8 vs 29.6), so capital raised is a reasonable capex proxy; raised exceeds capex where money went to land, legal costs and interest during construction.

### Gaps
- 1845 authorised total including loan powers: not found in an accessible primary source.
- Hawke's and Kenwood's alternative investment series were not accessible; only Mitchell's is tabulated here.

## 3. Revenue: gross traffic receipts, net receipts, dividends

### Takeaway
Gross receipts tripled from £4.5m (year to June 1843) to £13.2m (1850) and reached £21.5m in 1855, but capital quadrupled over 1843-50, so receipts per pound of capital fell from about 6.7% to 5.1% (1849) before recovering to 7.2% in 1855. Ordinary dividends collapsed to 1.8-1.9% in 1849-50.

### Cited Findings

Gross receipts, 12 months ending 30 June (primary returns) — [Lardner 1850, ch. XIII](https://archive.org/details/railwayeconomytr00larduoft):

| Year to 30 June | Passengers | Goods etc. | Total |
|---|---|---|---|
| 1843 | 3.110 | 1.425 | 4.535 |
| 1844 | 3.439 | 1.635 | 5.075 |
| 1845 | 3.976 | 2.233 | 6.210 |
| 1846 | 4.725 | 2.840 | 7.566 |
| 1847 | 5.148 | 3.363 | 8.511 |
| 1848 | 5.702 | 4.213 | 9.934 |
| Half-year to 31 Dec 1848 | 3.283 | 2.462 | 5.745 |

Calendar years 1849-1858 (primary) — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf):

| Year | Gross receipts | Interest on loans + pref. dividends | Available for ordinary dividend | Net receipts (sum, derived) | Net receipts % of capital | Ordinary dividend % |
|---|---|---|---|---|---|---|
| 1849 | 11.806 | 3.519 | 2.974 | 6.494 | 2.83 | 1.88 |
| 1850 | 13.205 | 4.509 | 2.753 | 7.263 | 3.02 | 1.83 |
| 1851 | 14.997 | 4.460 | 3.789 | 8.249 | 3.32 | 2.44 |
| 1852 | 15.711 | 4.764 | 3.887 | 8.651 | 3.27 | 2.40 |
| 1853 | 18.036 | 4.874 | 5.046 | 9.920 | 3.63 | 3.05 |
| 1854 | 20.216 | 5.496 | 5.622 | 11.119 | 3.88 | 3.39 |
| 1855 | 21.508 | 5.889 | 5.295 | 11.184 | 3.76 | 3.12 |
| 1856 | 23.165 | 6.335 | 5.943 | 12.278 | 3.97 | 3.40 |
| 1857 | 24.175 | 6.374 | 6.438 | 12.813 | 4.06 | 3.60 |
| 1858 | 23.957 | 6.653 | 5.565 | 12.218 | 3.75 | 3.06 |

- Mitchell series (scholar compilation), total revenue £m: 1843 4.5; 1844 5.0; 1845 6.1; 1846 7.5; 1847 8.4; 1848 9.8; 1849 11.4; 1850 12.7; 1851 14.4; 1852 15.0; 1853 17.2; 1854 19.3; 1855 20.5 — [Odlyzko 2010, Table 2](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf). Passenger/goods split is in data.csv. Goods overtook passengers in 1852.
- Source conflict: Mitchell's 1849-55 revenues are 3-5% below the Board of Trade's (e.g. 1850: 12.7 vs 13.2) — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf) vs [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf). Cause not established (coverage difference is my guess, not sourced).
- BoT notes working expenses "are based upon an average derived from the returns of those Companies which have furnished statements", so net figures are estimates — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- Interest burden: average rate on loans fell from 4.67% (1849) to 4.35% (1855); on preference shares from 5.63% to 4.92% — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- Lardner's estimate of profit ("major limit") as % of capital expended: 3.7 (1843), 3.9, 4.3, 4.7 (year to June 1846), 4.2, 3.9 (1848), using an assumed capital of £40,000 x miles — [Lardner 1850, ch. XIII](https://archive.org/details/railwayeconomytr00larduoft). Rough contemporary estimate, not a return.
- Dividend/par of railways established before the Mania rose from 4.4% (1843) to 7.0% (1847), then the industry ratio fell to 2.4% by 1852 — [Campbell 2014](https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf). Peak given as 7.2% in [Campbell 2010](https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf).
- Promoters of 85 new railways led investors to expect 7.9% dividend/par — [Campbell 2010](https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf).
- 1845-sanctioned lines (share capital £40.9m per Scottish Railway Gazette) were projected to earn £4.67m revenue and £2.85m profit a year, i.e. revenue of 11.4% of capital and 7% profit — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- Investors expected £30-50m annual revenue by 1850 per Odlyzko's 2008 talk slides (search-result summary only; not read in full) — [Odlyzko talk](https://www-users.cse.umn.edu/~odlyzko/talks/gmu2008.pdf). Actual 1850: £13.2m.
- Revenue on new lines was largely £1,000-1,500 per mile against promises of £2,000+ — [Odlyzko RM](https://www-users.cse.umn.edu/~odlyzko/doc/mania06.pdf).

### Inferences
Target ratios (derived; debt and capital at year-end, revenue for the year, all from the primary series):

| Year | Debt / revenue | (Debt + preference) / revenue | Total capital / revenue | Revenue % of capital | Net debt raised / revenue |
|---|---|---|---|---|---|
| 1849 | 4.35x | 6.03x | 19.46x | 5.14 | 0.65 |
| 1850 | 4.20x | 6.83x | 18.20x | 5.50 | 0.32 |
| 1851 | 3.91x | 6.21x | 16.55x | 6.04 | 0.21 |
| 1852 | 4.08x | 6.54x | 16.81x | 5.95 | 0.34 |
| 1853 | 3.59x | 6.00x | 15.15x | 6.60 | 0.04 |
| 1854 | 3.50x | 5.94x | 14.15x | 7.07 | 0.29 |
| 1855 | 3.49x | 5.95x | 13.84x | 7.23 | 0.21 |
| 1858 | 3.41x | 5.99x | 13.58x | 7.36 | 0.14 |

- Pre-1849 total capital / revenue (Mitchell year-end capital over Lardner year-to-June receipts; timing mismatch of six months, so indicative only): 1843 14.9x; 1844 15.3x; 1845 14.3x; 1846 16.7x; 1847 19.7x.
- End-1847 debt (£40.8m) against receipts of the year to June 1848 (£9.93m) gives about 4.1x; against year to June 1847 (£8.51m), 4.8x. Either way the peak debt/revenue ratio was roughly 4-5x and total capital/revenue peaked near 19-20x in 1847-49.
- Interest plus preference dividends absorbed 54% of net receipts in 1849 and 62% in 1850, which is why ordinary dividends fell below 2% even though no large company defaulted.

### Gaps
- No calendar-year receipts for 1843-1848; only years ending 30 June plus the half-year to Dec 1848. Calendar 1848 can be approximated as half of year-to-June-1848 plus H2 1848 (about £10.7m) but that is an approximation and is not in data.csv.
- No industry-wide net receipts or working expenses before 1849 other than Lardner's rough percentages.
- Receipts before mid-1842 were not systematically collected (Odlyzko: comprehensive government collection began with 1843).

## 4. Scale against the economy (GDP)

### Takeaway
At the 1847 peak, railway investment was about 6.7-7.3% of UK GDP and about half of all investment in the economy; cumulative Mania-era capital (about £160-200m) equalled 30-40% of one year's GDP.

### Cited Findings
- UK GDP at factor cost, current prices, £m: 1840 510; 1841 481; 1842 459; 1843 459; 1844 506; 1845 537; 1846 580; 1847 604; 1848 580; 1849 588; 1850 534; 1851 565; 1852 572; 1853 646; 1854 686; 1855 707 — [Odlyzko 2010, Table 1 (from Mitchell)](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf). Scholar estimate.
- Total UK investment £m: 1844 30; 1845 46; 1846 69; 1847 88; 1848 71; 1849 60; 1850 47 — same table.
- "railway investments of £44 million in 1847 came to 7.3% of a GDP of £600 million" and about 73% of government spending — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- Alternative: Mitchell (1964) estimates put railway investment at 5.7% of GDP in 1846, 6.7% in 1847 and 4.7% in 1848 — [Campbell 2010](https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf); repeated in [Campbell 2014](https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf).
- Mania put at about £200m, about 40% of a £500m GDP, in Odlyzko's 2008 slides (search-result summary only) — [Odlyzko talk](https://www-users.cse.umn.edu/~odlyzko/talks/gmu2008.pdf).
- National debt was about £800m, roughly 160% of GDP; total capitalisation of all British corporations in the early 1840s was estimated at about £220m, railways £57m of that — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).

### Inferences
- Derived from the Odlyzko table: railway investment / GDP = 1.0% (1843-44), 2.4% (1845), 5.2% (1846), 7.3% (1847), 5.7% (1848), 4.2% (1849), 2.5% (1850). Railway share of total investment in 1847 = 43.9/88 = 50%.
- Railway debt outstanding (£55.5m in 1850) was about 10% of GDP; total railway capital (£240m) about 45% of GDP. Railway revenue in 1850 (£13.2m) was about 2.5% of GDP.

### Gaps
- Bank of England "A millennium of macroeconomic data" was not consulted (spreadsheet download); its nominal GDP series may differ from the Mitchell-based figures by several percent. The report writer should treat GDP as ±10%.

## 5. Aftermath: share prices, dividends, and how long revenue took to catch up

### Takeaway
Railway shares fell about 58-64% from mid-1845 to a trough in late 1849/April 1850; ordinary dividends fell from about 7% of par (1847) to under 2% (1849-50). Receipts relative to capital regained their pre-Mania level (about 6.7-7%) only in 1854-55, roughly ten years after the 1845 peak, and returns on ordinary capital stayed near 3% through 1858.

### Cited Findings
- Gayer-Rostow-Schwartz railway share index: peak 167.9 in July 1845, trough 60.5 in October 1849 (−64%) — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf); also [Odlyzko RM](https://www-users.cse.umn.edu/~odlyzko/doc/mania06.pdf).
- Campbell's index: −18.2% between the August 1845 peak and end-November 1845; decline continued until April 1850, −57.5% peak to trough — [Campbell 2014](https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf). A Campbell-Turner VoxEU column reports −64.1% to April 1850 (seen only as a search snippet; page returned 403) — [VoxEU](https://cepr.org/voxeu/columns/railway-mania-not-so-great-expectations).
- Network trebled to about 6,100-6,600 miles by 1850 but new lines "tended to earn lower returns"; "During subsequent decades there was a legacy of low returns on capital" — [Campbell 2014](https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf).
- Ordinary dividend rate: 1.88% (1849), 1.83% (1850), 2.44% (1851), 3.05% (1853), 3.39% (1854), 3.60% (1857, the best year to 1858) — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- Net receipts on all capital: 2.83% (1849) rising to 4.06% (1857), below the 4.6-5.0% average cost of loans and preference capital throughout — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- Lines authorised after 1848 cost only £10,500 per mile against a system average of £34,243 — [BoT 1858](https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf).
- Long-run vindication of the bulls' aggregate forecast: capital reached £560m in 1872 and operating profit £28m in 1875, the levels James Morrison had projected in the 1840s for "some 20 or 30 years" ahead — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).
- Few British railways went bankrupt because of the leverage cap; losses fell on ordinary shareholders — [Odlyzko 2010](https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf).

### Inferences
- Revenue as % of capital: about 6.7% (1843), 7.0% (1845), 5.1% (1847-49 trough), 6.0% (1851), 7.1% (1854), 7.2% (1855), 7.7% (1857). "Catch-up" to pre-Mania revenue intensity took about 5-6 years from the 1849 trough and about a decade from the 1845 price peak.
- Revenue never caught up with what investors had been promised (11.4% of capital); 1850s receipts settled at about 7% of capital and net receipts at under 4%.
- The bust was an equity wipe-out and not a credit event: debt/revenue of about 4x and debt at a quarter of capital left interest covered roughly 2x by net receipts even in 1849 (net receipts £6.5m vs interest and preference charges £3.5m).

### Gaps
- No single consistent share index was read at source; three different peak-to-trough figures (−57.5%, −64%, −64.1%) are reported and not reconciled.
- Aggregate shareholder losses in pounds were not found.

## Data quality and error estimates

Every row in `data.csv` carries `value_low`, `value_high` (approximate 90% plausible range) and `range_basis`. Summary by metric:

| Metric | Main error sources | Likely bias | Range used |
|---|---|---|---|
| debt_outstanding (1847-58) | Exact official returns of statutory loans and debentures; omits temporary bank advances, directors' guarantees, unofficial borrowing; some small companies did not report | Understated | −3% / +10% |
| equity_outstanding | Exact returns; shares issued at discount or premium (book vs cash); 1849 ordinary/preference split inconsistent with 1850 | Roughly neutral for the total; 1849 preference understated | ±3% (1849 preference −5% / +75%) |
| total_capital_outstanding | Primary returns vs Mitchell series differ by 0-2% | Slightly understated | −2% / +4% (primary); −4% / +3% (Mitchell) |
| debt_raised, equity_raised (derived) | Differences of stocks; net of repayments; reclassifications | Net understates gross issuance | ±25% (debt), ±15% (equity) |
| total_capital_raised | Reported flow vs change in stock differ by up to 3%; pre-1848 values are derived from the Mitchell stock | Neutral | ±10% (reported), ±15% (derived) |
| capex | Mitchell reconstruction from company accounts decades later; treatment of land and legal costs | Unknown | ±15% |
| revenue | Exact returns; non-reporting small companies; June-year vs calendar-year; BoT vs Mitchell 3-5% apart | Lardner slightly understated; BoT possibly broader than Mitchell | −2% / +4% (Lardner); −5% / +2% (BoT); −3% / +5% (Mitchell) |
| net_income_or_dividends | Working expenses estimated by the Board of Trade from an average of reporting companies; some 1840s dividends were paid out of capital | Net receipts possibly overstated | ±12% (net receipts); ±25% (ordinary dividend) |
| nominal_gdp | Reconstructed national income; competing modern series | Unknown | ±10% |
| authorised capital | Statutory tallies; returns disagree slightly on mileage | Neutral | ±1% to ±4% |

Headline ranges:

- Cumulative debt (statutory loans/debentures): end-1847 £40.8m (range £39.6-44.9m); end-1850 £55.5m (£53.8-61.1m); end-1855 £75.2m (£72.9-82.7m). Broad definition including preference shares, 1850: £90.2m (£86.6-97.5m).
- Cumulative total capital: end-1847 £166.9m (£161.9-173.6m); end-1850 £240.3m (£235.5-249.9m, upper end reflects Mitchell's £245.8m); end-1855 £297.6m (£291.6-309.5m).
- Peak-year revenue: the Mania peak in investment was 1847; receipts for the year to June 1847 were £8.51m (£8.34-8.85m). Revenue had no peak-and-fall; it rose every year to 1857. For 1850: £13.2m (£12.5-13.5m, lower end reflects Mitchell's £12.7m).
- Debt / revenue 1850: 4.20x (about 3.9-4.8x). Total capital / revenue 1850: 18.2x (about 17.3-19.7x).

Confidence grades:

- **Debt figure: medium.** High for 1847-1858 as a count of statutory debt (official returns, cross-checked between Lardner and the Board of Trade), but there is no debt/equity split at all for 1840-46, unofficial borrowing is excluded, and the economically relevant leverage (uncalled share liability) is not in the debt number.
- **Revenue figure: high.** Official traffic returns from mid-1842, three partly independent tabulations agreeing within 5%; the main caveats are the June year-end before 1849 and softer net-receipt estimates.
- Capex and GDP: medium-low (scholar reconstructions, ±10-15%).

Method caveats: all Mitchell figures are quoted via Odlyzko's tables, not from Mitchell's volume; Lardner and Board of Trade text was read from OCR of scanned originals (figures cross-checked where two sources overlap: 1848 total raised £33.23m, 1849 raised £29.57m, end-1848 total £200.17m all reconcile). Ranges are my judgement except where labelled "source spread".
