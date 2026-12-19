import csv

import os as _os
OUT = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data.csv")
U = 'USD million nominal'
rows = []


def add(year, metric, value, lo, hi, basis, fs, scope, source, url, q, unit=U):
    rows.append([year, metric, value, lo, hi, basis, unit, fs, scope, source, url, q])


def pct(v, dn, up):
    return round(v * (1 - dn), 1), round(v * (1 + up), 1)


SA36_6 = 'https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-06.pdf'
SA36_7 = 'https://www2.census.gov/library/publications/1936/compendia/statab/58ed/1936-07.pdf'
SA33_5 = 'https://www2.census.gov/library/publications/1933/compendia/statab/55ed/1933-05.pdf'
SA33_6 = 'https://www2.census.gov/library/publications/1933/compendia/statab/55ed/1933-06.pdf'
HS_X = 'https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chX.pdf'
HS_F = 'https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p1-chF.pdf'
HS_N = 'https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chN.pdf'
HS_S = 'https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chS.pdf'
HS_R = 'https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chR.pdf'
BCYB = 'https://worldradiohistory.com/Archive-BC-YB/1950-YB/1950-BC-YB--for-OCR-Page-0060.pdf'
RAMS = 'https://worldradiohistory.com/GOLDTIME-RADIO/network-revenues.html'
FTC35 = 'https://www.ftc.gov/sites/default/files/documents/reports_annual/annual-report-1935/ar1935_0.pdf'
TIME1 = 'https://time.com/archive/6749146/business-shaken-empire/'
TIME2 = 'https://time.com/archive/6749197/business-shaken-empire-contd/'
TIME3 = 'https://time.com/archive/6750415/business-young-on-insull/'
CHIC = 'https://chicagology.com/notorious-chicago/samuelinsull/'
EBA = 'https://www.eba-net.org/wp-content/uploads/2023/02/3-Vol26_No1_2005_Art_From-Insull-to-Enron.pdf'
AGE = 'https://www.courtlistener.com/opinion/1607131/in-re-associated-gas-electric-co/'
LINC = 'https://law.justia.com/cases/federal/district-courts/FSupp/6/663/2264990/'
SEC51 = 'https://www.sec.gov/files/news/speech/1951/030851mcentire.pdf'
CAPE = 'https://www.capefearadvisors.com/strategy-lab/adding-it-up-the-asset-stays-the-owner-changes'
GFD = 'https://www.globalfinancialdata.com/rca-and-the-roaring-twenties'


def rca(y):
    return 'https://worldradiohistory.com/Archive-Station-Albums/Networks/NBC-Annual-Reports/RCA-Annual-Report-%d.pdf' % y


# ---------------- nominal GNP ----------------
gnp = {1919: 84.0, 1920: 91.5, 1921: 69.6, 1922: 74.1, 1923: 85.1, 1924: 84.7, 1925: 93.1, 1926: 97.0,
       1927: 94.9, 1928: 97.0, 1929: 103.1, 1930: 90.4, 1931: 75.8, 1932: 58.0, 1933: 55.6, 1934: 65.1}
for y, v in gnp.items():
    v = v * 1000
    if y >= 1929:
        lo, hi = pct(v, 0.02, 0.02)
        b = 'judgement: official Commerce Dept national accounts from 1929; later BEA revisions within about 2%'
    else:
        lo, hi = pct(v, 0.05, 0.05)
        b = 'judgement: pre-1929 GNP is a Kendrick/Kuznets reconstruction; alternative GDP series (e.g. Johnston-Williamson) differ by up to about 5%'
    add(y, 'nominal_gdp', v, lo, hi, b, 'flow', 'US nominal GNP (current prices)',
        'Historical Statistics of the US, Colonial Times to 1970, Series F 1', HS_F,
        'primary compilation (official 1929+; scholar reconstruction pre-1929); GNP not GDP')

# ---------------- C&FC public utilities, total issues (new capital + refunding) ----------------
tot = {1919: 462.3, 1920: 496.8, 1921: 671.1, 1922: 980.4, 1923: 1138.4, 1924: 1529.6, 1925: 1710.0, 1926: 1968.0,
       1927: 2977.4, 1928: 2562.3, 1929: 2442.8, 1930: 2566.2, 1931: 1538.9, 1932: 540.3, 1933: 92.7, 1934: 158.4}
new = {1925: 1481.0, 1926: 1597.9, 1927: 2065.3, 1928: 1811.5, 1929: 1932.0, 1930: 2365.1, 1931: 948.6, 1932: 274.4,
       1933: 34.2, 1934: 49.4}
SC_PU = 'US public utilities, ALL types (electric, gas, telephone, traction, water) INCLUDING utility holding companies - broader than electric light & power'
for y, v in tot.items():
    if y in new:
        lo, hi = pct(v, 0.05, 0.10)
        b = 'judgement: exact published C&FC figure; -5%/+10% for private placements missed, par-vs-proceeds valuation and classification of holding-company issues'
        m = 'other'
        sc = SC_PU + '; gross securities offered = new capital PLUS refunding, all classes (bonds, notes, preferred, common)'
        q = 'primary; gross issues incl. refunding - do not cumulate as new money; see total_capital_raised rows for new capital'
    else:
        lo = round(v * 0.70, 1)
        hi = round(v * 1.10, 1)
        b = 'definitional: published figure includes refunding; low bound strips an assumed 30% refunding share (1925-27 observed refunding share 13-31%), high bound +10% for private placements'
        m = 'total_capital_raised'
        sc = SC_PU + '; gross securities offered INCLUDING refunding (new-capital split by industry not found for 1919-24), all classes'
        q = 'primary; overstates new money because refunding is included; debt/equity split by industry not found'
    add(y, m, v, lo, hi, b, 'flow', sc, 'Commercial & Financial Chronicle via Statistical Abstract of the US 1936, Table 331', SA36_6, q)

# all-corporate domestic new capital by class, for the debt share (LT bonds, ST bonds, pref, common)
allc = {1925: (2231.3, 220.7, 594.3, 558.3), 1926: (2417.7, 249.2, 509.3, 577.8), 1927: (2962.0, 220.7, 874.2, 599.9),
        1928: (2174.8, 210.5, 1149.1, 1811.6), 1929: (1873.5, 204.7, 1516.7, 4407.1), 1930: (2459.7, 520.0, 412.2, 1091.2),
        1931: (950.7, 288.7, 116.2, 195.1), 1932: (271.0, 34.1, 10.5, 9.7)}
for y, v in new.items():
    src = 'Commercial & Financial Chronicle via Statistical Abstract of the US %s' % ('1933, Table 296' if y <= 1927 else '1936, Table 332')
    url = SA33_5 if y <= 1927 else SA36_6
    lo, hi = pct(v, 0.05, 0.10)
    add(y, 'total_capital_raised', v, lo, hi,
        'judgement: exact published C&FC new-capital figure (refunding excluded); -5%/+10% for private placements missed, par-vs-proceeds valuation, and inclusion of holding-company issues that re-finance the same operating assets',
        'flow', SC_PU + '; NEW CAPITAL only (refunding excluded), all classes', src, url,
        'primary; scope broader than electric; partly double counts holding-company and operating-company financing of the same assets')
    if y in allc:
        lt, st, pf, cm = allc[y]
        sh = (lt + st) / (lt + st + pf + cm)
        d = round(v * sh, 1)
        e = round(v - d, 1)
        dlo = round(v * max(sh - 0.12, 0), 1)
        dhi = round(v * min(sh + 0.15, 1), 1)
        bb = ('judgement: utility new capital x all-corporate debt share of %.0f%% for the year; the utility-specific bond/stock split was NOT found, '
              'range = share -12/+15 percentage points (utilities were probably more bond-heavy than industrials in 1928-29)') % (sh * 100)
        add(y, 'debt_raised', d, dlo, dhi, bb, 'flow',
            SC_PU + '; estimated bonds and notes within new capital', 'derived from ' + src + ' (public-utility new capital and all-corporate domestic new capital by class)', url,
            'derived: utility new capital x all-corporate share of long- and short-term bonds and notes in domestic corporate new capital; NOT a published statistic')
        add(y, 'equity_raised', e, round(v - dhi, 1), round(v - dlo, 1), bb, 'flow',
            SC_PU + '; estimated preferred plus common stock within new capital (preferred not separable)', 'derived from ' + src, url,
            'derived: utility new capital minus estimated debt; preferred and common not separable by industry')
    # refunding
    r = round(tot[y] - v, 1)
    add(y, 'other', r, round(r * 0.9, 1), round(r * 1.1, 1), 'judgement: difference of two exact published figures; +/-10% for rounding and classification',
        'flow', SC_PU + '; REFUNDING issues (old securities replaced, not new money)', 'derived from Statistical Abstract 1936 Table 331 and Tables 296/332', SA36_6,
        'derived: total issues minus new capital')

# investment trusts / holding
inv = {1925: 15.1, 1926: 71.1, 1927: 174.9, 1928: 786.7, 1929: 2222.2, 1930: 232.7, 1931: 4.1, 1932: 1.2}
for y, v in inv.items():
    lo, hi = pct(v, 0.05, 0.15)
    add(y, 'other', v, lo, hi, 'judgement: exact published C&FC figure; covers all sectors, only part relates to utility shares; private/unlisted trust financing missed',
        'flow', 'OFF-BALANCE-SHEET/HOLDING-LAYER: new capital issues by "investment trusts, trading, holding, etc." companies, all sectors (not utilities only), all security classes',
        'Commercial & Financial Chronicle via Statistical Abstract of the US %s' % ('1933, Table 296' if y <= 1927 else '1936, Table 332'),
        SA33_5 if y <= 1927 else SA36_6, 'primary; context for investment-trust layer; not all of it invested in utility shares and not all of it debt')

# all corporate issues context HSUS X 510-515
corp = {1919: (2668, 2246, 1122, 793, 753), 1920: (2788, 2563, 1750, 483, 555), 1921: (2270, 1702, 1994, 75, 200),
        1922: (2949, 2215, 2329, 333, 288), 1923: (3165, 2635, 2430, 407, 329), 1924: (3521, 3029, 2655, 346, 519),
        1925: (4223, 3605, 2975, 637, 610), 1926: (4574, 3754, 3354, 543, 677), 1927: (6507, 4657, 4769, 1054, 684),
        1928: (6930, 5346, 3439, 1397, 2094), 1929: (9376, 8002, 2620, 1695, 5062), 1930: (4957, 4483, 3431, 421, 1105),
        1931: (2372, 1551, 2028, 148, 195), 1932: (644, 325, 620, 10, 13), 1933: (380, 161, 227, 15, 137)}
for y, (t, n, b_, p, c) in corp.items():
    add(y, 'other', b_, round(b_ * 0.95, 0), round(b_ * 1.10, 0),
        'judgement: exact published series; +10% for private placements only included when known to compilers',
        'flow', 'CONTEXT: all US corporate bonds and notes issued (new capital + refunding), all industries',
        'Historical Statistics of the US to 1970, Series X 513 (C&FC via Banking and Monetary Statistics p.487)', HS_X, 'primary; context only')
    add(y, 'other', p + c, round((p + c) * 0.95, 0), round((p + c) * 1.10, 0),
        'judgement: exact published series; stocks at offering price; rights offerings partly missed',
        'flow', 'CONTEXT: all US corporate preferred plus common stock issued (new capital + refunding), all industries (preferred %d, common %d)' % (p, c),
        'Historical Statistics of the US to 1970, Series X 514-515', HS_X, 'primary; context only')

# ---------------- Electric: census of electrical industries ----------------
cen_inc = {1917: 486.634, 1922: 986.684, 1927: 1841.227, 1932: 2030.997}
cen_el = {1917: 462.474, 1922: 936.852, 1927: 1680.218, 1932: 1854.110}
cen_exp = {1917: 395.127, 1922: 792.496, 1927: 1318.255, 1932: 1477.139}
cen_int = {1917: 71.145, 1922: 125.596, 1927: 269.602, 1932: 354.165}
cen_ass = {1917: 3631.973, 1922: 5504.614, 1927: 12950.388, 1932: 17032.540}
cen_pl = {1917: 2933.017, 1922: 4229.356, 1927: 8880.291, 1932: 12124.807}
SC_C = 'US electric light & power industry - commercial (privately owned) central electric stations'
SRC_C = 'Census of Electrical Industries via Statistical Abstract of the US 1936, Tables 400-401'
for y in (1917, 1922, 1927, 1932):
    v = cen_inc[y]
    lo, hi = pct(v, 0.02, 0.02)
    add(y, 'revenue', v, lo, hi, 'judgement: quinquennial census, near-complete enumeration; +/-2% for coverage and (1927, 1932) inclusion of non-electric and non-operating income',
        'flow', SC_C + '; TOTAL income (electric service + investment income + other; 1927 and 1932 include net income of non-electric departments)', SRC_C, SA36_7, 'primary; census years only')
    v = cen_el[y]
    lo, hi = pct(v, 0.02, 0.02)
    add(y, 'revenue', v, lo, hi, 'judgement: quinquennial census; +/-2%; includes sales to other utilities for resale (double counting of about 10-11%)',
        'flow', SC_C + '; electric service revenue incl. sales for resale', SRC_C, SA36_7, 'primary; census years only; includes inter-utility sales')
    v = round(cen_inc[y] - cen_exp[y], 3)
    lo, hi = pct(v, 0.10, 0.10)
    add(y, 'net_income_or_dividends', v, lo, hi, 'judgement: difference of two census totals; expense definition changed in 1927/1932 (other deductions included), depreciation practice uneven; +/-10%',
        'flow', SC_C + '; income minus expenses (expenses include interest, taxes, depreciation)', 'derived from ' + SRC_C, SA36_7, 'derived: total income minus total expenses')
    v = cen_int[y]
    lo, hi = pct(v, 0.03, 0.03)
    add(y, 'other', v, lo, hi, 'judgement: census figure; +/-3%; includes interest on floating debt',
        'flow', SC_C + '; interest paid (operating-company level)', SRC_C, SA36_7, 'primary; used to back out debt outstanding')
    if y >= 1922:
        d = round(v / 0.0525, 0)
        add(y, 'debt_outstanding', d, round(v / 0.0575, 0), round(v / 0.0475, 0),
            'judgement: interest paid capitalised at 5.25% (range 4.75-5.75% average coupon); funded-debt totals from the census volumes themselves were not retrieved',
            'stock', SC_C + '; implied interest-bearing debt of OPERATING companies (holding-company debt excluded)', 'derived from ' + SRC_C, SA36_7,
            'derived: interest paid / assumed 5.25% average rate; scholar-style estimate, NOT a published statistic; cross-check: FPC long-term debt 6,850 in 1937')
    v = cen_ass[y]
    lo = round(v * 0.80, 0)
    hi = round(v * 1.02, 0)
    add(y, 'total_capital_outstanding', v, lo, hi,
        'judgement: census book assets; low bound -20% for write-ups of plant found by the FTC and for non-electric property and inter-company investments; high +2%',
        'stock', SC_C + '; total book assets (proxy for total capitalisation: debt + preferred + common + surplus + other liabilities)', SRC_C, SA36_7,
        'primary book values; includes inter-company security holdings and written-up plant; 1927 includes $902m plant not separable from other utility property')
    v = cen_pl[y]
    add(y, 'other', v, round(v * 0.80, 0), round(v * 1.02, 0),
        'judgement: census book value; low bound -20% for write-ups and (1927) $902m non-electric property; 1932 reported as "fixed capital"',
        'stock', SC_C + '; book value of plant and equipment', SRC_C, SA36_7, 'primary book values; definitional break 1932')

# plant increments as capex proxy
add(1927, 'capex', 4651, 3300, 4700, 'definitional: narrow = excludes $902m non-electric plant first reported in 1927 and a 10% write-up allowance; broad = full book increase',
    'flow', SC_C + '; CUMULATIVE increase in book plant and equipment 1922 to 1927 (5 years; average about 0.75-0.93bn a year)', 'derived from ' + SRC_C, SA36_7,
    'derived: 1927 plant minus 1922 plant; net of retirements, includes acquisitions of municipal/other plant and write-ups; 5-year total entered on end year')
add(1932, 'capex', 3245, 2600, 3400, 'judgement: book increase; -20% for write-ups and the 1932 switch to "fixed capital"; +5%',
    'flow', SC_C + '; CUMULATIVE increase in book plant and equipment 1927 to 1932 (5 years; average about 0.65bn a year)', 'derived from ' + SRC_C, SA36_7,
    'derived: 1932 fixed capital minus 1927 plant; 5-year total entered on end year')
add(1924, 'capex', 791.6, 700, 880, 'source spread: 791.6 as quoted from Ulmer (1960) by a secondary web source vs about 813-840 implied by Van Nieuwerburgh (2026) "0.96% of GDP in 1924"',
    'flow', 'US electric light & power industry (private + municipal) gross capital expenditure, plant and equipment', 'Ulmer (NBER 1960) as quoted by Cape Fear Advisors; cross-checked with Van Nieuwerburgh, BPEA draft 2026', CAPE,
    'scholar estimate (Ulmer) seen only via secondary citation; NBER original blocked to the fetch tool; other years of the Ulmer series NOT retrieved')

# construction N15
n15 = {1919: 156, 1920: 262, 1921: 163, 1922: 229, 1923: 412, 1924: 463, 1925: 421, 1926: 362, 1927: 362, 1928: 338,
       1929: 350, 1930: 377, 1931: 225, 1932: 109, 1933: 59, 1934: 66}
for y, v in n15.items():
    add(y, 'capex', v, round(v * 0.85, 0), round(v * 1.15, 0),
        'judgement: Commerce/Labor construction-put-in-place estimate, +/-15%; NOTE this is construction only and is roughly half of total capex (compare Ulmer 791.6 for 1924)',
        'flow', 'US privately owned electric light & power utilities - value of new CONSTRUCTION put in place (structures only; excludes generating and other equipment)',
        'Historical Statistics of the US to 1970, Series N 15', HS_N, 'primary estimate; understates total capex because equipment is excluded')

# EEI and combined ultimate-consumer revenue
SC_U = 'US electric light & power industry (commercial + municipal) - revenue from ULTIMATE consumers (no inter-utility double counting)'
eei = {1926: 1520.159, 1930: 1990.955, 1932: 1832.596, 1933: 1773.416, 1934: 1837.046}
for y, v in eei.items():
    lo, hi = pct(v, 0.02, 0.02)
    add(y, 'revenue', v, lo, hi, 'source spread: EEI 1932 = 1,832.6 vs Census of Electrical Industries 1932 = 1,821.1 (0.6% apart); +/-2% applied',
        'flow', SC_U, 'Edison Electric Institute via Statistical Abstract of the US 1936, Table 402', SA36_7, 'primary (industry association reports)')
add(1927, 'revenue', 1687.045, 1653, 1721, 'judgement: census enumeration, +/-2%', 'flow', SC_U,
    'Census of Electrical Industries 1927 via Statistical Abstract of the US 1933, Table 358', SA33_6, 'primary (census)')
add(1932, 'revenue', 1821.106, 1800, 1850, 'source spread: Census 1,821.1 vs EEI 1,832.6', 'flow', SC_U + ' [census measure, duplicate of EEI 1932 row for cross-check]',
    'Census of Electrical Industries 1932 via Statistical Abstract of the US 1936, Table 403', SA36_7, 'primary (census); cross-check row - do not add to EEI row')
add(1922, 'revenue', 897, 870, 925, 'judgement: built from census components (commercial light & power 773.1 + municipal lighting 40.9 + free service 0.6 + municipal stations income 85.4, part of which is not ultimate-consumer revenue)',
    'flow', SC_U, 'derived from Census of Electrical Industries 1922 via Statistical Abstract 1933 Tables 360-361', SA33_6, 'derived: sum of census components')
add(1917, 'revenue', 445, 430, 460, 'judgement: built from census components (commercial 373.3 + 31.5 + 0.5; municipal income 40.3)', 'flow', SC_U,
    'derived from Census of Electrical Industries 1917 via Statistical Abstract 1933 Tables 360-361', SA33_6, 'derived: sum of census components')
interp = {1920: (678, 0.12), 1921: (780, 0.12), 1923: (1023, 0.07), 1924: (1168, 0.07), 1925: (1332, 0.06), 1928: (1783, 0.04), 1929: (1884, 0.05), 1931: (1910, 0.045)}
for y, (v, e) in interp.items():
    lo, hi = pct(v, e, e)
    add(y, 'revenue', v, lo, hi,
        'judgement: INTERPOLATED - constant-growth (log-linear) path between the nearest observed anchors (1917, 1922, 1926, 1927, 1930, 1932); range reflects cyclical deviation risk (1920-21 slump, 1929 peak, 1931)',
        'flow', SC_U, 'INTERPOLATED by researcher between Census and EEI anchor years (anchors from Statistical Abstract 1933 and 1936)', SA36_7,
        'INTERPOLATED, not observed; annual EEI/NELA figures for these years exist in the original bulletins but were not retrieved')

# FPC 1937 anchor
add(1937, 'debt_outstanding', 6850, 6780, 6920, 'judgement: exact FPC regulatory statistic for Class A and B companies, +/-1%; smaller companies excluded',
    'stock', 'US privately owned electric utilities (FPC Class A & B) - long-term debt of OPERATING companies; post-period anchor', 'Historical Statistics of the US to 1970, Series S 138 (Federal Power Commission)', HS_S, 'primary; first year of FPC uniform series; outside 1920-33 window, cross-check only')
add(1937, 'equity_outstanding', 6432, 6370, 6500, 'judgement: exact FPC statistic, +/-1%; preferred and common not separated',
    'stock', 'US privately owned electric utilities (FPC Class A & B) - capital stock (preferred + common); post-period anchor', 'Historical Statistics of the US to 1970, Series S 137', HS_S, 'primary; cross-check only')
add(1937, 'revenue', 2532, 2500, 2560, 'judgement: exact FPC statistic, +/-1%', 'flow', 'US privately owned electric utilities (FPC Class A & B) - operating revenues; post-period anchor',
    'Historical Statistics of the US to 1970, Series S 142', HS_S, 'primary; cross-check only')

# ---------------- Holding layer ----------------
HL = 'OFF-BALANCE-SHEET/HOLDING-LAYER: '
add(1935, 'total_capital_outstanding', 4722.5, 4000, 4750, 'judgement: exact FTC figure for the 21 companies examined; low bound for write-ups; assets are largely securities of the layers below (double counting)',
    'stock', HL + 'corporate (unconsolidated) total assets of 21 top utility holding companies examined by the FTC (balance-sheet dates vary, about 1929-34)',
    'FTC Annual Report 1935, p.9 (Utility Corporations inquiry, S.Doc.92)', FTC35, 'primary; NOT additive with operating-company assets - same underlying plant')
add(1935, 'total_capital_outstanding', 3155.0, 2700, 3180, 'judgement: exact FTC figure; same caveats', 'stock',
    HL + 'corporate total assets of 42 SUB-holding companies examined by the FTC', 'FTC Annual Report 1935, p.9', FTC35, 'primary; double counts assets of operating companies below')
add(1935, 'total_capital_outstanding', 4081.2, 3300, 4100, 'judgement: exact FTC figure; low bound -20% for write-ups documented by the FTC', 'stock',
    'US electric and gas OPERATING companies examined by the FTC (96 companies) - total assets; comparison base for the holding layer', 'FTC Annual Report 1935, p.9', FTC35, 'primary; sample not whole industry')
add(1932, 'debt_outstanding', 60, 58, 62, 'judgement: figure repeated in Time (1932) and in court opinions; tight', 'stock',
    HL + 'Insull Utility Investments Inc - debentures outstanding at collapse', 'Time, 26 Dec 1932 "Young on Insull"', TIME3, 'primary press report; holding/investment-trust level, secured on Insull operating and holding company shares')
add(1932, 'debt_outstanding', 80, 65, 95, 'judgement: Time gives "about $80 million"; +/-20%', 'stock',
    HL + 'Insull Utility Investments + Corporation Securities Co of Chicago - bank loans against utility shares (investment-trust borrowing)', 'Time, 18 Apr 1932 "Shaken Empire"', TIME1, 'press report; approximate')
add(1932, 'debt_outstanding', 30, 21.9, 30, 'source spread: Time 18 Apr 1932 gives $21.9m, Time 25 Apr 1932 gives $30m', 'stock',
    HL + 'Middle West Utilities Co (Insull top holding company) - bank loans at receivership', 'Time, 25 Apr 1932', TIME2, 'press report')
add(1932, 'debt_outstanding', 40, 10, 40, 'source spread: court opinion (search-result excerpt, not opened) gives $40m notes outstanding of which $10m due 1 June 1932; Time gives the $10m maturity only',
    'stock', HL + 'Middle West Utilities Co - unsecured serial notes outstanding at receivership', 'Lincoln Printing Co. v. Middle West Utilities Co., 6 F.Supp. 663 (N.D. Ill. 1934), as excerpted in search results; Time 25 Apr 1932', LINC,
    'court opinion seen only as search excerpt (site blocked direct fetch) - verify before quoting')
add(1932, 'debt_outstanding', 27.7, 26, 29, 'judgement: single press figure; tight', 'stock', HL + 'National Electric Power Co (Insull sub-holding) - bank debt', 'Time, 18 Apr 1932', TIME1, 'press report')
add(1932, 'debt_outstanding', 254.0, 60, 254,
    'definitional: 1932 newspaper "liabilities" of $253,984,341 probably include preferred and other capital claims; narrow debt = $60m debentures only',
    'stock', HL + 'Insull Utility Investments Inc - total liabilities reported at receivership vs assets of $27.5m (securities that cost $237.9m were worth $30.4m in April 1932)',
    '1932 Chicago newspaper reports reproduced at Chicagology', CHIC, 'secondary reproduction of contemporary press; low quality; overlaps the $60m debenture and bank-loan rows - do not add')
for y, v in ((1931, 232), (1932, 261), (1933, 265)):
    add(y, 'debt_outstanding', v, round(v * 0.95), round(v * 1.05),
        'judgement: court-opinion figure seen as search excerpt; a 1944 press report gives $258.5m for related instruments; +/-5%', 'stock',
        HL + 'Associated Gas & Electric Co (top holding company) - fixed-interest debentures outstanding' + (' (15 May 1933)' if y == 1933 else ' (31 Dec)'),
        'In re Associated Gas & Electric Co., 61 F.Supp. 11 (S.D.N.Y. 1944), as excerpted in search results', AGE, 'court opinion seen only as search excerpt - verify before quoting; top-company debentures only, sub-holding debt excluded')
add(1932, 'debt_outstanding', 498.7, 400, 520,
    'judgement: sum of identified items (IUI debentures 60 + Insull trusts bank loans 80 + MWU notes 40 + MWU bank loans 30 + NEP bank debt 27.7 + AG&E debentures 261); low bound uses low ends; this is a FLOOR, true total is far higher',
    'stock', HL + 'IDENTIFIED holding-layer debt, partial FLOOR covering only the Insull top companies and Associated Gas & Electric top company; excludes preferred stock, Electric Bond & Share group, United Corp, Cities Service, Standard Gas & Electric, all sub-holding funded debt',
    'sum of rows above', TIME1, 'derived: sum of identified components; partial coverage; debt only')
add(1932, 'debt_outstanding', 3000, 1500, 5000,
    'judgement: ILLUSTRATIVE order of magnitude only = FTC corporate assets of 21 holding + 42 sub-holding companies (7.88bn) x assumed 20-60% financed by debt and preferred; no industry-wide published total was found',
    'stock', HL + 'ILLUSTRATIVE industry-wide debt PLUS preferred stock issued by utility holding and sub-holding companies on top of operating-company securities',
    'researcher estimate from FTC Annual Report 1935 asset totals', FTC35, 'judgement estimate, NOT a sourced statistic; debt and preferred not separable; low confidence')
add(1933, 'other', 1400, 1200, 1500, 'judgement: memoir-based claim relayed by a law-review article ("over $1.4 billion"); -15%/+7%', 'flow',
    HL + 'Insull group securities (operating and holding, all classes) underwritten by Halsey, Stuart & Co, CUMULATIVE 1923-1933',
    'Cudahy & Henderson, "From Insull to Enron", Energy Law Journal 26 (2005), n.173 citing Insull memoirs', EBA, 'scholar citation of a participant claim; cumulative flow entered on end year')
add(1929, 'other', 147, 140, 155, 'judgement: single secondary figure; +/-5%', 'flow',
    HL + 'Middle West Utilities - refinancing of securities placed after the October 1929 crash (mixed classes)', 'Cudahy & Henderson (2005), text at n.165', EBA, 'scholar citation; refunding/recapitalisation, not all new money')
add(1938, 'other', 282, 270, 295, 'judgement: SEC official figure; tight', 'stock', HL + 'dividend arrears on preferred stock of utility holding companies, end 1938',
    'SEC speech, R. B. McEntire, 8 Mar 1951', SEC51, 'primary (regulator); outcome indicator')
add(1936, 'other', 128, 128, 128, 'source-stated error: exact count by the SEC', 'stock',
    HL + 'number of utility companies (of which 52 operating companies) forced into bankruptcy, receivership or extension plans, 1 Sep 1929 to 15 Apr 1936',
    'SEC speech, R. B. McEntire, 8 Mar 1951', SEC51, 'primary (regulator); count not dollars', unit='count of companies')
add(1929, 'other', 500, 400, 550, 'judgement: Time says "about a half-billion"; ambiguous whether gross revenue or earnings; +/-20%', 'flow',
    'Insull group (all operating subsidiaries, about 150 companies) - combined 1929 "earning power" (gross revenue basis as reported by Time)', 'Time, 18 Apr 1932', TIME1, 'press report; definition unclear; low quality')
add(1932, 'other', 3000, 2500, 4000, 'source spread: Time "over $3 billion" market value of securities; 1932 newspapers "close to $4 billion" combined assets; Seligman "$3 billion empire"', 'stock',
    'Insull group - combined securities/assets at peak (operating + holding layers, overlapping)', 'Time, 18 Apr 1932; Chicagology press reproductions; Cudahy & Henderson (2005)', TIME1, 'press and secondary; overlapping layers; low quality')

# ---------------- Brokers' loans ----------------
bl = {1924: 2230, 1925: 3550, 1926: 3290, 1927: 4430, 1928: 6440, 1929: 4110, 1930: 2105, 1931: 715, 1932: 430}
for y, v in bl.items():
    add(y, 'other', v, round(v * 0.92), round(v * 1.08),
        'source-stated error: source notes the series was "assembled from various sources and, where gaps occurred, estimates were made"; +/-8% applied',
        'stock', 'STOCK-MARKET LEVERAGE, NOT COMPANY DEBT: brokers\' loans outstanding at end of year, all lenders (NYC banks, outside banks, others)',
        'Historical Statistics of the US to 1970, Series X 547 (Banking and Monetary Statistics p.494)', HS_X,
        'primary compilation with estimated gaps; year-end 1929 is after the crash (peak was about Oct 1929 and is not shown)')

# ---------------- RCA ----------------
gross = {1921: 4.160845, 1922: 14.830857, 1923: 26.394790, 1924: 54.848132, 1925: 50.405144, 1926: 60.835747, 1927: 65.082074,
         1928: 101.851603, 1929: 182.137739, 1930: 137.037596, 1931: 102.645420, 1932: 67.361143, 1933: 62.333496}
gnote = {1925: 'as first reported; restated to 50.994 in the 1927 report (royalties and real estate added)', 1926: 'gross income from operations as restated in the 1927 report; 61.157 incl. other income',
         1928: 'gross income incl. other income of 2.225; operations only 99.627', 1929: 'first year consolidating Victor Talking Machine', 1930: 'first year including manufacturing taken over from GE and Westinghouse'}
net = {1921: 0.426800, 1922: 2.974580, 1923: 4.737774, 1924: 9.503442, 1925: 5.737206, 1926: 7.396487, 1927: 11.799650,
       1928: 23.661990, 1929: 15.892562, 1930: 5.526293, 1931: 0.768903, 1932: -1.133586, 1933: -0.582094}
debt = {1921: 0, 1922: 0, 1923: 0, 1924: 0, 1925: 0, 1926: 0, 1927: 0, 1928: 0, 1929: 34.698427, 1930: 10.972879, 1931: 4.602650, 1932: 9.149951, 1933: 9.142598}
dnote = {1929: 'funded debt and other liabilities: $32.0m ADVANCE FROM GE AND WESTINGHOUSE (related parties, for the Victor purchase; cancelled against stock in 1930) + mortgages 1.79 + serial notes 0.91',
         1930: 'mortgages and building loans 5.12 + serial notes 0.86 + $5.0m bank notes of a subsidiary (current); excludes 18.18 due to GE and Westinghouse on current account',
         1931: 'mortgages 3.93 + serial notes 0.68; excludes 17.73 due to GE and Westinghouse on current account',
         1932: 'mortgages 3.74 + debentures 4.26 + notes 1.15', 1933: 'mortgages 3.70 + debentures 4.26 + notes 1.18'}
stock_ = {1921: 31.819478, 1922: 33.440034, 1923: 33.547134, 1924: 33.547134, 1925: 33.547134, 1926: 33.547134, 1927: 33.547134, 1928: 33.547134,
          1929: 52.662776, 1930: 92.529314, 1931: 62.471959, 1932: 67.471959, 1933: 67.471959}
assets = {1921: 35.712085, 1922: 40.975608, 1923: 46.430385, 1924: 58.292351, 1925: 60.176286, 1926: 61.976432, 1927: 54.197176, 1928: 73.250854,
          1929: 158.679883, 1930: 168.548068, 1931: 117.061156, 1932: 107.168039, 1933: 108.765059}
for y in range(1921, 1934):
    src = 'RCA Annual Report %d' % y
    v = round(gross[y], 3)
    lo, hi = pct(v, 0.01, 0.01)
    add(y, 'revenue', v, round(lo, 3), round(hi, 3), 'judgement: audited company figure, +/-1%; definition of "gross income" changes (other income included from 1928, all sources from 1929)',
        'flow', 'RCA (Radio Corporation of America) - gross income' + ('; ' + gnote[y] if y in gnote else ' from operations'), src, rca(y if y != 1926 else 1927), 'primary (audited annual report)')
    v = round(net[y], 3)
    add(y, 'net_income_or_dividends', v, round(v - abs(v) * 0.15 - 0.05, 3), round(v + abs(v) * 0.05 + 0.05, 3),
        'definitional: 1921-28 figure is "net income" BEFORE patent amortisation and federal tax reserves; 1929-33 is after them; range allows restating to a common after-tax basis',
        'flow', 'RCA - net income as reported (no common dividends were paid in any year 1921-1933)', src, rca(y if y != 1926 else 1927), 'primary (audited annual report); definition break 1928/1929')
    v = round(debt[y], 3)
    if y <= 1928:
        add(y, 'debt_outstanding', 0, 0, 0.7,
            'source-stated: annual reports 1924-1928 state "no bonded debt or notes outstanding"; 1921-23 balance sheets show none; high bound = small deferred purchase liability (0.3-0.6)',
            'stock', 'RCA - funded debt, bonds and notes outstanding at 31 Dec', src, rca(y), 'primary (audited annual report)')
    else:
        add(y, 'debt_outstanding', v, round(v * 0.99, 3), round(v * 1.01 + (18.2 if y in (1930, 1931) else 0), 3),
            'definitional: exact audited figure; high bound for 1930-31 adds the current-account balance due to GE and Westinghouse',
            'stock', 'RCA - funded debt and other long-term liabilities at 31 Dec: ' + dnote[y], src, rca(y), 'primary (audited annual report)')
    v = round(stock_[y], 3)
    add(y, 'equity_outstanding', v, round(v * 0.99, 3), round(v * 1.01, 3), 'judgement: exact audited stated capital, tight; excludes surplus and is far below market value',
        'stock', 'RCA - capital stock at stated value (preferred + common), 31 Dec', src, rca(y), 'primary (audited annual report); book stated value, not market value')
    v = round(assets[y], 3)
    add(y, 'total_capital_outstanding', v, round(v * 0.99, 3), round(v * 1.01, 3), 'judgement: exact audited balance-sheet total, tight; 1921-26 include patents/goodwill later written to $1',
        'stock', 'RCA - total assets (balance-sheet total), 31 Dec', src, rca(y), 'primary (audited annual report)')
for y in range(1924, 1929):
    add(y, 'equity_raised', 0, 0, 0.5, 'source-stated: capital stock unchanged at $33,547,133.56 in every balance sheet 1923-1928', 'flow',
        'RCA - new stock issued for cash', 'RCA Annual Report %d' % y, rca(y), 'derived: change in stated capital stock = 0')
    add(y, 'debt_raised', 0, 0, 0.5, 'source-stated: "no bonded debt or notes outstanding"', 'flow', 'RCA - bonds/notes issued', 'RCA Annual Report %d' % y, rca(y), 'derived from balance sheet')
add(1929, 'equity_raised', 19.116, 17, 85, 'definitional: stated-value increase 19.1 (B preferred 17.2 + common 1.9); at the $100 redemption value of 803,375 B preferred shares the consideration was about $80m',
    'flow', 'RCA - stock issued in EXCHANGE for Victor Talking Machine common (non-cash acquisition)', 'RCA Annual Report 1929', rca(1929), 'primary; non-cash; stated value')
add(1929, 'debt_raised', 34.698, 34, 35, 'judgement: exact audited figure', 'flow', 'RCA - new long-term liabilities in 1929, of which $32.0m advance from GE and Westinghouse (related parties) for the Victor acquisition', 'RCA Annual Report 1929', rca(1929), 'primary; related-party advance, not a market bond issue')
add(1930, 'equity_raised', 39.867, 32, 45, 'definitional: increase in stated capital 39.9; of which $32m (plus interest) was cancellation of the GE/Westinghouse advance',
    'flow', 'RCA - 6,580,375 common shares issued to GE and Westinghouse for manufacturing plants, patent rights and cancellation of the $32m advance (non-cash)', 'RCA Annual Report 1930', rca(1930), 'primary; non-cash; stated value')
add(1932, 'equity_raised', 5.0, 4.9, 5.1, 'judgement: exact stated value', 'flow', 'RCA - 100,000 A preferred shares ($50 par) issued November 1932', 'RCA Annual Report 1932', rca(1932), 'primary; consideration not stated in the passage read (likely part of the GE/Westinghouse separation settlement)')
add(1932, 'debt_raised', 4.785, 4.7, 4.9, 'judgement: exact audited figures', 'flow', 'RCA - debentures ($4.255m, 5% max) and a $0.53m non-interest note first appearing in the 1932 balance sheet', 'RCA Annual Report 1932', rca(1932), 'primary')
add(1929, 'other', 114.75, 110, 115, 'source spread: Global Financial Data 114.75 post-split; pre-split equivalents quoted as $549 (Time) to $573 (CNN)', 'stock',
    'CONTEXT ONLY: RCA common share price peak, September 1929 (after 5-for-1 split)', 'Global Financial Data, "RCA and the Roaring Twenties"', GFD, 'secondary; stock-price context', unit='USD per share')
add(1932, 'other', 2.5, 2.5, 2.625, 'source spread: 2.50 (Global Financial Data) vs 2.625 (other secondary)', 'stock',
    'CONTEXT ONLY: RCA common share price low, May 1932 (about -98% from peak)', 'Global Financial Data, "RCA and the Roaring Twenties"', GFD, 'secondary; stock-price context', unit='USD per share')

# ---------------- radio industry ----------------
ind = {1922: 60.0, 1923: 136.0, 1924: 358.0, 1925: 430.0, 1926: 506.0, 1927: 425.6, 1928: 690.55, 1929: 842.548, 1930: 496.432,
       1931: 300.0, 1932: 200.0, 1933: 300.0}
sets = {1922: 5.0, 1923: 15.0, 1924: 100.0, 1925: 165.0, 1926: 200.0, 1927: 168.0, 1928: 400.0, 1929: 600.0, 1930: 300.0, 1931: 225.0, 1932: 140.0, 1933: 180.5}
for y, v in ind.items():
    lo, hi = pct(v, 0.25, 0.15)
    add(y, 'revenue', v, lo, hi,
        'judgement: trade-press estimate (O.H. Caldwell), round numbers, RETAIL value incl. dealer margins and exports; a 1935 trade source cites about $600m for 1929 (sets only) and the 1929 Census of Manufactures gives $440m factory value of radio apparatus and phonographs; -25%/+15%',
        'flow', 'US radio set sales industry - total RETAIL sales of broadcast receivers, tubes, batteries and parts', 'Broadcasting Yearbook 1950, p.60 (compiled by O. H. Caldwell)', BCYB,
        'trade estimate; retail value (manufacturer revenue is roughly 50-60% of this)')
    v2 = sets[y]
    lo, hi = pct(v2, 0.25, 0.15)
    add(y, 'revenue', v2, lo, hi, 'judgement: trade-press estimate, round numbers; -25%/+15%', 'flow', 'US radio set sales industry - retail value of receiving SETS only',
        'Broadcasting Yearbook 1950, p.60 (compiled by O. H. Caldwell)', BCYB, 'trade estimate; subset of the total-sales row - do not add')
net_rev = {1927: 3.833, 1928: 10.227, 1929: 19.010, 1930: 26.818, 1931: 35.792, 1932: 37.799, 1933: 30.403}
for y, v in net_rev.items():
    lo, hi = pct(v, 0.05, 0.05)
    b = 'judgement: secondary compilation of network gross time sales; +/-5%'
    if y == 1929:
        lo = 18.7
        b = 'source spread: 19.0 (Ramsburg compilation) vs about 18.7 (Broadcasting magazine, as summarised in search results)'
    add(y, 'revenue', v, lo, hi, b, 'flow',
        'US radio broadcasting - national NETWORK gross time sales (NBC Red + Blue, CBS); excludes local and spot advertising, so total broadcast advertising was larger',
        'J. Ramsburg, "Radio Nets\' Grosses", Gold Time Radio (compiled from trade press)', RAMS, 'secondary compilation; gross billings before agency discounts; network only')
radios = {1922: 100, 1923: 500, 1924: 1500, 1925: 2000, 1926: 1750, 1927: 1350, 1928: 3250, 1929: 4428, 1930: 3789, 1931: 3594, 1932: 2446, 1933: 4157}
for y, v in radios.items():
    add(y, 'other', v, round(v * 0.85), round(v * 1.15), 'judgement: trade estimates before 1930s, +/-15%', 'flow', 'US radio sets produced (thousands of units)',
        'Historical Statistics of the US to 1970, Series R 102', HS_R, 'primary compilation of trade estimates', unit='thousand units')

hdr = ['year', 'metric', 'value', 'value_low', 'value_high', 'range_basis', 'unit', 'flow_or_stock', 'scope', 'source', 'source_url', 'quality_note']
rows.sort(key=lambda r: (r[8], r[1], r[0]))
with open(OUT, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(hdr)
    for r in rows:
        w.writerow(r)
print(len(rows))
ok = {'debt_raised', 'debt_outstanding', 'equity_raised', 'equity_outstanding', 'total_capital_raised', 'total_capital_outstanding', 'capex', 'revenue', 'net_income_or_dividends', 'nominal_gdp', 'other'}
for r in rows:
    assert r[1] in ok, r
    assert r[3] != '' and r[4] != '' and r[5], r
    assert float(r[3]) <= float(r[2]) <= float(r[4]), r
# headline sums
print('new cap 1925-29', sum(new[y] for y in range(1925, 1930)), '1925-32', sum(new[y] for y in range(1925, 1933)))
d = 0
for y in range(1925, 1933):
    lt, st, pf, cm = allc[y]
    sh = (lt + st) / (lt + st + pf + cm)
    print(y, round(sh, 3), round(new[y] * sh, 1))
    d += new[y] * sh
print('est debt 1925-32', round(d, 1))
print('tot issues 1919-32', sum(tot[y] for y in range(1919, 1933)), '1921-30', sum(tot[y] for y in range(1921, 1931)))
