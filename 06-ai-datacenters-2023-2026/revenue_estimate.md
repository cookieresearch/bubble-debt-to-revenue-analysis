# AI revenue 2022-2026: a multi-source composite estimate

Compiled 19 December 2026. Companion files: `data.csv` (rows with scope starting `COMPOSITE`, `COMPONENT:` and `TOP-DOWN:`) and `build_revenue_estimate.py` (rebuilds the composite from the component rows; standard library only).

All figures are USD billion, nominal. "Run-rate" always means annualised revenue at a date (latest month or quarter multiplied up), not revenue booked.

---

## 1. Summary

### 1.1 What is measured

**End-customer generative-AI revenue**: what final buyers (enterprises and consumers) pay for generative-AI products and services, counted once. It is the sum of (a) model labs' revenue, (b) AI services that hyperscalers sell to customers other than the labs, (c) AI application revenue net of the model costs the applications pass on to labs, and (d) consumer AI apps not captured elsewhere. It excludes chips and hardware, neocloud and hyperscaler compute bought by the labs, data and inference vendors selling to labs and apps, advertising uplift from AI inside Meta or Google, and IT services. **Scope is global excluding China** (China is shown as a memo line in section 3.7). The definition is the same for every year.

### 1.2 Composite series

**Table R1. Composite end-customer generative-AI revenue, global ex-China (USD bn)**

| Year | Calendar revenue: central | low | high | Year-end run-rate: central | low | high | Confidence |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | 0.14 | 0.74 | 0.73 | 0.31 | 1.4 | very low (immaterial) |
| 2023 | 3.1 | 1.9 | 4.7 | 6.7 | 4.4 | 9.5 | low |
| 2024 | 12.1 | 8.7 | 16.3 | 19.6 | 14.2 | 25.6 | low-medium |
| 2025 | 41 | 33 | 75 | 68 | 55 | 82 | medium |
| 2026 | 152 | 126 | 179 | 224 (Oct-Nov 2026) | 187 | 271 | medium-low |

Notes to Table R1:
- The 2026 run-rate is the latest available, not December: Anthropic as of 31 October, OpenAI as of end-November, other lines September-November. Calendar 2026 includes an extrapolated fourth quarter (about 30% of the year's total).
- Of the 2026 calendar central value of 152, about 46 (30%) is reported or press-reported from company financial statements (Anthropic nine months 33.2, OpenAI first half 12.4); the rest is derived or estimated. For 2025 the reported part is 17.7 of 41 (OpenAI 13.07 + Anthropic 4.585).
- The gross figure, summing every layer as the sellers report it (ex-chips), is 303 run-rate in late 2026 and 206 for calendar 2026; 26-27% of it is double counting that the composite removes (section 5).
- Adding China would raise the 2026 run-rate by roughly 15 (10-25) and calendar 2026 by roughly 9 (6-16); these are weak estimates (section 3.7).

### 1.3 Comparison with Menlo

**Table R2. Composite year-end run-rate versus Menlo enterprise deployment spend (USD bn)**

| Year | Menlo (2026 edition, annualised, enterprise only) | Composite run-rate, all end customers | Composite / Menlo | Composite restricted to Menlo's scope (my rough cut) | Verdict on Menlo |
|---|---|---|---|---|---|
| 2022 | not given (effectively 0) | 0.7 | - | - | - |
| 2023 | 1.7 | 6.7 | 3.9x | ~1.2 | Low for all-in revenue; about right to slightly high on its own scope |
| 2024 | 8.5 | 19.6 | 2.3x | ~5 | Low for all-in revenue; on its own scope 8.5 is plausible and the earlier 11.5-13.8 look high |
| 2025 | 33 | 68 | 2.1x | ~26 | Low for all-in revenue; about right to high on its own scope |
| 2026 | 176.8 (Sep) | 224 (Oct-Nov) | 1.27x | ~133 | Closest year; high on its own scope unless OpenAI is counted gross (~70) and Copilots/Azure OpenAI are included |

How the last column is made: composite minus consumer revenue (about 1.9, 5.2, 20 and 48 for 2023-2026, my estimate) minus hyperscaler AI sold to non-lab customers (line L5, which Menlo counts only partly). It is a rough cut, not a reconstruction of Menlo's model.

What this means for the ratios:
- **Menlo is low in every year as a measure of all AI end-customer revenue**, by a factor of about 4 in 2023 falling to about 1.3 in 2026. The cause is scope, not error: Menlo excludes consumers (most of OpenAI's revenue until 2026) and, before the 2026 edition, most cloud-delivered AI services.
- **Menlo overstates growth.** Menlo's series grows 104x from 2023 to September 2026; the composite run-rate grows 34x. Year by year: 2024 5.0x vs 2.9x; 2025 3.9x vs 3.5x; 2026 5.4x vs 3.3x. A debt-to-revenue ratio built on Menlo therefore starts too high in 2023 and falls too fast.
- **On its own scope Menlo is about right or somewhat high**, and its 2026 figure cross-checks: Menlo enterprise 176.8 plus Menlo's own consumer estimate of 40 gives 217, against a composite of 224 and an Exponential View-based figure of about 257 (section 6).
- **Calendar revenue is far below run-rate.** Calendar 2026 is about 152, or 68% of the late-2026 run-rate; calendar 2025 is about 41, or 60% of the end-2025 run-rate. Ratios that divide a year's debt issuance by a run-rate understate the ratio on a booked-revenue basis by about a third.

### 1.4 The three assumptions the result is most sensitive to

1. **How much of hyperscaler "AI revenue" is the labs' own compute bill.** Microsoft and AWS disclose a gross AI run-rate; I keep 55% (35-70%) of Microsoft's and 50% (30-70%) of AWS's as sold to non-lab end customers. This line is 43 of the 224 run-rate in 2026 with a range of 23-68, and a third of the 2023-2025 totals.
2. **Google's generative-AI revenue, which Alphabet does not disclose.** I use 28 (15-40) for late 2026, derived as a residual from Menlo's statement that Anthropic, OpenAI and Google together take 122.7 of enterprise spend. Earlier years are scaled back from that.
3. **OpenAI's basis and the fourth quarter of 2026.** OpenAI's late-2026 run-rate is reported as about 50 (WSJ, FT) and as nearly 70 (Axios); the gap is probably net versus gross of partner sales but that is not confirmed. Q4 2026 for both labs is extrapolated, and it is about 34 of the 152 calendar total.

The share of application revenue passed through to labs (40%, range 25-60%) is the fourth: it moves the 2026 run-rate by about plus or minus 5.

---

## 2. Method

### 2.1 Rule for the composite

- **Central** = bottom-up net figure (section 5), each line being reported, press-reported or estimated as labelled.
- **Low and high** = root-sum-square of the component low-high ranges (treating Microsoft and AWS as one correlated block), plus a systematic allowance of 30% (2022), 20% (2023), 15% (2024), 10% (2025) and 12% (2026) for undisclosed private-company revenue, consumer under-coverage and loose run-rate definitions; the range is then widened to include the lowest and highest scope-adjusted top-down estimates (section 6.2) and floored at reported OpenAI plus Anthropic revenue.
- **Cross-check**: where the median scope-adjusted top-down estimate differs from the bottom-up figure by more than 30%, the central value is kept but the range is made asymmetric and the conflict is described (this applies to 2025 only).

### 2.2 Run-rate to calendar revenue

- OpenAI and Anthropic calendar revenue is taken from reported annual or quarterly figures where they exist, and for missing quarters is derived by integrating between dated run-rates (labelled "derived").
- For all other lines only year-end run-rates are estimated; calendar revenue is the logarithmic mean of consecutive year-end run-rates, (R1 - R0) / ln(R1 / R0), which is exact for constant exponential growth. Test: applied to OpenAI 2025 (5.5 to 20) it gives 11.2 against a reported 13.07; applied to Anthropic 2025 (1 to 9) it gives 3.6 against 4.585. The method therefore tends to understate calendar revenue by 15-20% when growth is front-loaded.
- For 2026 the latest run-rate (October-November) is used as the year-end value, which understates slightly if growth continues in December.

### 2.3 Labels used in the tables

- **reported**: from a company filing or release.
- **company run-rate**: a run-rate the company itself stated.
- **press (outlet)**: reported by a named outlet from unnamed sources or leaked documents.
- **analyst**: third-party estimate.
- **my estimate**: assumption or derivation made here.
- **[snippet]**: seen only in a search-result summary. **[fetch]**: page opened through a summarising fetch tool. Nothing in this file was read as raw page text.

---

## 3. Bottom-up build

### 3.1 Model labs

**Table R3. OpenAI (net basis: books only its share of sales made through cloud partners)**

| Item | Value | Label | Source and date |
|---|---|---|---|
| Calendar 2022 | 0.028 | press (The Information) [fetch] | [Epoch AI, 27 Aug 2026](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number) |
| Run-rate 2022 | "$200M in 2022" | analyst (Sacra) [fetch] | [Sacra](https://sacra.com/c/openai/) |
| Run-rate Aug 2023 | ~1.0 ($80m a month) | press (Fortune) [snippet] | [Fortune, 30 Aug 2023](https://www.fortune.com/2023/08/30/chatgpt-creator-openai-earnings-80-million-a-month-1-billion-annual-revenue-540-million-loss-sam-altman) |
| Run-rate Dec 2023 | 1.6 (The Information) or 2.0 (FT) | press [snippet]; Epoch uses 2.0 [fetch] | [SiliconANGLE, 1 Jan 2024](https://siliconangle.com/2024/01/01/openais-annualized-revenue-reportedly-tops-1-6b/); [Epoch data](https://epoch.ai/data-insights/openai-revenue) |
| Calendar 2023 | 1.0 (0.8-1.6) | my estimate (derived by integrating the run-rates above) | no audited figure found |
| Run-rate Jun 2024 / Dec 2024 | 3.4 / 5.5 | analyst (Epoch) [fetch] | [Epoch data](https://epoch.ai/data-insights/openai-revenue) |
| Calendar 2024 | 3.7 | press (FT, leaked audited statements) [snippet] | [Bloomberg Law / FT, Jun 2026](https://news.bloomberglaw.com/ip-law/openais-losses-soar-eightfold-after-costs-hit-34-billion-ft) |
| Run-rate Aug 2025 / Dec 2025 | 13 / "20+" | analyst (Epoch) [fetch]; company (CFO) [snippet] | [Epoch](https://epoch.ai/data-insights/openai-revenue); [Yahoo/Reuters](https://finance.yahoo.com/news/openai-cfo-says-annualized-revenue-173519097.html) |
| Calendar 2025 | 13.07 | press (FT, leaked audited statements) [snippet] | as 2024 |
| Q1 2026 / Q2 2026 revenue | 5.7 / 6.7 | analyst (Sacra, citing press) [fetch] | [Sacra](https://sacra.com/c/openai/) |
| Run-rate Jul 2026 / Sep 2026 | 40 / 50 | analyst (Sacra) [fetch] | [Sacra](https://sacra.com/c/openai/) |
| Run-rate late Sep 2026 | "nears $70B" | press (Axios) [snippet]; disputed | [Axios, 29 Sep 2026](https://axios.com/2026/09/29/scoop-openais-annual-recurring-revenue-nears-70b) |
| Run-rate Oct 2026 | "nears $50 billion, less than reported" | press (FT via Bloomberg) [snippet] | [Bloomberg Law, 8 Oct 2026](https://news.bloomberglaw.com/states-of-play/openais-annualized-revenue-nears-50-billion-ft-says) |
| Run-rate end-Nov 2026 | "about $50 billion", "largely unchanged from two months earlier" | press (WSJ via TechCrunch) [fetch] | [TechCrunch, 4 Dec 2026](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/) |
| Advertising run-rate | 1 (Aug 2026), 3 (Dec 2026, extrapolated from one day) | company (CFO) [fetch] | TechCrunch, 4 Dec 2026 |
| Calendar 2026 | 35 (33-38) | my estimate: 5.7 + 6.7 + ~9.8 (Q3, run-rate ~29 to ~50) + ~12.8 (Q4, flat ~50) | matches the internal projection of ~35 reported by The Information |
| Consumer / enterprise split | "enterprise now represents more than 50% of revenue" (2026); ~70% consumer earlier (unverified blog) | analyst (Sacra) [fetch]; unverified [snippet] | [Sacra](https://sacra.com/c/openai/) |
| Subscribers | "more than 50 million" consumer subscribers (Feb-Mar 2026) | company [fetch/snippet] | [Sacra](https://sacra.com/c/openai/) |

**Table R4. Anthropic (gross basis: books the full price of sales made through AWS and Google marketplaces)**

| Item | Value | Label | Source and date |
|---|---|---|---|
| Calendar 2023 / 2024 / 2025 | 0.041 / 0.386 / 4.585 | reported (S-1) via press [snippet]; 2025 also [fetch] via Sacra | [Sacra](https://sacra.com/c/anthropic/); [Fortune, 29 Sep 2026](https://fortune.com/2026/09/29/anthropic-leaked-ipo-prospectus-losses-growth-ai-end-humanity/) |
| Q1 / Q2 / Q3 2026 revenue | 4.731 / 11.555 / 16.956 | reported (S-1/A) via Sacra and 24/7 Wall St [fetch] | [Sacra](https://sacra.com/c/anthropic/); [24/7 Wall St, 11 Nov 2026](https://247wallst.com/investing/2026/11/11/anthropic-says-its-revenue-run-rate-jumped-to-an-81-billion-run-rate/) |
| Nine months 2026 | 33.242 (consumption 26.3 = 79%, subscriptions 6.9 = 21%) | reported (S-1/A) via Sacra [fetch] | [Sacra](https://sacra.com/c/anthropic/) |
| Run-rate end-2023 / end-2024 / end-2025 | ~0.1 / 1 / 9 | analyst (Epoch) [fetch] | [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number) |
| Run-rate Mar-Apr 2026 / late May / end-Jul | ~30 / 47 / 65 | press (Bloomberg; TechCrunch; Axios) [snippet/fetch] | [Bloomberg, 6 Apr 2026](https://www.bloomberg.com/news/articles/2026-04-06/broadcom-confirms-deal-to-ship-google-tpu-chips-to-anthropic); [TechCrunch, 8 Jul 2026](https://techcrunch.com/2026/07/08/these-ai-startups-are-growing-revenue-at-faster-and-faster-rates/) |
| Run-rate 30 Sep / 31 Oct 2026 | ~71 (derived by 24/7 Wall St) / ~81 | company run-rate (S-1 Amendment No. 2, accepted 10 Nov 2026) [fetch] | [24/7 Wall St](https://247wallst.com/investing/2026/11/11/anthropic-says-its-revenue-run-rate-jumped-to-an-81-billion-run-rate/) |
| Run-rate end-Nov 2026 | ~89-91 | analyst estimate [snippet] | [FourWeekMBA](https://fourweekmba.com/ai-analyst-sees-anthropics-run-rate-near-89b-in-november/) |
| Run-rate definition | trailing 28 days of consumption fees x 13, plus monthly subscription fees x 12 | reported (S-1/A) [fetch] | 24/7 Wall St |
| Calendar 2026 | 54.5 (52-57) | my estimate: 33.242 reported + ~21 for Q4 (run-rate 71 to ~95) | derived |
| Share sold through cloud marketplaces | 11% (2023), 32% (2024), 47% (2025, ~2.16), ~48% (H1 2026) | press (Reuters, from the filing) [snippet] | [The Star / Reuters, 30 Sep 2026](https://www.thestar.com.my/tech/tech-news/2026/09/30/exclusive-anthropic-ipo-prospectus-lays-bare-deep-dependence-on-big-tech-partners) |
| Consumer share | not disclosed; subscriptions (which include business seats) were 0.789 of 4.585 in 2025 and 21% in 9M 2026, so consumer is below 21% | derived | Sacra; Reuters |

A claim that Anthropic's run-rate was "past $100B" in September 2026 (Enterprise DNA) contradicts the filing and is discarded.

**Table R5. Other labs (ex-China)**

| Company | Value | Label | Source |
|---|---|---|---|
| Google (Gemini API, Vertex AI, Gemini Enterprise, consumer AI plans) | **not disclosed in dollars.** Disclosed: Cloud revenue 30.71 in Q3 2026 (+103%), "nearly 32 billion tokens per minute", Gemini app one billion users, revenue from products built on gen-AI models "grew nearly 800%" y/y in Q1 2026 | reported (growth only) [fetch/snippet] | [9to5Google, 28 Oct 2026](https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/); [Google blog Q1 2026](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q1-2026/) |
| Google, line used | run-rate 0.3 (2023), 1.0 (2024), 8 (2025), 28 (late 2026; range 15-40) | my estimate: 2026 = Menlo's 122.7 for Anthropic + OpenAI + Google enterprise, less ~60 Anthropic and ~30 OpenAI enterprise, plus a few billion of consumer plans | [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/) |
| xAI | ~0.5 run-rate at end-2025 excluding X advertising (3.8 including X); "crossed $1 billion" early 2026 | analyst (Sacra) [snippet] | [Sacra](https://sacra.com/c/xai/) |
| Mistral | 0.1 to ~1.0 across aggregators - conflicting, unusable as a point | [snippet] | none reliable |
| Cohere | ~0.1 annualised (2025) | press [snippet] | [AOL / Reuters](https://www.aol.com/news/ai-firm-cohere-doubles-annualized-203247393.html) |
| xAI, Mistral, Chinese labs | each "below $1B/year" as of late 2025 or 2026 | analyst (Epoch) [fetch] | [Epoch AI](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number) |
| Line used (L4) | run-rate 0.05, 0.3, 1.2, 4 (2023-2026) | my estimate | - |

### 3.2 Hyperscaler AI services

**Table R6. Hyperscaler disclosures and the part kept as end-customer revenue**

| Company | Disclosure | Label | Source | Treatment |
|---|---|---|---|---|
| Microsoft | AI business run-rate "surpassed $13 billion", +175% (quarter to Dec 2024); $37bn, +123% (quarter to Mar 2026). No AI run-rate given for the quarters to June or September 2026. Azure revenue 33.17 in the Sep-2026 quarter (+48%); M365 Copilot "over 30 million paid seats" (Jul 2026) | company run-rate [snippet] | [Fortune, 30 Jan 2025](https://fortune.com/2025/01/30/microsofts-ai-business-has-topped-an-annual-revenue-run-rate-of-13-billion/); [GeekWire, Apr 2026](https://geekwire.com/2026/microsoft-tops-wall-street-expectations-reports-accelerating-azure-growth-and-37b-ai-run-rate); [SiliconANGLE, 28 Oct 2026](https://siliconangle.com/2026/10/28/microsofts-stock-rises-on-solid-earnings-and-revenue-beat-with-azure-growing-48/) | Gross run-rate by year-end: 4.7 (2023, derived from +175%), 13 (2024), ~30 (2025, interpolated), ~55 (late 2026, extrapolated; range 48-65). Kept: 55% (35-70%). Dubach removes 11 of 37 (keeps 70%); a leaked "$17 billion Microsoft bill" for OpenAI in 2025 [snippet headline only] argues for keeping much less |
| AWS | AI revenue run-rate "over $15 billion" in Q1 2026; inference "well over half" of AWS AI revenue; Bedrock "fastest growing multi-billion dollar service"; AWS revenue 46.0 in Q3 2026 (+39%) | company run-rate [snippet] | [About Amazon, Q3 2026](https://www.aboutamazon.com/news/company-news/aws-growth-ai-demand-q3-2026-earnings) | Gross: 2, 5, 12.5, 25 (2023-2026; only the 15 is disclosed, the rest is my extrapolation). Kept: 50% (30-70%) because Anthropic's compute and Claude resale sit inside it |
| Google Cloud | no AI revenue figure | - | section 3.1 | Google's own models are line L3; Anthropic's compute on Google Cloud is excluded and cannot be quantified |
| Oracle | no separable end-customer AI revenue found; OCI AI demand is dominated by OpenAI and other labs | not found | - | treated as intermediate; excluded |
| Meta | no separable AI revenue; AI shows up as advertising performance | not separable | - | excluded |
| GitHub Copilot | GitHub run-rate $2bn (Jul 2024), Copilot >40% of growth; 4.7 million paid subscribers; an unsourced ~1.8 run-rate (Apr 2026) | company (2024) [snippet]; unsourced 2026 | [Siasat / Nadella](https://www.siasat.com/copilot-driving-githubs-growth-annual-revenue-run-rate-at-2-billion-nadella-3071173/) | inside Microsoft's AI run-rate; not added again |

Context for the netting: Menlo says Anthropic and OpenAI are "25%+" of AWS, Azure and Google Cloud revenue. The three clouds ran at about 440 annualised in Q3 2026 (33.17 + 46.0 + 30.71, times four), so the labs' cloud bill is of the order of 110 a year - larger than Microsoft's and AWS's disclosed AI run-rates combined. This is why the net-of-labs share is the dominant uncertainty.

### 3.3 Neoclouds and intermediate vendors (reported, excluded from end-customer revenue)

**Table R7. Intermediate layers**

| Company | Value | Label | Source |
|---|---|---|---|
| CoreWeave | Q3 2026 revenue 3.66 (+168%); 2026 guidance 13.0-13.3; FY2025 ~5.1; backlog 132.5 | reported [snippet]; FY2025 via Dubach [fetch] | [Pulse 2.0](https://pulse2.com/coreweave-record-q3-revenue-reaches-3-66-billion-as-backlog-grows-to-132-5-billion/) |
| Nebius | Q3 2026 revenue 0.981, of which ~0.325 one-off | reported [snippet] | [24/7 Wall St, 26 Nov 2026](https://247wallst.com/investing/2026/11/26/coreweave-has-the-backlog-lead-nebius-has-the-leverage-edge-who-wins-the-next-100b/) |
| Lambda / Crusoe | 0.9 / 0.75 run-rate (mid-2026) | press compilation [fetch] | [TechStartups, 15 Jul 2026](https://techstartups.com/2026/07/15/these-19-ai-startups-are-generating-18-3-billion-in-annual-revenue-and-are-worth-a-combined-319-billion/) |
| Together / Fireworks / Baseten (inference platforms) | 1.5 / 1.0 / 0.825 run-rate | press compilation [fetch] | TechStartups |
| Scale AI / Mercor (training data and labour, sold to labs) | 2.0 / 2.0 ("gross annualized") | press compilation; company post [fetch] | TechStartups; [TechCrunch, 8 Jul 2026](https://techcrunch.com/2026/07/08/these-ai-startups-are-growing-revenue-at-faster-and-faster-rates/) |
| Lines used | neoclouds 0.5, 3, 8, 19; platforms and data 0.3, 1, 2, 7.3 (run-rate 2023-2026) | my estimate for 2023-2025 | - |

Customer concentration for CoreWeave and Nebius (share from Microsoft, OpenAI, Meta, Anthropic) was not found for 2026. I treat 100% as intermediate; the small part sold to ordinary enterprises is inside the systematic allowance.

### 3.4 AI application companies

**Table R8. Application revenue (annualised, as claimed; definitions of "ARR" vary)**

| Company | Value and date | Label | Source |
|---|---|---|---|
| Cursor (Anysphere) | 0.1 (Jan 2025), 0.5 (Jun 2025), 1.0 (Nov 2025), 2.0 (Feb 2026), 4.0 (May-Jun 2026); forecast >6 at end-2026 | press (Bloomberg, TechCrunch), analyst (Sacra) [snippet] | [Bloomberg, 2 Mar 2026](https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion); [Sacra](https://sacra.com/c/cursor) |
| Cognition | ~0.9-1.0 (Sep 2026) | press [snippet] | [FourWeekMBA](https://fourweekmba.com/ai-cognition-modal-among-4-ai-startups-past-a-1b-run-rate/) |
| Decagon / Harvey / Midjourney | 0.7 each (mid-2026); Harvey elsewhere 0.35-0.4; Midjourney elsewhere 0.3 | press compilation [fetch]; conflicting | TechStartups, 15 Jul 2026 |
| ElevenLabs / Replit / Lovable / Perplexity / Higgsfield | 0.6 / 0.525 / 0.5 / 0.5 / 0.5 (mid-2026) | press compilation [fetch] | TechStartups |
| Glean | 0.3 ARR (May 2026); 0.2 (Dec 2025) | company via press [fetch] | TechCrunch, 8 Jul 2026 |
| Sierra | ~0.2 (May 2026) | company post via press [fetch] | TechCrunch, 8 Jul 2026 |
| Salesforce Agentforce | ARR >0.5 (Oct 2025), >1.5 (Jul 2026); dropped from the Q3 FY27 release | reported [snippet] | [Salesforce Q3 FY26](https://investor.salesforce.com/news/news-details/2025/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2026-Results-Driven-by-Agentforce--Data-360/default.aspx); [Let's Data Science](https://letsdatascience.com/news/salesforce-drops-agentforce-arr-from-q3-results-reports-72b-bf781284) |
| Workday AI / Zscaler AI / Adobe Firefly / Box AI | 0.4 / 0.4 / 0.25 / 0.118 | company disclosures via Dubach [fetch] | [Dubach](https://philippdubach.com/posts/reconciling-enterprise-ai-revenue/) |
| ServiceNow, Palantir AIP, Abridge, OpenEvidence, Suno, Character | not found or not separable | gap | - |
| Line used (L6, before pass-through) | 1.0 (0.6-1.5), 3.5 (2.5-5), 12 (9-16), 30 (22-40) run-rate, 2023-2026 | my estimate: named companies sum to ~14 in 2026; the rest is long tail | cross-check: Menlo 2026 application layer 77.3 less 40.0 of lab first-party apps = 37.3, less Microsoft Copilots (in L5) |

**Pass-through assumption.** 40% (range 25-60%) of application revenue is paid on to labs or inference clouds as model cost and is already counted in lines L1-L5. No source gives an industry figure; coding tools are at the top of the range and vertical software at the bottom. The range is carried into the total.

### 3.5 Consumer subscriptions

**Table R9. Consumer evidence**

| Item | Value | Label | Source |
|---|---|---|---|
| Global consumer AI spend | 12 (2025), 40 (2026); basis (run-rate or calendar) not stated | analyst (Menlo) [fetch] | [Menlo consumer report, 16 Sep 2026](https://menlovc.com/perspective/2026-the-state-of-consumer-ai/) |
| Gen-AI app in-app purchases, 2025 | "more than tripled to top $5 billion"; ChatGPT 3.4 | analyst (Sensor Tower) [snippet] | [TechCrunch, 21 Jan 2026](https://techcrunch.com/2026/01/21/consumers-spent-more-on-mobile-apps-than-games-in-2025-driven-by-ai-app-adoption/) |
| Gen-AI app in-app purchases, H1 2026 | expected to "surpass $4 billion" (+36% on H2 2025); Q2 2026 +108% y/y, ChatGPT ~60% share | analyst (Sensor Tower) [snippet] | Sensor Tower releases, Jun and Aug 2026 |
| OpenAI consumer subscribers | >50 million (Feb-Mar 2026) | company [fetch] | Sacra |
| Google One | 150 million subscribers (all tiers, not only AI); Alphabet 350 million paid subscriptions | reported [snippet] | [TechCrunch, 29 Apr 2026](https://techcrunch.com/2026/04/29/google-gains-25m-subscriptions-in-q1-driven-by-youtube-and-google-one) |
| Copilot Pro, Grok / X Premium, Character | not found | gap | - |

Consumer revenue is mostly inside the lab lines (ChatGPT, Claude, Gemini). The only separate consumer line is L7, the app-store long tail (0.3, 0.8, 2, 4 run-rate for 2023-2026, my estimate from Sensor Tower totals less ChatGPT). Implied consumer total in the composite: about 20 run-rate at end-2025 (calendar ~12, equal to Menlo's 12) and about 48 in late 2026 (Menlo 40).

### 3.6 Chips and hardware (supplier revenue; never added)

Already in `data.csv`: Nvidia data center revenue 15.0 (FY2023), 47.5 (FY2024), 115.3 (FY2025), 193.7 (FY2026), 107.6 in Q3 FY2027 alone. Dubach's census (as of about May 2026) annualises Nvidia data center at ~249, AMD data center at ~23 and Broadcom AI semiconductors at ~34, and removes 310.5 of gross silicon from his vendor sum [fetch]. These are the buyers' capital spending and are excluded here.

### 3.7 China (memo; not in the composite)

**Table R10. China evidence**

| Item | Value | Label | Source |
|---|---|---|---|
| Alibaba AI-related product revenue | RMB 8.97bn (~1.32) in the Mar-2026 quarter, 30% of external cloud revenue; ~1.8 in the Jun-2026 quarter | reported [snippet] | [Alibaba Group](https://www.alibabagroup.com/document-1991364841188622336); [eWeek](https://www.eweek.com/news/alibaba-ai-revenue-cloud-sales-rise-apac/) |
| Volcano Engine (ByteDance) | model-as-a-service revenue target for 2026 raised to RMB 15bn (~2.2); claims 45.1% share of China MaaS revenue | press (36Kr) [snippet] | [36Kr](https://eu.36kr.com/en/p/4048044517791363) |
| China MaaS market, H1 2026 | "106.3 billion yuan" - inconsistent with Volcano's 45% share and RMB 15bn target (which imply ~RMB 33bn a year); probably a different unit or scope; not used | [snippet], unresolved | 36Kr |
| DeepSeek | 1.1 | third-party claim via Dubach [fetch] | Dubach |
| Kling AI | 0.5 run-rate (mid-2026) | press compilation [fetch] | TechStartups |
| Line used | run-rate 0.3, 1.5, 5, 15 (10-25) for 2023-2026 | my estimate, low confidence | - |

The composite is **global ex-China**, the same scope as Exponential View. Chinese "AI-related" cloud revenue mixes GPU rental with model revenue, so it cannot be netted the way the Western lines are.

---

## 4. Bottom-up result by line

**Table R11. Net end-customer revenue by line, year-end annualised run-rate (USD bn; central, with low-high)**

| Line | 2022 | 2023 | 2024 | 2025 | 2026 (Oct-Nov) | Basis |
|---|---|---|---|---|---|---|
| L1 OpenAI (net) | 0.1 (0.03-0.2) | 2.0 (1.6-2.0) | 5.5 (5.0-6.0) | 20 (20-21.4) | 50 (48-70) | press |
| L2 Anthropic (gross) | 0.01 | 0.1 (0.1-0.2) | 1.0 (0.9-1.1) | 9 (8.5-10) | 81 (80-91) | press; company run-rate (2026) |
| L3 Google gen-AI | 0 | 0.3 (0.1-0.8) | 1.0 (0.5-2.5) | 8 (4-12) | 28 (15-40) | my estimate |
| L4 Other labs | 0.01 | 0.05 | 0.3 (0.15-0.5) | 1.2 (0.8-2) | 4 (2.5-6) | my estimate |
| L5 Hyperscaler AI to non-lab customers (Microsoft, AWS) | 0.5 (0.1-1.1) | 3.6 (1.9-6.0) | 9.7 (5.4-14.3) | 22.8 (12.8-32.9) | 42.8 (22.8-67.9) | company run-rates x my net share |
| L6 Applications, net of pass-through | 0.12 | 0.6 (0.2-1.1) | 2.1 (1.0-3.8) | 7.2 (3.6-12) | 18 (8.8-30) | press ARR claims x my pass-through |
| L7 Consumer long tail | 0.05 | 0.3 (0.15-0.5) | 0.8 (0.5-1.2) | 2 (1.5-3) | 4 (3-6) | my estimate |
| Less OpenAI's revenue share on Azure OpenAI (counted in L1 and L5) | -0.04 | -0.3 | -0.8 | -1.8 | -3.3 | my estimate |
| **Net total** | **0.73** | **6.7** | **19.6** | **68** | **224** | |

**Table R12. Net end-customer revenue by line, calendar year (USD bn; central, with low-high)**

| Line | 2022 | 2023 | 2024 | 2025 | 2026 | Basis |
|---|---|---|---|---|---|---|
| L1 OpenAI | 0.028 | 1.0 (0.8-1.6) | 3.7 (3.5-4.0) | 13.07 (12.5-13.5) | 35 (33-38) | press; 2023 and H2 2026 derived |
| L2 Anthropic | 0.01 | 0.041 | 0.386 | 4.585 (4.3-4.6) | 54.5 (52-57) | reported via press; Q4 2026 derived |
| L3 Google gen-AI | 0 | 0.12 | 0.58 (0.25-1.5) | 3.4 (1.7-6.1) | 16 (8.3-23.3) | derived from run-rates |
| L4 Other labs | 0.005 | 0.025 | 0.14 | 0.65 (0.4-1.1) | 2.3 (1.5-3.6) | derived |
| L5 Hyperscaler AI to non-lab customers | 0.24 | 1.5 (0.7-2.9) | 6.1 (3.3-9.5) | 15.3 (8.6-22.3) | 31.7 (17.3-48.3) | derived |
| L6 Applications, net of pass-through | 0.06 | 0.3 (0.1-0.6) | 1.2 (0.5-2.2) | 4.1 (2.0-7.1) | 11.8 (5.8-19.6) | derived |
| L7 Consumer long tail | 0.025 | 0.14 | 0.51 | 1.3 (0.9-2.0) | 2.9 (2.2-4.3) | derived |
| Less OpenAI revenue share | -0.02 | -0.12 | -0.49 | -1.2 | -2.5 | derived |
| **Net total** | **0.35** | **3.1** | **12.1** | **41** | **152** | |

---

## 5. Double-counting bridge (gross to net)

**Table R13. Gross revenue across layers and what is removed (USD bn, ex-chips, ex-China)**

| Item | 2023 run-rate | 2024 run-rate | 2025 run-rate | 2026 run-rate (Oct-Nov) | 2026 calendar |
|---|---|---|---|---|---|
| Gross: labs + Microsoft and AWS AI (gross) + neoclouds + inference and data vendors + applications + consumer tail | 11.3 | 34.1 | 105 | 303 | 206 |
| less labs' own compute inside Microsoft and AWS AI revenue | -3.1 | -8.4 | -19.8 | -37.2 | -27.6 |
| less neoclouds (compute sold to labs and hyperscalers) | -0.5 | -3.0 | -8.0 | -19.0 | -12.7 |
| less inference platforms and data vendors | -0.3 | -1.0 | -2.0 | -7.3 | -4.1 |
| less application revenue passed through to labs | -0.4 | -1.4 | -4.8 | -12.0 | -7.9 |
| less OpenAI's revenue share on Azure OpenAI | -0.3 | -0.8 | -1.8 | -3.3 | -2.5 |
| **Net end-customer revenue** | **6.7** | **19.6** | **68** | **224** | **152** |
| Double counting removed, share of gross | 41% | 43% | 35% | 26% | 27% |

Two limits on this bridge:
- The gross figure is **understated**, because the labs' compute bills at Google Cloud and Oracle are not disclosed and so are not in it. If the labs' cloud bill is of the order of 110 a year (section 3.2), true gross including it is about 380-400 in late 2026 and the double-counted share is nearer 40%.
- Adding chip suppliers (Nvidia data center about 430 annualised, plus AMD and Broadcom) would take the gross above 750; none of that is end-customer revenue.

For comparison, Dubach's enterprise census goes from 521.3 gross to 122.6 net, removing 310.5 of silicon, 65.95 of hardware-maker overlap and 22.21 of resale overlap.

---

## 6. Independent top-down estimates

### 6.1 What each source says

**Table R14. Top-down estimates as published**

| Source, date | Value | Exact definition and scope | Basis | How read |
|---|---|---|---|---|
| Menlo, State of Enterprise AI, 3 Nov 2026 | 1.7 (2023), 8.5 (2024), 33 (2025), 176.8 (Sep 2026) | enterprise gen-AI deployment spend (applications + infrastructure including model inference); global in effect; excludes consumer | annualised run-rate | already in notes.md |
| Menlo, 9 Dec 2025 edition | 37 (2025), 11.5 (2024) | enterprise gen-AI spend, excludes inference | annual | already in notes.md |
| Menlo, 20 Nov 2024 edition | 13.8 (2024), 2.3 (2023) | enterprise gen-AI spend | annual | already in notes.md |
| Menlo, State of Consumer AI, 16 Sep 2026 | 12 (2025), 40 (2026) | global consumer AI spend; US survey of 5,067 adults scaled to global | not stated | [fetch] |
| Exponential View, State of the AI Economy, 25 Jun 2026 | 110 over the trailing 12 months; 175 annualising the latest month; ~25 in Q1 2026 | de-duplicated end-customer gen-AI sales across apps, models and hosting; ex-China; excludes chips, internal AI uplift, professional services; >1,000 companies | trailing 12 months; run-rate | [fetch] primary post for 110 and 175; [snippet] for Q1 and company count |
| Exponential View dashboard, boomorbubble.ai | not readable (page renders by script) | - | - | failed |
| Dubach, Reconciling Enterprise AI Revenue, 17 May 2026 (updated 16 Aug 2026) | 63.2 "audit-grade floor"; ~72.5 broad floor; 100-135 vendor sum, netted midpoint 123 | worldwide enterprise AI vendor revenue, 68 vendors; the floor uses only filings and executive dollar disclosures (Microsoft AI 26 after removing 11 of OpenAI overlap, AWS AI 15, Palantir/IBM/Baidu/Alibaba 19, long tail 3) and so excludes the private labs; the 123 adds private-company claims (OpenAI 25, Anthropic 19, Cursor 2) | run-rate, about May 2026 | [fetch] |
| Epoch AI, 27 Aug 2026 | OpenAI + Anthropic combined run-rate 2.1 (start 2024), 6.5 (start 2025), 30 (start 2026), ~55 (end Q1 2026), ~105 (Aug 2026) | two labs only; mixed net and gross accounting | run-rate | [fetch] |
| Gartner, 10 Jul 2025 | 14.2 (2025) | worldwide end-user spending on gen-AI models only | calendar forecast | [snippet] |
| Gartner, 20 Jul 2026 | 39 (2025), 64 (2026); foundation gen-AI models 23.4 (2026) | worldwide end-user spending on AI models and platforms | calendar | [snippet] |
| Gartner, 16 Sep 2026 | 2,700 total AI spending 2026: infrastructure ~1,480, services ~577, software ~462 | all AI including devices, servers and services | calendar forecast | [snippet] |
| Gartner, 31 Mar 2025 | 644 (2025) | "GenAI spending" including devices and servers | calendar forecast | [snippet] |
| IDC (via Dubach) | 307 (2025) | AI solutions spending including hardware, services, software; enterprise | calendar | [fetch] |
| S&P Global 451 Research | ~16 (2024) | generative-AI market (vendor) revenue | calendar | [snippet] |
| ABI Research (Oct 2024); Statista; Grand View; Mordor | 64; ~63; 22; 21 (all 2025) | "generative-AI software / market", scope unstated | forecasts | [snippet] |
| Sensor Tower, Jan 2026 | >5 (2025) | gen-AI app in-app purchases, mobile stores only | calendar | [snippet] |
| Deedy Das list, Jul 2026 | 18.3 | 19 AI startups excluding the largest labs; includes neoclouds and data vendors | run-rate | [fetch] |
| Sequoia (Cahn), Bain | revenue *required* (600; 2,000 by 2030), not actual revenue | - | - | in notes.md |

**Not found** (searched, nothing usable returned): an AI-revenue total from Goldman Sachs, Morgan Stanley, JPMorgan (Cembalest), UBS, Bernstein or Bloomberg Intelligence; IDC generative-AI software spending for 2025-2026; The Information's revenue tracker; Stanford AI Index 2026; Ramp AI Index; a16z, ICONIQ or Bessemer aggregate revenue; any IMF, BIS, Fed or BoE statement quoting an AI revenue total other than those already in notes.md.

### 6.2 Scope adjustments and how each candidate was used

**Table R15. Candidates by year after scope adjustment (USD bn)**

| Year, basis | Bottom-up net | Scope-adjusted top-down candidates | Use |
|---|---|---|---|
| 2023 run-rate | 6.7 | Menlo 1.7 enterprise + ~1.9 consumer + 3.6 hyperscaler line = ~7.2 (circular: uses my lines) | no independent check; range from components only |
| 2024 calendar | 12.1 | S&P 451 ~16 (scope unread) | inside range (8.7-16.3) |
| 2024 run-rate | 19.6 | Menlo 8.5 + ~5 consumer + 9.7 hyperscaler line = ~23 (partly circular) | inside range |
| 2025 calendar | 41 | Menlo-based ~43 (enterprise ~20 calendar-equivalent + Menlo consumer 12 + hyperscaler line ~11); ABI 64; Exponential View-implied ~65-85 | bottom-up kept; high raised to 75 |
| 2025 run-rate | 68 | Menlo 33 + Menlo consumer 12 + hyperscaler line 22.8 = 67.5; Exponential View Q1 2026 of ~25 implies roughly 80-85 at end-2025 | high set at 82 |
| 2026 calendar | 152 | Menlo-based ~156 (enterprise ~111 + consumer ~30 + ~15 of cloud AI outside Menlo); Exponential View-style ~173 (Q1 25, mid-year run-rate 175, extended at the composite's growth) | inside range (126-179) |
| 2026 run-rate (Oct-Nov) | 224 | Menlo 176.8 + Menlo consumer 40 = 217 (Sep); Exponential View 175 (June) scaled by the composite's June-to-November growth (153 to 224) = ~257 | median of the three = 224; range 187-271 |

Discarded or used only as bounds:
- **Gartner and IDC totals** (307 to 2,700): include servers, devices and services; not revenue from generative-AI products.
- **Gartner models and platforms** (39 in 2025, 64 in 2026): calendar forecasts that sit below reported lab revenue (OpenAI plus Anthropic alone are about 90 in calendar 2026); stale for 2026.
- **Dubach's floor** (63.2): by construction excludes OpenAI and Anthropic; a floor for auditable public-company AI revenue, not a total. His netted 123 for May 2026 is enterprise-only; my enterprise-only equivalent for May 2026 is about 110, a 10% difference.
- **Market-research sizes** (ABI, Statista, Grand View, Mordor: 21 to 64 for 2025): unstated scope, a threefold spread; used only to justify a wide 2025 range.

### 6.3 The one real conflict: 2025

Exponential View's 110 for the twelve months to about May 2026 is much higher than this build gives for the same window (about 75). Its own figures are also hard to fit together: Q1 2026 at ~25 and a mid-2026 run-rate of 175 leave 45-58 for the second half of 2025, which would mean no growth between late 2025 and early 2026. I could not read the report's quarterly series (the charts are images and the dashboard did not load), so I cannot tell whether the difference is a broader hosting layer, a different window, or an error in the secondary reports of the Q1 figure. I have kept the bottom-up central value for 2025 (calendar 41, run-rate 68) and stretched the high side (75 and 82). **If Exponential View is right, calendar 2025 is nearer 65-80 and the 2025 debt-to-revenue ratios are 40-50% lower than on my central value.**

---

## 7. Error sources and what the range covers

**Table R16. Error sources**

| Source of error | Direction | Size | Where it is carried |
|---|---|---|---|
| Hyperscaler AI revenue net of the labs' own compute (35-70% of Microsoft, 30-70% of AWS kept) | either | plus or minus 20-25 on the 2026 run-rate | component range L5 |
| Google gen-AI revenue undisclosed | either | plus or minus 12 in 2026 | component range L3 |
| OpenAI net (~50) versus gross (~70) | up | +20 in 2026 | high side of L1 |
| Q4 2026 not reported; December run-rates unknown | either | plus or minus 8 on calendar 2026; run-rate is as of Oct-Nov | L1 and L2 calendar ranges; note to Table R1 |
| Run-rate is not booked revenue; log-mean conversion understates when growth is front-loaded | down | 15-20% on derived calendar lines (about half of each year's total) | systematic allowance |
| Application ARR claims unaudited ("ARR" may include signed deals and pilots); long tail undisclosed | either | plus or minus 8 in 2026 | L6 range |
| Pass-through share of application revenue (25-60%) | either | plus or minus 5 in 2026 | L6 range |
| Consumer under-coverage (Google AI plans, Copilot Pro, Grok, web-billed apps) | down | a few billion | systematic allowance; L7 |
| Undisclosed private-company revenue, non-US vendors | down | a few percent | systematic allowance |
| Anthropic marketplace sales (47-48% of its revenue) also sit in AWS and Google Cloud revenue | up if not netted | handled by the AWS net share; Google Cloud's part never enters | L5 |
| China excluded | down versus a global figure | +15 (10-25) in 2026 | memo line, not in range |
| Leaked or draft financial statements read through the press | either | small for OpenAI and Anthropic | lab ranges |
| Exponential View implies a higher 2025 | up | calendar 2025 up to ~75-80 | high side of 2025 |

---

## 8. Gaps

1. Alphabet, Amazon (after Q1 2026), Oracle and Meta give no dollar figure for generative-AI revenue; Microsoft has given none since the March-2026 quarter.
2. No source separates the labs' compute purchases from hyperscaler AI revenue. Dubach's 11 for OpenAI at Microsoft and 7 for Anthropic at AWS and Google are his assumptions.
3. OpenAI's calendar 2023 revenue and its consumer / enterprise / API split for any year were not found in a primary or first-rank press source; the gross-versus-net explanation of the 50 versus 70 run-rate is my inference.
4. Anthropic's consumer share is not disclosed; only the subscription share is.
5. Exponential View's quarterly history and layer split were not readable; the 2025 conflict in section 6.3 is unresolved.
6. No sell-side or official-sector estimate of total AI revenue was found.
7. 2022-2024 rest almost entirely on run-rates reported by the press and on my extrapolations of hyperscaler lines back from a 2024-2026 disclosure; treat those years as order-of-magnitude.
8. Everything was read through a summarising fetch tool or search summaries. The S-1 figures for Anthropic and the leaked OpenAI statements were not opened as documents.
9. Customer concentration at CoreWeave and Nebius for 2026, GitHub Copilot and Microsoft 365 Copilot revenue, ServiceNow and Palantir AI-attributable revenue: not found.

---

## 9. Reproducing the numbers

`python3 build_revenue_estimate.py` reads the rows in `data.csv` whose scope starts `COMPONENT: [line|runrate]` or `COMPONENT: [line|calendar]`, applies the four assumptions at the top of the script (Microsoft and AWS net shares, pass-through share, OpenAI revenue-share factor) and the systematic allowance, and prints Tables R1, R11, R12 and R13. Changing a component row or an assumption and re-running gives the revised composite. `--append` writes the rows once and refuses to write them twice.
