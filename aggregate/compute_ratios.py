#!/usr/bin/env python3
"""
compute_ratios.py - debt-to-revenue and capital-to-revenue ratios across six
company-based investment bubbles, with low/high ranges.

Standard library only. Run from anywhere:

    python3 aggregate/compute_ratios.py

Inputs : ../<bubble folder>/data.csv   (six files, read-only)
Outputs: aggregate/ratios_by_year.csv  (one row per series and year)
         aggregate/peak_summary.csv    (peak / bust / latest rows + sensitivities)
         aggregate/report_tables.md    (the same numbers as Markdown tables;
                                        the report's tables are copied from it)
         aggregate/cumulative_by_year.csv  (cumulative debt against cumulative
                                        revenue over each boom; see CUMULATIVE STEP)

CUMULATIVE STEP (added; does not change any number in the three files above)
Reads ../<bubble folder>/cumulative_estimate.csv (six files, each written by
that folder's build_cumulative_estimate.py and documented in its
cumulative_estimate.md), computes cumulative debt / cumulative revenue,
cumulative debt / that year's revenue and, as memo, debt outstanding / that
year's revenue, writes aggregate/cumulative_by_year.csv and appends the
cumulative tables to report_tables.md. Those files contain ESTIMATES, flagged
row by row; this script does not make any estimate itself.

HOW ROWS ARE SELECTED
Every number comes from an explicitly named CSV row: the SERIES list below
gives, per quantity, the years, the `metric` and the substrings that must
(and must not) appear in `scope`. `pick()` fails loudly unless exactly one
row matches. Nothing is interpolated or chained across data sets here.
Figures that exist only in a notes.md are named constants in the
"CONSTANTS FROM NOTES" block, each with its source.

RANGES (conservative interval arithmetic, NOT statistical confidence intervals)
    ratio_low  = numerator_low  / denominator_high
    ratio_high = numerator_high / denominator_low
    sums       : low = sum of lows,  high = sum of highs
    differences: low = a_low - b_high, high = a_high - b_low
Numerator and denominator errors are treated as independent and worst-case,
so the resulting bands are OUTER bounds; where errors are positively
correlated (same-sample ratios) the true uncertainty is narrower.
For a negative numerator the division uses whichever denominator bound gives
the wider interval.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cumulative_lib as CL  # noqa: E402  (shared with the folders' build_cumulative_estimate.py)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

F_UK = "01-british-railway-mania-1840s"
F_USRR = "02-us-railroads-1865-1895"
F_1920 = "03-us-1920s-radio-and-electric-utilities"
F_TEL = "04-dotcom-telecom-1996-2002"
F_SHALE = "05-us-shale-2010-2016"
F_AI = "06-ai-datacenters-2023-2026"

# --------------------------------------------------------------------------
# CONSTANTS FROM NOTES (not in any data.csv)
# --------------------------------------------------------------------------
# British railways: no debt/equity split exists before end-1847. The notes
# (01-.../notes.md, section 1 "Gaps") say the only defensible proxy is a
# labelled assumption that debt was 22-25% of paid-up capital (the observed
# 1847-49 range). Used ONLY to estimate debt already outstanding at end-1843
# so that "debt raised during the Mania" can be approximated. ASSUMPTION.
UK_PRE1847_DEBT_SHARE_LOW = 0.22
UK_PRE1847_DEBT_SHARE_HIGH = 0.25

# AI: calendar-year-2026 equivalent of Menlo's September-2026 annualised
# run-rate. Researcher's own estimate, 06-.../notes.md section 4 Inferences:
# "a rough calendar-2026 equivalent of Menlo's series is ~$90-130bn". The
# notes give no central value; the midpoint is used as centre and labelled so.
AI_CAL2026_REV_LOW = 90.0
AI_CAL2026_REV_HIGH = 130.0

# Prior work, quoted not recomputed (00-prior-work/notes.md, sections 2-3).
# RBC PH&N (25 Jun 2026): capex / TOTAL company revenue.
RBC_CAPEX_TO_REVENUE = {"Railroads 1869-1888 (20-yr avg)": 1.89,
                        "Dot-com 1997-2000 (4-yr avg)": 4.08,
                        "Big 5 hyperscalers 2026E": 0.36}
# RBC's inputs for the hyperscaler bar: capex $0.7tn on TOTAL revenue $2.0tn
# (2026E, Big 5). Used only as an alternative-denominator sensitivity row;
# RBC gives no range, so none is shown. Scope differs from the Fed numerators.
RBC_BIG5_TOTAL_REVENUE_2026E = 2000.0   # USD bn
# Dubach (17 May 2026, upd. 16 Aug 2026): hyperscaler capex guidance ($690bn)
# / AI-ATTRIBUTABLE revenue.
DUBACH_CAPEX_TO_AI_REVENUE = {"AI 2026, audit-grade revenue floor ($63.2bn)": 10.9,
                              "AI 2026, broad floor (~$72.5bn)": 9.5,
                              "AI 2026, reconciled midpoint ($123bn)": 5.6,
                              "1990s telecom peak (coverage ~28%)": 3.5}

# --------------------------------------------------------------------------
# interval helpers: a value is a tuple (central, low, high) or None
# --------------------------------------------------------------------------


def iv(c, l=None, h=None):
    c = float(c)
    l = c if l is None or l == "" else float(l)
    h = c if h is None or h == "" else float(h)
    return (c, min(l, h, c), max(l, h, c))


def add(a, b):
    if a is None or b is None:
        return None
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    if a is None or b is None:
        return None
    return (a[0] - b[0], a[1] - b[2], a[2] - b[1])


def div(n, d):
    """Interval division for a strictly positive denominator."""
    if n is None or d is None:
        return None
    if d[1] <= 0 or d[0] <= 0:
        return None
    lo = min(n[1] / d[2], n[1] / d[1])
    hi = max(n[2] / d[1], n[2] / d[2])
    return (n[0] / d[0], lo, hi)


# --------------------------------------------------------------------------
# CSV access
# --------------------------------------------------------------------------
_cache = {}


def load(folder):
    if folder not in _cache:
        path = os.path.join(ROOT, folder, "data.csv")
        with open(path, newline="", encoding="utf-8") as f:
            _cache[folder] = list(csv.DictReader(f))
    return _cache[folder]


def pick(folder, year, metric, must, must_not=(), fs=None):
    """Return ((c, l, h), quality_note) for exactly one CSV row."""
    hits = []
    for r in load(folder):
        if r["year"] != str(year) or r["metric"] != metric:
            continue
        if fs and r["flow_or_stock"] != fs:
            continue
        s = r["scope"]
        if all(m in s for m in must) and not any(x in s for x in must_not):
            hits.append(r)
    if len(hits) != 1:
        raise SystemExit("SELECTION ERROR %s %s %s %s -> %d rows" %
                         (folder, year, metric, must, len(hits)))
    r = hits[0]
    return (iv(r["value"], r["value_low"], r["value_high"]),
            r["quality_note"] + " || " + r["scope"])


def tag(note):
    n = note.lower()
    tags = []
    if "interpolat" in n:
        tags.append("interpolated")
    if "researcher estimate" in n or "assumption-driven" in n or \
            "not a sourced statistic" in n or "judgement estimate" in n:
        tags.append("researcher's estimate")
    if "search" in n and ("summary" in n or "snippet" in n or "result" in n):
        tags.append("seen second-hand")
    elif "snippet" in n:
        tags.append("seen second-hand")
    if "proxy" in n:
        tags.append("proxy")
    return tags


def yrs(a, b):
    return list(range(a, b + 1))


# --------------------------------------------------------------------------
# SERIES DEFINITIONS (the explicit row selection)
# Each selection: (quantity, [years], metric, [must], [must_not], fs,
#                  csv_year or None)
# quantities: revenue, debt_raised, debt_out, obs, obs_leases, obs_guar,
#             cap_raised (debt + equity raised in year), capex, cap_stock
# --------------------------------------------------------------------------
POORS = "Poor's Manual basis"
ICC = "ICC reporting roads"
S29 = "29 US-focused public shale E&Ps"
UTIL = "US public utilities, ALL types"
ELEC = "commercial (privately owned) central electric stations"

SERIES = [
    # ------------------------------------------------------------ 1. UK
    dict(
        key="uk_rail", short="UK railways (GBP m)", bubble="British Railway Mania",
        series="UK railways (primary returns; Mitchell capital before 1847)",
        folder=F_UK, unit="GBP m", years=yrs(1843, 1855),
        fin="cap_raised", cum_fin_from=1844, cum_rev_from=1844,
        cum_debt_from=None,          # no debt/equity split before end-1847
        sel=[
            # revenue: years ending 30 June for 1843-48 (Lardner), calendar
            # years 1849-55 (Board of Trade)
            ("revenue", yrs(1843, 1848), "revenue",
             ["12 months ending 30 June"], [], "flow", None),
            ("revenue", yrs(1849, 1855), "revenue",
             ["UK gross receipts, calendar year"], [], "flow", None),
            ("debt_out", [1847], "debt_outstanding",
             ["paid by lenders on debentures"], [], "stock", None),
            ("debt_out", [1848], "debt_outstanding",
             ["loans and debentures to 1 Jan 1849"], [], "stock", None),
            ("debt_out", yrs(1849, 1855), "debt_outstanding",
             ["UK railway loans and debentures raised, at 31 Dec"], [], "stock", None),
            # debt flows are NET changes in the loan stock
            ("debt_raised", [1848], "debt_raised",
             ["paid up in loans during 1848"], [], "flow", None),
            ("debt_raised", yrs(1849, 1855), "debt_raised",
             ["net increase in loans/debentures during year"], [], "flow", None),
            ("cap_raised", yrs(1843, 1847), "total_capital_raised",
             ["capital raised in year, shares + loans (Mitchell series)"], [], "flow", None),
            ("cap_raised", [1848], "total_capital_raised",
             ["shares + loans raised during 1848"], [], "flow", None),
            ("cap_raised", yrs(1849, 1855), "total_capital_raised",
             ["UK money raised by shares and loans during year"], [], "flow", None),
            ("capex", yrs(1843, 1855), "capex",
             ["UK railway investment"], [], "flow", None),
            ("cap_stock", yrs(1843, 1846), "total_capital_outstanding",
             ["Mitchell series"], [], "stock", None),
            ("cap_stock", [1847], "total_capital_outstanding",
             ["shares + loans paid up to 1 Jan 1848"], [], "stock", None),
            ("cap_stock", [1848], "total_capital_outstanding",
             ["shares + loans raised to 1 Jan 1849"], [], "stock", None),
            ("cap_stock", yrs(1849, 1855), "total_capital_outstanding",
             ["UK total raised by shares and loans to 31 Dec"], [], "stock", None),
            # for the off-balance-sheet equivalent (uncalled share liability)
            ("_nominal", yrs(1844, 1850), "other",
             ["nominal (fully-called) share value of NEW railways"], [], "stock", None),
            ("_paid", yrs(1844, 1850), "other",
             ["amount actually paid up on shares of NEW railways"], [], "stock", None),
            # half-year Jul-Dec 1848 bridges June-year and calendar-year revenue
            ("_rev_extra", [1848], "other",
             ["HALF-YEAR 1 July - 31 Dec 1848"], [], "flow", None),
            ("_cap1843", [1843], "total_capital_outstanding",
             ["Mitchell series"], [], "stock", None),
        ],
        flags={
            "all": "debt flows are net changes in loan stock",
            1843: "revenue year ends 30 June", 1844: "revenue year ends 30 June",
            1845: "revenue year ends 30 June", 1846: "revenue year ends 30 June",
            1847: "revenue year ends 30 June; first year with debt/equity split",
            1848: "revenue year ends 30 June; cumulative revenue adds Jul-Dec 1848 half-year",
        },
    ),
    # ------------------------------------------------------ 2a. US rail Poor's
    dict(
        key="us_rail_poors", short="US railroads, Poor's basis (USD m)", bubble="US railroads",
        series="US railroads, Poor's Manual basis (1867, 1871-1890)",
        folder=F_USRR, unit="USD m", years=[1867] + yrs(1871, 1890),
        fin="cap_raised", cum_fin_from=1872, cum_rev_from=1872,
        cum_debt_from=1872, zero_ok={"debt_raised": [1876]},
        sel=[
            ("revenue", [1867] + yrs(1871, 1890), "revenue",
             [POORS, "total traffic earnings"], [], "flow", None),
            ("debt_out", [1867] + yrs(1872, 1890), "debt_outstanding",
             [POORS, "year); bonded debt"], [], "stock", None),
            ("debt_out", [1871], "debt_outstanding",
             [POORS, "ALL debt"], [], "stock", None),
            ("debt_raised", yrs(1872, 1875) + yrs(1877, 1890), "debt_raised",
             [POORS, "net change in bonded debt"], [], "flow", None),
            ("cap_raised", yrs(1871, 1890), "total_capital_raised",
             [POORS], [], "flow", None),
            ("capex", yrs(1877, 1890), "capex",
             [POORS, "PROXY"], [], "flow", None),
            ("cap_stock", [1867] + yrs(1871, 1890), "total_capital_outstanding",
             [POORS], [], "stock", None),
        ],
        flags={
            "all": "capital at par incl. watered stock = upper bound; capex is a weak book-change proxy",
            1867: "isolated benchmark year",
            1871: "debt is ALL debt (residual), not bonded debt",
            1872: "debt incl. other/floating debt", 1873: "debt incl. other/floating debt",
            1874: "debt incl. other/floating debt", 1875: "debt incl. other/floating debt",
            1876: "definition break: debt flow not computable (counted as 0 in cumulative); total-capital flow is an ARTEFACT",
            1877: "total-capital flow overstated (1876 base on narrower definition)",
            1890: "Poor's basis; do not chain to ICC 1890",
        },
        blank_ratio={"fin_flow_over_rev": [1876]},
    ),
    # ------------------------------------------------------ 2b. US rail ICC
    dict(
        key="us_rail_icc", short="US railroads, ICC basis, FY to June (USD m)", bubble="US railroads",
        series="US railroads, ICC basis (fiscal years to 30 June, 1890-1897)",
        folder=F_USRR, unit="USD m", years=yrs(1890, 1897),
        fin="cap_raised", cum_fin_from=1891, cum_rev_from=1891,
        cum_debt_from=1891,
        sel=[
            ("revenue", yrs(1890, 1897), "revenue", [ICC, "operating revenue"], [], "flow", None),
            ("debt_out", yrs(1890, 1897), "debt_outstanding", [ICC, "funded debt unmatured"], [], "stock", None),
            ("debt_raised", yrs(1891, 1897), "debt_raised", [ICC, "net change in funded debt"], [], "flow", None),
            ("cap_raised", yrs(1891, 1897), "total_capital_raised", [ICC], [], "flow", None),
            ("capex", yrs(1891, 1897), "capex", [ICC, "PROXY"], [], "flow", None),
            ("cap_stock", yrs(1890, 1897), "total_capital_outstanding", [ICC], [], "stock", None),
        ],
        flags={
            "all": "fiscal year ends 30 June; capital at par, gross of intercorporate holdings; cumulatives restart at FY1891 (not chained to Poor's)",
            1894: "first full bust year (FY to June 1894)",
            1896: "debt falls through conversion of defaulted bonds to preferred stock, not repayment",
            1897: "debt falls through conversion of defaulted bonds to preferred stock, not repayment",
        },
    ),
    # ------------------------------------------------------ 3a. 1920s utilities
    dict(
        key="us_utilities", short="US electric utilities (USD m)", bubble="US 1920s electric utilities",
        series="US electric utilities (operating level; issuance = ALL public utilities)",
        folder=F_1920, unit="USD m", years=yrs(1920, 1932),
        fin="cap_raised", cum_fin_from=1925, cum_rev_from=1925,
        cum_debt_from=1925,
        sel=[
            ("revenue", yrs(1920, 1932), "revenue",
             ["ULTIMATE consumers (no inter-utility double counting)"],
             ["census measure, duplicate"], "flow", None),
            # operating-company debt, DERIVED from interest paid at assumed 5.25%
            ("debt_out", [1922, 1927, 1932], "debt_outstanding",
             [ELEC, "implied interest-bearing debt"], [], "stock", None),
            # estimated debt raised: ALL public utilities x all-corporate bond share
            ("debt_raised", yrs(1925, 1932), "debt_raised",
             [UTIL, "estimated bonds"], [], "flow", None),
            ("cap_raised", yrs(1920, 1924), "total_capital_raised",
             [UTIL, "gross securities"], [], "flow", None),
            ("cap_raised", yrs(1925, 1932), "total_capital_raised",
             [UTIL, "NEW CAPITAL only"], [], "flow", None),
            ("capex", yrs(1920, 1932), "capex",
             ["new CONSTRUCTION put in place"], [], "flow", None),
            ("cap_stock", [1922, 1927, 1932], "total_capital_outstanding",
             [ELEC, "total book assets"], [], "stock", None),
            # holding-company layer = off-balance-sheet equivalent
            ("obs", [1932], "debt_outstanding",
             ["OFF-BALANCE-SHEET/HOLDING-LAYER: ILLUSTRATIVE industry-wide"], [], "stock", None),
            ("_obs_floor", [1932], "debt_outstanding",
             ["OFF-BALANCE-SHEET/HOLDING-LAYER: IDENTIFIED holding-layer debt"], [], "stock", None),
        ],
        flags={
            "all": "issuance series covers ALL public utilities incl. holding companies (broader than electric revenue) -> flow ratios are upper-side indicative; operating debt derived from interest paid at assumed 5.25%",
            1920: "capital raised is GROSS incl. refunding", 1921: "capital raised is GROSS incl. refunding",
            1922: "capital raised is GROSS incl. refunding", 1923: "capital raised is GROSS incl. refunding",
            1924: "capital raised is GROSS incl. refunding",
            1928: "debt share borrowed from all-corporate mix, likely understates utility debt",
            1929: "debt share borrowed from all-corporate mix, likely understates utility debt",
            1932: "holding-layer line is an order-of-magnitude estimate (debt + preferred), not a sourced statistic",
        },
    ),
    # ------------------------------------------------------ 3b. RCA (radio)
    dict(
        key="us_rca", short="RCA / radio (USD m)", bubble="US 1920s radio",
        series="RCA (radio; equity-financed contrast case)",
        folder=F_1920, unit="USD m", years=yrs(1921, 1933),
        fin=None, cum_fin_from=None, cum_rev_from=1921, cum_debt_from=None,
        sel=[
            ("revenue", yrs(1921, 1933), "revenue",
             ["RCA (Radio Corporation of America) - gross income"], [], "flow", None),
            ("debt_out", yrs(1921, 1933), "debt_outstanding",
             ["RCA - funded debt"], [], "stock", None),
            ("debt_raised", yrs(1924, 1928), "debt_raised", ["RCA - bonds/notes issued"], [], "flow", None),
            ("debt_raised", [1929], "debt_raised", ["RCA - new long-term liabilities in 1929"], [], "flow", None),
            ("debt_raised", [1932], "debt_raised", ["RCA - debentures"], [], "flow", None),
            ("cap_stock", yrs(1921, 1933), "total_capital_outstanding",
             ["RCA - total assets"], [], "stock", None),
        ],
        flags={
            "all": "capital stock column = total assets (balance-sheet total)",
            1929: "debt is 32.0 related-party advance from GE/Westinghouse (Victor purchase) of 34.7; first year consolidating Victor",
            1930: "advance converted to stock; revenue incl. manufacturing taken over from GE/Westinghouse",
        },
    ),
    # ------------------------------------------------------ 4a. telecom
    dict(
        key="us_telecom", short="US telecom carriers (USD bn)", bubble="Telecom 1996-2002",
        series="US telecom carriers (debt = IRS SOI corporate balance sheets; debt raised = derived net change)",
        folder=F_TEL, unit="USD bn", years=yrs(1995, 2003),
        fin="capex", cum_fin_from=1996, cum_rev_from=1996,
        cum_debt_from=1996,           # annual net change in IRS SOI debt stock
        sel=[
            ("revenue", yrs(1995, 2002), "revenue",
             ["US telecom carriers: total telecommunications revenues"], [], "flow", None),
            ("capex", yrs(1995, 2001), "capex",
             ["US telecom carriers: telephone and other communications services"], [], "flow", None),
            # debt stock: IRS Statistics of Income, all US telecom corporations,
            # notes and bonds payable (short + long), year-end
            ("debt_out", yrs(1995, 2003), "debt_outstanding",
             ["US telecom corporations, IRS SOI balance sheet, notes and bonds payable (short + long)"],
             [], "stock", None),
            # debt raised: DERIVED net change in that stock (not gross issuance)
            ("debt_raised", yrs(1996, 2003), "debt_raised",
             ["US telecom corporations, IRS SOI: NET change in notes and bonds payable during year"],
             [], "flow", None),
            # CSV's own cumulative row, used only as a cross-check in the memo
            ("_cum_debt_row", [2001], "debt_raised",
             ["US telecom corporations, IRS SOI: CUMULATIVE NET change in notes and bonds payable 1996-2001"],
             [], "flow", None),
            # SUPERSEDED placeholder (45% of global gross issuance): kept only
            # as a labelled gross-issuance sensitivity row
            ("_gross_placeholder", [2001], "debt_raised",
             ["US telecom carriers: CUMULATIVE gross debt raised 1996-2001", "RESEARCHER ESTIMATE"], [], "flow", None),
            # cross-check series (memo only)
            ("_ilec_debt", [1995, 2001], "debt_outstanding",
             ["US telecom ILECs only", "notes payable + current maturities + total long-term debt"], [], "stock", None),
            ("_holdco_ltd", [1995, 2001], "debt_outstanding",
             ["US telecom holding companies of FCC reporting carriers"], [], "stock", None),
            ("_snc", [2001], "debt_outstanding",
             ["US telecom AND cable: syndicated loan commitments"], [], "stock", None),
            ("_broad513", [2001], "debt_outstanding",
             ["US telecom + broadcasting + cable corporations"], [], "stock", None),
            # vendor financing commitments (peak ~end-2000, GLOBAL customers)
            ("obs", [2000], "debt_outstanding",
             ["OFF-BALANCE-SHEET: vendor financing COMMITMENTS, five largest"], [], "stock", None),
            ("obs", [2001], "debt_outstanding",
             ["OFF-BALANCE-SHEET: vendor financing COMMITMENTS, five largest"], [], "stock", 2000),
            ("_obs_drawn", [2000], "debt_outstanding",
             ["OFF-BALANCE-SHEET: vendor financing actually DRAWN"], [], "stock", None),
            # alternative "new revenue" denominators (sensitivity table only)
            ("_rev_clec", [2001], "revenue",
             ["US telecom carriers: CAPs/CLECs gross revenue"], [], "flow", None),
            ("_rev_ldpl", [2001], "revenue",
             ["US telecom carriers: long distance private line"], [], "flow", None),
            # GLOBAL memo items - never divided by US revenue
            ("_global_debt", [2001], "debt_raised",
             ["global telecom: CUMULATIVE gross debt raised 1996-2001"], [], "flow", None),
            ("_global_total", [2001], "total_capital_raised",
             ["global telecom: CUMULATIVE debt + equity raised 1996-2001"], [], "flow", None),
        ],
        flags={
            "all": "debt stock = IRS SOI tax-return balance sheets of all US telecom corporations (includes pre-boom legacy debt; excludes partnerships and foreign-incorporated issuers); debt raised = DERIVED NET change in that stock, not gross issuance; revenue is FCC all-telecom revenue incl. legacy (a different population from the IRS filers)",
            1998: "IRS industry classification changes from SIC 4825 to NAICS 513300 between 1997 and 1998",
            2001: "vendor commitments are the end-2000 peak, global customers",
            2002: "IRS industry now includes cable distribution (NAICS-2002 group 517): stock and net change not like-for-like (ex-cable roughly 35-45 lower); net fall includes debt cancelled in bankruptcy; revenue preliminary; no 2002 capex in data",
            2003: "no revenue or capex in data for 2003 - amounts only; fall in debt includes debt cancelled in bankruptcy",
        },
    ),
    # ------------------------------------------------------ 4b. dot-com
    dict(
        key="us_dotcom", short="US dot-com (USD bn)", bubble="Dot-com 1995-2002",
        series="US internet companies (equity only; debt negligible, not quantified)",
        folder=F_TEL, unit="USD bn", years=yrs(1995, 2003),
        fin="cap_raised", cum_fin_from=1995, cum_rev_from=1998,
        cum_debt_from=None,
        sel=[
            ("revenue", yrs(1998, 2003), "revenue",
             ["US internet companies (proxy): retail e-commerce sales + online advertising"], [], "flow", None),
            ("cap_raised", yrs(1995, 2003), "total_capital_raised",
             ["US internet companies (proxy): VC Internet-related + tech IPO proceeds"], [], "flow", None),
        ],
        flags={
            "all": "capital = internet VC + tech IPO proceeds (upper-bound proxy, equity only); revenue = retail e-commerce + online ads (narrow proxy); no debt row exists",
        },
    ),
    # ------------------------------------------------------ 5a. shale S29
    dict(
        key="us_shale_s29", short="Shale, 29 public E&Ps (USD bn)", bubble="US shale",
        series="29 public shale E&Ps (S29, survivors only, same-sample)",
        folder=F_SHALE, unit="USD bn", years=yrs(2010, 2018),
        fin="capex", cum_fin_from=2010, cum_rev_from=2010,
        cum_debt_from=2011,
        sel=[
            ("revenue", yrs(2010, 2018), "revenue", [S29], [], "flow", None),
            ("debt_out", yrs(2010, 2018), "debt_outstanding", [S29], [], "stock", None),
            ("debt_raised", yrs(2011, 2018), "debt_raised", [S29], [], "flow", None),
            ("cap_raised", yrs(2011, 2018), "total_capital_raised", [S29], [], "flow", None),
            ("capex", yrs(2010, 2018), "capex", [S29], [], "flow", None),
        ],
        flags={
            "all": "survivors only (bankrupt firms excluded); long-term debt only; debt and capital flows are NET",
            2010: "revenue inflated by downstream/international segments", 2011: "revenue inflated by downstream/international segments",
            2012: "revenue inflated by downstream/international segments", 2013: "revenue inflated by downstream/international segments",
        },
    ),
    # ------------------------------------------------------ 5b. shale sector
    dict(
        key="us_shale_sector", short="Shale sector, cross-universe (USD bn)", bubble="US shale",
        series="Shale sector, cross-universe (broad E&P debt / derived value of all shale output) - indicative",
        folder=F_SHALE, unit="USD bn", years=[2010, 2014, 2015],
        fin=None, cum_fin_from=None, cum_rev_from=None, cum_debt_from=None,
        sel=[
            ("revenue", [2010, 2014, 2015], "revenue",
             ["DERIVED gross value of all US tight oil + shale gas"], [], "flow", None),
            ("debt_out", [2010], "debt_outstanding",
             ["US upstream (E&P) companies excluding ExxonMobil and Chevron - total debt"], ["4Q14"], "stock", None),
            ("debt_out", [2014], "debt_outstanding",
             ["US upstream (E&P) companies excluding ExxonMobil and Chevron - total debt at 4Q14"], [], "stock", None),
            ("debt_out", [2015], "debt_outstanding",
             ["Top 63 North American E&Ps"], [], "stock", None),
        ],
        flags={
            "all": "numerator and denominator come from DIFFERENT company universes; indicative only",
            2015: "debt universe changes to 63 rated North American E&Ps (incl. Canadian)",
        },
    ),
    # ------------------------------------------------------ 6a. AI market
    dict(
        key="ai_market", short="AI market: Fed Fig. A / Menlo run-rate (USD bn)", bubble="AI / data centres",
        series="AI market: Fed Fig. A debt, 5-hyperscaler capex, Menlo revenue (annualised run-rate)",
        folder=F_AI, unit="USD bn", years=yrs(2022, 2026),
        fin="capex", cum_fin_from=2023, cum_rev_from=2023,
        cum_debt_from=2022, zero_ok={"revenue": [2022]},
        sel=[
            ("revenue", yrs(2023, 2026), "revenue",
             ["Menlo enterprise generative-AI DEPLOYMENT spend"], [], "flow", None),
            ("debt_raised", yrs(2022, 2026), "debt_raised",
             ["Fed FSR Box 2.2 Fig A: total debt issuance"], [], "flow", None),
            ("debt_out", [2026], "debt_outstanding",
             ["Fed FSR Box 2.2: outstanding PUBLIC debt"], [], "stock", None),
            ("capex", yrs(2022, 2025), "capex",
             ["Five hyperscalers (Alphabet, Amazon, Meta, Microsoft, Oracle) total capex"], [], "flow", None),
            ("capex", [2026], "capex",
             ["Five hyperscalers calendar-2026 capex guidance"], [], "flow", None),
            # Tier 2 off-balance-sheet: ACTUAL debt raised by investees/SPVs (IMF)
            ("obs", [2026], "debt_raised",
             ["OFF-BALANCE-SHEET: IMF GFSR Oct 2026: portion of circular-deal debt"], [], "stock", None),
            # alternative denominators for the sensitivity table
            ("_rev_dev", [2026], "revenue", ["Menlo 2026: DEVELOPMENT spend"], [], "flow", None),
            ("_rev_labs", [2026], "revenue",
             ["OpenAI + Anthropic combined annualised revenue run-rate at Aug 2026"], [], "flow", None),
            ("_rev_ev", [2026], "revenue", ["Exponential View: generative-AI market"], [], "flow", None),
            ("_cum_issuance_row", [2026], "debt_outstanding", ["Cumulative Fed Fig A issuance"], [], "stock", None),
        ],
        flags={
            "all": "Fed Fig. A values are 'about' values from a prose chart description; gross issuance; revenue is an ANNUALISED RUN-RATE of enterprise spend (no consumer); capex is whole-company, global",
            2022: "debt covers Nov-Dec 2022 only; no Menlo figure (enterprise gen-AI revenue ~0, counted as 0 in cumulative)",
            2025: "debt source disagreement: Fed/BofA ~410 vs Morgan Stanley <225 (range 200-490)",
            2026: "debt covers Jan-Oct only; capex is guidance; revenue is Sept 2026 run-rate; public debt outstanding (>1,100) excludes most private credit; off-balance-sheet line = IMF ~320 investee/SPV debt (announced, overlaps Fig. A)",
        },
    ),
    # ------------------------------------------------------ 6b. AI seven firms
    dict(
        key="ai_seven", short="AI seven firms: Fed Fig. C / Menlo run-rate (USD bn)", bubble="AI / data centres",
        series="AI: seven firms, Fed Fig. C (on-balance-sheet debt + undiscounted commitments) / Menlo revenue",
        folder=F_AI, unit="USD bn", years=yrs(2022, 2026),
        fin=None, cum_fin_from=None, cum_rev_from=2023, cum_debt_from=None,
        sel=[
            ("revenue", yrs(2023, 2026), "revenue",
             ["Menlo enterprise generative-AI DEPLOYMENT spend"], [], "flow", None),
            ("debt_out", yrs(2022, 2026), "debt_outstanding",
             ["Fed FSR Box 2.2 Fig C: ON-BALANCE-SHEET debt of 7 firms"], [], "stock", None),
            ("obs_leases", yrs(2022, 2026), "other",
             ["Fed FSR Box 2.2 Fig C 'Leases yet to start'"], [], "stock", None),
            ("obs_guar", yrs(2022, 2026), "other",
             ["Fed FSR Box 2.2 Fig C 'Guarantees & contract commitments'"], [], "stock", None),
            ("obs", yrs(2022, 2026), "other",
             ["OFF-BALANCE-SHEET: total = Fed Fig C"], [], "stock", None),
        ],
        flags={
            "all": "debt is TOTAL company debt incl. pre-AI legacy debt; off-balance-sheet items are UNDISCOUNTED commitments, NOT debt, and overlap with debt raised by developers/SPVs; revenue is Menlo annualised run-rate",
            2026: "stocks at 2026:Q2; debt raised covers the first half of 2026 only",
        },
    ),
]

QUANT = ["revenue", "debt_raised", "debt_out", "obs", "obs_leases", "obs_guar",
         "cap_raised", "capex", "cap_stock",
         "cum_revenue", "cum_debt_raised", "cum_revenue_debt_matched", "cum_fin"]
RATIOS = ["debt_out_over_rev", "debt_out_plus_obs_over_rev", "obs_over_rev",
          "debt_raised_over_rev", "fin_flow_over_rev",
          "cum_fin_over_rev", "cap_stock_over_rev",
          "cum_debt_over_cum_rev", "cum_debt_plus_obs_over_cum_rev",
          "cum_debt_over_rev", "cum_debt_plus_obs_over_rev"]


def build(cfg):
    raw = {}       # (quantity, year) -> interval
    notes = {}     # (quantity, year) -> quality note
    for q, years, metric, must, must_not, fs, csv_year in cfg["sel"]:
        for y in years:
            v, n = pick(cfg["folder"], csv_year or y, metric, must, must_not, fs)
            if (q, y) in raw:
                raise SystemExit("duplicate selection %s %s %s" % (cfg["key"], q, y))
            raw[(q, y)] = v
            notes[(q, y)] = n
    zero_ok = cfg.get("zero_ok", {})
    blank = cfg.get("blank_ratio", {})
    out = []
    cum = {"rev": None, "revd": None, "debt": None, "fin": None}
    broken = {"rev": False, "revd": False, "debt": False, "fin": False}

    def step(name, start, q, y):
        if start is None or y < start or broken[name]:
            return None
        v = raw.get((q, y))
        if v is None:
            if y in zero_ok.get(q, []):
                v = iv(0.0)
            else:
                broken[name] = True
                cum[name] = None
                return None
        cum[name] = v if cum[name] is None else add(cum[name], v)
        return cum[name]

    for y in cfg["years"]:
        row = {"bubble": cfg["bubble"], "series": cfg["series"], "key": cfg["key"],
               "short": cfg["short"],
               "unit": cfg["unit"], "year": y}
        v = {q: raw.get((q, y)) for q in
             ["revenue", "debt_raised", "debt_out", "obs", "obs_leases",
              "obs_guar", "cap_raised", "capex", "cap_stock"]}
        fl = []
        if cfg["flags"].get(y):
            fl.append(cfg["flags"][y])

        # ---- series-specific derived quantities --------------------------
        if cfg["key"] == "uk_rail":
            # off-balance-sheet equivalent: uncalled liability on partly-paid
            # shares of NEW London-listed railways (subset of the industry)
            if ("_nominal", y) in raw:
                v["obs"] = sub(raw[("_nominal", y)], raw[("_paid", y)])
                fl.append("off-balance-sheet line = uncalled share liability, new London-listed railways only (subset)")
        if cfg["key"] == "ai_seven":
            # net change in the seven firms' on-balance-sheet debt (derived)
            if ("debt_out", y - 1) in raw and v["debt_out"]:
                v["debt_raised"] = sub(v["debt_out"], raw[("debt_out", y - 1)])
                fl.append("debt raised = derived net change in Fig. C debt")

        # ---- cumulatives --------------------------------------------------
        fin_q = cfg["fin"]
        v["cum_revenue"] = step("rev", cfg["cum_rev_from"], "revenue", y)
        if cfg["key"] == "uk_rail" and y == 1848 and v["cum_revenue"]:
            cum["rev"] = add(cum["rev"], raw[("_rev_extra", 1848)])
            v["cum_revenue"] = cum["rev"]
        v["cum_debt_raised"] = step("debt", cfg["cum_debt_from"], "debt_raised", y)
        v["cum_revenue_debt_matched"] = step("revd", cfg["cum_debt_from"], "revenue", y)
        v["cum_fin"] = step("fin", cfg["cum_fin_from"], fin_q, y) if fin_q else None

        if cfg["key"] == "uk_rail" and v["debt_out"]:
            # ASSUMPTION-BASED: debt raised since end-1843 = debt outstanding
            # minus (22-25% of end-1843 paid-up capital)
            c43 = raw[("_cap1843", 1843)]
            mid = (UK_PRE1847_DEBT_SHARE_LOW + UK_PRE1847_DEBT_SHARE_HIGH) / 2
            base = (c43[0] * mid, c43[1] * UK_PRE1847_DEBT_SHARE_LOW,
                    c43[2] * UK_PRE1847_DEBT_SHARE_HIGH)
            v["cum_debt_raised"] = sub(v["debt_out"], base)
            v["cum_revenue_debt_matched"] = v["cum_revenue"]
            fl.append("cumulative debt raised since end-1843 is ASSUMPTION-BASED (pre-1847 debt share 22-25%)")
        if cfg["key"] == "ai_seven" and y >= 2023:
            # increment in on-balance-sheet debt since end-2022
            v["cum_debt_raised"] = sub(v["debt_out"], raw[("debt_out", 2022)])
            v["cum_revenue_debt_matched"] = v["cum_revenue"]

        # ---- ratios -------------------------------------------------------
        rev = v["revenue"]
        fin_flow = v.get(fin_q) if fin_q else None
        r = {}
        r["debt_out_over_rev"] = div(v["debt_out"], rev)
        r["debt_out_plus_obs_over_rev"] = div(add(v["debt_out"], v["obs"]), rev)
        r["obs_over_rev"] = div(v["obs"], rev)
        r["debt_raised_over_rev"] = div(v["debt_raised"], rev)
        r["fin_flow_over_rev"] = div(fin_flow, rev)
        r["cum_fin_over_rev"] = div(v["cum_fin"], rev)
        r["cap_stock_over_rev"] = div(v["cap_stock"], rev)
        r["cum_debt_over_cum_rev"] = div(v["cum_debt_raised"], v["cum_revenue_debt_matched"])
        r["cum_debt_plus_obs_over_cum_rev"] = div(add(v["cum_debt_raised"], v["obs"]),
                                                  v["cum_revenue_debt_matched"])
        r["cum_debt_over_rev"] = div(v["cum_debt_raised"], rev)
        r["cum_debt_plus_obs_over_rev"] = div(add(v["cum_debt_raised"], v["obs"]), rev)
        for name, ys in blank.items():
            if y in ys:
                r[name] = None

        # ---- provenance tags ---------------------------------------------
        for q in ["revenue", "debt_raised", "debt_out", "obs", "cap_raised", "capex", "cap_stock"]:
            n = notes.get((q, y))
            if n:
                for t in tag(n):
                    fl.append("%s: %s" % (q, t))
        row.update(v)
        row.update(r)
        row["fin_basis"] = {"cap_raised": "debt+equity raised", "capex": "capex",
                            None: ""}[fin_q]
        row["flags"] = "; ".join(dict.fromkeys(fl))
        out.append(row)
    return out, raw


# --------------------------------------------------------------------------
# peak / bust rows
# --------------------------------------------------------------------------
PEAKS = [
    ("uk_rail", 1847, "peak (investment peak; revenue to 30 June 1847)"),
    ("uk_rail", 1849, "bust (share-price and dividend trough)"),
    ("us_rail_poors", 1873, "peak (first wave)"),
    ("us_rail_poors", 1877, "bust (revenue trough after 1873)"),
    ("us_rail_poors", 1883, "peak (second wave)"),
    ("us_rail_poors", 1885, "bust (after 1884)"),
    ("us_rail_icc", 1893, "peak (FY to June 1893, pre-panic)"),
    ("us_rail_icc", 1894, "bust (FY to June 1894)"),
    ("us_utilities", 1927, "boom (census year with debt stock)"),
    ("us_utilities", 1930, "peak (revenue and issuance peak)"),
    ("us_utilities", 1932, "bust (holding-company collapse)"),
    ("us_rca", 1929, "peak"),
    ("us_rca", 1932, "bust"),
    ("us_telecom", 2000, "peak (capex peak)"),
    ("us_telecom", 2001, "peak (revenue peak and debt-stock peak)"),
    ("us_telecom", 2002, "bust"),
    ("us_dotcom", 2000, "peak"),
    ("us_dotcom", 2002, "bust"),
    ("us_shale_s29", 2014, "peak"),
    ("us_shale_s29", 2016, "bust (revenue trough)"),
    ("us_shale_sector", 2014, "peak"),
    ("us_shale_sector", 2015, "bust (first year)"),
    ("ai_market", 2026, "latest (not a known peak)"),
    ("ai_seven", 2026, "latest (2026:Q2 stocks)"),
]


# --------------------------------------------------------------------------
# CUMULATIVE STEP: cumulative debt against cumulative revenue over each boom
# --------------------------------------------------------------------------
# (csv series name, folder, label, key of the existing series that carries the
#  off-balance-sheet line or None, marked year, role of that year, what the
#  cumulative debt is, note on what is estimated)
CUM_SERIES = [
    ("UK railways", F_UK, "British railways (GBP m)", "uk_rail", 1847, "break",
     "stock less estimated end-1843 stock", "end-1843 debt (loan share of capital)"),
    ("US railroads, first wave (1868-1878)", F_USRR, "US railroads, first wave (USD m)", None, 1873, "break",
     "stock less end-1867 stock", "revenue and debt of 1868-70"),
    ("US railroads, second wave (1879-1890)", F_USRR, "US railroads, second wave (USD m)", None, 1884, "break",
     "stock less end-1878 stock", "nothing"),
    ("US railroads, continuous (1868-1897)", F_USRR, "US railroads, continuous 1868-1897 (USD m)", None, 1893,
     "peak before the 1893 panic (fiscal year)", "stock less end-1867 stock; ICC changes added from fiscal 1891",
     "revenue and debt of 1868-70; splice of two sources from 1891"),
    ("US electric utilities", F_1920, "US electric utilities (USD m)", "us_utilities", 1931, "break",
     "estimated stock less estimated end-1921 stock",
     "end-1921 debt; debt between the 1922, 1927 and 1932 benchmarks; interpolated revenue years"),
    ("RCA (radio)", F_1920, "RCA / radio (USD m)", None, 1929, "peak",
     "stock (end-1920 debt assumed nil)", "end-1920 debt assumed nil"),
    ("US telecom carriers", F_TEL, "US telecom carriers (USD bn)", "us_telecom", 2001, "break",
     "stock less end-1995 stock", "2003 revenue only"),
    ("US dot-com (internet companies)", F_TEL, "US dot-com (USD bn)", None, 2000, "break",
     "zero by construction (no debt data)", "debt assumed zero; revenue of 1995-97"),
    ("US shale, 29 public producers", F_SHALE, "Shale, 29 public producers (USD bn)", None, 2014, "break",
     "stock less estimated end-2009 stock", "net debt raised in 2010"),
    ("AI, composite calendar-year revenue", F_AI, "AI, composite calendar-year revenue (USD bn)", "ai_market", 2026,
     "latest", "running sum of gross issuance since Nov 2022",
     "all revenue (composite estimate); debt is gross issuance, Jan-Oct for 2026"),
    ("AI, Menlo enterprise run-rate", F_AI, "AI, Menlo run-rate converted to calendar years (USD bn)", "ai_market", 2026,
     "latest", "running sum of gross issuance since Nov 2022",
     "all revenue (run-rate integrated to calendar years); debt is gross issuance, Jan-Oct for 2026"),
]
CUM_Q = ["debt_out", "cum_debt", "revenue", "cum_revenue", "obs", "cum_revenue_above_preboom"]
CUM_R = ["cum_debt_over_cum_rev", "cum_debt_over_rev", "debt_out_over_rev",
         "cum_debt_plus_obs_over_cum_rev", "cum_debt_plus_obs_over_rev",
         "cum_debt_over_cum_rev_above_preboom"]
EST_SHARE_FLAG = 0.10   # a point is marked "estimated" if its cumulative debt is estimated or
                        # more than this share of its cumulative revenue comes from estimated years


def cumulative_rows(by_key):
    out = []
    for name, folder, label, obs_key, mark_year, role, debt_def, est_note in CUM_SERIES:
        rows = [r for r in CL.read_cumulative(os.path.join(ROOT, folder)) if r["series"] == name]
        if not rows:
            raise SystemExit("CUMULATIVE: series %r not found in %s/cumulative_estimate.csv" % (name, folder))
        pre = [r for r in rows if r["boom_year"] == 0]
        rev0 = pre[0]["revenue"] if pre else None
        obs_by_year = {}
        if obs_key:
            obs_by_year = {x["year"]: x["obs"] for x in by_key[obs_key] if x.get("obs")}
        est_rev = 0.0
        for r in rows:
            if r["boom_year"] < 1:
                continue
            d = dict(r)
            d.update(label=label, folder=folder, debt_def=debt_def, est_note=est_note,
                     role=role if r["year"] == mark_year else "")
            if r["revenue"] and r["revenue_basis"] == CL.EST:
                est_rev += r["revenue"][0]
            cr = r["cum_revenue"]
            d["est_rev_share"] = est_rev / cr[0] if cr and cr[0] > 0 else None
            d["point_estimated"] = (r["debt_basis"] == CL.EST or
                                    (d["est_rev_share"] or 0) > EST_SHARE_FLAG)
            d["obs"] = obs_by_year.get(r["year"])
            d["cum_debt_over_cum_rev"] = div(r["cum_debt"], cr)
            d["cum_debt_over_rev"] = div(r["cum_debt"], r["revenue"])
            d["debt_out_over_rev"] = div(r["debt_out"], r["revenue"])
            d["cum_debt_plus_obs_over_cum_rev"] = div(add(r["cum_debt"], d["obs"]), cr)
            d["cum_debt_plus_obs_over_rev"] = div(add(r["cum_debt"], d["obs"]), r["revenue"])
            # memo: revenue above the level of the year before the boom
            d["cum_revenue_above_preboom"] = None
            d["cum_debt_over_cum_rev_above_preboom"] = None
            if rev0 and cr:
                n = r["boom_year"]
                above = (cr[0] - n * rev0[0], cr[1] - n * rev0[2], cr[2] - n * rev0[1])
                if above[0] > 0:
                    d["cum_revenue_above_preboom"] = above
                    c = r["cum_debt"][0] / above[0]
                    if above[1] > 0:
                        d["cum_debt_over_cum_rev_above_preboom"] = div(r["cum_debt"], above)
                    else:      # the low bound of the denominator is not positive: no upper bound
                        d["cum_debt_over_cum_rev_above_preboom"] = (c, r["cum_debt"][1] / above[2], float("inf"))
            out.append(d)
    return out


def fr_open(t):
    """central (low-high), with 'no upper bound' when the high side is unbounded."""
    if t is None:
        return "n/a"
    if t[2] == float("inf"):
        nd = 1 if abs(t[0]) >= 10 else 2
        return "%s (%s\u2013no upper bound)" % (f(t[0], nd), f(t[1], nd))
    return CL.fr(t, True)


def est_text(d):
    s = d["est_rev_share"] or 0.0
    return "debt: %s; revenue: %.0f%% of the cumulative total from estimated years. Estimated: %s" % (
        d["debt_basis"], 100 * s, d["est_note"])


def cumulative_step(by_key):
    """Writes cumulative_by_year.csv; returns Markdown lines for report_tables.md."""
    rows = cumulative_rows(by_key)
    cols = ["series", "label", "unit", "year", "boom_year", "role"]
    for q in CUM_Q + CUM_R:
        cols += [q, q + "_low", q + "_high"]
    cols += ["debt_basis", "revenue_basis", "est_rev_share", "point_estimated", "cum_debt_definition", "source_file"]
    with open(os.path.join(HERE, "cumulative_by_year.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for d in rows:
            line = [d["series"], d["label"], d["unit"], d["year"], d["boom_year"], d["role"]]
            for q in CUM_Q + CUM_R:
                t = d.get(q)
                line += ["", "", ""] if t is None else [
                    "%.4f" % t[0], "%.4f" % t[1], "" if t[2] == float("inf") else "%.4f" % t[2]]
            line += [d["debt_basis"], d["revenue_basis"],
                     "" if d["est_rev_share"] is None else "%.4f" % d["est_rev_share"],
                     "yes" if d["point_estimated"] else "no", d["debt_def"],
                     d["folder"] + "/cumulative_estimate.csv"]
            w.writerow(line)

    md = ["", "## Cumulative debt against cumulative revenue (from the folders' cumulative_estimate.csv)\n",
          "These tables contain estimates. Each folder's cumulative_estimate.md documents them. "
          "\"Estimated\" in the basis columns means the value does not come straight from a source.\n"]
    marked = [d for d in rows if d["role"]]
    md.append("### Cumulative summary: at each bubble's break or peak year, and AI latest\n")
    md.append(md_table(
        ["Series", "Year", "Role", "Cumulative debt since boom start", "How cumulative debt is measured",
         "Cumulative revenue since boom start", "Cumulative debt / cumulative revenue",
         "Cumulative debt / that year's revenue", "Memo: debt outstanding / that year's revenue",
         "How much is estimated"],
        [[d["label"], str(d["year"]), d["role"], CL.fr(d["cum_debt"]), d["debt_def"], CL.fr(d["cum_revenue"]),
          CL.fr(d["cum_debt_over_cum_rev"], True), CL.fr(d["cum_debt_over_rev"], True),
          CL.fr(d["debt_out_over_rev"], True), est_text(d)] for d in marked]) + "\n")
    md.append("### Cumulative summary with the off-balance-sheet line (kept separate; shown where the project has one)\n")
    with_obs = [d for d in rows if d["obs"] and (d["role"] or (d["series"] == "US electric utilities" and d["year"] == 1932)
                                                 or (d["series"] == "US telecom carriers" and d["year"] == 2000))]
    md.append(md_table(
        ["Series", "Year", "Off-balance-sheet line", "Cumulative debt / cumulative revenue", "with the line added",
         "Cumulative debt / that year's revenue", "with the line added"],
        [[d["label"], str(d["year"]), CL.fr(d["obs"]), CL.fr(d["cum_debt_over_cum_rev"], True),
          CL.fr(d["cum_debt_plus_obs_over_cum_rev"], True), CL.fr(d["cum_debt_over_rev"], True),
          CL.fr(d["cum_debt_plus_obs_over_rev"], True)] for d in with_obs]) + "\n")
    md.append("### Cumulative memo: revenue above the pre-boom level\n")
    md.append(md_table(
        ["Series", "Year", "Revenue in the year before the boom", "Cumulative revenue",
         "Cumulative revenue above the pre-boom level", "Cumulative debt / cumulative revenue",
         "Cumulative debt / cumulative revenue above the pre-boom level"],
        [[d["label"], str(d["year"]),
          CL.fr([x for x in CL.read_cumulative(os.path.join(ROOT, d["folder"]))
                 if x["series"] == d["series"] and x["boom_year"] == 0][0]["revenue"]),
          CL.fr(d["cum_revenue"]), CL.fr(d["cum_revenue_above_preboom"]),
          CL.fr(d["cum_debt_over_cum_rev"], True), fr_open(d["cum_debt_over_cum_rev_above_preboom"])]
         for d in marked if d["cum_revenue_above_preboom"]]) + "\n")
    for name, folder, label, obs_key, mark_year, role, debt_def, est_note in CUM_SERIES:
        md.append("### Cumulative by year: %s\n" % label)
        md.append("Cumulative debt = %s. Source: %s/cumulative_estimate.csv\n" % (debt_def, folder))
        md.append(md_table(
            ["Year", "Boom year", "Cumulative debt", "Cumulative revenue", "Cumulative debt / cumulative revenue",
             "Cumulative debt / that year's revenue", "Memo: debt outstanding / that year's revenue",
             "Debt basis", "Revenue basis"],
            [[("%d (%s)" % (d["year"], d["role"])) if d["role"] else str(d["year"]), str(d["boom_year"]),
              CL.fr(d["cum_debt"]), CL.fr(d["cum_revenue"]), CL.fr(d["cum_debt_over_cum_rev"], True),
              CL.fr(d["cum_debt_over_rev"], True), CL.fr(d["debt_out_over_rev"], True),
              d["debt_basis"], d["revenue_basis"]] for d in rows if d["series"] == name]) + "\n")
    print("wrote cumulative_by_year.csv (%d rows)" % len(rows))
    return md


def f(x, nd=None):
    """Format a number with sensible precision."""
    if x is None:
        return ""
    a = abs(x)
    if nd is None:
        nd = 0 if a >= 1000 else 1 if a >= 100 else 1 if a >= 10 else 2
    s = "{:,.{nd}f}".format(x, nd=nd)
    return s


def SEP(low):
    """range separator: en dash, or ' to ' when the low bound is negative"""
    return " to " if low < 0 else "\u2013"


def fr(t, ratio=False):
    """central (low-high)"""
    if t is None:
        return "n/a"
    c, l, h = t
    if ratio:
        nd = 1 if abs(c) >= 10 else 2
        return "%s (%s%s%s)" % (f(c, nd), f(l, nd), SEP(l), f(h, nd))
    if abs(l - c) < 1e-9 and abs(h - c) < 1e-9:
        return f(c)
    a = max(abs(c), abs(l), abs(h))
    nd = 0 if a >= 1000 else 1 if a >= 10 else 2
    return "%s (%s%s%s)" % (f(c, nd), f(l, nd), SEP(l), f(h, nd))


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join(["---"] * len(header)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(r) + " |")
    return "\n".join(out)


def main():
    all_rows = []
    by_key = {}
    raws = {}
    for cfg in SERIES:
        rows, raw = build(cfg)
        all_rows += rows
        by_key[cfg["key"]] = rows
        raws[cfg["key"]] = raw

    # ---------------- AI calendar-2026 sensitivity row --------------------
    base = [r for r in by_key["ai_market"] if r["year"] == 2026][0]
    cal = dict(base)
    cal["series"] = "AI market, 2026 with CALENDAR-year revenue (researcher's estimate 90-130; centre = midpoint)"
    cal["key"] = "ai_market_cal2026"
    cal["short"] = "AI market, calendar-2026 revenue sensitivity (USD bn)"
    rev = ((AI_CAL2026_REV_LOW + AI_CAL2026_REV_HIGH) / 2, AI_CAL2026_REV_LOW, AI_CAL2026_REV_HIGH)
    prev = [r for r in by_key["ai_market"] if r["year"] == 2025][0]
    cal["revenue"] = rev
    cal["cum_revenue"] = add(prev["cum_revenue"], rev)
    cal["cum_revenue_debt_matched"] = add(prev["cum_revenue_debt_matched"], rev)
    cal["debt_out_over_rev"] = div(cal["debt_out"], rev)
    cal["debt_out_plus_obs_over_rev"] = div(add(cal["debt_out"], cal["obs"]), rev)
    cal["obs_over_rev"] = div(cal["obs"], rev)
    cal["debt_raised_over_rev"] = div(cal["debt_raised"], rev)
    cal["fin_flow_over_rev"] = div(cal["capex"], rev)
    cal["cum_fin_over_rev"] = div(cal["cum_fin"], rev)
    cal["cum_debt_over_cum_rev"] = div(cal["cum_debt_raised"], cal["cum_revenue_debt_matched"])
    cal["cum_debt_plus_obs_over_cum_rev"] = div(add(cal["cum_debt_raised"], cal["obs"]),
                                                cal["cum_revenue_debt_matched"])
    cal["cum_debt_over_rev"] = div(cal["cum_debt_raised"], rev)
    cal["cum_debt_plus_obs_over_rev"] = div(add(cal["cum_debt_raised"], cal["obs"]), rev)
    cal["flags"] = ("SENSITIVITY: 2026 revenue replaced by researcher's calendar-2026 estimate "
                    "(90-130, midpoint 110 is not a sourced value); " + base["flags"])
    all_rows.append(cal)
    by_key["ai_market_cal2026"] = [cal]

    # ---------------- write ratios_by_year.csv ----------------------------
    cols = ["bubble", "series", "unit", "year", "fin_basis"]
    for q in QUANT + RATIOS:
        cols += [q, q + "_low", q + "_high"]
    cols.append("flags")
    with open(os.path.join(HERE, "ratios_by_year.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in all_rows:
            line = [r["bubble"], r["series"], r["unit"], r["year"], r.get("fin_basis", "")]
            for q in QUANT + RATIOS:
                t = r.get(q)
                line += ["", "", ""] if t is None else ["%.4f" % t[0], "%.4f" % t[1], "%.4f" % t[2]]
            line.append(r["flags"])
            w.writerow(line)

    # ---------------- peak_summary.csv ------------------------------------
    peaks = PEAKS + [("ai_market_cal2026", 2026, "latest, calendar-year revenue sensitivity")]
    psum = []
    for key, year, role in peaks:
        r = [x for x in by_key[key] if x["year"] == year][0]
        d = dict(r)
        d["role"] = role
        psum.append(d)

    # AI alternative-denominator sensitivities (all from CSV rows)
    raw = raws["ai_market"]
    b = base
    alt = [
        ("Menlo deployment + development spend (run-rate)", add(b["revenue"], raw[("_rev_dev", 2026)])),
        ("OpenAI + Anthropic combined run-rate (Aug 2026)", raw[("_rev_labs", 2026)]),
        ("Exponential View gen-AI market run-rate (June 2026)", raw[("_rev_ev", 2026)]),
        ("TOTAL revenue of Big 5 hyperscalers 2026E (RBC, quoted from prior work; no range given; scope differs from numerators)",
         iv(RBC_BIG5_TOTAL_REVENUE_2026E)),
    ]
    sens = []
    for name, rev in alt:
        sens.append(dict(
            bubble="AI / data centres",
            series="AI market 2026, alternative revenue denominator: " + name,
            unit="USD bn", year=2026, role="sensitivity", revenue=rev,
            debt_out=b["debt_out"], obs=b["obs"], debt_raised=b["debt_raised"],
            capex=b["capex"], cum_fin=b["cum_fin"], cum_debt_raised=b["cum_debt_raised"],
            debt_out_over_rev=div(b["debt_out"], rev),
            debt_out_plus_obs_over_rev=div(add(b["debt_out"], b["obs"]), rev),
            debt_raised_over_rev=div(b["debt_raised"], rev),
            fin_flow_over_rev=div(b["capex"], rev),
            cum_fin_over_rev=div(b["cum_fin"], rev),
            cum_debt_over_rev=div(b["cum_debt_raised"], rev),
            flags="alternative denominator; do NOT add revenue layers together",
            fin_basis="capex"))
    psum += sens

    # Telecom 2001 alternative denominators: the telecom analogue of the
    # "total revenue vs attributable revenue" problem
    rt = raws["us_telecom"]
    t01 = [r for r in by_key["us_telecom"] if r["year"] == 2001][0]
    t96 = [r for r in by_key["us_telecom"] if r["year"] == 1996][0]
    talt = [
        ("Total US telecom revenue 2001 (headline; includes legacy voice)", t01["revenue"]),
        ("Revenue GAIN 1996 to 2001 (derived difference of two CSV rows)", sub(t01["revenue"], t96["revenue"])),
        ("New-entrant + long-haul data revenue 2001 (CLEC gross revenue + long-distance private line)",
         add(rt[("_rev_clec", 2001)], rt[("_rev_ldpl", 2001)])),
    ]
    tsens = []
    for name, rev in talt:
        tsens.append(dict(
            bubble="Telecom 1996-2002",
            series="US telecom 2001, alternative revenue denominator: " + name,
            unit="USD bn", year=2001, role="sensitivity", revenue=rev, obs=t01["obs"],
            cum_fin=t01["cum_fin"], cum_debt_raised=t01["cum_debt_raised"],
            cum_fin_over_rev=div(t01["cum_fin"], rev),
            cum_debt_over_rev=div(t01["cum_debt_raised"], rev),
            cum_debt_plus_obs_over_rev=div(add(t01["cum_debt_raised"], t01["obs"]), rev),
            flags="alternative denominator; cumulative debt is the IRS net increase for ALL US telecom corporations and also funded wireless, incumbents and acquisitions - illustrative only",
            fin_basis="capex"))
    # superseded gross-issuance placeholder, as a labelled sensitivity
    gp = rt[("_gross_placeholder", 2001)]
    tsens.append(dict(
        bubble="Telecom 1996-2002",
        series="US telecom 2001, alternative revenue denominator: "
               "SENSITIVITY - superseded GROSS-issuance placeholder (45% of global loans + bonds) on total revenue",
        unit="USD bn", year=2001, role="sensitivity", revenue=t01["revenue"], obs=t01["obs"],
        cum_fin=t01["cum_fin"], cum_debt_raised=gp,
        cum_fin_over_rev=div(t01["cum_fin"], t01["revenue"]),
        cum_debt_over_rev=div(gp, t01["revenue"]),
        cum_debt_plus_obs_over_rev=div(add(gp, t01["obs"]), t01["revenue"]),
        flags="SUPERSEDED researcher's estimate (45% US share of global gross loans + bonds assumed); gross issuance incl. refinancing, not comparable with the net series",
        fin_basis="capex"))
    psum += tsens

    pcols = ["bubble", "series", "unit", "year", "role", "fin_basis"]
    pq = ["revenue", "debt_out", "obs", "debt_raised", "cap_raised", "capex", "cap_stock",
          "cum_fin", "cum_debt_raised", "cum_revenue_debt_matched"] + RATIOS
    for q in pq:
        pcols += [q, q + "_low", q + "_high"]
    pcols.append("flags")
    with open(os.path.join(HERE, "peak_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(pcols)
        for r in psum:
            line = [r["bubble"], r["series"], r["unit"], r["year"], r["role"], r.get("fin_basis", "")]
            for q in pq:
                t = r.get(q)
                line += ["", "", ""] if t is None else ["%.4f" % t[0], "%.4f" % t[1], "%.4f" % t[2]]
            line.append(r.get("flags", ""))
            w.writerow(line)
        # prior-work constants, quoted not recomputed
        for k, val in RBC_CAPEX_TO_REVENUE.items():
            w.writerow(["PRIOR WORK (quoted, not recomputed)",
                        "RBC PH&N Jun 2026: annual capex / TOTAL company revenue - " + k,
                        "ratio", "", "prior work", "capex"] + [""] * (3 * pq.index("fin_flow_over_rev"))
                       + ["%.4f" % val, "", ""] + [""] * (3 * (len(pq) - pq.index("fin_flow_over_rev") - 1))
                       + ["source: 00-prior-work/notes.md; underlying series not inspected"])
        for k, val in DUBACH_CAPEX_TO_AI_REVENUE.items():
            w.writerow(["PRIOR WORK (quoted, not recomputed)",
                        "Dubach 2026: capex / AI-ATTRIBUTABLE revenue - " + k,
                        "ratio", "", "prior work", "capex"] + [""] * (3 * pq.index("fin_flow_over_rev"))
                       + ["%.4f" % val, "", ""] + [""] * (3 * (len(pq) - pq.index("fin_flow_over_rev") - 1))
                       + ["source: 00-prior-work/notes.md"])

    # ---------------- report_tables.md ------------------------------------
    md = []
    md.append("<!-- generated by aggregate/compute_ratios.py - do not edit by hand -->\n")
    md.append("Format: central (low\u2013high). Ranges are conservative interval arithmetic, not statistical confidence intervals.\n")

    def is_bust(r):
        return r["role"].startswith("bust")

    main_rows = [r for r in psum if r["role"] != "sensitivity"]
    md.append("## Cross-bubble summary 1: headline amounts at peak / bust / latest\n")
    hdr = ["Series", "Year", "Role", "Debt outstanding", "Off-balance-sheet line",
           "Cumulative debt raised since start", "Cumulative financing since start (basis)",
           "Capital stock", "Revenue in year", "Cumulative revenue since start"]
    rows = []
    for r in main_rows:
        rows.append([r["short"], str(r["year"]), r["role"], fr(r.get("debt_out")),
                     fr(r.get("obs")), fr(r.get("cum_debt_raised")),
                     fr(r.get("cum_fin")) + (" (%s)" % r["fin_basis"] if r.get("cum_fin") else ""),
                     fr(r.get("cap_stock")), fr(r.get("revenue")), fr(r.get("cum_revenue"))])
    md.append(md_table(hdr, rows) + "\n")

    hdr = ["Series", "Year", "Debt outstanding / revenue", "(Debt + OBS) / revenue",
           "Debt raised in year / revenue", "Financing in year / revenue (basis)",
           "Cumulative financing / revenue", "Capital stock / revenue",
           "Cumulative debt / cumulative revenue", "incl. OBS",
           "Cumulative debt / annual revenue", "incl. OBS"]

    def ratio_rows(sel):
        out = []
        for r in sel:
            basis = " (%s)" % r["fin_basis"] if r.get("fin_flow_over_rev") else ""
            out.append([r["short"], str(r["year"]),
                        fr(r.get("debt_out_over_rev"), True),
                        fr(r.get("debt_out_plus_obs_over_rev"), True),
                        fr(r.get("debt_raised_over_rev"), True),
                        fr(r.get("fin_flow_over_rev"), True) + basis,
                        fr(r.get("cum_fin_over_rev"), True),
                        fr(r.get("cap_stock_over_rev"), True),
                        fr(r.get("cum_debt_over_cum_rev"), True),
                        fr(r.get("cum_debt_plus_obs_over_cum_rev"), True),
                        fr(r.get("cum_debt_over_rev"), True),
                        fr(r.get("cum_debt_plus_obs_over_rev"), True)])
        return out

    md.append("## Cross-bubble summary 2: ratios at each bubble's peak (AI: latest)\n")
    md.append(md_table(hdr, ratio_rows([r for r in main_rows if not is_bust(r)])) + "\n")
    md.append("## Cross-bubble summary 3: ratios at the bust year\n")
    md.append(md_table(hdr, ratio_rows([r for r in main_rows if is_bust(r)])) + "\n")

    md.append("## AI 2026: alternative revenue denominators\n")
    hdr = ["Denominator", "Revenue (USD bn)", "Public debt outstanding / revenue",
           "incl. IMF investee/SPV debt", "Debt raised 2026 (Jan-Oct) / revenue",
           "Capex 2026 / revenue", "Cumulative capex 2023-26 / revenue",
           "Cumulative issuance / revenue"]
    rows = []
    for r in [base, cal] + sens:
        name = r["series"].replace("AI market 2026, alternative revenue denominator: ", "")
        if r is base:
            name = "Menlo deployment spend, Sept 2026 run-rate (headline)"
        if r is cal:
            name = "Calendar-2026 equivalent of Menlo (researcher's estimate)"
        rows.append([name, fr(r["revenue"]), fr(r["debt_out_over_rev"], True),
                     fr(r["debt_out_plus_obs_over_rev"], True),
                     fr(r["debt_raised_over_rev"], True), fr(r["fin_flow_over_rev"], True),
                     fr(r["cum_fin_over_rev"], True), fr(r["cum_debt_over_rev"], True)])
    md.append(md_table(hdr, rows) + "\n")

    md.append("## Telecom 2001: alternative revenue denominators\n")
    hdr = ["Denominator", "Revenue (USD bn)", "Cumulative US net debt raised 1996-2001 (IRS, derived) / revenue",
           "incl. vendor-financing commitments", "Cumulative capex 1996-2001 / revenue"]
    rows = [[r["series"].replace("US telecom 2001, alternative revenue denominator: ", ""),
             fr(r["revenue"]), fr(r["cum_debt_over_rev"], True),
             fr(r["cum_debt_plus_obs_over_rev"], True), fr(r["cum_fin_over_rev"], True)] for r in tsens]
    md.append(md_table(hdr, rows) + "\n")

    # per-series year-by-year tables
    for cfg in SERIES:
        rows_s = by_key[cfg["key"]]
        md.append("## %s - %s (%s)\n" % (cfg["bubble"], cfg["series"], cfg["unit"]))
        fin_label = {"cap_raised": "Debt+equity raised in year", "capex": "Capex in year",
                     None: "Financing in year"}[cfg["fin"]]
        hdr = ["Year", "Debt raised in year", "Debt outstanding", "Cumulative debt raised",
               "Off-balance-sheet line", "Debt+equity raised in year", "Capex in year",
               "Capital stock", "Cumulative financing since start", "Revenue in year",
               "Cumulative revenue"]
        rows = []
        for r in rows_s:
            rows.append([str(r["year"]), fr(r["debt_raised"]), fr(r["debt_out"]),
                         fr(r["cum_debt_raised"]), fr(r["obs"]), fr(r["cap_raised"]),
                         fr(r["capex"]), fr(r["cap_stock"]), fr(r["cum_fin"]),
                         fr(r["revenue"]), fr(r["cum_revenue"])])
        # drop columns that are empty for the whole series
        keep = [i for i in range(len(hdr)) if i == 0 or any(x[i] != "n/a" for x in rows)]
        md.append("Amounts (cumulative financing basis: %s)\n" % (fin_label.lower()))
        md.append(md_table([hdr[i] for i in keep], [[x[i] for i in keep] for x in rows]) + "\n")
        hdr = ["Year", "Debt outstanding / revenue", "(Debt + OBS) / revenue", "OBS / revenue",
               "Debt raised in year / revenue", "Financing in year / revenue",
               "Cumulative financing / revenue", "Capital stock / revenue",
               "Cumulative debt / cumulative revenue", "incl. OBS",
               "Cumulative debt / annual revenue"]
        keys = ["debt_out_over_rev", "debt_out_plus_obs_over_rev", "obs_over_rev",
                "debt_raised_over_rev", "fin_flow_over_rev", "cum_fin_over_rev",
                "cap_stock_over_rev", "cum_debt_over_cum_rev",
                "cum_debt_plus_obs_over_cum_rev", "cum_debt_over_rev"]
        rows = [[str(r["year"])] + [fr(r[k], True) for k in keys] for r in rows_s]
        keep = [i for i in range(len(hdr)) if i == 0 or any(x[i] != "n/a" for x in rows)]
        md.append("Ratios\n")
        md.append(md_table([hdr[i] for i in keep], [[x[i] for i in keep] for x in rows]) + "\n")
        fl = ["- all years: " + cfg["flags"]["all"]] if cfg["flags"].get("all") else []
        for r in rows_s:
            if r["flags"]:
                fl.append("- %s: %s" % (r["year"], r["flags"]))
        md.append("Flags\n\n" + "\n".join(fl) + "\n")
        if cfg["key"] == "ai_seven":
            hdr = ["Year", "On-balance-sheet debt", "OBS: leases not yet commenced (undiscounted)",
                   "OBS: guarantees and contract commitments (undiscounted)", "OBS total",
                   "Increase in debt since end-2022"]
            rows = [[str(r["year"]), fr(r["debt_out"]), fr(r["obs_leases"]), fr(r["obs_guar"]),
                     fr(r["obs"]), fr(r["cum_debt_raised"])] for r in rows_s]
            md.append("Fed Fig. C components\n")
            md.append(md_table(hdr, rows) + "\n")

    # memo lines
    rt = raws["us_telecom"]
    ru = raws["us_utilities"]
    md.append("## Memo items (selected from CSVs, not used in ratios)\n")
    md.append("- Telecom GLOBAL cumulative gross debt raised 1996-2001 (loans + bonds): %s USD bn; "
              "GLOBAL debt + equity: %s USD bn. Never divided by US revenue."
              % (fr(rt[("_global_debt", 2001)]), fr(rt[("_global_total", 2001)])))
    md.append("- Telecom cross-checks at end-2001 (USD bn): CSV cumulative-net-change row 1996-2001 %s "
              "(script's own sum of annual rows: %s); regulated ILEC operating-company debt %s (1995: %s); "
              "long-term debt of the holding companies listed by the FCC %s (1995: %s); "
              "telecom + cable syndicated loan COMMITMENTS %s; broad IRS group incl. broadcasting and cable %s; "
              "superseded gross-issuance placeholder %s."
              % (fr(rt[("_cum_debt_row", 2001)]),
                 fr([r for r in by_key["us_telecom"] if r["year"] == 2001][0]["cum_debt_raised"]),
                 fr(rt[("_ilec_debt", 2001)]), fr(rt[("_ilec_debt", 1995)]),
                 fr(rt[("_holdco_ltd", 2001)]), fr(rt[("_holdco_ltd", 1995)]),
                 fr(rt[("_snc", 2001)]), fr(rt[("_broad513", 2001)]),
                 fr(rt[("_gross_placeholder", 2001)])))
    md.append("- Telecom vendor financing actually drawn (Lucent + Nortel + Motorola, ~end-2000): %s USD bn."
              % fr(rt[("_obs_drawn", 2000)]))
    md.append("- 1920s utilities: holding-layer debt actually identified (floor, three groups): %s USD m."
              % fr(ru[("_obs_floor", 1932)]))
    md.append("- AI: CSV row 'Cumulative Fed Fig A issuance Nov 2022-Oct 2026': %s USD bn "
              "(script's own sum of annual rows: %s)."
              % (fr(raws["ai_market"][("_cum_issuance_row", 2026)]), fr(base["cum_debt_raised"])))
    md.append("")
    md.append("## Prior work, quoted not recomputed\n")
    md.append(md_table(["Source", "Measure", "Value"],
                       [["RBC PH&N (Jun 2026)", "capex / TOTAL revenue, " + k, "%.0f%%" % (v * 100)]
                        for k, v in RBC_CAPEX_TO_REVENUE.items()] +
                       [["Dubach (2026)", "capex / AI-attributable revenue, " + k, "%.1fx" % v]
                        for k, v in DUBACH_CAPEX_TO_AI_REVENUE.items()]) + "\n")
    # cumulative step: appended after everything else so the existing tables are unchanged
    md += cumulative_step(by_key)
    with open(os.path.join(HERE, "report_tables.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))

    print("wrote ratios_by_year.csv (%d rows), peak_summary.csv (%d rows), report_tables.md"
          % (len(all_rows), len(psum) + len(RBC_CAPEX_TO_REVENUE) + len(DUBACH_CAPEX_TO_AI_REVENUE)))


if __name__ == "__main__":
    main()
