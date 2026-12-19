#!/usr/bin/env python3
"""Composite estimate of END-CUSTOMER generative-AI revenue, 2022-2026.

Standard library only.  Usage:
    python3 build_revenue_estimate.py            # print tables (reads COMPONENT rows from data.csv if present)
    python3 build_revenue_estimate.py --append   # append COMPONENT / TOP-DOWN / COMPOSITE rows to data.csv (once)

Measure: what final buyers (enterprises and consumers) pay for generative-AI
products and services, counted once, global EX-CHINA, USD bn nominal.
Two bases: calendar-year revenue, and year-end annualised run-rate
(2026 = latest known, Oct-Nov 2026).

Every component is (low, central, high).  Labels in the CSV quality_note say
whether a value is reported, press-reported, or the author's estimate.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "data.csv")
YEARS = [2022, 2023, 2024, 2025, 2026]
HEADER = ["year", "metric", "value", "value_low", "value_high", "range_basis", "unit",
          "flow_or_stock", "scope", "source", "source_url", "quality_note"]
UNIT = "USD billion nominal"

U_EPOCH = "https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number"
U_EPOCH_OAI = "https://epoch.ai/data-insights/openai-revenue"
U_SACRA_OAI = "https://sacra.com/c/openai/"
U_SACRA_ANT = "https://sacra.com/c/anthropic/"
U_TC_OAI = "https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/"
U_247 = "https://247wallst.com/investing/2026/11/11/anthropic-says-its-revenue-run-rate-jumped-to-an-81-billion-run-rate/"
U_DUBACH = "https://philippdubach.com/posts/reconciling-enterprise-ai-revenue/"
U_EV = "https://www.exponentialview.co/p/the-state-of-the-ai-economy"
U_MENLO_C = "https://menlovc.com/perspective/2026-the-state-of-consumer-ai/"
U_MENLO_E = "https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/"
U_FORT_MS = "https://fortune.com/2025/01/30/microsofts-ai-business-has-topped-an-annual-revenue-run-rate-of-13-billion/"
U_GEEK = "https://geekwire.com/2026/microsoft-tops-wall-street-expectations-reports-accelerating-azure-growth-and-37b-ai-run-rate"
U_AMZN = "https://www.aboutamazon.com/news/company-news/aws-growth-ai-demand-q3-2026-earnings"
U_DAS = "https://techstartups.com/2026/07/15/these-19-ai-startups-are-generating-18-3-billion-in-annual-revenue-and-are-worth-a-combined-319-billion/"
U_ST = "https://techcrunch.com/2026/01/21/consumers-spent-more-on-mobile-apps-than-games-in-2025-driven-by-ai-app-adoption/"

# ---------------------------------------------------------------- components
# year-end annualised run-rate (low, central, high); 2026 = latest known (Oct-Nov 2026)
RUNRATE = {
    "L1_openai": {  # net basis: books only its share of cloud-partner sales
        2022: (0.03, 0.10, 0.20), 2023: (1.6, 2.0, 2.0), 2024: (5.0, 5.5, 6.0),
        2025: (20.0, 20.0, 21.4), 2026: (48.0, 50.0, 70.0)},
    "L2_anthropic": {  # gross basis: books full cloud-marketplace sales
        2022: (0.005, 0.01, 0.02), 2023: (0.1, 0.1, 0.2), 2024: (0.9, 1.0, 1.1),
        2025: (8.5, 9.0, 10.0), 2026: (80.0, 81.0, 91.0)},
    "L3_google_genai": {  # Gemini API/Vertex/Gemini Enterprise/consumer AI plans; NOT disclosed
        2022: (0.0, 0.0, 0.02), 2023: (0.1, 0.3, 0.8), 2024: (0.5, 1.0, 2.5),
        2025: (4.0, 8.0, 12.0), 2026: (15.0, 28.0, 40.0)},
    "L4_other_labs": {  # xAI ex-X ads, Mistral, Cohere etc., ex-China
        2022: (0.0, 0.01, 0.03), 2023: (0.02, 0.05, 0.15), 2024: (0.15, 0.3, 0.5),
        2025: (0.8, 1.2, 2.0), 2026: (2.5, 4.0, 6.0)},
    "L5a_microsoft_ai_gross": {  # company 'AI business' run-rate, incl. OpenAI's own Azure spend
        2022: (0.3, 0.6, 1.0), 2023: (4.5, 4.7, 5.0), 2024: (12.5, 13.0, 13.5),
        2025: (28.0, 30.0, 33.0), 2026: (48.0, 55.0, 65.0)},
    "L5b_aws_ai_gross": {  # company AI run-rate, incl. Anthropic compute and Claude resale
        2022: (0.1, 0.3, 0.6), 2023: (1.0, 2.0, 3.5), 2024: (3.5, 5.0, 7.0),
        2025: (10.0, 12.5, 14.0), 2026: (20.0, 25.0, 32.0)},
    "L6_apps": {  # AI-native apps + non-Microsoft incumbents' disclosed AI revenue, ex-China
        2022: (0.1, 0.2, 0.4), 2023: (0.6, 1.0, 1.5), 2024: (2.5, 3.5, 5.0),
        2025: (9.0, 12.0, 16.0), 2026: (22.0, 30.0, 40.0)},
    "L7_consumer_tail": {  # consumer AI apps not captured elsewhere (app-store long tail)
        2022: (0.02, 0.05, 0.10), 2023: (0.15, 0.3, 0.5), 2024: (0.5, 0.8, 1.2),
        2025: (1.5, 2.0, 3.0), 2026: (3.0, 4.0, 6.0)},
    # intermediate layers: reported in the GROSS figure only, never in net
    "X1_neoclouds": {  # CoreWeave, Nebius, Lambda, Crusoe: lab/hyperscaler compute
        2022: (0.0, 0.05, 0.1), 2023: (0.3, 0.5, 0.8), 2024: (2.5, 3.0, 3.5),
        2025: (7.0, 8.0, 9.0), 2026: (17.0, 19.0, 21.0)},
    "X2_platforms_data": {  # inference platforms (Together, Fireworks, Baseten), data vendors (Scale, Mercor)
        2022: (0.1, 0.2, 0.3), 2023: (0.2, 0.3, 0.5), 2024: (0.7, 1.0, 1.5),
        2025: (1.5, 2.0, 3.0), 2026: (5.0, 7.3, 9.0)},
}
# calendar-year revenue where reported or derivable from quarters
CALENDAR_DIRECT = {
    "L1_openai": {2022: (0.02, 0.028, 0.2), 2023: (0.8, 1.0, 1.6), 2024: (3.5, 3.7, 4.0),
                  2025: (12.5, 13.07, 13.5), 2026: (33.0, 35.0, 38.0)},
    "L2_anthropic": {2022: (0.003, 0.01, 0.02), 2023: (0.04, 0.041, 0.045), 2024: (0.38, 0.386, 0.39),
                     2025: (4.3, 4.585, 4.6), 2026: (52.0, 54.5, 57.0)},
}
# assumptions (low, central, high)
MSFT_NET = (0.35, 0.55, 0.70)   # share of Microsoft AI run-rate that is NOT OpenAI's own compute
AWS_NET = (0.30, 0.50, 0.70)    # share of AWS AI run-rate that is NOT Anthropic compute / Claude resale
PASS = (0.25, 0.40, 0.60)       # share of app revenue passed through to labs/clouds as model cost
OAI_CUT = (0.03, 0.06, 0.08)    # OpenAI's rev-share on Azure OpenAI as a share of Microsoft AI gross
# systematic allowance (share of central) for undisclosed private revenue, consumer under-coverage,
# run-rate definitions; larger where almost nothing is reported
SYSTEMATIC = {2022: 0.30, 2023: 0.20, 2024: 0.15, 2025: 0.10, 2026: 0.12}
# China memo (not in composite): (low, central, high) year-end run-rate and calendar
CHINA_RR = {2022: (0, 0, 0.05), 2023: (0.1, 0.3, 0.6), 2024: (0.8, 1.5, 3.0), 2025: (3.0, 5.0, 8.0), 2026: (10.0, 15.0, 25.0)}
# scope-adjusted top-down candidates used to widen the range (see revenue_estimate.md section 6)
TOPDOWN_RR = {2025: [67.5, 82.0], 2026: [216.8, 257.0]}
TOPDOWN_CAL = {2024: [16.0], 2025: [43.0, 64.0, 75.0], 2026: [156.0, 173.0]}

NET_LINES = ["L1_openai", "L2_anthropic", "L3_google_genai", "L4_other_labs", "L5_hyperscaler_net",
             "L6_apps_net", "L7_consumer_tail", "D_openai_cut"]


def logmean(a, b):
    """Calendar revenue for a year whose run-rate grows exponentially from a to b."""
    if a <= 0 or b <= 0:
        return 0.5 * (a + b) * 0.8 if (a + b) > 0 else 0.0
    if abs(a - b) < 1e-12:
        return a
    return (b - a) / math.log(b / a)


def load_overrides():
    """If data.csv already holds COMPONENT rows tagged [key|runrate] or [key|calendar], use them."""
    if not os.path.exists(CSV):
        return
    with open(CSV, newline="") as f:
        for r in csv.DictReader(f):
            s = r.get("scope", "")
            if not s.startswith("COMPONENT: ["):
                continue
            tag = s[len("COMPONENT: ["):s.index("]")]
            key, basis = tag.split("|")
            try:
                y = int(r["year"]); t = (float(r["value_low"]), float(r["value"]), float(r["value_high"]))
            except ValueError:
                continue
            if basis == "runrate" and key in RUNRATE:
                RUNRATE[key][y] = t
            elif basis == "calendar" and key in CALENDAR_DIRECT:
                CALENDAR_DIRECT[key][y] = t


def runrate_series(key, i):
    return {y: RUNRATE[key][y][i] for y in YEARS}


def calendar_line(key, y, i):
    if key in CALENDAR_DIRECT:
        return CALENDAR_DIRECT[key][y][i]
    cur = RUNRATE[key][y][i]
    if y == 2022:
        return 0.5 * cur            # products launched during the year
    return logmean(RUNRATE[key][y - 1][i], cur)


def build(basis):
    """Return {year: {line: (low, c, high)}} for net lines plus gross lines."""
    out = {}
    for y in YEARS:
        def v(key, i):
            return RUNRATE[key][y][i] if basis == "runrate" else calendar_line(key, y, i)
        d = {}
        for k in ["L1_openai", "L2_anthropic", "L3_google_genai", "L4_other_labs", "L7_consumer_tail"]:
            d[k] = tuple(v(k, i) for i in range(3))
        ms = [v("L5a_microsoft_ai_gross", i) for i in range(3)]
        aw = [v("L5b_aws_ai_gross", i) for i in range(3)]
        d["L5_hyperscaler_net"] = tuple(ms[i] * MSFT_NET[i] + aw[i] * AWS_NET[i] for i in range(3))
        ap = [v("L6_apps", i) for i in range(3)]
        d["L6_apps_net"] = (ap[0] * (1 - PASS[2]), ap[1] * (1 - PASS[1]), ap[2] * (1 - PASS[0]))
        d["D_openai_cut"] = (-ms[2] * OAI_CUT[2], -ms[1] * OAI_CUT[1], -ms[0] * OAI_CUT[0])
        # gross: every line as its seller reports it (ex-chips, ex-China)
        gross = (sum(v(k, 1) for k in ["L1_openai", "L2_anthropic", "L3_google_genai", "L4_other_labs",
                                         "L5a_microsoft_ai_gross", "L5b_aws_ai_gross", "L6_apps",
                                         "L7_consumer_tail", "X1_neoclouds", "X2_platforms_data"]))
        c = sum(d[k][1] for k in NET_LINES)
        dn = math.sqrt(sum((d[k][1] - d[k][0]) ** 2 for k in NET_LINES))
        up = math.sqrt(sum((d[k][2] - d[k][1]) ** 2 for k in NET_LINES))
        sysf = SYSTEMATIC[y]            # coverage/definition allowance, added in quadrature
        dn = math.sqrt(dn ** 2 + (sysf * c) ** 2); up = math.sqrt(up ** 2 + (sysf * c) ** 2)
        lo, hi = c - dn, c + up
        td = (TOPDOWN_RR if basis == "runrate" else TOPDOWN_CAL).get(y, [])
        if td:
            lo, hi = min(lo, min(td)), max(hi, max(td))
        # hard floor: reported/press-reported OpenAI + Anthropic
        floor = d["L1_openai"][0] + d["L2_anthropic"][0]
        lo = max(lo, floor)
        d["_net"] = (lo, c, hi)
        d["_gross"] = gross
        d["_bridge"] = {
            "labs_own_compute_in_hyperscaler": ms[1] * (1 - MSFT_NET[1]) + aw[1] * (1 - AWS_NET[1]),
            "neoclouds": v("X1_neoclouds", 1), "platforms_data": v("X2_platforms_data", 1),
            "app_passthrough": ap[1] * PASS[1], "openai_cut": ms[1] * OAI_CUT[1]}
        out[y] = d
    return out


def r(x):
    ax = abs(x)
    return round(x, 3) if ax < 1 else round(x, 2) if ax < 10 else round(x, 1) if ax < 100 else round(x)


CONF = {2022: "very low (immaterial)", 2023: "low", 2024: "low-medium", 2025: "medium", 2026: "medium-low"}


def print_tables(rr, cal):
    print("COMPOSITE (USD bn, global ex-China)")
    print("year | calendar c (low-high) | year-end run-rate c (low-high) | confidence")
    for y in YEARS:
        a, b = cal[y]["_net"], rr[y]["_net"]
        print(f"{y} | {r(a[1])} ({r(a[0])}-{r(a[2])}) | {r(b[1])} ({r(b[0])}-{r(b[2])}) | {CONF[y]}")
    for name, t in (("run-rate", rr), ("calendar", cal)):
        print(f"\nNET LINES, {name}")
        print("line | " + " | ".join(str(y) for y in YEARS))
        for k in NET_LINES:
            print(k + " | " + " | ".join(f"{r(t[y][k][1])} ({r(t[y][k][0])}-{r(t[y][k][2])})" for y in YEARS))
        print("GROSS | " + " | ".join(str(r(t[y]["_gross"])) for y in YEARS))
        print("NET | " + " | ".join(str(r(t[y]["_net"][1])) for y in YEARS))
        print("removed | " + " | ".join(f"{r(t[y]['_gross'] - t[y]['_net'][1])} ({round(100 * (1 - t[y]['_net'][1] / t[y]['_gross']))}%)" for y in YEARS))
        for bk in ["labs_own_compute_in_hyperscaler", "neoclouds", "platforms_data", "app_passthrough", "openai_cut"]:
            print("  bridge " + bk + " | " + " | ".join(str(r(t[y]["_bridge"][bk])) for y in YEARS))


# ------------------------------------------------------------------ CSV rows
COMP_META = {
    "L1_openai": ("OpenAI annualised revenue run-rate at year-end (2026: end-Nov 2026, 'about $50bn' net basis; high = Axios 'nears $70B' Sep 2026)",
                  "Sacra / Epoch AI / TechCrunch citing WSJ 4 Dec 2026", U_TC_OAI,
                  "press-reported run-rates (WSJ via TechCrunch, FT, The Information via Epoch); 2022 is an estimate; net of cloud-partner share"),
    "L2_anthropic": ("Anthropic run-rate revenue at year-end (2026: 31 Oct 2026, $81bn per S-1 Amendment No. 2; high = analyst Nov estimate ~89-91); gross of cloud-marketplace share",
                     "Anthropic S-1/A via 24/7 Wall St 11 Nov 2026; Epoch AI; Sacra", U_247,
                     "company-stated run-rate via press reading of S-1/A (2026); press-reported (2023-2025); 2022 author's estimate"),
    "L3_google_genai": ("Google generative-AI revenue from end customers (Gemini API/Vertex, Gemini Enterprise/Workspace, consumer AI plans), excluding Anthropic compute; year-end run-rate; NOT DISCLOSED by Alphabet",
                        "author's estimate; 2026 derived as residual of Menlo's $122.7bn (Anthropic+OpenAI+Google enterprise) plus consumer", U_MENLO_E,
                        "your estimate; largest undisclosed line; Alphabet discloses only growth rates and token volumes"),
    "L4_other_labs": ("Other model labs ex-China (xAI excluding X advertising, Mistral, Cohere and similar), year-end run-rate",
                      "Sacra (xAI ~$0.5bn ex-X at end-2025); aggregator figures for Mistral conflict (0.1-1.0)", "https://sacra.com/c/xai/",
                      "your estimate from third-party estimates seen in search snippets"),
    "L5a_microsoft_ai_gross": ("Microsoft 'AI business' annual revenue run-rate at year-end, GROSS (includes OpenAI's own Azure consumption, Azure OpenAI resale, Copilots); disclosed points: $13bn Dec-2024 quarter (+175%), $37bn Mar-2026 quarter (+123%); other dates interpolated",
                               "Microsoft via Fortune 30 Jan 2025 and GeekWire Apr 2026", U_FORT_MS,
                               "company-stated run-rate at two dates (search-snippet only); year-ends derived by geometric interpolation/extrapolation; no figure disclosed for the Sep-2026 quarter"),
    "L5b_aws_ai_gross": ("AWS AI revenue run-rate at year-end, GROSS (includes Anthropic compute and Claude resale via Bedrock); disclosed point: 'over $15bn' in Q1 2026; other dates author's extrapolation",
                         "Amazon Q1 2026 statement (via search snippet); Amazon Q3 2026 release", U_AMZN,
                         "one company-stated point (search-snippet only); all other years your estimate"),
    "L6_apps": ("AI-native application companies plus non-Microsoft incumbents' disclosed AI revenue (Cursor, Cognition, Decagon, Harvey, Midjourney, ElevenLabs, Replit, Lovable, Perplexity, Glean, Sierra, Agentforce etc.), ex-China, year-end run-rate, before removing model-cost pass-through",
                "company/press ARR claims compiled by Deedy Das (via TechStartups 15 Jul 2026), TechCrunch, Sacra; Menlo app-layer cross-check", U_DAS,
                "your estimate summing press-reported/unaudited ARR claims plus an undisclosed long tail; ARR definitions vary"),
    "L7_consumer_tail": ("Consumer AI apps not captured in other lines (app-store long tail: image/video/companion apps), year-end run-rate",
                         "Sensor Tower State of Mobile 2026 via TechCrunch (gen-AI IAP >$5bn in 2025, ChatGPT $3.4bn)", U_ST,
                         "your estimate from app-store totals less ChatGPT; search-snippet only"),
    "X1_neoclouds": ("INTERMEDIATE (excluded from net): neocloud revenue run-rate (CoreWeave, Nebius, Lambda, Crusoe) - mostly compute sold to labs and hyperscalers; CoreWeave Q3 2026 $3.66bn, 2026 guidance $13.0-13.3bn",
                     "CoreWeave and Nebius Q3 2026 results via press; Deedy Das list", "https://pulse2.com/coreweave-record-q3-revenue-reaches-3-66-billion-as-backlog-grows-to-132-5-billion/",
                     "reported quarters annualised (2026, search-snippet only); earlier years your estimate"),
    "X2_platforms_data": ("INTERMEDIATE (excluded from net): inference platforms (Together, Fireworks, Baseten) and data vendors (Scale, Mercor) selling mainly to labs and apps, run-rate",
                          "Deedy Das compilation via TechStartups 15 Jul 2026", U_DAS,
                          "unaudited ARR claims/rumours; earlier years your estimate"),
}
CAL_META = {
    "L1_openai": ("OpenAI calendar-year revenue (2022: The Information via Epoch; 2023: derived by integrating run-rates ~0.1 -> 1.0 Aug -> 1.3 Oct -> 1.6-2.0 Dec; 2024-2025: leaked audited statements; 2026: Q1 5.7 + Q2 6.7 press-reported, Q3-Q4 derived from run-rate ~29 -> ~50 -> ~50)",
                  "FT/leaked statements via press; Sacra; TechCrunch citing WSJ", U_SACRA_OAI,
                  "reported via press 2024-2025; derived 2023 and H2 2026 (your estimate)"),
    "L2_anthropic": ("Anthropic calendar-year revenue (2023 $41m, 2024 $386m, 2025 $4,585m per S-1; 2026 = nine months $33.242bn + Q4 derived ~21bn from run-rate $71bn Sep -> $81bn Oct -> ~$89bn Nov)",
                     "Anthropic S-1 via Sacra / press", U_SACRA_ANT,
                     "reported via secondary readings of the S-1 (2023-2025, 9M 2026); Q4 2026 your estimate; 2022 your estimate"),
}


def rows(rr, cal):
    out = []

    def add(y, v, lo, hi, basis, fs, scope, src, url, q):
        out.append([y, "revenue", r(v), r(lo), r(hi), basis, UNIT, fs, scope, src, url, q])

    for k, (scope, src, url, q) in COMP_META.items():
        for y in YEARS:
            lo, c, hi = RUNRATE[k][y]
            add(y, c, lo, hi, "judgement: low-high span of sources and author's assumptions (see revenue_estimate.md)", "flow",
                f"COMPONENT: [{k}|runrate] " + scope, src, url, q + "; annualised run-rate")
    for k, (scope, src, url, q) in CAL_META.items():
        for y in YEARS:
            lo, c, hi = CALENDAR_DIRECT[k][y]
            add(y, c, lo, hi, "judgement: spread across press reports / derivation error", "flow",
                f"COMPONENT: [{k}|calendar] " + scope, src, url, q)
    for y in YEARS:
        for basis, t in (("runrate", rr), ("calendar", cal)):
            g = t[y]["_gross"]; n = t[y]["_net"][1]
            add(y, g, g * 0.8, g * 1.25, "judgement: +/-20-25%; understated because Google Cloud and Oracle lab-compute revenue is undisclosed", "flow",
                f"COMPONENT: [GROSS|{basis}] gross gen-AI revenue summed across layers as sellers report it (labs + Microsoft/AWS AI gross + neoclouds + inference/data vendors + apps + consumer tail), ex-chips, ex-China; double counting removed to reach net = {r(g - n)} ({round(100 * (1 - n / g))}%)",
                "build_revenue_estimate.py", "", "your estimate; " + ("annualised run-rate at year-end (2026: Oct-Nov)" if basis == "runrate" else "calendar year"))
        lo, c, hi = CHINA_RR[y]
        add(y, c, lo, hi, "judgement: very wide; Chinese disclosures mix AI compute rental with model revenue", "flow",
            "COMPONENT: [CHINA|runrate] MEMO, NOT IN COMPOSITE: China generative-AI end-customer revenue run-rate at year-end (Alibaba AI-related products RMB 8.97bn in Mar-2026 quarter and ~$1.8bn in Jun-2026 quarter; Volcano Engine MaaS target RMB 15bn for 2026; Baidu, Tencent, DeepSeek)",
            "Alibaba results; 36Kr on Volcano Engine", "https://www.alibabagroup.com/document-1991364841188622336",
            "your estimate from company-reported fragments seen in search snippets; low confidence")
    # top-down rows
    td = [
        (2026, 110, 95, 125, "TOP-DOWN: Exponential View 'State of the AI Economy' - de-duplicated generative-AI sales over the trailing 12 months to ~May/June 2026; end-customer dollars counted once; ex-China; excludes chips, internal AI uplift, professional services", "Exponential View, 25 Jun 2026", U_EV, "analyst estimate; read first-hand on the primary post; bottom-up from >1,000 companies; trailing-12-month, not calendar year"),
        (2026, 175, 150, 200, "TOP-DOWN: Exponential View - annualised run-rate of the most recent month (~May/June 2026), same de-duplicated ex-China definition", "Exponential View, 25 Jun 2026", U_EV, "analyst estimate; read first-hand; annualised run-rate"),
        (2026, 25, 22, 30, "TOP-DOWN: Exponential View - Q1 2026 quarterly AI sales outside China (~$25bn) vs ~$21bn quarterly depreciation", "Exponential View via Bloomberg coverage, Jun 2026", "https://news.bloomberglaw.com/artificial-intelligence/ai-demand-begins-to-justify-massive-cost-of-data-center-buildout", "analyst estimate; search-snippet only; one quarter; hard to reconcile with the $110bn trailing-12-month figure"),
        (2026, 123, 100, 135, "TOP-DOWN: Dubach 'Reconciling Enterprise AI Revenue' - bottom-up vendor run-rate sum, worldwide ENTERPRISE AI, 68 vendors, fully netted midpoint (gross 521.3 less silicon 310.5, OEM overlap 65.95, resale 22.21), as of May 2026", "Philipp Dubach, 17 May 2026 (updated 16 Aug 2026)", U_DUBACH, "analyst estimate; read via summarising fetch; annualised run-rate; enterprise only, includes some non-generative AI and Chinese vendors"),
        (2026, 63.2, 63.2, 72.5, "TOP-DOWN: Dubach - 'audit-grade floor' of enterprise AI revenue (only SEC filings and executive dollar disclosures; Microsoft AI 26 after removing 11 OpenAI overlap, AWS AI 15, Palantir/IBM/Baidu/Alibaba 19, long tail 3); broad floor 72.5 adds hardware OEMs net of silicon", "Philipp Dubach, 17 May 2026 (updated 16 Aug 2026)", U_DUBACH, "analyst estimate; read via summarising fetch; run-rate as of ~May 2026; excludes private labs entirely, so it is a floor not a total"),
        (2025, 12, 9, 15, "TOP-DOWN: Menlo 'State of Consumer AI' - global CONSUMER AI spend 2025 ($12bn); basis (run-rate vs calendar) not stated", "Menlo Ventures, 16 Sep 2026 (and 2025 edition)", U_MENLO_C, "analyst estimate; read via summarising fetch; US survey scaled to global"),
        (2026, 40, 30, 50, "TOP-DOWN: Menlo 'State of Consumer AI' - global CONSUMER AI spend 2026 ('has reached $40 billion'); basis not stated, survey July 2026", "Menlo Ventures, 16 Sep 2026", U_MENLO_C, "analyst estimate; read via summarising fetch; 5,067 US adults scaled to global"),
        (2025, 14.2, 12, 18, "TOP-DOWN: Gartner - worldwide end-user spending on generative-AI MODELS only, 2025 forecast", "Gartner, 10 Jul 2025", "https://www.gartner.com/en/newsroom/press-releases/2025-07-10-gartner-forecasts-worldwide-end-user-spending-on-generative-ai-models-to-total-us-dollars-14-billion-in-2025", "forecast; search-snippet only; models only, calendar year"),
        (2026, 64, 55, 100, "TOP-DOWN: Gartner - worldwide end-user spending on AI models and platforms 2026 ($64bn, +63.4% from $39bn in 2025); foundation gen-AI models $23.4bn", "Gartner, 20 Jul 2026", "https://www.gartner.com/en/newsroom/press-releases/2026-07-20-gartner-forecasts-worldwide-ai-platforms-and-models-market-to-grow-63-percent-in-2026", "forecast; search-snippet only; calendar year; well below reported lab revenue for 2026, so treated as stale"),
        (2025, 39, 33, 45, "TOP-DOWN: Gartner - worldwide end-user spending on AI models and platforms 2025", "Gartner, 20 Jul 2026", "https://www.gartner.com/en/newsroom/press-releases/2026-07-20-gartner-forecasts-worldwide-ai-platforms-and-models-market-to-grow-63-percent-in-2026", "estimate; search-snippet only; calendar year"),
        (2024, 16, 12, 20, "TOP-DOWN: S&P Global 451 Research - generative-AI market (vendor) revenue 2024 (~$16bn)", "S&P Global Market Intelligence", "https://www.spglobal.com/market-intelligence/en/news-insights/research/generative-ai-market-revenue-projected-to-grow-at-a-40-cagr-from-2024-2029", "analyst estimate; search-snippet only; calendar year; scope not read"),
        (2025, 64, 20, 64, "TOP-DOWN: ABI Research - generative-AI software market 2025 ($64bn); Statista ~$63bn; Grand View $22bn; Mordor $21bn (market-research estimates with unstated scope)", "ABI Research, Oct 2024", "https://www.abiresearch.com/blogs/2024/10/10/generative-ai-software-market-report-summary/", "forecast made in 2024; search-snippet only; low quality, used only to bound the range"),
        (2025, 5, 3.5, 5.5, "TOP-DOWN: Sensor Tower - global in-app-purchase revenue of generative-AI apps 2025 ('more than tripled to top $5 billion'; ChatGPT $3.4bn); mobile app stores only", "Sensor Tower State of Mobile 2026 via TechCrunch, 21 Jan 2026", U_ST, "reported estimate; search-snippet only; calendar year; excludes web billing and enterprise"),
        (2026, 18.3, 15, 20, "TOP-DOWN: Deedy Das compilation - combined annualised revenue of 19 AI startups excluding the largest labs (Cursor 4.0, Mercor 2.0, Scale 2.0, Together 1.5, Fireworks 1.0 ...), mid-2026; includes neoclouds and data vendors", "TechStartups, 15 Jul 2026", U_DAS, "press compilation of reported, estimated and rumoured ARR; table sums to 19.35 not 18.3"),
    ]
    for (y, v, lo, hi, scope, src, url, q) in td:
        add(y, v, lo, hi, "judgement: source's own precision unknown; range reflects definitional ambiguity", "flow", scope, src, url, q)
    for y in YEARS:
        lo, c, hi = cal[y]["_net"]
        add(y, c, lo, hi, "method: central = bottom-up net; low/high = root-sum-square of component ranges and a 10-30% systematic allowance, widened to the lowest/highest scope-adjusted top-down estimate, floored at reported OpenAI+Anthropic",
            "flow", "COMPOSITE end-customer gen-AI revenue, calendar year; global ex-China; enterprises + consumers, counted once (labs + hyperscaler AI sold to non-lab customers + apps net of model pass-through); excludes chips, neoclouds, labs' own compute" + ("; Q4 2026 not yet reported - extrapolated" if y == 2026 else ""),
            "build_revenue_estimate.py (author's composite; see revenue_estimate.md)", "", "your estimate; confidence " + CONF[y])
        lo, c, hi = rr[y]["_net"]
        add(y, c, lo, hi, "method: central = bottom-up net; low/high = root-sum-square of component ranges and a 10-30% systematic allowance, widened to the lowest/highest scope-adjusted top-down estimate, floored at reported OpenAI+Anthropic",
            "flow", "COMPOSITE end-customer gen-AI revenue, year-end annualised run-rate" + (" (2026: latest run-rate, as of Oct-Nov 2026 - Anthropic 31 Oct, OpenAI end-Nov, other lines Sep-Nov)" if y == 2026 else " (December of the year)") + "; global ex-China; enterprises + consumers, counted once; excludes chips, neoclouds, labs' own compute",
            "build_revenue_estimate.py (author's composite; see revenue_estimate.md)", "", "your estimate; annualised run-rate, not booked revenue; confidence " + CONF[y])
    return out


def main():
    appending = "--append" in sys.argv
    if not appending:
        load_overrides()
    rr, cal = build("runrate"), build("calendar")
    print_tables(rr, cal)
    if appending:
        with open(CSV, newline="") as f:
            txt = f.read()
        if "COMPOSITE end-customer gen-AI revenue" in txt:
            print("\nCOMPOSITE rows already present in data.csv - nothing appended."); return
        with open(CSV, "a", newline="") as f:
            if not txt.endswith("\n"):
                f.write("\r\n")
            w = csv.writer(f, lineterminator="\r\n")
            rs = rows(rr, cal)
            w.writerows(rs)
        print(f"\nappended {len(rs)} rows to data.csv")


if __name__ == "__main__":
    main()
