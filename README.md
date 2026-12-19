# Bubble debt-to-revenue analysis

**How much debt was created to finance past investment bubbles, compared with the revenue they produced, and where does the AI buildout sit against them?**

> Short description (for the GitHub "About" field):
> Debt created versus revenue generated in six company-based investment bubbles, from the 1840s British Railway Mania to the 2023–2026 AI data-centre buildout. Sourced year-by-year data with error ranges, reproducible ratios and charts.
>
> Suggested topics: `financial-history` `bubbles` `ai` `data-centers` `debt` `economic-history` `railway-mania` `dot-com` `telecom` `shale` `research`

![Figure 7: cumulative debt against cumulative revenue at each bubble's break, and AI at the latest date](aggregate/charts/figure7_cumulative_at_peak.svg)

*Figure 7 of the report. Over its whole boom, AI has borrowed about 7 times what it has earned so far; the earlier bubbles were at 0.06 to 0.9 times when they broke. An HTML version of the full report is in [`html/`](html/index.html).*

## 1. What this is

A research project that puts six investment bubbles on one scale: debt raised (and total capital raised) against the revenue the new industry actually generated, per year and cumulatively. The purpose is to judge where the current AI buildout stands: whether it looks like the earlier infrastructure bubbles and, if so, where it is on the timeline towards a break.

Only company-based bubbles are included, meaning cases where companies raised capital to build a revenue-generating business. Housing and property bubbles are deliberately out of scope.

| # | Bubble | Period | Folder |
|---|---|---|---|
| 1 | British Railway Mania | 1840s | `01-british-railway-mania-1840s/` |
| 2 | US railroads | 1865–1895 | `02-us-railroads-1865-1895/` |
| 3 | US electric utilities and radio | 1920s | `03-us-1920s-radio-and-electric-utilities/` |
| 4 | Telecom and dot-com | 1996–2002 | `04-dotcom-telecom-1996-2002/` |
| 5 | US shale | 2010–2016 | `05-us-shale-2010-2016/` |
| 6 | AI and data centres | 2023–2026 | `06-ai-datacenters-2023-2026/` |

## 2. Start here

Read **[Bubble debt to revenue analysis.md](Bubble%20debt%20to%20revenue%20analysis.md)**. It is the aggregate report. Every section, table and figure in it has an id (for example section 13.2, Table 34, Figure 4), and an index near the top lists them all.

The sections most readers want:

- **Section 13, "Where the AI buildout stands":** is it a bubble like the earlier ones, and where is it on the timeline.
- **Section 1:** the cross-bubble comparison at each peak and bust.
- **Section 7:** the AI case in depth, including off-balance-sheet obligations and how the answer changes with the revenue definition.
- **Section 14:** cumulative debt against cumulative revenue over the life of each boom.
- **Section 15:** how big each buildout was against GDP.

## 3. Headline findings

Figures are central estimates; the report gives a low–high range for each.

- **AI carries more debt per unit of revenue than any earlier bubble did at its peak.** Public AI-related debt outstanding is about 6.2x annualised AI revenue in 2026, against 3–5x for railways and utilities at their peaks, about 1.75x for US telecom in 2001 and about 1x for shale in 2014.
- **The gap is widest on borrowing per year.** AI debt raised in 2026 is about 3.9x revenue; no earlier bubble exceeded about 0.8x in its peak year.
- **AI's ratios are falling, the earlier bubbles' ratios rose.** Revenue started near zero and is multiplying, so every AI ratio has fallen each year. In the earlier cases debt climbed relative to revenue as the boom aged.
- **The level of the ratio did not predict the busts.** Shale failed at about 1x when revenue halved; British railways at about 5x were an equity wipe-out with interest still covered. What broke each one was revenue falling short of what the financing assumed.
- **On the timeline, AI is late in the boom phase and before any break.** New financing is still accelerating, the shift to debt and off-balance-sheet structures is a late-boom feature, and 2026 is the fourth year, the age at which several earlier booms peaked.
- **The revenue definition decides how extreme AI looks.** Against AI-attributable revenue the debt ratio is 5–10x; against the total revenue of the large technology companies that owe much of the debt it is about 0.55x.
- **Against GDP the AI buildout is mid-sized; its revenue is what is small.** Investment was about 2.5% of GDP in 2026, a third of the railway peaks and about twice telecom's. AI revenue is about 0.5% of GDP, against 1.4% to 6% for the earlier industries at their break.

This is a description of how the buildout is financed relative to past cases. It is not a forecast and not investment advice.

## 4. Repository layout

```
.
├── Bubble debt to revenue analysis.md   The aggregate report (start here)
├── README.md
├── aggregate/
│   ├── compute_ratios.py                Builds every ratio and range from the six data files
│   ├── compute_scale.py                 Financing, debt and revenue as a share of GDP
│   ├── make_charts.py                   Draws the report's figures as SVG
│   ├── cumulative_lib.py                Shared helper for the per-folder cumulative builds
│   ├── build_html.py                    Builds html/index.html from the report
│   ├── ratios_by_year.csv               Ratios per bubble and year, with low/high
│   ├── peak_summary.csv                 Ratios at each peak, bust and sensitivity case
│   ├── cumulative_by_year.csv           Cumulative debt and revenue per boom year
│   ├── report_tables.md                 The same numbers as Markdown tables
│   └── charts/                          figure1_… to figure8_….svg
├── html/
│   └── index.html                       The report as one self-contained web page
├── 00-prior-work/
│   └── notes.md                         Who has done similar comparisons, and what is new here
└── 01-… to 06-…/                        One folder per bubble
    ├── notes.md                         Sourced research notes, data quality and error estimates
    ├── data.csv                         Every figure, one row each
    ├── cumulative_estimate.md / .csv    Cumulative series, with each estimate documented
    └── build_*.py                       Scripts that rebuild derived files (where present)
```

The AI folder also holds `revenue_estimate.md` and `build_revenue_estimate.py`: an independent composite estimate of AI revenue built from company disclosures and several published estimates, used alongside the Menlo Ventures series.

## 5. Data format

Each bubble's `data.csv` has one figure per row:

| Column | Meaning |
|---|---|
| `year` | Calendar or fiscal year the figure refers to |
| `metric` | `debt_raised`, `debt_outstanding`, `equity_raised`, `total_capital_raised`, `capex`, `revenue`, `nominal_gdp`, … |
| `value` | Central value |
| `value_low`, `value_high` | Approximate 90% plausible range |
| `range_basis` | Where the range comes from: source spread, source-stated error, definitional, or judgement (with the reason) |
| `unit` | Nominal currency of the day (GBP million, USD million or USD billion) |
| `flow_or_stock` | Raised in the year, or outstanding at year-end |
| `scope` | Exactly what is covered; off-balance-sheet rows start `OFF-BALANCE-SHEET:` |
| `source`, `source_url` | Where the figure comes from |
| `quality_note` | Primary, scholar's estimate, derived, interpolated, seen second-hand, and so on |

Amounts are not inflation-adjusted; the ratios are unit-free.

## 6. Reproducing the numbers and charts

Python 3.8 or later, standard library only.

```bash
python3 aggregate/compute_ratios.py
```

```bash
python3 aggregate/compute_scale.py
```

```bash
python3 aggregate/make_charts.py
```

```bash
python3 aggregate/build_html.py
```

The first script selects named rows from the six `data.csv` files (it stops if a selection does not match exactly one row), computes the ratios with their ranges and writes the CSV and Markdown tables in `aggregate/`. The second draws the figures from those tables. The report's tables are taken from that output. The third rebuilds the HTML version of the report in `html/`.

## 7. Method in brief

- **Ratios.** Debt outstanding over annual revenue (the stock), debt raised in the year over annual revenue (the flow), total financing over revenue, and cumulative debt over cumulative revenue.
- **Ranges.** Every figure has a low and high value. Ratio ranges divide the low numerator by the high denominator and the reverse. This is conservative interval arithmetic, not a statistical confidence interval; most underlying ranges are reasoned judgement or the spread between sources.
- **Off-balance-sheet debt is always a separate line.** For AI that means special-purpose vehicles, leases not yet commenced, guarantees and purchase commitments; for telecom, vendor financing; for 1920s utilities, the holding-company layer; for British railways, uncalled liability on partly-paid shares.
- **Estimates are labelled.** Anything interpolated, derived or estimated by the researchers is flagged in the data and documented in the relevant bubble folder.

## 8. Main sources

- **AI:** Federal Reserve, *Financial Stability Report*, November 2026, box "Leverage in the Data Center Build-out"; Menlo Ventures, *2026: The State of Enterprise AI*; company filings; IMF and Bank of England publications.
- **British railways:** Board of Trade railway returns; work by Andrew Odlyzko and by Gareth Campbell and John Turner.
- **US railroads:** Poor's Manual and Interstate Commerce Commission statistics via *Historical Statistics of the United States*.
- **1920s utilities and radio:** Census of Electrical Industries, Edison Electric Institute, Federal Trade Commission utility investigation, RCA annual reports.
- **Telecom and dot-com:** IRS Statistics of Income corporate balance sheets, FCC carrier statistics, US Census capital spending, Jay Ritter's IPO data, NVCA venture data.
- **Shale:** Sightline Institute and IEEFA company samples, EY upstream studies, EIA production and prices, Haynes Boone bankruptcy monitor.

Full citations with URLs are in each folder's `notes.md` and `data.csv`.

## 9. Limitations

- **Six cases is a small sample**, and each bubble broke for a different immediate reason.
- **The research was carried out with AI research agents** reading published sources. Figures were cross-checked between sources where possible, but they have not been independently audited against the original documents. Each folder's notes state which figures were read first-hand and which were seen only second-hand.
- **Several inputs are weak:** the 1920s holding-company layer is an order-of-magnitude estimate; US railroad capital is par value including watered stock; AI revenue for 2026 includes an extrapolated fourth quarter; private credit to AI data centres is largely unmeasured.
- **Boom start years and break dates are judgement** and general historical knowledge, not sourced measurements.
- **AI figures are as of late 2026** and cover January to October for debt.

## 10. Status and contributing

Work in progress. Corrections, better sources and additional bubbles (canals, 1920s automobiles, cleantech) are welcome: open an issue naming the section, table or figure id and the row in the relevant `data.csv`.

Licence: [CC0 1.0 Universal](LICENSE). The analysis, scripts, charts and compiled tables in this repository are dedicated to the public domain. The underlying figures come from the original sources cited in each folder; CC0 covers this project's own work, not those sources, so check each source's terms before republishing long series.
