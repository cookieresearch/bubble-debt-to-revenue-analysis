# AI / data center buildout 2023-2026: debt created vs revenue created

Research date: 19 December 2026. All amounts nominal USD billions unless stated. Companion dataset: `data.csv` (214 rows; every row carries value_low / value_high / range_basis).

**What was read first-hand and what was not**

- Fed FSR Nov 2026, Box 2.2 "Leverage in the Data Center Buildout": raw HTML downloaded and read in full, including the accessible-version data for Figures A, B and C. Figure A has no data table, only a prose chart description with "about" values; Figures B and C have exact tables.
- Menlo 2026, 2025 and 2024 reports: fetched from menlovc.com and read through a fetch tool that returns a model-written extraction, not the raw page. Numbers below are as extracted; I did not see the charts themselves.
- IMF GFSR Oct 2026 Chapter 1 and Background Analysis 1.1: PDFs downloaded and text-extracted locally (first-hand; chart values not machine-readable).
- Bank of England FPC Record of 25 Sep 2026: PDF downloaded and read first-hand. The BoE November 2026 FSR itself was NOT read (only press coverage).
- Alphabet Q3 2026 earnings release on sec.gov: read via fetch tool (primary).
- Epoch AI, UBS AM, FactSet, Fortune, Reuters (via The Star), FRED GDPA, Nvidia FY2024 release: read via fetch tool.
- Everything marked "search-result summary only" in data.csv (Axios, Bloomberg, Crunchbase, Dealroom, GeekWire, CoreWeave trackers, OpenAI leaked financials, Q3 2026 capex for Amazon/Microsoft/Meta, Nvidia FY2026/Q3 FY2027, McKinsey, Bain, Sequoia, JPMorgan) was seen only as a search-engine summary; the page itself was not opened or returned HTTP 403. Treat those as lower confidence.

---

## 1. Debt raised per year 2022-2026, by channel and issuer type

### Takeaway
The Fed (using BofA/Bloomberg data) counts advanced-computing debt issuance of about $130bn in 2023, $200bn in 2024, $410bn in 2025 and more than $680bn in January-October 2026, with more than $1.1tn of public debt outstanding; this excludes most private credit. Other trackers using narrower definitions are 30-50% lower (Morgan Stanley: ~$450bn to early September 2026 and under $225bn for 2025).

### Cited Findings

**Fed FSR Box 2.2 (published 13 Nov 2026)**
- "Advanced computing-related debt issuance rose to more than $680 billion by October 2026, about a fivefold increase from $130 billion in all of 2023." — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Figure A annual totals (approximate, from the Fed's chart description): 2022 ~25 (data start November 2022), 2023 ~130, 2024 ~200, 2025 ~410, 2026 (to October) ~680. — [Fed accessible Fig A](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a)
- Figure A by channel:

| Channel | 2023 | 2024 | 2025 | 2026 (Jan-Oct) |
|---|---|---|---|---|
| Investment-grade corporate bonds | largest segment | ~100 | ~180 | ~285 |
| Securitization | ~15 | n/s | ~60 | ~65 |
| Corporate loans | n/s | n/s | ~50 | ~110 |
| Non-USD corporate | n/s | n/s | ~50 | ~115 |
| High-yield corporate bonds | n/s | n/s | n/s | ~25 |
| Other corporate (not rated) | n/s | n/s | n/s | ~30 |
| High-yield project finance | - | - | "noticeable" | ~50 |
| Investment-grade project finance | - | - | "noticeable" | ~50 |
| Total | ~130 | ~200 | ~410 | ~680 |

  n/s = not stated in the description. The 2026 channel values as described sum to ~730, not ~680 (rounding in the Fed's prose). — [Fed accessible Fig A](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a)
- Fed channel names differ from the brief: the box has no separate "leveraged loans", "ABS" or "CMBS" lines; it uses "corporate loans" and "securitization". Private credit is discussed but not quantified. — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Scope caveat (Fed footnote 2): the estimate "includes public deal issuance and trackable private securities" (Rule 144A); "the data in this analysis do not capture all of these private deals. Private placements issued under section 4(a)(2) are excluded." Source: Bank of America Global Research; Bloomberg. — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Advanced-computing borrowing rose from "less than 6 percent" of nonfinancial IG corporate issuance in 2023 to "about 31 percent" in 2026. — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- "Outstanding public debt related to advanced computing is estimated at more than $1.1 trillion as of October 2026. Sizable transactions also occur in the private credit market, making the exact magnitude ... more difficult to measure." — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Largest US bank holding companies have "close to $1 trillion of exposure to large technology firms, data center developers, advanced computing-related SPEs and private credit vehicles, and utility companies." — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Figure B (five hyperscalers, cumulative since 2020:Q1, % of GDP): cumulative debt issuance 0.75 (2022:Q4), 0.97 (2023:Q4), 0.49 (2024:Q4), 1.51 (2025:Q4), 3.44 (2026:Q2); cumulative capex 5.66, 7.50, 10.26, 14.92, 18.58. The Fed says hyperscalers' cash flows "reduced their need to issue debt ... at least until this year." — [Fed accessible Fig B](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-b)

**Cross-checks from other institutions**
- Morgan Stanley: global AI-related debt issuance "around $450 billion" as of early September 2026, "more than double the total issuance in all of 2025." JP Morgan: AI capex financed by debt ~$4.1tn over 2026-2030. Hyperscalers were 47% of GBP corporate bond issuance in 2026 to date. — [BoE FPC Record, 25 Sep 2026](https://www.bankofengland.co.uk/-/media/boe/files/financial-policy-committee-record/2026/fpc-summary-and-record-september-2026.pdf)
- BoE Nov 2026 FSR (via press): hyperscaler AI-related bond issuance to exceed $305bn in 2026, about 8% of global IG issuance; JPMorgan expects $450bn of IG AI debt in 2027 after $368bn in 2026. — [The Next Web, 26 Nov 2026](https://thenextweb.com/news/ai-financing-bank-of-england-financial-stability-hyperscaler-bonds)
- IMF: hyperscalers' share of global IG corporate bond issuance rose to almost 10% in 2026 to date from 0.5% in 2024; their share of the US IG index par outstanding rose over 3 points in a year to close to 5%; interest expense of the five hyperscalers was nearly $6bn in Q2 2026, more than double a year earlier. — [IMF GFSR Oct 2026, Background Analysis 1.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/backgroundanalysis11.pdf)
- UBS AM: hyperscaler net IG issuance $40bn (2022), $130bn (2025), ~$274bn (2026 to August); reported hyperscaler debt ~$808bn. — [UBS AM, 29 Sep 2026](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)
- Reuters: the five hyperscalers issued $121bn of US corporate bonds in 2025 versus an average $28bn a year in 2020-2024 (search summary only). — [Reuters via Yahoo](https://finance.yahoo.com/news/ai-hyperscalers-drive-higher-us-225314460.html)
- FactSet: five hyperscalers' incremental debt as a share of capex rose from 9% in FY24 to 32% in the twelve months before June 2026; aggregate total debt ~$700bn; Oracle raised $43bn of debt in FY26. — [FactSet Insight, 23 Jul 2026](https://insight.factset.com/hyperscalers-tap-external-financing-as-ai-capex-outruns-cash-flow)
- Alphabet long-term debt: $46.5bn (31 Dec 2025) to $125.1bn (30 Sep 2026). — [Alphabet Q3 2026 release](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm)
- Individual 2025-2026 deals reported (search summary only): Meta $30bn (Oct 2025); Oracle $18bn (Sep 2025) and $25bn (Feb 2026); Amazon $15bn (Nov 2025), ~$37bn and $25bn (2026); Microsoft $25bn (first US bond since 2017); Alphabet ~$32bn incl. a 100-year sterling bond. — [Reuters factbox via Yahoo](https://finance.yahoo.com/news/factbox-tech-companies-tap-debt-225411778.html)

**Neoclouds and AI labs**
- CoreWeave: principal $47.5bn at 30 Sep 2026, of which GPU-backed delayed-draw term loans $17.6bn (tracker citing 10-Q); $35bn at 30 Jun 2026 per another source; $8.5bn GPU-backed loan tied to a Meta contract in March 2026. Sources conflict on earlier balances. — [FourWeekMBA tracker](https://fourweekmba.com/ai-data-center-debt-tracker/); [Capacity](https://capacityglobal.com/news/coreweaves-debt-hits-35bn/); [Bloomberg, 31 Mar 2026](https://www.bloomberg.com/news/articles/2026-03-31/coreweave-crwv-raises-8-5-billion-gpu-loan-backed-by-meta-deal)
- Anthropic: ~$35bn Apollo/Blackstone private-credit package (June 2026) via an SPV that buys ~1m Google TPUs and leases them to Anthropic; Broadcom backs the senior notes, Google backstops site leases. — [UBS AM, 29 Sep 2026](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)
- IMF: 14 publicly disclosed "circular financing" deals since 2023 total ~$300bn equity plus ~$650bn debt in exchange for ~$1.4tn of future revenue commitments; ~$320bn of the debt sits with investees, "including debt backed by investor guarantees, contingent financing, and other off-balance-sheet debt." — [IMF GFSR Oct 2026 Ch. 1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf)

### Inferences
- The Fed/BofA series is the broadest public count and is the best "debt raised" numerator, but it is gross issuance (includes refinancing) and is not limited to US issuers (it has a non-USD bucket: ~17% of 2026).
- Fed 2025 (~410) is nearly double Morgan Stanley's implied 2025 figure (<225). The gap is definitional (BofA counts loans, non-USD, securitization and unrated debt for a wide set of "advanced computing" issuers). Use 200-490 as the 2025 range.
- Cumulative Fed Fig A issuance Nov 2022-Oct 2026 = ~1,445 gross, versus ">1,100" outstanding; the two are consistent if ~25% was refinancing/short-dated or if the outstanding figure covers a narrower set.
- Reading Fed Fig B: the five hyperscalers' cumulative net debt issuance was flat-to-down through 2024 and then rose by ~1.0 point of GDP in 2025 and ~1.9 points in the first half of 2026. The debt-financed phase of the hyperscaler buildout therefore starts in 2025, two years after the capex ramp.

### Gaps
- No source gives issuance split by issuer type (hyperscaler / neocloud / lab / developer) on a consistent basis for each year. The split above is assembled from deal reports.
- The Fed's Figure A has no numeric table; values are approximate readings. 2022 is only two months.
- Private credit and Section 4(a)(2) placements are not measured by anyone on an annual basis; only forecasts exist (Morgan Stanley: $700-800bn through 2028).
- I found no reliable figures for OpenAI borrowing, xAI's total debt, or Stargate/Crusoe (Abilene) financing. The "$20bn xAI/Valor GPU SPV" was not confirmed in anything I read.
- The Axios/S&P figure ($326bn of stock plus bonds for five hyperscalers in 2026 to late October) could not be opened and looks inconsistent with bond-only figures elsewhere.

---

## 2. Off-balance-sheet debt and commitments (separate line)

### Takeaway
Off-balance-sheet obligations are now several times on-balance-sheet debt: for seven large firms the Fed shows $879bn of debt against $1,019bn of not-yet-commenced leases and $2,068bn of guarantees and contract commitments at mid-2026, up from $58bn and $173bn in 2022. These are undiscounted commitments, not debt, and they overlap heavily with debt raised by developers, SPVs and neoclouds.

### Cited Findings

**On-balance-sheet vs off-balance-sheet, stock, seven firms (Alphabet, Amazon, Meta, Microsoft, Oracle, Broadcom, Nvidia)** — [Fed accessible Fig C](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-c)

| End of | On-balance-sheet debt | OBS: leases yet to start | OBS: guarantees and contract commitments | OBS total | Combined |
|---|---|---|---|---|---|
| 2020 | 346.0 | 46.9 | 79.6 | 126.5 | 472.5 |
| 2021 | 392.8 | 54.6 | 138.5 | 193.1 | 585.9 |
| 2022 | 447.4 | 58.0 | 172.6 | 230.6 | 678.0 |
| 2023 | 516.7 | 92.8 | 217.4 | 310.2 | 826.9 |
| 2024 | 501.7 | 231.1 | 305.5 | 536.6 | 1,038.3 |
| 2025 | 663.1 | 534.1 | 637.4 | 1,171.5 | 1,834.6 |
| 2026:Q2 | 879.3 | 1,019.2 | 2,067.8 | 3,087.1 | 3,966.3 |
| Change 2022 to 2026:Q2 | +431.9 | +961.3 | +1,895.2 | +2,856.5 | +3,288.3 |

  "OBS total", "Combined" and the change row are my sums of the Fed's three series.

**Market-wide view (all issuers), on- vs off-balance-sheet-type financing**

| Item | Basis | Amount | Range | Source |
|---|---|---|---|---|
| Public + 144A advanced-computing debt issued Nov 2022-Oct 2026 (gross) | flow, cumulative | ~1,445 | 1,000-1,750 | [Fed Fig A](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a) |
| Public advanced-computing debt outstanding, Oct 2026 | stock | >1,100 | 900-1,600 | [Fed Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0) |
| of which project finance + securitization issued in 2026 (SPV-type, inside Fig A) | flow | ~165 | 140-200 | [Fed Fig A](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a) |
| Debt in 14 "circular" deals taken on by investees incl. guaranteed/contingent/OBS debt (announced, since 2023) | cumulative | ~320 (of 650) | 150-400 | [IMF GFSR Ch. 1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf) |
| Leases not yet commenced, big-tech (undiscounted) | stock, mid-2026 | 1,019-1,250 | 950-1,300 | Fed; [Reuters](https://www.thestar.com.my/tech/tech-news/2026/08/05/ai-data-centre-race-builds-1-trillion-lease-burden-for-big-tech); [UBS](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html) |
| Guarantees, take-or-pay and purchase commitments, big-tech (undiscounted) | stock, mid-2026 | ~2,068 | 1,700-2,400 | Fed; UBS |
| Combined big-tech debt + OBS obligations | stock, mid-2026 | ~3,966 | 3,500-4,600 | Fed; UBS (3,500 net of cash); BoE (~4,000) |

**What the Fed box includes and excludes**
- Figure A includes: public bonds, Rule 144A placements, corporate loans, securitization, project finance, non-USD issuance. Because project finance and securitization are in Figure A, part of what is economically "off-balance-sheet" for the sponsor (SPV debt) is already inside the Fed's issuance total. — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Figure A excludes: Section 4(a)(2) private placements, and private deals it cannot track; direct private-credit loans are described as "sizable" but unmeasured. — same source
- Figure C covers only seven firms and reports leases and guarantees undiscounted: they "are generally not discounted and therefore are not directly comparable with on-balance-sheet debt" (footnote 5). It does not cover OpenAI, Anthropic, xAI, neoclouds or developers. — same source
- The Fed's description of the mechanism: hyperscaler leases "are then used by the third-party developers to secure financing for the data center's construction"; GPU makers "often provide a guaranteed residual value of the GPU collateral"; equity stakes on top create "a 'circular financing' dynamic"; the firms' "economic exposure ... may be substantially larger than suggested by their on-balance-sheet liabilities." — same source

**(1) SPV / JV / developer financings**
- Meta Hyperion: JV with Blue Owl funds (80%) and Meta (20%); ~$27bn total development cost; Blue Owl funds contributed ~$7bn cash, Meta received ~$3bn distribution; Meta gives a residual value guarantee for the first 16 years; leases have a 4-year initial term. — [Meta release, 17 Oct 2025](https://about.fb.com/news/2025/10/meta-blue-owl-capital-develop-hyperion-data-center/)
- Press describes the same deal as ~$27bn of debt plus ~$2.5bn equity, structured to keep debt off Meta's balance sheet. — [The Register, 17 Oct 2025](https://www.theregister.com/2025/10/17/meta_blue_owl_hyperion/)
- Meta's RVG has an aggregate threshold of $28bn, deemed "not probable", so no liability is recorded. — [Fortune, 25 Feb 2026](https://fortune.com/2026/02/25/hyperscaler-risk-off-balance-sheet-662-billion-data-center-commitments-meta-amazon-microsoft-oracle-alphabet/)
- Oracle/Stargate developer debt: JPMorgan and MUFG led ~$38bn of loans ($23.25bn Texas, $14.75bn Wisconsin) to Vantage Data Centers sites leased to Oracle; almost fully syndicated by April 2026, reportedly partly at a discount (search summary only). — [Bloomberg, 4 Sep 2025](https://www.bloomberg.com/news/articles/2025-09-04/banks-ready-38-billion-of-debt-for-data-centers-tied-to-oracle)
- Anthropic chip SPV ~$35bn (June 2026), see section 1. — [UBS AM](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)

**(2) Private credit**
- Morgan Stanley: ~$700bn of data centre capex in 2026-2028 to be financed by private credit. — [BoE FPC Record, Sep 2026](https://www.bankofengland.co.uk/-/media/boe/files/financial-policy-committee-record/2026/fpc-summary-and-record-september-2026.pdf)
- Morgan Stanley (2025): $1.5tn financing gap through 2028, ~$800bn of it private credit. — [Morgan Stanley podcast, 6 Aug 2025](https://www.morganstanley.com/insights/podcasts/thoughts-on-the-market/credit-markets-ai-financing-gap-vishy-tirupattur-vishwas-patkar)

**(3) Leases not yet commenced (undiscounted)**
- As of early August 2026: Microsoft $329.1bn, Meta $279.0bn (plus $68bn signed in July), Oracle $260bn, Amazon $137.2bn (includes non-data-center leases), Alphabet $85.2bn; total ~$1.09tn (~$1.16tn with Meta's July deals) versus ~$285bn of recognised lease liabilities. — [Reuters via The Star, 5 Aug 2026](https://www.thestar.com.my/tech/tech-news/2026/08/05/ai-data-centre-race-builds-1-trillion-lease-burden-for-big-tech)
- End-2025 (Moody's): $969bn total undiscounted lease commitments for the five, of which $662bn not yet commenced (113% of adjusted debt). Alphabet's not-yet-commenced leases were $42.6bn in Q3 2025, up from $23.9bn in Q2 2025. — [Fortune, 25 Feb 2026](https://fortune.com/2026/02/25/hyperscaler-risk-off-balance-sheet-662-billion-data-center-commitments-meta-amazon-microsoft-oracle-alphabet/)
- UBS (Aug 2026): leases not commenced ~$1.25tn; service commitments ~$1.63tn; production commitments ~$374bn; backstops and guarantees ~$86bn; total adjusted obligations ~$3.5tn after deducting ~$620bn cash. — [UBS AM](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)
- S&P includes Oracle's $260bn of uncommenced leases in adjusted debt. — [Reuters via The Star](https://www.thestar.com.my/tech/tech-news/2026/08/05/ai-data-centre-race-builds-1-trillion-lease-burden-for-big-tech)

**(4) GPU-backed loans**
- CoreWeave GPU-backed DDTLs $17.6bn at 30 Sep 2026; $8.5bn, $3.1bn and $2.6bn facilities in 2026. — [FourWeekMBA tracker](https://fourweekmba.com/ai-data-center-debt-tracker/)

**(5) Purchase / compute commitments (commitments, not debt)**
- OpenAI: commitments "near USD 1.4tn" (figure originates from Sam Altman); includes Oracle ~$300bn over five years and AWS $38bn over seven years. Independent tallies give ~$1.0-1.15tn. — [HPCwire, 6 Nov 2025](https://www.hpcwire.com/bigdatawire/2025/11/06/inside-openais-38b-aws-deal-and-the-race-to-own-ai-infrastructure/); [Tunguz](https://tomtunguz.com/openai-hardware-spending-2025-2035/)
- Anthropic: $518bn of future cloud, computing and infrastructure commitments per its prospectus. — [Fortune, 29 Sep 2026](https://fortune.com/2026/09/29/anthropic-leaked-ipo-prospectus-losses-growth-ai-end-humanity/)
- Mirror image on suppliers' books: Oracle RPO $638bn (from $138bn a year earlier). — [UBS AM](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)

### Inferences
- **Double counting.** One economic chain is counted up to four times: (a) OpenAI's ~$300bn commitment to Oracle; (b) Oracle's RPO; (c) Oracle's ~$260bn of not-yet-commenced leases to Vantage and others; (d) the ~$38bn of bank loans Vantage raised against those leases. Only (d) is debt. Similarly the Anthropic chip SPV's ~$35bn of debt is supported by Broadcom guarantees (inside "guarantees") and by Anthropic's $518bn of commitments. Never add Fed Fig A issuance to Fig C leases/guarantees as if both were debt.
- A defensible "debt-like" off-balance-sheet number is much smaller than $3.1tn. Discounting 15-19 year leases at ~5-6% removes roughly 40-50% of the undiscounted value, and take-or-pay/purchase commitments are expenses matched to future revenue rather than borrowing. The debt actually raised off sponsors' balance sheets that I can name is ~$150-400bn (IMF: ~$320bn announced).
- For cross-bubble comparison, use three tiers: Tier 1 market debt (Fed Fig A: ~1.1-1.45tn); Tier 2 adds unmeasured private credit and SPV loans (+0.15-0.4tn); Tier 3 adds undiscounted leases and commitments (~+3.1tn, upper bound, not debt).

### Gaps
- No year-by-year series exists for SPV debt, private credit or GPU-backed loans; only the Fed's seven-firm lease and commitment stocks are annual.
- Company-level lease figures come from Reuters, not from the 10-Q/10-K filings themselves, which I did not open. Later figures (Oracle $288bn, Meta $355.7bn at 30 Sep 2026) appear in aggregator sites only.
- Stargate/Crusoe Abilene, Related Digital Michigan, Lambda and xAI/Valor GPU financing: no reliable figures found.
- Fed Fig C does not separate AI-related purchase commitments from ordinary supply commitments at Nvidia and Broadcom.

---

## 3. Capex per year 2022-2026 and how it was funded

### Takeaway
Capex of the five hyperscalers was ~$162bn in 2022 and 2023, $260bn in 2024, $448bn in 2025 and is guided to roughly $800bn in 2026 (range 690-940), about 2.5% of US GDP. Until 2024 it was funded from operating cash flow; in 2026 capex is roughly 100% of operating cash flow and debt plus new equity fund the gap.

### Cited Findings
- Five-hyperscaler capex (cash PP&E plus finance-lease additions), from SEC filings: — [Epoch AI, 26 Feb 2026](https://epoch.ai/data-insights/hyperscaler-capex-trend)

| | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| Microsoft | 27.8 | 40.6 | 74.5 | 108.3 |
| Amazon | 64.3 | 53.4 | 83.9 | 134.7 |
| Alphabet | 31.5 | 32.3 | 52.8 | 93.1 |
| Meta | 32.0 | 28.1 | 38.5 | 72.5 |
| Oracle | 6.7 | 6.9 | 10.7 | 39.6 |
| Total | 162.3 | 161.3 | 260.4 | 448.2 |
| % of US GDP | 0.62 | 0.58 | 0.89 | 1.45 |

- Four hyperscalers excluding Oracle: $251bn (2024), $416bn (2025); Microsoft's 2025 figure is $118bn including ~$29bn of finance leases. — [Platformonomics, 25 Feb 2026](https://platformonomics.com/?p=34926)
- 2026: five hyperscalers' calendar-2026 guidance "close to $800bn" including finance leases and customer prepayments; FY26 aggregate >$690bn; compute is ~60% of capex versus ~43% in 2022. — [FactSet Insight, 23 Jul 2026](https://insight.factset.com/hyperscalers-tap-external-financing-as-ai-capex-outruns-cash-flow)
- 2026 after Q3 results (aggregator, not verified): Amazon ~$220bn, Alphabet $195-205bn, Microsoft ~$170bn, Meta $135-145bn, total ~$730bn for four; Q3 2026 alone $208.7bn. — [valueaddvc](https://valueaddvc.com/blog/big-tech-ai-capex-in-2025-microsoft-google-meta-amazon-and-the-spending-race); [averin.com](https://averin.com/en/journal/ruslan-averin-big-tech-q3-2026-earnings-ai-capex-stress-test-microsoft-alphabet-meta-amazon-apple)
- Alphabet (primary): capex $51.4bn in Q3 2026 and $132.0bn in nine months; operating cash flow $127.1bn in nine months; Q3 free cash flow -$9.1bn; common stock issuance proceeds $42.9bn and mandatory convertible preferred $19.1bn in nine months. — [Alphabet Q3 2026 release](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm)
- IMF: hyperscaler capex projected to grow ~20% to ~$1tn in 2027; "dwindling free cash flow has pushed hyperscalers to rely increasingly on debt financing"; Alphabet priced an ~$85bn equity raise in June 2026 and Oracle plans $45-50bn of 2026 gross proceeds, about half equity; US net equity issuance expected to turn positive in 2026 for the first time since 2021. — [IMF GFSR Background Analysis 1.1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/backgroundanalysis11.pdf)
- Bloomberg consensus (Aug 2026): hyperscaler capex ~$940bn in 2026 and $1.3tn in 2027; all-in data center cost ~$60m per MW. — [UBS AM](https://www.ubs.com/no/en/assetmanagement/insights/investment-outlook/the-red-thread/trt-end-year-2026/articles/webs-of-ai-debt.html)
- Goldman Sachs: hyperscaler capex ~100% of cash flow from operations in 2026 (search summary only). — [Yahoo Finance](https://finance.yahoo.com/sectors/technology/articles/goldman-sachs-spots-troubling-big-191300302.html)
- US nominal GDP: 26,059.7 (2022), 27,825.9 (2023), 29,381.0 (2024), 30,861.3 (2025). — [FRED GDPA](https://fred.stlouisfed.org/data/GDPA.txt)
- The Fed notes hyperscaler capex relative to GDP has tracked the 1995-2002 telecom cycle and "may surpass that of the 1990s telecom cycle relatively soon." — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)

### Inferences
- Cumulative five-hyperscaler capex 2023-2026 is about 1,670 (161 + 260 + 448 + ~800), range 1,490-1,830; including 2022, ~1,830.
- Funding mix by phase: 2022-2024 almost entirely internal cash flow (FactSet: debt 9% of capex in FY24; Fed Fig C: seven-firm debt fell in 2024). 2025: debt roughly 25-35% of capex (Fed Fig C debt +161 against capex 448; UBS net IG issuance 130). 2026: debt plus equity roughly 40-50% (first-half Fig C debt +216; Alphabet alone +79 debt and +62 equity in nine months).
- 2026 US GDP is not yet published; I assume ~32,400 (2025 +5%), giving capex of ~2.5% of GDP (range 2.1-2.9%).
- These capex figures are whole-company (Amazon logistics, offices) and global, so they overstate AI-specific and US-located capex; they also omit neoclouds, developers, AI labs, sovereign and Chinese spending, so they understate the total buildout. The two biases roughly offset.

### Gaps
- No verified full-year 2026 capex; Q3 2026 figures for Amazon, Microsoft and Meta come from aggregator sites only.
- No source gave a clean "AI share" of hyperscaler capex or a US-versus-rest-of-world split.
- Broader (non-hyperscaler) AI data center capex per year: only forecasts found.

---

## 4. Revenue per year 2022-2026 under five definitions

### Takeaway
End-demand AI revenue in late 2026 is roughly $120-230bn annualised on Menlo's enterprise definition ($176.8bn), up from $33bn in 2025 and $1.7bn in 2023; calendar-year 2026 revenue is lower than the run-rate. Nvidia's data center revenue (~$430bn annualised) is larger than all end-demand measures combined, because it is someone else's capex.

### Cited Findings

**(i) Menlo enterprise generative-AI spend**
- 2026 edition (3 Nov 2026): deployment spend "$1.7B in 2023", "$8.5B in 2024 (5.0x)", "$33B in 2025 (3.9x)", "By September 2026, spending reached $176.8B, up 5.4x." Split: infrastructure $99.5bn, applications $77.3bn (coding $34.0bn, enterprise chatbots $25.0bn, other horizontal $8.8bn, vertical $10.1bn). Separately, $102.5bn spent on building models (training compute $87.2bn, data/services $15.3bn). Anthropic, OpenAI and Google take $122.7bn (69% of deployment). Methodology: ~400 US enterprise decision-makers, 8-26 Sep 2026, bottoms-up sizing, "revenue is shown as annualized run rate." No numeric forecasts. — [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- The 2026 edition gives no separate "foundation models/APIs" dollar line; model inference is inside "infrastructure". — [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- AI deployment spend "now equals more than 30% of public cloud revenue, up from just 6% a year ago"; Anthropic and OpenAI are 25%+ of AWS, Azure and Google Cloud revenue. — [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 2025 edition (9 Dec 2025): $37bn in 2025 (applications $19bn; infrastructure $18bn = model APIs $12.5bn, training infrastructure $4.0bn, AI infrastructure $1.5bn); 2024 restated to $11.5bn and 2023 to $1.7bn, "excludes inference". 495 respondents. — [Menlo 2025](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/)
- 2024 edition (20 Nov 2024): $13.8bn in 2024 and $2.3bn in 2023; applications $4.6bn, foundation models $3.5bn; excludes chips and cloud compute. 600 respondents. — [Menlo 2024](https://menlovc.com/2024-the-state-of-generative-ai-in-the-enterprise/)

**(ii) AI model companies**
- OpenAI calendar revenue: $28m (2022); $3.7bn (2024); $13.07bn (2025); operating loss $8.78bn (2024) and $20.92bn (2025) (leaked statements via press; search summary only). — [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number); [Bloomberg Law/FT](https://news.bloomberglaw.com/ip-law/openais-losses-soar-eightfold-after-costs-hit-34-billion-ft)
- OpenAI run-rate: ~$13bn (Aug 2025), "over $40 billion" (Aug 2026), "nears $70B" (late Sep 2026, Axios; other reports ~$50bn on a net basis). Internal projection: ~$35bn revenue in 2026, ~$105bn in 2027; ~$45bn cash burn in 2026. — [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number); [Axios](https://axios.com/2026/09/29/scoop-openais-annual-recurring-revenue-nears-70b); [The Next Web](https://thenextweb.com/news/openai-cash-burn-45-billion-2026-the-information)
- Anthropic calendar revenue: ~$4.6bn in 2025 (+1,088%, implying ~$0.39bn in 2024); operating loss $8.06bn (2025), $2.98bn (2024); compute and infrastructure cost $7.33bn in 2025. — [Fortune, 29 Sep 2026](https://fortune.com/2026/09/29/anthropic-leaked-ipo-prospectus-losses-growth-ai-end-humanity/)
- Anthropic 2026: $16.3bn revenue in the first half (secondary reading of the S-1); run-rate ~$9bn at end-2025 and ~$65bn at end-July 2026. — [HackerNoon](https://hackernoon.com/anthropics-s-1-shows-$163b-in-half-year-revenue-a-900percent-nrr-and-an-$807b-loss-that-mostly-isnt); [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number)
- Combined OpenAI + Anthropic run-rate: $2.1bn (start 2024), $6.5bn (start 2025), $30bn (start 2026), $105bn (Aug 2026). OpenAI books only its share of cloud-partner sales; Anthropic books the gross amount. — [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number)

**(iii) Hyperscaler-disclosed AI revenue**
- Microsoft AI business run-rate: $13bn (Jan 2025), $37bn (quarter to 31 Mar 2026, +123%); commercial RPO $627bn, a significant part tied to OpenAI (search summary only). — [GeekWire](https://geekwire.com/2026/microsoft-tops-wall-street-expectations-reports-accelerating-azure-growth-and-37b-ai-run-rate)
- Google Cloud revenue $30.7bn in Q3 2026, +103% y/y (all cloud, not only AI). — [Alphabet Q3 2026 release](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm)

**(iv) Nvidia data center revenue (supplier revenue = customers' capex; keep separate)**
- FY2024 (to Jan 2024) $47.5bn, +217% (implies ~$15.0bn in FY2023). — [Nvidia Q4 FY2024](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2024)
- FY2026 (to Jan 2026) $193.7bn, +68% (implies ~$115.3bn in FY2025); Q3 FY2027 (to Oct 2026) $107.6bn in one quarter, +110% (search summary only). — [Nvidia Q4 FY2026](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026); [StreetInsider](https://www.streetinsider.com/dr/news.php?gfv=1&id=27363954)

**(v) Consumer and all-in estimates**
- Exponential View: generative-AI market ~$175bn annualised as of June 2026. — [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number)

**Revenue "required" benchmarks**
- Sequoia: "AI's $600B question" (2024). — [Sequoia](https://www.sequoiacap.com/article/ais-600b-question/)
- Bain: ~$2tn of annual AI revenue needed by 2030; likely ~$800bn short. — [Bloomberg, 23 Sep 2025](https://www.bloomberg.com/news/articles/2025-09-23/an-800-billion-revenue-shortfall-threatens-ai-future-bain-says)

### Inferences
- **Recommended revenue series for the ratio (Menlo deployment, annualised):** 2023 1.7 (1.5-2.5); 2024 8.5 (8-14); 2025 33 (28-40); 2026 176.8 (120-230). 2022 is effectively zero (OpenAI $0.03bn).
- **Double counting between layers.** Menlo applications ($77bn) pay model APIs (inside Menlo infrastructure, $99.5bn), which pay clouds (Microsoft "AI run-rate", Google Cloud), which pay Nvidia. Menlo's deployment total is designed to be additive across apps and infrastructure at the enterprise-buyer level, but lab revenue ($122.7bn) is a subset of it, hyperscaler AI revenue largely re-counts lab compute spend, and Menlo's $102.5bn "development" spend is labs' cost paid to clouds, funded mostly by investors. Do not add (i), (ii), (iii) and (iv).
- Menlo is enterprise-only. Adding consumer subscriptions (most of OpenAI's revenue) and non-US enterprise suggests all-in end-demand gen-AI revenue of perhaps $200-300bn annualised at end-2026; this is my judgement, not a sourced figure.
- Calendar-year 2026 revenue is well below September run-rates given 5x growth: a rough calendar-2026 equivalent of Menlo's series is ~$90-130bn (my estimate from 33 at end-2025 and 177 in September).

### Gaps
- No reliable aggregate estimate of consumer AI subscription revenue for any year was found. OpenAI's internal projection of 122m consumer subscribers in 2026 was the only data point.
- Menlo's geography (checked first-hand on the report page, 19 Dec 2026): the survey sample is US ("nearly 400 U.S. enterprise decision-makers"), but the dollar market size is not a scaled-up survey figure. The methodology says totals are "Menlo Ventures estimates built from a bottoms-up model informed by survey responses, public filings, and third-party reports." The page text never states "global" or "U.S." for the market size, but the vendor-level figures it is built from (e.g. $122.7bn for Anthropic, OpenAI and Google) are whole-company revenues, so the total is in effect a global figure. Treat the Menlo series as global enterprise spend, with a US survey used for shares and mix.
- No Menlo layer split for 2023-2024 on the 2026-edition basis.
- AWS and Google AI-specific revenue: not disclosed; the "$15bn Amazon AI run-rate" is from a search summary only.
- OpenAI and Anthropic figures come from leaked or draft filings via press, not from documents I opened.

---

## 5. Independent estimates and forecasts (2027-2030, all forecasts)

### Takeaway
Forecasts cluster at $3-7tn of cumulative data center capex by 2028-2030 with $1.5-4tn debt-financed; the "required revenue" benchmarks ($600bn, $2tn a year by 2030) are 3-10 times current end-demand revenue.

### Cited Findings
- JP Morgan: ~$4.1tn of AI capex financed through debt 2026-2030; Morgan Stanley: ~$700bn private credit 2026-2028. — [BoE FPC Record, Sep 2026](https://www.bankofengland.co.uk/-/media/boe/files/financial-policy-committee-record/2026/fpc-summary-and-record-september-2026.pdf)
- JPMorgan (Nov 2025): at least $5tn (up to $7tn) buildout; ~$1.5tn IG bonds over five years; $1.4tn residual gap (search summary only). — [Bloomberg](https://www.bloomberg.com/news/articles/2025-11-10/ai-s-5-trillion-data-center-boom-will-dip-into-every-debt-market-jpmorgan-says)
- Morgan Stanley (2025): $1.5tn financing gap through 2028; ~$2.9tn total capex in secondary coverage only. — [Morgan Stanley](https://www.morganstanley.com/insights/podcasts/thoughts-on-the-market/credit-markets-ai-financing-gap-vishy-tirupattur-vishwas-patkar)
- McKinsey: $6.7tn data center capex by 2030, $5.2tn AI-related; scenarios $3-8tn (search summary only). — [McKinsey](https://www.mckinsey.com/mgi/our-research/the-cost-of-compute-a-7-trillion-dollar-race-to-scale-data-centers)
- Moody's: six US hyperscalers' capex could approach $785bn in 2026; at least $3tn investment need over five years (search summary only). — [Insurance Journal](https://www.insurancejournal.com/news/national/2026/01/12/853930.htm)
- IMF: an AI investment unwind could cut global GDP by up to 0.4% and investment by 1.3% by 2028. — [IMF GFSR Ch. 1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf)
- BoE (via press): hyperscaler debt plus off-balance-sheet commitments "around $4tn"; financing "increasingly complex, circular and opaque." — [The Next Web, 26 Nov 2026](https://thenextweb.com/news/ai-financing-bank-of-england-financial-stability-hyperscaler-bonds)

### Inferences
- Independent totals for combined debt plus commitments agree closely: Fed 3,966 (7 firms, Q2), UBS 3,500 net / 4,150 gross (Aug), BoE ~4,000 (Nov).

### Gaps
- BIS and S&P estimates: nothing usable found. Goldman's $7.6tn (2026-2031) seen only on a low-quality site. BoE November FSR not read first-hand.

---

## 6. Ratios for the cross-bubble comparison

### Takeaway
On Menlo's revenue and the Fed's debt, annual debt raised fell from ~76x annual revenue in 2023 to ~4x in 2026, and cumulative market debt stands at roughly 6-8x annualised revenue (plausible range 4-15x); adding undiscounted off-balance-sheet obligations gives ~22x (15-38x).

### Cited Findings
- Inputs: Fed Fig A and Fig C; Menlo 2026; Epoch capex. — [Fed](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a); [Menlo](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/); [Epoch](https://epoch.ai/data-insights/hyperscaler-capex-trend)

### Inferences (all derived by me)

| Year | Debt raised (Fed A) | Capex (5 hyperscalers) | Revenue (Menlo, annualised) | Debt raised / revenue | Capex / revenue |
|---|---|---|---|---|---|
| 2022 | ~25 (Nov-Dec) | 162.3 | ~0 | n/m | n/m |
| 2023 | 130 | 161.3 | 1.7 | 76x (46-107) | 95x |
| 2024 | 200 | 260.4 | 8.5 | 24x (13-31) | 31x |
| 2025 | 410 | 448.2 | 33 | 12x (5-18) | 14x |
| 2026 | 680 (Jan-Oct) | ~800 (guidance) | 176.8 (Sep) | 3.8x (2.0-7.1) | 4.5x (3.0-7.8) |

| Cumulative ratio at end-2026 | Central | Range |
|---|---|---|
| Public debt outstanding (>1,100) / revenue 176.8 | 6.2x | 3.9-13x |
| Cumulative gross issuance (1,445) / revenue | 8.2x | 4.3-15x |
| Cumulative capex 2023-2026 (1,670) / revenue | 9.4x | 6.5-15x |
| Debt + undiscounted OBS (3,966, 7 firms) / revenue | 22x | 15-38x |
| Public debt outstanding / (deployment + development spend, 279) | 3.9x | 2.5-8x |

- Ranges combine the low/high of numerator and denominator (low numerator over high denominator, and the reverse), so they are wider than a formal 90% interval; treat them as outer bounds.
- The ratio is falling fast because revenue is growing ~5x a year while debt issuance grows ~1.7-2x. The level still depends heavily on the revenue definition: using OpenAI + Anthropic run-rate (~105-150) instead of Menlo raises every ratio by 20-70%; using calendar-2026 revenue (~90-130) roughly doubles the 2026 figures.

### Gaps
- Numerator and denominator are mismatched in scope (debt and capex are global and whole-company; Menlo revenue is enterprise and possibly US-weighted). No source provides a matched pair.

---

## 7. Has this analysis been done before?

### Takeaway
The closest published equivalents are the Fed's Figure B (hyperscaler capex and debt versus 1995-2002 telecom, scaled by GDP) and the "required revenue" exercises by Sequoia and Bain; I found no published year-by-year debt-to-revenue ratio compared across historical bubbles.

### Cited Findings
- Fed Fig B compares five hyperscalers' cumulative capex and debt issuance since 2020 with all telecom firms from 1995, as % of GDP: by year 6 Q2 hyperscaler cumulative capex is 18.6 versus telecom 18.5, but cumulative debt issuance is 3.4 versus telecom 7.6. — [Fed accessible Fig B](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-b)
- Sequoia's method: Nvidia run-rate revenue x2 (total data center cost) x2 (50% margin) = revenue required, compared with actual AI revenue. — [Sequoia](https://www.sequoiacap.com/article/ais-600b-question/)
- Bain compares capex-implied required revenue ($2tn by 2030) with projected revenue. — [Bloomberg](https://www.bloomberg.com/news/articles/2025-09-23/an-800-billion-revenue-shortfall-threatens-ai-future-bain-says)
- Menlo: "$1.70 of deployment AI revenue for every $1 going to training." — [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- IMF maps equity, debt and revenue commitments in circular deals ($300bn / $650bn / $1.4tn). — [IMF GFSR Ch. 1](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf)

### Inferences
- The Fed's telecom comparison is the key precedent: at the same point in the cycle, AI capex relative to GDP equals telecom's, but hyperscaler debt relative to GDP is under half of telecom's, before counting off-balance-sheet obligations.

### Gaps
- I did not run a dedicated literature search for cross-bubble debt/revenue studies (academic or sell-side); this section reflects only what surfaced during the main research.

---

## 8. Data quality and error estimates

### Takeaway
Debt figures: medium confidence for public-market debt, low for off-balance-sheet and private credit. Revenue figures: low-to-medium confidence, because the headline is a survey-based annualised run-rate that has been restated by 10-40% each year. Ratios should be quoted as ranges, not points.

### Cited Findings
- Fed's own caveats: 4(a)(2) deals excluded; not all private deals captured; private credit "more difficult to measure"; leases and guarantees undiscounted. — [Fed FSR Box 2.2](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-borrowing-by-businesses-and-households.htm#xbox2-2-leverageinthedatacenterbuild-c81740c0)
- Menlo restatements: 2024 spend published as $13.8bn (2024 ed.), $11.5bn (2025 ed.), $8.5bn (2026 ed.); 2025 as $37bn then $33bn; inference excluded in the 2025 edition and included in 2026. — [Menlo 2024](https://menlovc.com/2024-the-state-of-generative-ai-in-the-enterprise/); [Menlo 2025](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/); [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- Source disagreement on 2025 debt issuance: Fed/BofA ~$410bn versus Morgan Stanley under $225bn. — [Fed Fig A](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-a); [BoE FPC Record](https://www.bankofengland.co.uk/-/media/boe/files/financial-policy-committee-record/2026/fpc-summary-and-record-september-2026.pdf)
- Source disagreement on end-2025 uncommenced leases: Fed $534bn (7 firms) versus Moody's $662bn (5 firms). — [Fed Fig C](https://www.federalreserve.gov/publications/2026-november-financial-stability-report-accessibility-tables.htm#xfig-box2-c); [Fortune](https://fortune.com/2026/02/25/hyperscaler-risk-off-balance-sheet-662-billion-data-center-commitments-meta-amazon-microsoft-oracle-alphabet/)

### Inferences

**Per metric: error sources, bias direction, range**

| Metric | Main error sources | Likely bias of central value | Typical range used in data.csv |
|---|---|---|---|
| debt_raised (Fed Fig A) | chart values rounded; gross not net; broad "advanced computing" definition; private deals excluded; 2026 only to October | definition biases up versus narrow trackers; exclusions and partial year bias down | -10% / +20% generally; 2025: 200-490; 2026: 450-850 |
| debt_outstanding (public) | "more than" lower bound; unknown share of pre-2022 or non-AI debt; no private credit | down (private credit missing) | 900-1,600 around 1,100 |
| On-balance-sheet debt, 7 firms (Fig C) | fiscal-year timing; includes legacy and non-AI debt (e.g. Broadcom acquisition debt) | up as a measure of AI-attributable debt | +/-3% on level; AI-attributable increment since 2022 = 432 (350-450) |
| Off-balance-sheet (leases, guarantees, commitments) | undiscounted; definitions differ across companies and trackers; Amazon includes non-data-center leases; rapid change between filing dates | strongly up as a "debt" measure (present value perhaps 50-60% of leases; purchase commitments are not borrowing) | leases 950-1,300; commitments 1,700-2,400; total 2,650-3,700 |
| SPV / private credit / GPU loans | deal announcements not drawdowns; many deals undisclosed | announced totals up; coverage down | named deals ~170; IMF 320; range 150-400 |
| capex | cash versus finance-lease definitions (Microsoft 83 vs 108 vs 118 for 2025); fiscal-year mapping; whole-company not AI-only; 2026 is guidance | AI-specific: up; total buildout: down (excludes neoclouds, developers, labs) | 2022-2025 +/-5-8%; 2026: 690-940 |
| revenue (Menlo) | survey of ~400 US buyers scaled bottoms-up; annualised run-rate; definition changed each edition; enterprise only | calendar revenue: up (run-rate); all AI revenue: down (no consumer) | 2026: 120-230; 2025: 28-40; 2024: 8-14; 2023: 1.5-2.5 |
| revenue (labs) | leaked or draft filings via press; gross versus net; run-rate versus calendar | run-rates up versus calendar | OpenAI 2025: 12.5-13.5; combined run-rate late 2026: 90-170 |
| revenue (Nvidia DC) | fiscal year offset one month | none (reported) | +/-1% |
| equity_raised | provider differences; staged, conditional, in-kind tranches | up | 2026: 350-600 |
| nominal_gdp | 2026 not published | none | 2022-2025 +/-1%; 2026: 32,100-32,800 |

**Headline totals with ranges (end-2026 or latest)**

| Headline | Central | Low | High | Basis |
|---|---|---|---|---|
| Cumulative debt, on-balance-sheet / public market (outstanding, Oct 2026) | 1,100 | 900 | 1,600 | Fed lower bound; high adds private credit |
| Cumulative gross issuance Nov 2022-Oct 2026 | 1,445 | 1,000 | 1,750 | Fed vs Morgan Stanley spread |
| Off-balance-sheet obligations, undiscounted (7 firms, 2026:Q2) | 3,087 | 2,650 | 3,700 | Fed vs UBS vs Reuters |
| Off-balance-sheet actual debt raised via SPVs/developers/GPU loans | 320 | 150 | 400 | IMF vs my deal tally |
| Combined debt + undiscounted OBS (7 firms) | 3,966 | 3,500 | 4,600 | Fed, UBS, BoE |
| Cumulative capex 2023-2026, five hyperscalers | 1,670 | 1,490 | 1,830 | Epoch + 2026 guidance spread |
| 2026 revenue: Menlo enterprise deployment (annualised, Sep) | 176.8 | 120 | 230 | survey/run-rate judgement |
| 2026 revenue: Menlo deployment + development | 279 | 185 | 365 | same |
| 2026 revenue: OpenAI + Anthropic run-rate (Aug-Oct) | 105 | 90 | 170 | Epoch vs later press |
| 2026 revenue: Microsoft AI run-rate (Mar quarter) | 37 | 35 | 60 | disclosed; later quarters higher |
| 2026 revenue: Nvidia data center, Q3 FY27 annualised (supplier, not end-demand) | 430 | 400 | 480 | 107.6 x 4; Q4 guidance higher |
| 2026 revenue: all-in gen-AI end-demand incl. consumer | ~230 | 175 | 300 | Exponential View 175 (Jun) + my judgement |

**Confidence grades**
- Debt figure (public-market, on-balance-sheet): **medium**. Central-bank source with a named data provider, corroborated in order of magnitude by IMF, BoE, UBS; weakened by approximate chart values, a 2x definitional spread against Morgan Stanley for 2025, and unmeasured private credit.
- Debt figure (off-balance-sheet and combined): **low** as a debt measure (undiscounted, heavy double counting), though **medium-high** as a count of disclosed obligations (three independent tallies within 15%).
- Revenue figure: **low-to-medium**. Single private-sector survey with large year-to-year restatements and run-rate basis; direction and order of magnitude are corroborated by lab disclosures (OpenAI + Anthropic > $100bn run-rate) and by Exponential View.
- Capex figure: **high** for 2022-2025 (company filings), **medium** for 2026 (guidance with nine months reported).

### Gaps
- The ranges are my judgement of ~90% plausible bounds, not statistically derived; only the McKinsey scenario range and the IMF's 0.5%/<1% are source-stated.
- No source quantifies the AI-attributable share of hyperscaler debt or capex, so that definitional uncertainty is not reducible with public data.
