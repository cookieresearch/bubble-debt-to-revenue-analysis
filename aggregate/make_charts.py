#!/usr/bin/env python3
"""Draw the report's charts as SVG files in aggregate/charts/.

Standard library only. Reads aggregate/ratios_by_year.csv and
aggregate/peak_summary.csv (written by compute_ratios.py), so run
compute_ratios.py first, then this script, whenever the data changes.

Charts (numbered Figure 1-5 in the order they appear in the report)
  1 timeline_by_bubble.svg   yearly financing/revenue and debt/revenue, one panel per bubble
  2 ai_financing_per_year.svg  AI debt raised, capex and revenue per year (absolute)
  3 peak_comparison.svg      debt/revenue at each bubble's peak, and peak yearly debt raised/revenue
  4 ai_revenue_definitions.svg  AI debt/revenue under different revenue definitions
  5 off_balance_sheet.svg    debt/revenue with and without the off-balance-sheet line

Added (read aggregate/cumulative_by_year.csv, which contains flagged estimates):
  Figure 6 figure6_cumulative_debt_vs_revenue.svg  cumulative debt / cumulative revenue by year of the boom
  Figure 7 figure7_cumulative_at_peak.svg          the cumulative ratios at each break or peak year, AI latest
"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts")
os.makedirs(OUT, exist_ok=True)

# Palette (validated default categorical slots, light surface)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
GREY = "#8a8a8a"
TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e4e4e4", "#ffffff"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def load(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def num(row, key):
    try:
        return float(row.get(key, ""))
    except (TypeError, ValueError):
        return None


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fmt(v):
    if v is None:
        return ""
    if abs(v) >= 100:
        return "%.0f" % v
    if abs(v) >= 10:
        return "%.1f" % v
    return "%.2f" % v if abs(v) < 1 else "%.1f" % (v + 1e-9)


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, []
        self.p.append('<rect width="%d" height="%d" fill="%s"/>' % (w, h, SURF))

    def text(self, x, y, s, size=12, fill=TEXT, anchor="start", weight="400"):
        self.p.append('<text x="%.1f" y="%.1f" font-size="%d" fill="%s" text-anchor="%s" font-weight="%s">%s</text>'
                      % (x, y, size, fill, anchor, weight, esc(s)))

    def line(self, x1, y1, x2, y2, stroke=GRID, width=1, dash=None, cap="butt"):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.p.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="%s"%s/>'
                      % (x1, y1, x2, y2, stroke, width, cap, d))

    def rect(self, x, y, w, h, fill, rx=0, opacity=1):
        self.p.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" rx="%s" opacity="%s"/>'
                      % (x, y, max(w, 0), max(h, 0), fill, rx, opacity))

    def circle(self, x, y, r, fill, ring=True):
        s = ' stroke="%s" stroke-width="2"' % SURF if ring else ""
        self.p.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"%s/>' % (x, y, r, fill, s))

    def path(self, pts, stroke, width=2):
        if len(pts) < 2:
            return
        d = "M" + " L".join("%.1f %.1f" % p for p in pts)
        self.p.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>'
                      % (d, stroke, width))

    def save(self, name):
        body = "\n".join(self.p)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s">\n%s\n</svg>\n'
               % (self.w, self.h, self.w, self.h, FONT, body))
        with open(os.path.join(OUT, name), "w") as f:
            f.write(svg)
        print("wrote charts/" + name)


def legend(s, x, y, items):
    for label, color in items:
        s.rect(x, y - 9, 12, 12, color, rx=2)
        s.text(x + 18, y + 1, label, 12, TEXT2)
        x += 30 + 6.6 * len(label)


RATIOS = load("ratios_by_year.csv")
PEAKS = load("peak_summary.csv")


def series_rows(sub, y0=None, y1=None):
    out = [r for r in RATIOS if sub in r["series"]]
    if y0 is not None:
        out = [r for r in out if y0 <= int(r["year"]) <= y1]
    return sorted(out, key=lambda r: int(r["year"]))


# ---------------------------------------------------------------- chart 1
VIOLET, MAGENTA, GREEN, YELLOW = "#6a4ce2", "#ee7fac", "#008a17", "#f2a600"
INK = "#191919"


def chart_timeline():
    # Earlier bubbles lined up on the year their new financing peaked relative to revenue
    # (peak and break years are judgement applied to the yearly series; see the report).
    bubbles = [  # label, series substring, first year, last year, peak year, break year, colour
        ("British railways", "UK railways", 1843, 1855, 1846, 1847, BLUE),
        ("US railroads, first wave", "Poor's", 1871, 1879, 1873, 1873, ORANGE),
        ("US railroads, second wave", "Poor's", 1879, 1890, 1881, 1884, AQUA),
        ("US electric utilities", "US electric utilities", 1920, 1932, 1930, 1931, YELLOW),
        ("Dot-com", "US internet companies", 1998, 2003, 1999, 2000, MAGENTA),
        ("US telecom", "US telecom carriers", 1995, 2002, 2000, 2001, GREEN),
        ("US shale", "S29", 2010, 2018, 2012, 2014, VIOLET),
    ]
    measures = [("fin_flow_over_rev", "New financing raised in the year / revenue", 0.03, 150.0, (0.1, 1, 10, 100)),
                ("debt_out_over_rev", "Debt outstanding / revenue", 0.3, 400.0, (1, 10, 100))]
    left, pw, gapx, top, ph, gapy = 56, 470, 70, 150, 250, 96
    W = left + 2 * pw + gapx + 24
    H = top + 2 * ph + gapy + 70
    s = Svg(W, H)
    s.text(20, 28, "Earlier bubbles: financing peaked, the money stopped, debt then weighed on revenue. AI has no peak yet", 17, TEXT, weight="600")
    s.text(20, 48, "Multiples of that year's industry revenue, log scale. Top: earlier bubbles lined up on the year new financing peaked (year 0). Bottom: AI on the same scale, by calendar year.", 12, TEXT2)
    x, y = 20, 76
    for i, (label, sub, a, b, pk, brk, color) in enumerate(bubbles):
        lab = "%s (peak %d)" % (label, pk)
        if x + 30 + 6.6 * len(lab) > W - 20:
            x, y = 20, y + 20
        s.rect(x, y - 9, 12, 12, color, rx=2)
        s.text(x + 18, y + 1, lab, 12, TEXT2)
        x += 34 + 6.6 * len(lab)
    # break-marker key
    s.p.append('<rect x="%.1f" y="%.1f" width="9" height="9" fill="%s" stroke="%s" stroke-width="2" transform="rotate(45 %.1f %.1f)"/>'
               % (x + 2, y - 8, SURF, TEXT, x + 6.5, y - 3.5))
    s.text(x + 20, y + 1, "year the flow of new money broke", 12, TEXT2)

    r0, r1 = -4, 6
    for m, (key, mtitle, lo, hi, ticks) in enumerate(measures):
        x0 = left + m * (pw + gapx)

        def Y(v, y0):
            v = min(max(v, lo), hi)
            return y0 + ph - (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * ph

        for row in (0, 1):
            y0 = top + row * (ph + gapy)
            head = ("Earlier bubbles: " if row == 0 else "AI and data centres: ") + mtitle[0].lower() + mtitle[1:]
            s.text(x0, y0 - 12, head, 13, TEXT, weight="600")
            for t in ticks:
                s.line(x0, Y(t, y0), x0 + pw, Y(t, y0), GRID, 1)
                s.text(x0 - 6, Y(t, y0) + 4, "%gx" % t, 11, TEXT2, "end")
            s.line(x0, y0 + ph, x0 + pw, y0 + ph, "#bdbdbd", 1)

        # --- top: earlier bubbles aligned on financing peak
        y0 = top

        def XR(rel):
            return x0 + 14 + (rel - r0) / float(r1 - r0) * (pw - 28)

        s.line(XR(0), y0, XR(0), y0 + ph, "#555555", 1, dash="3 3")
        for rel in range(r0, r1 + 1, 2):
            s.text(XR(rel), y0 + ph + 16, ("%+d" % rel) if rel else "0", 11, TEXT2, "middle")
        s.text(x0 + pw / 2.0, y0 + ph + 34, "years before and after the financing peak", 11, TEXT2, "middle")
        for label, sub, a, b, pk, brk, color in bubbles:
            pts = []
            for r in series_rows(sub, a, b):
                v, rel = num(r, key), int(r["year"]) - pk
                if v is not None and v > 0 and r0 <= rel <= r1:
                    pts.append((rel, v))
            xy = [(XR(rel), Y(v, y0)) for rel, v in pts]
            if len(pts) > 1 and all(pts[i + 1][0] - pts[i][0] <= 2 for i in range(len(pts) - 1)):
                s.path(xy, color, 2)
            elif len(pts) > 1:
                d = "M" + " L".join("%.1f %.1f" % q for q in xy)
                s.p.append('<path d="%s" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="2 4"/>' % (d, color))
            for (rel, v), (px, py) in zip(pts, xy):
                if rel == brk - pk:
                    s.p.append('<rect x="%.1f" y="%.1f" width="9" height="9" fill="%s" stroke="%s" stroke-width="2.5" transform="rotate(45 %.1f %.1f)"/>'
                               % (px - 4.5, py - 4.5, SURF, color, px, py))
                else:
                    s.circle(px, py, 3.5, color)

        # --- bottom: AI by calendar year, same y scale
        y0 = top + ph + gapy

        def XA(yr):
            return x0 + 14 + (yr - 2023) / 3.0 * (pw - 28) * 0.55

        for yr in (2023, 2024, 2025, 2026):
            s.text(XA(yr), y0 + ph + 16, str(yr), 11, TEXT2, "middle")
        series = [("AI market: Fed Fig. A", INK, "whole market")]
        if key == "debt_out_over_rev":
            series.append(("AI: seven firms", GREY, "seven largest firms"))
        for sub, color, name in series:
            pts = [(int(r["year"]), num(r, key)) for r in series_rows(sub, 2023, 2026)]
            pts = [(yr, v) for yr, v in pts if v is not None and v > 0]
            xy = [(XA(yr), Y(v, y0)) for yr, v in pts]
            s.path(xy, color, 3 if color == INK else 2)
            for (yr, v), (px, py) in zip(pts, xy):
                s.circle(px, py, 4.5, color)
                up = not (color == GREY and yr == 2026)
                s.text(px + 9, py + (-7 if up else 15), fmt(v) + "x", 12, TEXT, "start", "600")
            if pts:
                px, py = xy[-1]
                s.text(px + 58, py + (4 if color == INK else 15), name, 11, TEXT2)
        note = ("Still falling: revenue started near zero and is multiplying." if key == "fin_flow_over_rev"
                else "Whole-market debt stock is reported for 2026 only.")
        s.text(x0 + pw - 4, y0 + 16, note, 11, TEXT2, "end")
        s.text(x0 + pw - 4, y0 + 32, "No financing peak and no break to date.", 11, TEXT2, "end")
    s.text(20, H - 30, "New financing = debt plus equity raised in the year; capital spending for telecom, shale and AI. Years with zero or negative net financing are not drawn. Dotted = years missing between points.", 11, TEXT2)
    s.text(20, H - 14, "Utilities: new capital of all public utilities over electric revenue (level overstated). Peak and break years are judgement. AI revenue is Menlo's annualised run-rate. Source: aggregate/ratios_by_year.csv.", 11, TEXT2)
    s.text(W - 20, 28, "Figure 4", 13, TEXT2, "end", "600")
    s.save("figure4_timeline_by_bubble.svg")


# ---------------------------------------------------------------- chart 2
def chart_ai_absolute():
    rows = series_rows("AI market: Fed Fig. A", 2023, 2026)
    W, H, left, top, ph = 760, 430, 60, 96, 250
    s = Svg(W, H)
    s.text(20, 28, "AI: borrowing and capital spending are still rising every year", 17, TEXT, weight="600")
    s.text(20, 48, "USD billion per year. The financing peak that preceded every earlier break has not appeared.", 12, TEXT2)
    keys = [("debt_raised", "Debt raised (Fed)", BLUE), ("capex", "Capital spending, five hyperscalers", ORANGE),
            ("revenue", "Revenue (Menlo, annualised run-rate)", AQUA)]
    legend(s, 20, 72, [(k[1], k[2]) for k in keys])
    vmax = 1000.0

    def Y(v):
        return top + ph - v / vmax * ph

    for t in (0, 250, 500, 750, 1000):
        s.line(left, Y(t), W - 20, Y(t), GRID if t else "#bdbdbd", 1)
        s.text(left - 8, Y(t) + 4, "%d" % t, 11, TEXT2, "end")
    gw = (W - 20 - left) / float(len(rows))
    bw = 44
    for i, r in enumerate(rows):
        cx = left + gw * (i + 0.5)
        s.text(cx, top + ph + 18, r["year"], 12, TEXT, "middle")
        for j, (k, _, color) in enumerate(keys):
            v, lo, hi = num(r, k), num(r, k + "_low"), num(r, k + "_high")
            if v is None:
                continue
            x = cx + (j - 1) * (bw + 2) - bw / 2.0
            s.rect(x, Y(v), bw, top + ph - Y(v), color, rx=3)
            s.rect(x, top + ph - 3, bw, 3, color)
            if lo is not None and hi is not None and hi - lo > 0.12 * v and v > 60:
                xm = x + bw / 2.0
                s.line(xm, Y(min(hi, vmax)), xm, Y(lo), TEXT, 1.5)
                s.line(xm - 5, Y(min(hi, vmax)), xm + 5, Y(min(hi, vmax)), TEXT, 1.5)
                s.line(xm - 5, Y(lo), xm + 5, Y(lo), TEXT, 1.5)
                s.text(x + bw / 2.0, Y(min(hi, vmax)) - 5, fmt(v), 11, TEXT, "middle", "600")
            else:
                s.text(x + bw / 2.0, Y(v) - 5, fmt(v), 11, TEXT, "middle", "600")
    s.text(20, H - 44, "Whiskers show the low to high range where it is wide. 2026: debt covers January to October only; capital spending is company guidance;", 11, TEXT2)
    s.text(20, H - 28, "revenue is the September 2026 annualised run-rate, not calendar-year revenue. Debt values are 'about' figures read from the Fed's description.", 11, TEXT2)
    s.text(20, H - 12, "Source: Federal Reserve FSR Nov 2026 Box 2.2; Epoch AI; Menlo Ventures 2026. Data: aggregate/ratios_by_year.csv.", 11, TEXT2)
    s.text(W - 20, 28, "Figure 5", 13, TEXT2, "end", "600")
    s.save("figure5_ai_financing_per_year.svg")


# ---------------------------------------------------------------- dot-and-range helper
def dot_range_panel(s, x0, y0, pw, rowh, items, vmax, ticks, title, band=None, suffix="x", missing="no yearly figure"):
    """items: list of (label, value, low, high, highlight)."""
    ph = rowh * len(items)

    def X(v):
        return x0 + min(v, vmax) / vmax * pw

    s.text(x0, y0 - 26, title, 13, TEXT, weight="600")
    if band:
        s.rect(X(band[0]), y0, X(band[1]) - X(band[0]), ph, "#f1f1f1")
        s.text((X(band[0]) + X(band[1])) / 2.0, y0 + ph + 30, band[2], 11, TEXT2, "middle")
    for t in ticks:
        s.line(X(t), y0, X(t), y0 + ph, GRID if t else "#bdbdbd", 1)
        s.text(X(t), y0 + ph + 15, ("%g" % t) + suffix, 11, TEXT2, "middle")
    for i, (label, v, lo, hi, hl) in enumerate(items):
        cy = y0 + rowh * (i + 0.5)
        color = BLUE if hl else GREY
        if label:
            s.text(x0 - 10, cy + 4, label, 12, TEXT, "end", "600" if hl else "400")
        if v is None:
            s.text(x0 + 6, cy + 4, missing, 11, TEXT2)
            continue
        if lo is not None and hi is not None:
            s.line(X(lo), cy, X(hi), cy, color, 3, cap="round")
            if hi > vmax:
                s.text(x0 + pw + 4, cy - 8, "to %s%s" % (fmt(hi), suffix), 10, TEXT2, "end")
        s.circle(X(v), cy, 6, color)
        lx = X(hi if hi is not None else v)
        if lx + 46 > x0 + pw:
            s.text(X(lo if lo is not None else v) - 10, cy + 4, fmt(v) + suffix, 12, TEXT, "end", "600")
        else:
            s.text(lx + 10, cy + 4, fmt(v) + suffix, 12, TEXT, "start", "600")
    return ph


def peak_row(sub, year, role_sub=None):
    for r in PEAKS:
        if sub in r["series"] and r["year"] == str(year) and (role_sub is None or role_sub in r["role"]):
            return r
    return None


def max_flow(sub, y0, y1):
    best = None
    for r in series_rows(sub, y0, y1):
        v = num(r, "debt_raised_over_rev")
        if v is not None and (best is None or v > num(best, "debt_raised_over_rev")):
            best = r
    return best


# ---------------------------------------------------------------- chart 3
def chart_peaks():
    spec = [  # label, series substring, peak year, stock key, flow window
        ("AI, 2026 (latest)", "AI market: Fed Fig. A", 2026, "debt_out_over_rev", (2026, 2026), True),
        ("British railways, 1847", "UK railways", 1847, "debt_out_over_rev", (1848, 1855), False),
        ("US railroads, 1873", "Poor's", 1873, "debt_out_over_rev", (1872, 1879), False),
        ("US railroads, 1893", "ICC basis", 1893, "debt_out_over_rev", (1891, 1897), False),
        ("US electric utilities, 1927", "US electric utilities", 1927, "debt_out_over_rev", (1925, 1932), False),
        ("US telecom, 2001", "US telecom carriers", 2001, "debt_out_over_rev", (1996, 2002), False),
        ("US shale, 2014", "S29", 2014, "debt_out_over_rev", (2011, 2018), False),
        ("Radio (RCA), 1929", "RCA", 1929, "debt_out_over_rev", (1929, 1929), False),
    ]
    stock, flow = [], []
    for label, sub, yr, key, win, hl in spec:
        r = peak_row(sub, yr)
        v = num(r, key) if r else None
        if v is None and r is not None:  # fall back if the telecom series gains a yearly debt stock
            key = "debt_out_over_rev" if key != "debt_out_over_rev" else "cum_debt_over_rev"
            v = num(r, key)
        stock.append((label, v, num(r, key + "_low") if r else None, num(r, key + "_high") if r else None, hl))
        m = max_flow(sub, win[0], win[1])
        if m:
            flow.append(("", num(m, "debt_raised_over_rev"), num(m, "debt_raised_over_rev_low"),
                         num(m, "debt_raised_over_rev_high"), hl))
        else:
            flow.append(("", None, None, None, hl))
    W, rowh, y0, lab = 1000, 36, 118, 200
    pw = (W - lab - 60) / 2.0 - 20
    H = y0 + rowh * len(spec) + 92
    s = Svg(W, H)
    s.text(20, 28, "AI carries more debt per unit of revenue than any earlier bubble did at its peak", 17, TEXT, weight="600")
    s.text(20, 48, "Central estimate (dot) and low to high range (bar). The gap is widest on borrowing per year.", 12, TEXT2)
    dot_range_panel(s, lab, y0, pw, rowh, stock, 14.0, (0, 2, 4, 6, 8, 10, 12, 14),
                    "Debt outstanding / annual revenue at the peak")
    dot_range_panel(s, lab + pw + 60, y0, pw, rowh, flow, 8.0, (0, 2, 4, 6, 8),
                    "Debt raised in a year / annual revenue, highest year")
    s.text(20, H - 44, "Telecom's debt is all US telecom corporations' notes and bonds (IRS tax returns) over FCC revenue. Ranges are conservative interval arithmetic on each", 11, TEXT2)
    s.text(20, H - 28, "figure's low and high value, not statistical confidence intervals. AI revenue is Menlo's September 2026 annualised run-rate.", 11, TEXT2)
    s.text(20, H - 12, "Source: aggregate/peak_summary.csv and aggregate/ratios_by_year.csv.", 11, TEXT2)
    s.text(W - 20, 28, "Figure 1", 13, TEXT2, "end", "600")
    s.save("figure1_peak_comparison.svg")


# ---------------------------------------------------------------- chart 4
def chart_denominators():
    spec = [
        ("OpenAI + Anthropic run-rate", "OpenAI + Anthropic"),
        ("Calendar-2026 revenue (estimate)", "CALENDAR-year revenue"),
        ("Gen-AI market run-rate (Exponential View)", "Exponential View"),
        ("Menlo enterprise AI spend, run-rate", "AI market: Fed Fig. A"),
        ("Menlo incl. model-building spend", "deployment + development"),
        ("Total revenue of five hyperscalers", "TOTAL revenue of Big 5"),
    ]
    items = []
    for label, sub in spec:
        r = next((x for x in PEAKS if sub in x["series"] and x["year"] == "2026"), None)
        if r is None:
            continue
        v = num(r, "debt_out_over_rev")
        lo, hi = num(r, "debt_out_over_rev_low"), num(r, "debt_out_over_rev_high")
        if lo == hi:
            lo = hi = None
        items.append((label, v, lo, hi, "AI market: Fed" in sub))
    W, rowh, y0, lab = 860, 40, 112, 300
    pw = W - lab - 60
    H = y0 + rowh * len(items) + 96
    s = Svg(W, H)
    s.text(20, 28, "The revenue definition decides whether AI looks extreme", 17, TEXT, weight="600")
    s.text(20, 48, "AI public debt outstanding (about $1,100bn) divided by six different measures of 2026 revenue.", 12, TEXT2)
    dot_range_panel(s, lab, y0, pw, rowh, items, 18.0, (0, 3, 6, 9, 12, 15, 18),
                    "Debt outstanding / revenue", band=(3.0, 5.0, "earlier bubbles at peak: 3–5x"))
    s.text(20, H - 28, "The highlighted row is the definition used in the report's headline. Total hyperscaler revenue includes all their non-AI business.", 11, TEXT2)
    s.text(20, H - 12, "Source: aggregate/peak_summary.csv (sensitivity rows).", 11, TEXT2)
    s.text(W - 20, 28, "Figure 3", 13, TEXT2, "end", "600")
    s.save("figure3_ai_revenue_definitions.svg")


# ---------------------------------------------------------------- chart 5
def chart_obs():
    spec = [  # label, series substring, year, on-balance key, what the off-balance-sheet line is
        ("AI, seven firms, mid-2026", "AI: seven firms", 2026, "debt_out_over_rev", "leases not yet commenced, guarantees and commitments (undiscounted, overlapping)"),
        ("AI, whole market, 2026", "AI market: Fed Fig. A", 2026, "debt_out_over_rev", "debt in special-purpose vehicles and investees"),
        ("British railways, 1847", "UK railways", 1847, "debt_out_over_rev", "uncalled liability on partly-paid shares"),
        ("US electric utilities, 1932", "US electric utilities", 1932, "debt_out_over_rev", "holding-company debt and preferred (rough estimate)"),
        ("US telecom, 2001", "US telecom carriers", 2001, "debt_out_over_rev", "vendor-financing commitments"),
    ]
    W, rowh, y0, lab = 980, 50, 112, 210
    pw = W - lab - 40
    H = y0 + rowh * len(spec) + 78
    s = Svg(W, H)
    s.text(20, 28, "Off-balance-sheet obligations add most at AI's largest firms", 17, TEXT, weight="600")
    s.text(20, 48, "Multiples of annual revenue. Earlier busts began in these outer layers, not in the operating companies.", 12, TEXT2)
    legend(s, 20, 74, [("Debt on the balance sheet / revenue", BLUE), ("Off-balance-sheet line / revenue", ORANGE)])
    vmax = 30.0

    def X(v):
        return lab + v / vmax * pw

    ph = rowh * len(spec)
    for t in (0, 5, 10, 15, 20, 25, 30):
        s.line(X(t), y0, X(t), y0 + ph, GRID if t else "#bdbdbd", 1)
        s.text(X(t), y0 + ph + 15, "%gx" % t, 11, TEXT2, "middle")
    for i, (label, sub, yr, key, what) in enumerate(spec):
        r = peak_row(sub, yr)
        cy = y0 + rowh * i + 8
        s.text(lab - 10, cy + 14, label, 12, TEXT, "end")
        if r is None:
            continue
        d = num(r, key)
        if d is None:
            d = num(r, "debt_out_over_rev") or num(r, "cum_debt_over_rev") or 0.0
        o = num(r, "obs_over_rev") or 0.0
        s.rect(X(0), cy, X(d) - X(0), 20, BLUE, rx=3)
        s.rect(X(0), cy, 3, 20, BLUE)
        if o > 0:
            ow = max(X(d + o) - X(d) - 2, 2)
            s.rect(X(d) + 2, cy, ow, 20, ORANGE, rx=3)
        s.text(X(d + o) + 8, cy + 14, "%sx + %sx = %sx" % (fmt(d), fmt(o), fmt(d + o)), 12, TEXT, "start", "600")
        s.text(lab + 4, cy + 34, "Off-balance-sheet: " + what, 11, TEXT2)
    s.text(20, H - 28, "The off-balance-sheet lines are different things in each case and are not strictly comparable. For AI's seven firms they are", 11, TEXT2)
    s.text(20, H - 12, "commitments, not debt, and the same contract can be counted more than once. Source: aggregate/peak_summary.csv.", 11, TEXT2)
    s.text(W - 20, 28, "Figure 2", 13, TEXT2, "end", "600")
    s.save("figure2_off_balance_sheet.svg")


# ---------------------------------------------------------------- Figures 6 and 7 (cumulative)
CUM = load("cumulative_by_year.csv") if os.path.exists(os.path.join(HERE, "cumulative_by_year.csv")) else []


def cum_rows(name):
    return sorted([r for r in CUM if r["series"] == name], key=lambda r: int(r["year"]))


def diamond(s, px, py, color, size=9, width=2.5):
    s.p.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="%s" transform="rotate(45 %.1f %.1f)"/>'
               % (px - size / 2.0, py - size / 2.0, size, size, SURF, color, width, px, py))


def hollow(s, px, py, color, r=3.5):
    s.p.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (px, py, r, SURF, color))


def chart_cumulative_timeline():
    series = [  # label, csv series, colour, line width, dash, emphasised
        ("British railways (from 1844)", "UK railways", BLUE, 2, None, False),
        ("US railroads, first wave (from 1868)", "US railroads, first wave (1868-1878)", ORANGE, 2, None, False),
        ("US railroads, second wave (from 1879)", "US railroads, second wave (1879-1890)", AQUA, 2, None, False),
        ("US electric utilities (from 1922)", "US electric utilities", YELLOW, 2, None, False),
        ("US telecom (from 1996)", "US telecom carriers", GREEN, 2, None, False),
        ("US shale (from 2010)", "US shale, 29 public producers", VIOLET, 2, None, False),
        ("Radio, RCA (from 1921)", "RCA (radio)", GREY, 2, None, False),
        ("AI, Menlo-based revenue (from 2023)", "AI, Menlo enterprise run-rate", "#555555", 2, "6 4", False),
        ("AI, composite revenue (from 2023)", "AI, composite calendar-year revenue", INK, 3.5, None, True),
    ]
    W, left, top, pw, ph = 1000, 64, 150, 800, 400
    H = top + ph + 128
    lo, hi, xmax = 0.03, 300.0, 13
    s = Svg(W, H)
    s.text(20, 28, "AI has borrowed about 7 times what it has earned so far; earlier booms peaked at 0.1 to 0.9 times", 17, TEXT, weight="600")
    s.text(20, 48, "Cumulative debt raised since the start of each boom / cumulative revenue since the start of the boom, by year of the boom. Log scale.", 12, TEXT2)
    x, y = 20, 76
    for label, name, color, lw, dash, emph in series:
        if x + 44 + 6.6 * len(label) > W - 20:
            x, y = 20, y + 20
        if dash:
            s.line(x, y - 3, x + 22, y - 3, color, lw, dash="6 4")
        else:
            s.line(x, y - 3, x + 22, y - 3, color, lw, cap="round")
        s.text(x + 28, y + 1, label, 12, TEXT if emph else TEXT2, weight="600" if emph else "400")
        x += 44 + 6.6 * len(label)
    x, y = 20, y + 22
    s.circle(x + 6, y - 3, 3.5, TEXT2)
    s.text(x + 18, y + 1, "from data", 12, TEXT2)
    x += 94
    hollow(s, x + 6, y - 3, TEXT2)
    s.text(x + 18, y + 1, "estimated (hollow marker)", 12, TEXT2)
    x += 190
    diamond(s, x + 6, y - 3, TEXT, 9, 2)
    s.text(x + 20, y + 1, "year the flow of new money broke (AI: none to date)", 12, TEXT2)

    def Y(v):
        v = min(max(v, lo), hi)
        return top + ph - (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * ph

    def X(b):
        return left + 20 + (b - 1) / float(xmax - 1) * (pw - 40)

    for t in (0.1, 1, 10, 100):
        s.line(left, Y(t), left + pw, Y(t), "#9a9a9a" if t == 1 else GRID, 1, dash="3 3" if t == 1 else None)
        s.text(left - 6, Y(t) + 4, "%gx" % t, 11, TEXT2, "end")
    s.line(left, top + ph, left + pw, top + ph, "#bdbdbd", 1)
    for b in range(1, xmax + 1):
        s.text(X(b), top + ph + 16, str(b), 11, TEXT2, "middle")
    s.text(left + pw / 2.0, top + ph + 34, "year of the boom (1 = the boom start year)", 11, TEXT2, "middle")
    s.text(left + pw - 4, Y(1) - 6, "debt raised = revenue earned", 11, TEXT2, "end")

    for label, name, color, lw, dash, emph in series:
        pts = []
        for r in cum_rows(name):
            v, b = num(r, "cum_debt_over_cum_rev"), int(r["boom_year"])
            if v is not None and v >= lo and b <= xmax:
                pts.append((b, v, r))
        xy = [(X(b), Y(v)) for b, v, _ in pts]
        if len(xy) > 1:
            d = "M" + " L".join("%.1f %.1f" % q for q in xy)
            s.p.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s/>'
                       % (d, color, lw, ' stroke-dasharray="%s"' % dash if dash else ""))
        for (b, v, r), (px, py) in zip(pts, xy):
            if r["role"] in ("break", "peak"):
                diamond(s, px, py, color)
            elif r["point_estimated"] == "yes":
                hollow(s, px, py, color, 4.5 if emph else 3.5)
            else:
                s.circle(px, py, 4.5 if emph else 3.5, color)
            if emph:
                s.text(px, py + 20, fmt(v) + "x", 12, TEXT, "middle", "600")
            elif dash and b in (1, 4):
                s.text(px + 9, py - 8, fmt(v) + "x", 11, TEXT2, "start")
    s.text(20, H - 60, "Cumulative debt = debt outstanding less debt outstanding before the boom (net); for AI the running sum of gross issuance since November 2022 (to October 2026), which overstates net debt.", 11, TEXT2)
    s.text(20, H - 44, "Hollow markers: the cumulative debt is estimated, or more than a tenth of the cumulative revenue comes from estimated years. All AI revenue is estimated. Dot-com is not drawn: no debt.", 11, TEXT2)
    s.text(20, H - 28, "Earlier industries already had revenue when their boom began; AI started near zero. The start year of each boom is a judgement. RCA: no debt until 1929, below 0.03x after.", 11, TEXT2)
    s.text(20, H - 12, "Source: aggregate/cumulative_by_year.csv, built from each folder's cumulative_estimate.csv (methods in cumulative_estimate.md).", 11, TEXT2)
    s.text(W - 20, 28, "Figure 6", 13, TEXT2, "end", "600")
    s.save("figure6_cumulative_debt_vs_revenue.svg")


def chart_cumulative_peaks():
    spec = [  # label, csv series, year, highlight
        ("AI, composite revenue, 2026 (latest)", "AI, composite calendar-year revenue", 2026, True),
        ("AI, Menlo-based revenue, 2026 (latest)", "AI, Menlo enterprise run-rate", 2026, False),
        ("British railways, 1847", "UK railways", 1847, False),
        ("US railroads, 1873", "US railroads, first wave (1868-1878)", 1873, False),
        ("US railroads, 1884", "US railroads, second wave (1879-1890)", 1884, False),
        ("US electric utilities, 1931", "US electric utilities", 1931, False),
        ("US telecom, 2001", "US telecom carriers", 2001, False),
        ("US shale, 2014", "US shale, 29 public producers", 2014, False),
        ("Radio (RCA), 1929", "RCA (radio)", 1929, False),
        ("Dot-com, 2000 (no debt)", "US dot-com (internet companies)", 2000, False),
    ]
    a, b = [], []
    for label, name, yr, hl in spec:
        r = next((x for x in CUM if x["series"] == name and x["year"] == str(yr)), None)
        for items, key, lab in ((a, "cum_debt_over_cum_rev", label), (b, "cum_debt_over_rev", "")):
            v = num(r, key) if r else None
            lo, hi = (num(r, key + "_low"), num(r, key + "_high")) if r else (None, None)
            if v is not None and lo == hi:
                lo = hi = None
            items.append((lab, v, lo, hi, hl))
    W, rowh, y0, lab = 1040, 36, 118, 250
    pw = (W - lab - 60) / 2.0 - 20
    H = y0 + rowh * len(spec) + 108
    s = Svg(W, H)
    s.text(20, 28, "Debt raised during the boom, against revenue earned during the boom (left) and in one year (right)", 17, TEXT, weight="600")
    s.text(20, 48, "Left: AI about 7x, earlier booms 0.06 to 0.9x. Right: AI about 9.5x, earlier booms 0.2 to 2.9x. At each break or peak year; AI latest. Dot = central, bar = range.", 12, TEXT2)
    dot_range_panel(s, lab, y0, pw, rowh, a, 12.0, (0, 2, 4, 6, 8, 10, 12),
                    "Debt raised in the boom / ALL revenue earned in the boom")
    dot_range_panel(s, lab + pw + 60, y0, pw, rowh, b, 16.0, (0, 4, 8, 12, 16),
                    "Debt raised in the boom / revenue of that ONE year")
    s.text(20, H - 60, "Cumulative debt is net (change in debt outstanding) for the earlier bubbles and gross issuance since November 2022 for AI, which overstates net debt. AI revenue is", 11, TEXT2)
    s.text(20, H - 44, "estimated in both rows; the British, utilities and shale debt figures rest on an estimated pre-boom stock; 43% of US railroad revenue to 1873 is estimated.", 11, TEXT2)
    s.text(20, H - 28, "Earlier industries had revenue before their boom began; AI started near zero. Ranges are conservative interval arithmetic, not confidence intervals.", 11, TEXT2)
    s.text(20, H - 12, "Source: aggregate/cumulative_by_year.csv, built from each folder's cumulative_estimate.csv (methods in cumulative_estimate.md).", 11, TEXT2)
    s.text(W - 20, 28, "Figure 7", 13, TEXT2, "end", "600")
    s.save("figure7_cumulative_at_peak.svg")


# ---------------------------------------------------------------- figure 8: size against GDP
SCALE = load("scale_by_year.csv") if os.path.exists(os.path.join(HERE, "scale_by_year.csv")) else []


def chart_scale():
    order = ["AI and data centres", "British railways", "US railroads, first wave", "US railroads, second wave",
             "US electric utilities", "US telecom", "US dot-com", "US shale", "Radio (RCA)"]
    inv, debt, rev = [], [], []
    for name in order:
        rows = [r for r in SCALE if r["series"] == name]
        if not rows:
            continue
        hl = name.startswith("AI")
        with_inv = [r for r in rows if num(r, "invest_pct") is not None]
        pk = max(with_inv, key=lambda r: num(r, "invest_pct")) if with_inv else None
        at = next((r for r in rows if r["role"]), rows[-1])
        short = name.replace(" and data centres", "")
        inv.append(("%s, %s" % (short, pk["year"]) if pk else short, num(pk, "invest_pct") if pk else None,
                    num(pk, "invest_pct_low") if pk else None, num(pk, "invest_pct_high") if pk else None, hl))
        debt.append(("%s%s" % (at["year"], " (latest)" if hl else ""), num(at, "cum_debt_pct"), num(at, "cum_debt_pct_low"), num(at, "cum_debt_pct_high"), hl))
        rev.append(("", num(at, "revenue_pct"), num(at, "revenue_pct_low"), num(at, "revenue_pct_high"), hl))
    W, rowh, y0, lab, gap = 1180, 36, 122, 200, 92
    pw = (W - lab - 2 * gap - 60) / 3.0
    H = y0 + rowh * len(inv) + 108
    s = Svg(W, H)
    s.text(20, 28, "Against GDP, the AI buildout is mid-sized; what is small is the revenue it earns so far", 17, TEXT, weight="600")
    s.text(20, 48, "Percent of that year's national GDP. Central estimate (dot) and low to high range (bar). Each panel has its own scale.", 12, TEXT2)
    dot_range_panel(s, lab, y0, pw, rowh, inv, 10.0, (0, 2, 4, 6, 8, 10),
                    "Investment in ONE year (the peak), % of GDP", suffix="%", missing="no investment series")
    x2 = lab + pw + gap
    dot_range_panel(s, x2, y0, pw, rowh, debt, 20.0, (0, 5, 10, 15, 20),
                    "Debt raised over the whole boom, % of one year's GDP", suffix="%")
    x3 = x2 + pw + gap
    dot_range_panel(s, x3, y0, pw, rowh, rev, 8.0, (0, 2, 4, 6, 8),
                    "Industry revenue, % of GDP", suffix="%")
    s.text(x2 - 10, y0 - 8, "at break year", 10, TEXT2, "end")
    s.text(20, H - 60, "Left: highest year of the boom. Middle and right: at each bubble's break year (the year beside each dot); AI at the latest date, 2026.", 11, TEXT2)
    s.text(20, H - 44, "Investment is capital spending where available, otherwise capital raised: US railroads at par value (upper bound), utilities all public utilities, shale 29 producers only,", 11, TEXT2)
    s.text(20, H - 28, "AI five hyperscalers worldwide over US GDP. AI debt is gross issuance since November 2022; AI revenue is the composite calendar-year estimate; 2026 GDP is an estimate.", 11, TEXT2)
    s.text(20, H - 12, "Source: aggregate/scale_by_year.csv, built by aggregate/compute_scale.py from each folder's data.csv (nominal GDP rows).", 11, TEXT2)
    s.text(W - 20, 28, "Figure 8", 13, TEXT2, "end", "600")
    s.save("figure8_size_against_gdp.svg")



if __name__ == "__main__":
    chart_timeline()
    chart_ai_absolute()
    chart_peaks()
    chart_denominators()
    chart_obs()
    if CUM:
        chart_cumulative_timeline()
        chart_cumulative_peaks()
    if SCALE:
        chart_scale()
