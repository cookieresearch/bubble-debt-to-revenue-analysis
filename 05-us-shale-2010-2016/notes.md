# US shale oil & gas boom and bust, 2010-2016 (aftermath to 2020): debt created vs revenue created

Companion data file: `data.csv` (317 rows; columns `year,metric,value,value_low,value_high,range_basis,unit,flow_or_stock,scope,source,source_url,quality_note`). All money is nominal USD billions unless stated. Research done December 2026.

Reading guide - four company universes are used and must not be mixed:

| Tag | Universe | Years | What it is good for |
|---|---|---|---|
| **S29** | 29 US-focused public shale E&Ps (Sightline/IEEFA, Morningstar data). Survivors only: firms that went bankrupt 2010-18 are excluded | 2010-2018 (IEEFA 34/30-company samples for 2019-2020) | The only year-by-year, internally consistent set with revenue, long-term debt, net stock issuance, capex, operating cash flow, free cash flow |
| **EY50** | 50 largest US oil & gas companies by US reserves, US upstream operations only. Includes US upstream of ExxonMobil, Chevron, BP etc. and conventional production | 2009-2020 | Broadest consistent revenue / capex / profit / impairment series; no debt or equity data |
| **ALL** | All US tight oil + shale gas output (EIA), valued at WTI / Henry Hub. Derived, not company revenue | 2008-2020 | Sector-wide "revenue created" ceiling, includes majors and private producers |
| **Broad debt** | S&P Capital IQ "US upstream ex ExxonMobil & Chevron"; Bloomberg 57-company NA independent E&P index; CGEP 63 rated NA E&Ps | 2010, 2014, 2015 only | Sector-level debt stock, select years only |

## Key question 1: Capital raised and outstanding - debt (bonds, loans) vs equity, per year

### Takeaway
No free public source gives a clean annual gross debt-issuance series for US shale E&Ps; what exists is (a) an exact debt *stock* series for 29 surviving public shale firms (long-term debt $72.9bn in 2010 to $114.8bn in 2014 and $120.9bn at the 2015 peak), (b) broad-universe debt stocks for select years ($128bn in 2010 to $199bn at end-2014 for US upstream ex-majors), and (c) scattered Dealogic/PLS gross issuance figures (about $66bn debt+equity in 2012, $77.7bn for upstream in 2016, about $22bn in 2018). Debt financed the 2010-2014 build-out; equity (net $32bn in 2015-16 for the 29 firms) financed the 2015-16 repair.

### Cited Findings

**Debt outstanding (stock)**
- S29 long-term debt at year-end, $bn: 2010 72.9; 2011 78.5; 2012 98.5; 2013 101.8; 2014 114.8; 2015 120.9; 2016 116.6; 2017 115.8; 2018 115.7. Primary aggregate of filings; long-term debt only. — [Sightline/IEEFA, More Red Flags on Fracking, Data Appendix](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- The same report states the 29 firms "owed $116 billion in long-term debt, virtually unchanged over the last five years" at end-2018. — [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- US upstream companies excluding ExxonMobil and Chevron had $128bn of total debt in 2010 and $199bn at 4Q14 (+55%), per S&P Capital IQ. Secondary report; the same figures were attributed to the WSJ (Jan 2015) by the Christian Science Monitor. — [Market Realist, Mar 2015](https://marketrealist.com/2015/03/energy-companies-increased-debt); [CSMonitor](https://csmonitor.com/Environment/Energy-Voices/2015/0108/Mounting-debt-for-energy-firms-as-oil-prices-plummet)
- The 57 companies in the Bloomberg Intelligence North America Independent E&P index had $248.5bn of debt (early 2015), 86% higher than three years earlier. Includes Canadian independents. — [Market Realist, Mar 2015](https://marketrealist.com/2015/03/energy-companies-increased-debt)
- Top 63 North American E&Ps rated A to CCC: total debt rose from about $50bn (2005) to about $200bn (2015); interest expense about $4bn to about $10bn; EBITDA about $95bn (2005), about $160bn (2014), about $70bn (2015); more than $160bn of book equity wiped out by impairments. Estimate (S&P Capital IQ, read from report text/charts). — [Azar, Columbia CGEP, May 2017](https://www.energypolicy.columbia.edu/?p=13007)
- Global context (not US-only, not in CSV): oil & gas sector bonds outstanding rose from $455bn (2006) to $1.4trn (2014), syndicated loans from $600bn to an estimated $1.6trn, total debt about $1trn to about $2.5trn. Leverage (debt/assets) "almost doubled" on average for US producers other than the large oil firms. Energy was about 15% of major US investment-grade and high-yield indices, up from under 10% five years earlier. — [BIS Quarterly Review, March 2015, "Oil and debt"](https://www.bis.org/publ/qtrpdf/r_qt1503f.htm)
- Energy bonds in the Barclays US High-Yield index exceeded $140bn (of a $1.3trn index) in late 2014. — [Fortune, 2 Dec 2014](https://fortune.com/2014/12/02/nervous-times-ahead-for-energy-bonds-but-whose-problems-would-you-rather-have/)
- Energy share of the high-yield market: about 7% in the early 2000s (half E&P), 16% by Jan 2015 of which E&P 9 points. — [Pacific Income Advisers, Jan 2015](https://www.pacificincome.com/wp-content/uploads/2015/10/High-Yield-Energy-Sector-1-15.pdf)
- Aftermath stocks: 34 shale-focused E&Ps had $106bn long-term debt at end-2019 (IEEFA); 30 firms "almost $90 billion" at end-2020 (IEEFA); Rystad's top-40 US shale oil producers had more than $112bn debt in Sept 2019 with about $71bn maturing 2020-2026. IEEFA figures were read from search-result summaries (IEEFA pages returned HTTP 403). — [IEEFA 2020](https://ieefa.org/resources/shale-producers-spilled-21-billion-red-ink-last-year); [IEEFA 2021](https://ieefa.org/resources/tumultuous-2020-shale-firms-slashed-capex-generate-cash); [Rystad via OGJ](https://www.ogj.com/drilling-production/production-operations/unconventional-resources/article/14040625/rystad-energy-us-shale-bankruptcies-not-industrywide-epidemic)

**Debt raised (flow)**
- Energy high-yield issuance averaged $10bn/yr in 2001-2010 and $54bn/yr in 2012-2013 (all HY energy, not E&P only). Over the "four years" to end-2014 the HY market financed more than 80 independent US E&Ps through more than 190 bonds with face value above $100bn, average coupon about 7.75%; only 20% of those issuers were free-cash-flow positive. Asset-manager estimate. — [Pacific Income Advisers](https://www.pacificincome.com/wp-content/uploads/2015/10/High-Yield-Energy-Sector-1-15.pdf)
- US energy high-yield issuance totalled $120bn over the three years to late 2014, more than two-thirds of such issuance worldwide (Dealogic). — [Fortune](https://fortune.com/2014/12/02/nervous-times-ahead-for-energy-bonds-but-whose-problems-would-you-rather-have/)
- H1 2015: US E&P borrowing via loans and bonds was $28.4bn in Q1 and $31.4bn in Q2 (Dealogic, via FT). Half-year only. — [BusinessDay/FT](https://businessday.ng/companies/article/oil-explorers-learn-to-hug-bankers-as-commodity-prices-crash/)
- 2016: US upstream bond offerings $46bn in 70 deals (PLS Capitalize). — [PLS via Yahoo Finance](https://uk.finance.yahoo.com/news/oil-gas-industry-raised-186-172000916.html)
- 2017: US E&P bond sales "just under $60bn" year-to-date in December, up 28% on 2016, the most since the 2014 slump (Dealogic via FT). Implies about $47bn for 2016, consistent with PLS. — [Oil & Gas Investor / Hart Energy](https://www.oilandgasinvestor.com/us-shale-groups-step-bond-sales-finance-drilling-1674416)
- S29 net change in long-term debt (derived, net of repayments), $bn: 2011 +5.6; 2012 +20.1; 2013 +3.3; 2014 +13.0; 2015 +6.1; 2016 -4.3; 2017 -0.8; 2018 -0.1. Sum 2011-2015: +48.0. — derived from [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)

**Equity raised (flow)**
- S29 net stock issuance (issuance minus buybacks), $bn: 2010 4.3; 2011 2.5; 2012 0.3; 2013 1.4; 2014 -2.0; 2015 10.5; 2016 21.5; 2017 1.7; 2018 -6.5. Sum 2010-2018: 33.7. Dividends paid over the same years: 25.7. — [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- IEEFA's 34-company sample averaged $8.7bn/yr of net new cash from equity investors in 2010-2017, $0.73bn in 2018 and $1.4bn in 2019 (search-result summary of IEEFA report). — [IEEFA](https://ieefa.org/media/2185/download?attachment)
- US E&Ps raised a record $10.8bn of equity in Q1 2015 and $3.7bn in Q2 2015 (Dealogic). E&P equity and debt issuance fell 35% in 2015, the largest drop since 2000 (Dealogic). — [BusinessDay/FT](https://businessday.ng/?p=96196); [BusinessDay/FT](https://businessday.ng/companies/article/oil-explorers-learn-to-hug-bankers-as-commodity-prices-crash/)
- 2016: US upstream equity offerings $31.7bn in 80 deals (PLS), up 69% on 2015 (implying about $18.8bn in 2015). — [PLS via Yahoo Finance](https://uk.finance.yahoo.com/news/oil-gas-industry-raised-186-172000916.html); [Oil & Gas 360](https://www.oilandgas360.com/?p=664746)

**Debt + equity combined (flow)**
- Shale companies raised "about $22 billion from equity and debt financing in 2018, less than half the total in 2016 and almost one-third of what they raised in 2012" (Dealogic, via WSJ 24 Feb 2019). — quoted in [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- All US oil & gas (upstream + midstream + services + downstream + integrated) public bond and equity offerings, $bn: 2011 119; 2012 196; 2013 193; 2014 211; 2015 196 (bonds 156); 2016 186 (bonds 133, equity 53). Much broader than shale E&P. — [PLS via Yahoo Finance](https://uk.finance.yahoo.com/news/oil-gas-industry-raised-186-172000916.html)
- EIA: for onshore oil producers, 83% of operating cash flow went to debt repayments in the four quarters to 30 June 2015, the highest since at least 2012; below-investment-grade energy bond spreads averaged about 11 points over the risk-free rate from August 2015. — [EIA Today in Energy, 18 Sep 2015](https://www.eia.gov/todayinenergy/detail.php?id=22992)

### Inferences
- Rough composition of external funding for S29, 2010-2014: cumulative free-cash-flow deficit $111.6bn, covered by about +$42bn net long-term debt (2011-2014; 2010 change unknown) and only about +$6.5bn net equity; the remainder must be asset sales, cash draw-down and unobserved 2010 borrowing. Debt was therefore the dominant external source in the boom; equity dominated in 2015-16 (+$32.0bn net vs +$1.8bn net debt).
- Dealogic's verbal comparisons imply shale debt+equity of roughly $66bn in 2012 (22 x 3) and more than $44bn in 2016. PLS's upstream-only 2016 total is $77.7bn, so the two databases use different universes. One trade summary describes "$60 billion" as 2017 bond+equity combined, while the FT/Dealogic figure describes about $60bn as bonds alone; this conflict is unresolved.
- Gross issuance overstates "debt created" because a large share refinanced earlier debt; net change in stock understates it because debt erased in bankruptcy (about $177bn for North American E&Ps 2015-2021) disappears from surviving-company balance sheets.

### Gaps
- No year-by-year Dealogic/LCD series for US E&P bond, loan or equity issuance 2008-2020 was found in free sources; years 2008-2011, 2013-2014 and 2019-2020 have no E&P-specific gross issuance figure. The Columbia CGEP report and EIA's 2021 article show such series only as charts.
- Reserve-based (RBL) bank lending volumes per year were not found. The CGEP report notes more than $43bn of non-investment-grade bank credit facilities maturing in 2019 (PLS) but gives no annual drawn amounts.
- Investment-grade vs high-yield split for E&P-only issuance was not found.
- No equity market capitalisation (stock) series for the E&P universe was found; `equity_outstanding` is empty in the CSV.
- Private and private-equity-backed producers are outside every dataset used.
- 2008 and 2009: no company-set financing data found.

## Key question 2: Capex, operating cash flow and free cash flow per year

### Takeaway
The 29 surviving public shale firms outspent operating cash flow every year 2010-2018 for a cumulative deficit of $181.1bn on $629bn of capex; sector-wide estimates of the cumulative deficit run from about $250bn (IEA, 2010-2017) to $280bn (Evercore ISI via WSJ, 2007-2017) and about $300bn (Deloitte, 2010 to mid-2020). The "~$280-300bn" figures are therefore sector-wide consultancy estimates, not sums of audited accounts, and each covers a different window.

### Cited Findings
- S29 annual figures, $bn ([Sightline/IEEFA Data Appendix](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)):

| Year | Operating cash flow | Capex | Free cash flow |
|---|---|---|---|
| 2010 | 47.5 | 67.9 | -20.4 |
| 2011 | 54.6 | 73.8 | -19.2 |
| 2012 | 57.8 | 91.1 | -33.3 |
| 2013 | 68.6 | 83.2 | -14.6 |
| 2014 | 72.1 | 96.3 | -24.2 |
| 2015 | 29.4 | 61.9 | -32.5 |
| 2016 | 23.9 | 39.3 | -15.4 |
| 2017 | 36.8 | 51.8 | -15.0 |
| 2018 | 57.1 | 63.8 | -6.7 |
| Sum | 448.0 | 629.1 | -181.1 |

- Scope of the S29 set: constituents of the SPDR S&P Oil & Gas E&P ETF (XOP), excluding companies without full 2010-2018 data, companies that declared bankruptcy, and companies with significant midstream/downstream or non-US E&P revenue. Chesapeake alone accounts for -$40.7bn of the cumulative deficit. — [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- Through Q1 2019 the same 29 firms had cumulative negative free cash flow of $184bn. — [Sightline/IEEFA, June 2019](https://ieefa.org/wp-content/uploads/2019/06/Red-Ink-Keeps-Flowing-for-US-Fracking-Sector_June-2019.pdf)
- IEEFA's 34-company sample: -$2.1bn free cash flow in 2019, -$189bn cumulative 2010-2019, only 12 of 34 positive in 2019. IEEFA's revised 30-company sample: +$1.8bn in 2020 (first positive year), capex cut from $48.9bn (2019) to $28.8bn (2020), and a restated 2010-2019 cumulative of -$158bn. Read from search-result summaries. — [IEEFA 2020](https://ieefa.org/resources/shale-producers-spilled-21-billion-red-ink-last-year); [IEEFA 2021](https://ieefa.org/resources/tumultuous-2020-shale-firms-slashed-capex-generate-cash)
- IEA World Energy Investment 2018: US shale has generated "cumulative negative free cash flow of about $250 billion" since 2010 and was "on track" for its first positive year in 2018; average interest rate on debt about 6%. — [OGJ summary of IEA WEI 2018](https://www.ogj.com/general-interest/companies/article/17297240/iea-global-energy-investment-decline-for-third-straight-year)
- WSJ (Dec 2017), citing Evercore ISI: since 2007 energy companies "have spent $280 billion more than they generated from operations on shale investments". Tertiary quotation; original article not retrieved. — [Wolf Street quoting WSJ](https://wolfstreet.com/2018/08/15/shale-profits-remain-elusive/)
- Deloitte (June 2020): the US shale industry "registered net negative free cash flows of $300 billion, impaired more than $450 billion of invested capital, and saw more than 190 bankruptcies since 2010". Company universe not disclosed in press coverage. — [JPT on Deloitte](https://jpt.spe.org/are-half-companies-shale-really-superfluous)
- EY50 total capital expenditures (costs incurred, including property acquisitions), $bn: 2009 74.0; 2010 179.0; 2011 154.7; 2012 186.0; 2013 148.0 (2018 edition) / 173.5 (2014 edition); 2014 198.1; 2015 117.0; 2016 86.6; 2017 114.5; 2018 136.4; 2019 152.4; 2020 60.2. — [EY 2014 study](https://www.ourenergypolicy.org/wp-content/uploads/2014/06/reserves.pdf); [EY 2018 study](https://s3.amazonaws.com/media.dailyoilbulletin.com/pdf/ey-us-oil-and-gas-reserves-and-production-study-2018.pdf); [EY 2024 study](https://ey.com/content/dam/ey-unified-site/ey-com/en-us/insights/oil-gas/documents/ey-us-oil-and-gas-reserves-study-2024.pdf); 2018 via [NGI](https://www.naturalgasintel.com/?p=106004) (search-result summary)
- EIA: in 2012 and early 2013, operating cash flow of US onshore producers covered only about half of capital expenditure. — [EIA Today in Energy](https://www.eia.gov/todayinEnergy/detail.php?id=27112) (search-result summary)
- Rystad: its 40 US shale oil producers generated $23.7bn cash from operations against $28bn capex in H1 2019. — [Rystad via OGJ](https://www.ogj.com/drilling-production/production-operations/unconventional-resources/article/14040625/rystad-energy-us-shale-bankruptcies-not-industrywide-epidemic)

### Inferences
- S29 cumulative capex: $412.2bn for 2010-2014 and $513.4bn for 2010-2016. EY50 cumulative capex: about $866bn for 2010-2014 and about $1,069bn for 2010-2016, but that includes majors, conventional assets and property acquisitions (transfers between companies), so it is an upper bound for shale investment.
- The gap between -$181bn (S29) and -$250bn to -$300bn (sector) is consistent with the excluded bankrupt firms, private operators and the longer windows; the estimates are not contradictory.

### Gaps
- No public table gives the IEA, Evercore or Deloitte cumulative figures broken down by year or by company.
- 2008-2009 capex/cash-flow for a shale company set was not found (EY50 2009 capex only).
- 2019-2020 operating cash flow and revenue for the IEEFA samples could not be read (IEEFA PDFs returned HTTP 403).

## Key question 3: Revenue per year

### Takeaway
Peak-year (2014) revenue was $141bn for the 29 shale firms, $218bn for the top-50 US upstream set, and about $195bn for all US tight oil plus shale gas valued at benchmark prices; all three fell 40-45% in 2015 and troughed in 2016. Debt stock roughly equalled one year of revenue at the 2014 peak and reached about 1.5-1.8x revenue in 2015-16 because revenue collapsed while debt did not.

### Cited Findings
- Revenue series, $bn:

| Year | S29 total revenues | EY50 US upstream revenues | ALL: derived tight oil + shale gas value | of which tight oil | of which shale gas |
|---|---|---|---|---|---|
| 2008 | n/a | n/a | 37.5 | 18.0 | 19.4 |
| 2009 | n/a | 124.6 | 25.6 | 12.9 | 12.7 |
| 2010 | 127.7 | 150.7 | 46.3 | 22.1 | 24.2 |
| 2011 | 120.7 | 184.6 | 75.4 | 42.3 | 33.2 |
| 2012 | 112.0 | 180.1 | 99.2 | 69.7 | 29.6 |
| 2013 | 129.8 | 194.5 (199.0 in 2014 edition) | 148.3 | 104.1 | 44.2 |
| 2014 | 141.4 | 218.0 | 195.4 | 134.4 | 60.9 |
| 2015 | 81.4 | 129.6 | 123.6 | 82.3 | 41.3 |
| 2016 | 66.0 | 102.9 | 112.5 | 68.0 | 44.5 |
| 2017 | 88.9 | 135.9 | 146.9 | 89.3 | 57.6 |
| 2018 | 119.9 | 180.9 | 223.2 | 151.2 | 72.0 |
| 2019 | n/a | 165.3 | 225.6 | 157.7 | 67.8 |
| 2020 | n/a | 111.8 | 157.6 | 102.6 | 55.0 |

  Sources: S29 — [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf). EY50 — [EY 2014](https://www.ourenergypolicy.org/wp-content/uploads/2014/06/reserves.pdf), [EY 2018](https://s3.amazonaws.com/media.dailyoilbulletin.com/pdf/ey-us-oil-and-gas-reserves-and-production-study-2018.pdf), [EY 2024](https://ey.com/content/dam/ey-unified-site/ey-com/en-us/insights/oil-gas/documents/ey-us-oil-and-gas-reserves-study-2024.pdf), 2018 via [NGI](https://www.naturalgasintel.com/?p=106004). ALL — derived, inputs below.
- Inputs to the derived series (label: DERIVED = tight oil mb/d x days x WTI + shale gas Bcf x 1.037 MMBtu/Mcf x Henry Hub):

| Year | Tight oil, mb/d | WTI, $/bbl | Shale gas, Bcf | Henry Hub, $/MMBtu |
|---|---|---|---|---|
| 2008 | 0.494 | 99.67 | 2,116 | 8.86 |
| 2009 | 0.570 | 61.95 | 3,110 | 3.94 |
| 2010 | 0.761 | 79.48 | 5,336 | 4.37 |
| 2011 | 1.220 | 94.88 | 7,994 | 4.00 |
| 2012 | 2.024 | 94.05 | 10,371 | 2.75 |
| 2013 | 2.911 | 97.98 | 11,415 | 3.73 |
| 2014 | 3.953 | 93.17 | 13,447 | 4.37 |
| 2015 | 4.632 | 48.66 | 15,213 | 2.62 |
| 2016 | 4.291 | 43.29 | 17,032 | 2.52 |
| 2017 | 4.815 | 50.80 | 18,589 | 2.99 |
| 2018 | 6.350 | 65.23 | 22,054 | 3.15 |
| 2019 | 7.583 | 56.99 | 25,556 | 2.56 |
| 2020 | 7.158 | 39.16 | 26,139 | 2.03 |

  Sources: tight oil — annual day-weighted average computed from [EIA tight oil production estimates by play (xlsx)](https://www.eia.gov/energyexplained/oil-and-petroleum-products/data/US-tight-oil-production.xlsx); shale gas — [EIA U.S. Shale Production](https://www.eia.gov/dnav/ng/hist/res_epg0_r5302_nus_bcfa.htm); WTI — [EIA](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=RWTC&f=A); Henry Hub — [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdA.htm). The 1.037 heat-content factor is an assumption.
- EIA articles have quoted somewhat higher tight oil figures from other data vintages (4.9 mb/d for 2015; 6.5 mb/d for 2018, 61% of US output). — [EIA Today in Energy](https://www.eia.gov/todayinenergy/detail.php?id=38852) (search-result summary)
- S29 net income, $bn: 2010 14.4; 2011 16.4; 2012 11.7; 2013 17.5; 2014 11.7; 2015 -67.5; 2016 -33.9; 2017 0.2; 2018 10.3 (sum -19.3). — [Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf)
- EY50 after-tax results of operations, $bn: 2009 5.1; 2010 38.2; 2011 47.0; 2012 21.8; 2013 33.3; 2014 30.0; 2015 -98.4; 2016 -33.6; 2017 17.2; 2018 34.1; 2019 -4.1; 2020 -90.2. — EY studies as above
- EIA: 43 US oil producers earned $28bn net income in 2018, a five-year high; upstream revenue $48/boe; they accounted for about one-third of US crude and NGL output in Q4 2018. — [EIA Today in Energy, May 2019](https://www.eia.gov/todayinenergy/detail.php?id=39413)

### Inferences
- S29 revenue for 2010-2013 is overstated as a measure of shale revenue: it falls from $127.7bn to $112.0bn between 2010 and 2012 while tight oil output nearly tripled. The likely cause is that Marathon Oil (refining, spun off mid-2011) and Hess (refining/marketing, exited by 2013) plus Apache/Anadarko/Murphy international segments are inside "total revenues". This is my inference from the numbers, not stated by the source. For ratios, 2014 onward is the cleaner S29 window.
- Ratios (S29, same-sample debt stock / revenue): 2010 0.57; 2011 0.65; 2012 0.88; 2013 0.78; 2014 0.81; 2015 1.48; 2016 1.77; 2017 1.30; 2018 0.96. Cumulative capex since 2010 / annual revenue: 2014 2.9; 2016 7.8; 2018 5.2.
- Cross-universe ratio (indicative only, scopes differ): broad US upstream ex-majors debt $199bn (end-2014) vs derived sector value $195bn (2014) is about 1.0x; vs $124bn (2015) about 1.6x using a flat ~$200bn debt stock.
- The derived ALL series exceeds S29 revenue from 2013 and exceeds EY50 revenue from 2016, as expected since it includes majors' and private producers' shale output and uses benchmark rather than realised prices.

### Gaps
- No source separates shale from conventional revenue within company accounts; EY50 includes conventional onshore, Gulf of Mexico and Alaska production.
- EIA's quarterly "financial review" of 40-100 producers publishes charts, not downloadable annual tables; no annual revenue total for the EIA company set was found other than the 2018 net income figure.
- NGL revenue (material for wet-gas and Permian producers) is not in the derived series.

## Key question 4: Aftermath - bankruptcies, defaults, impairments, equity destroyed

### Takeaway
274 North American oil and gas producers filed for bankruptcy in 2015-2021 with $176.9bn of debt, concentrated in 2016 (70 filings, $56.8bn) and 2020 (46 filings, $53.1bn); the Fitch trailing-12-month high-yield default rate for E&Ps hit a record 27% in May 2016. Impairments of roughly $290bn (EY top-50, 2010-2020 excluding 2018) to more than $450bn (Deloitte) were booked, but no clean market-capitalisation loss figure was found.

### Cited Findings
- Haynes Boone final Oil Patch Bankruptcy Monitor (31 Jan 2022), North American E&P filings and aggregate debt:

| Year | Filings | Secured debt, $bn | Unsecured debt, $bn | Total debt, $bn |
|---|---|---|---|---|
| 2015 | 44 | 9.43 | 7.95 | 17.38 |
| 2016 | 70 | 20.38 | 36.46 | 56.84 |
| 2017 | 24 | 4.03 | 4.52 | 8.54 |
| 2018 | 28 | 8.47 | 4.69 | 13.16 |
| 2019 | 42 | 11.65 | 14.11 | 25.77 |
| 2020 | 46 | 24.49 | 28.65 | 53.14 |
| 2021 | 20 | 1.11 | 0.99 | 2.11 |
| 2015-2021 | 274 | 79.56 | 97.37 | 176.93 |

  Annual counts are summed from the report's quarterly chart labels. — [Haynes Boone](https://www.haynesboone.com/getcontentasset/c2982c72-433a-4db2-80d1-752406f53062/141d77fc-2e06-49eb-b14c-2ff58f5ce730/oil_patch_bankruptcy_monitor.pdf?language=en-US)
- Including 330 oilfield services and midstream filings, the 2015-2021 North American total exceeds 600 bankruptcies and $321bn of secured and unsecured debt. — [Haynes Boone](https://www.haynesboone.com/getcontentasset/c2982c72-433a-4db2-80d1-752406f53062/141d77fc-2e06-49eb-b14c-2ff58f5ce730/oil_patch_bankruptcy_monitor.pdf?language=en-US)
- Press reports of earlier editions give 29 for 2018 and 45 for 2020 rather than 28 and 46. — [Law.com](https://law.com/texaslawyer/2019/01/10/after-big-dip-in-2017-oil-patch-bankruptcy-activity-stayed-steady-in-2018); [S&P Global Platts](https://www.spglobal.com/platts/en/market-insights/latest-news/oil/121720-north-america-posts-45-upstream-bankruptcies-in-2020-report) (search-result summaries)
- Fitch: E&P high-yield trailing-12-month default rate 5.1% in July 2015 (energy 2.6%); record 27% for E&P and record 13% for energy in May 2016 (previous energy record 9.7% in 1999). — [OGJ](https://www.ogj.com/general-interest/companies/article/17246441/fitch-notes-increase-in-energy-default-rate); [Fitch via BusinessWire](https://www.businesswire.com/news/home/20160502005906/en/Fitch-NewFilings-Propel-US-Energy-HY-Default-Rate-to-Record-13)
- Fitch: high-yield energy defaulted at just over 5%/yr on average since 2001, "nearly 19%" in 2016 and 14% in 2020. Search-result summary. — [S&P Global Market Intelligence](https://www.spglobal.com/market-intelligence/en/news-insights/articles/2021/1/fitch-cuts-expected-default-rate-for-high-yield-energy-bonds-in-half-for-2021-62245538)
- JPMorgan estimate (Jan 2015): at $65 WTI and $2.50 gas, 20% of the high-yield E&P universe would default in 2016 and a further 15% in 2017; precedent 28% of HY energy defaulting in 1987. — [Pacific Income Advisers](https://www.pacificincome.com/wp-content/uploads/2015/10/High-Yield-Energy-Sector-1-15.pdf)
- EY50 property impairments, $bn: 2009 31.7; 2010 1.1; 2011 4.3; 2012 23.3; 2013 7.3; 2014 19.9; 2015 118.2 (141.8 in EY's 2016 press release, different sample); 2016 19.3; 2017 10.2; 2019 20.1; 2020 68.5 (2018 not found). — EY studies as above; [EY 2016 release](https://prnewswire.com/news-releases/transitioning-from-growth-to-value-amid-abundant-oil-ey-releases-9th-annual-us-oil-and-gas-reserves-study-300284370.html)
- Morgan Stanley estimate (c. 2020): since the late-2014 price collapse the E&P sector outspent cash flow by $41bn and impaired $211bn of assets; over the prior 10 years the S&P Oil & Gas E&P index returned -70% against +230% for the S&P 500. Search-result summary. — [Oil & Gas Investor](https://www.midstreambusiness.com/exclusives/how-make-eps-investable-again-189951)
- Energy high-yield bond spreads widened from 330bp (June 2014) to over 800bp (Feb 2015). — [BIS](https://www.bis.org/publ/qtrpdf/r_qt1503f.htm)

### Inferences
- Bankrupt E&P debt in 2015-2016 ($74.2bn) equals roughly 37% of the ~$199bn broad end-2014 upstream debt stock; 2015-2020 ($174.8bn) equals about 88% of it. The populations are not identical (Haynes Boone includes Canadian and private filers; debt was also raised after 2014), so this is an order-of-magnitude comparison only.
- Sum of EY50 after-tax results 2015-2020: about -$175bn, against about +$170bn for 2010-2014; the top-50 US upstream set roughly gave back its boom-era profits.

### Gaps
- Recovery rates / actual creditor losses in the bankruptcies were not researched; Haynes Boone reports debt at filing, not losses.
- No reliable aggregate figure for E&P equity market value destroyed (peak-to-trough market cap) was found; only index returns and single-company or mixed-sector anecdotes (e.g. 24 energy firms lost $263bn market value by Jan 2015, per [Fortune/FactSet](https://fortune.com/2015/01/09/energy-companies-market-value/), which is not E&P-only).
- Moody's default-rate series was not retrieved.

## Key question 5: US nominal GDP for scale

### Takeaway
US nominal GDP was $17.6trn in 2014; the broad E&P debt stock (~$199bn) was about 1.1% of GDP and peak-year sector revenue (~$195bn derived) also about 1.1% of GDP.

### Cited Findings
- Nominal GDP, $bn: 2008 14,769.9; 2009 14,478.1; 2010 15,049.0; 2011 15,599.7; 2012 16,254.0; 2013 16,880.7; 2014 17,608.1; 2015 18,295.0; 2016 18,804.9; 2017 19,612.1; 2018 20,656.5; 2019 21,540.0; 2020 21,375.3. — [BEA via FRED GDPA](https://fred.stlouisfed.org/data/GDPA.txt)

### Inferences
- S29 cumulative 2010-2014 capex ($412bn) is about 2.3% of one year's (2014) GDP; EY50 cumulative 2010-2014 capex (~$866bn) about 4.9%.

### Gaps
- None material; values are the current BEA vintage and differ slightly from figures published at the time.

## Data quality and error estimates

### Takeaway
Every CSV row carries `value_low`, `value_high` (approximate 90% plausible range) and `range_basis`. Sample-level accounting figures are tight (+/-2-4%); the uncertainty that matters is definitional (which companies count as "shale"), which moves the sector debt stock by a factor of about two and peak revenue by about 1.5x. Confidence grade: **debt = medium for the stock (low for annual gross issuance)**; **revenue = medium-high**.

### Cited Findings
- Headline ranges (central value, 90% plausible range, basis):

| Headline | Central | Low | High | Basis |
|---|---|---|---|---|
| Debt outstanding at end-2014 (cumulative debt) | $199bn (Capital IQ, US upstream ex-majors) | $115bn (S29 long-term debt) | $260bn (Bloomberg 57-company index $248.5bn plus allowance for private producers) | definitional / source spread |
| Debt outstanding at 2015 peak | ~$200bn (CGEP 63 firms) | $121bn (S29) | $250bn | definitional |
| Net new debt 2010-2014, broad universe | +$71bn (199 minus 128) | +$42bn (S29, 2011-2014) | +$115bn (Bloomberg index: 248.5 minus ~134) | source spread; derived |
| Cumulative capex 2010-2014 | $412bn (S29) | $400bn | $866bn (EY50, incl. majors, conventional, acquisitions) | definitional |
| Cumulative capex 2010-2016 | $513bn (S29) | $500bn | $1,069bn (EY50) | definitional |
| Cumulative free cash flow deficit, 2010 to 2018/20 | -$250bn (IEA) | -$158bn (IEEFA 30 firms) | -$300bn (Deloitte) | source spread |
| Peak-year (2014) revenue | $195bn (derived, all shale output) | $141bn (S29) | $218bn (EY50) | definitional |
| Trough-year (2016) revenue | $112bn (derived) | $66bn (S29) | $113bn (derived; EY50 $103bn) | definitional |
| Bankrupt E&P debt 2015-2021 | $176.9bn | $168bn | $191bn | judgement on court-filing tally |

  Sources for each row are the documents cited in the sections above ([Sightline/IEEFA](https://www.sightline.org/wp-content/uploads/2019/03/Q4-2018_More-Red-Flags-on-Fracking_March-2019.pdf), [Market Realist](https://marketrealist.com/2015/03/energy-companies-increased-debt), [CGEP](https://www.energypolicy.columbia.edu/?p=13007), EY studies, [OGJ/IEA](https://www.ogj.com/general-interest/companies/article/17297240/iea-global-energy-investment-decline-for-third-straight-year), [JPT/Deloitte](https://jpt.spe.org/are-half-companies-shale-really-superfluous), [Haynes Boone](https://www.haynesboone.com/getcontentasset/c2982c72-433a-4db2-80d1-752406f53062/141d77fc-2e06-49eb-b14c-2ff58f5ce730/oil_patch_bankruptcy_monitor.pdf?language=en-US)).
- Documented source-to-source spreads used to set ranges: EY 2013 revenue 194.5 vs 199.0 and 2013 capex 148.0 vs 173.5 between editions; EY 2015 impairments 118.2 vs 141.8; IEEFA cumulative 2010-2019 deficit -189 (34 firms) vs -158 (30 firms); Haynes Boone 2018 count 28 vs 29 and 2020 count 46 vs 45; EIA tight oil 4.63 vs 4.9 mb/d for 2015 across vintages. — sources as cited in sections 2-4

### Inferences
Per-metric error assessment (my judgement unless a spread is cited above):

- **debt_outstanding** — Main errors: company universe (29 survivors vs ~60 rated independents vs all producers incl. private/PE-backed); long-term debt only in S29 (excludes current maturities, some revolver draws, leases, preferred); Canadian firms inside the Bloomberg and CGEP sets; survivorship (bankrupt firms' debt vanishes). Direction of bias: S29 understates sector debt, probably by 40-55% at the 2014-15 peak; broad figures may slightly overstate *shale* debt because they include conventional and offshore independents. Range for sector stock at peak: $115-260bn. Grade: **medium**.
- **debt_raised** — Main errors: only net stock changes (S29) or fragmentary gross issuance are available; gross figures count refinancing as new debt (overstates), net figures miss debt written off in bankruptcy and all bank/RBL and private credit (understates); HY energy averages include services and midstream. Direction: ambiguous; annual values should be treated as +/-40%. Grade: **low**.
- **equity_raised** — S29 is net of buybacks (understates gross); PLS excludes at-the-market programs and private equity (understates); 2015-16 are the only years with independent corroboration (S29 net 10.5/21.5 vs PLS gross 18.8/31.7). Grade: **low-medium**.
- **total_capital_raised** — inherits both of the above; PLS "all oil & gas" rows are 3-4x too broad for a shale ratio and are included only as an upper envelope. Grade: **low**.
- **capex** — Sample totals exact (+/-2%). Sector-level error is definitional: S29 excludes bankrupt and private firms and majors' shale spending (understates shale capex, perhaps by 30-50%); EY50 includes conventional/offshore and property acquisitions (overstates, and acquisition treatment shifts single years by up to 17% between editions). Range for cumulative 2010-2014: $400-866bn; best single estimate for shale-specific investment is not available from these sources. Grade: **medium**.
- **revenue** — S29 exact for the sample but contaminated by downstream/international revenue in 2010-2013 (overstates by perhaps 20-45% in 2010-11); EY50 exact but includes conventional and majors (overstates shale); derived ALL series uses benchmark prices (overstates realised wellhead value by roughly 5-20%) but omits NGLs (understates) and depends on EIA play classification (+/-7%). The three independent measures bracket 2014 at $141-218bn and agree on the shape (peak 2014, -40% to -45% in 2015, trough 2016). Grade: **medium-high**.
- **net_income / impairments** — exact per sample; non-cash impairments dominate 2015 and 2020 and vary by sample (+/-20% in 2015).
- **free cash flow** — exact per sample; sector totals are consultancy estimates with undisclosed universes; range -$158bn to -$300bn.
- **bankruptcy debt** — exact court-filing tally; small upward bias possible from Canadian cases, small downward bias from untracked small filings; +/-5-8%. Grade: **high**.
- **nominal_gdp, prices, production volumes** — official statistics; +/-1%, +/-0.5%, +/-6-7% respectively. Grade: **high**.
- **Ratios** — for same-sample ratios (S29 debt/revenue) numerator and denominator errors are small and correlated, so 2014-2018 ratios are good to roughly +/-10%; 2010-2013 ratios are biased low because revenue is inflated. Cross-universe ratios (broad debt / derived sector value) should carry roughly -45%/+35% uncertainty.

### Gaps
- Ranges are approximate 90% plausible intervals set by judgement or by the spread between two or three sources; none is a statistically estimated confidence interval, and no source publishes a stated error.
- The upper bound for sector debt in 2019 ($200bn) is judgement only; no broad-universe 2019 debt figure was found.
- Figures marked "search-result summary" in the CSV `quality_note` (IEEFA 2019-2020, EY 2018, Fitch 2016/2020 annual rates) were not verified against the original documents because the pages blocked automated access.
