#!/usr/bin/env python3
"""Shared helpers for the six <bubble folder>/build_cumulative_estimate.py scripts.

Standard library only. Each folder script reads that folder's data.csv
(read-only), applies its documented estimates and writes, next to itself,
    cumulative_estimate.csv   (one block of rows per series)
    cumulative_estimate.md    (method, inputs, formulas, values, sensitivity)

A value is an interval tuple (central, low, high). Range arithmetic follows
aggregate/compute_ratios.py: sums add lows and highs, differences are
a_low - b_high .. a_high - b_low, ratios are num_low / den_high ..
num_high / den_low. These are outer bounds, not confidence intervals.
"""
import csv
import os

COLS = ["series", "year", "boom_year",
        "debt_out", "debt_out_low", "debt_out_high",
        "cum_debt", "cum_debt_low", "cum_debt_high",
        "revenue", "revenue_low", "revenue_high",
        "cum_revenue", "cum_revenue_low", "cum_revenue_high",
        "debt_basis", "revenue_basis", "unit"]

DATA, DERIVED, EST = "data", "derived from data", "estimated"


# ---------------------------------------------------------------- intervals
def iv(c, l=None, h=None):
    c = float(c)
    l = c if l is None or l == "" else float(l)
    h = c if h is None or h == "" else float(h)
    return (c, min(l, h, c), max(l, h, c))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[2], a[2] - b[1])


def scale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def div(n, d):
    if n is None or d is None or d[0] <= 0 or d[1] <= 0:
        return None
    return (n[0] / d[0], min(n[1] / d[2], n[1] / d[1]), max(n[2] / d[1], n[2] / d[2]))


# ---------------------------------------------------------------- data.csv
def load(folder):
    with open(os.path.join(folder, "data.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pick(rows, year, metric, must, must_not=(), fs=None, prefix=None):
    """Exactly one data.csv row -> (interval, row). Fails loudly otherwise."""
    hits = []
    for r in rows:
        if r["year"] != str(year) or r["metric"] != metric:
            continue
        if fs and r["flow_or_stock"] != fs:
            continue
        s = r["scope"]
        if prefix and not s.startswith(prefix):
            continue
        if all(m in s for m in must) and not any(x in s for x in must_not):
            hits.append(r)
    if len(hits) != 1:
        raise SystemExit("SELECTION ERROR %s %s %s -> %d rows" % (year, metric, must, len(hits)))
    r = hits[0]
    return iv(r["value"], r["value_low"], r["value_high"]), r


def val(rows, year, metric, must, must_not=(), fs=None, prefix=None):
    return pick(rows, year, metric, must, must_not, fs, prefix)[0]


# ---------------------------------------------------------------- estimates
def allocate(total, weights, shift=(0.0, 0.0, 0.0)):
    """Spread a known total change over years in proportion to an observed
    related series. weights: list of (year, weight). Returns
    {year: cumulative interval}. The cumulative fraction f is moved by
    shift = (central, low, high) and clipped to 0..1; the last year always
    receives the whole total."""
    tot = float(sum(w for _, w in weights))
    out, run = {}, 0.0
    last = weights[-1][0]
    for y, w in weights:
        run += w
        f = run / tot
        if y == last:
            out[y] = total
            continue
        fc = min(1.0, max(0.0, f + shift[0]))
        fl = min(1.0, max(0.0, f + shift[1]))
        fh = min(1.0, max(0.0, f + shift[2]))
        out[y] = (total[0] * fc, min(total[1] * fl, total[0] * fc), max(total[2] * fh, total[0] * fc))
    return out


def fractions(weights):
    tot = float(sum(w for _, w in weights))
    out, run = {}, 0.0
    for y, w in weights:
        run += w
        out[y] = run / tot
    return out


# ---------------------------------------------------------------- series
def make_series(name, unit, start, years, cum_debt, revenue, debt_out=None,
                pre=None, cum_rev_extra=None):
    """cum_debt, revenue: {year: (interval, basis)}; debt_out: {year: interval}.
    pre: dict for the boom_year 0 row (year before the boom start) with optional
    keys debt_out, cum_debt, debt_basis, revenue, revenue_basis.
    cum_rev_extra: {year: interval} added to cumulative revenue only."""
    rows = []
    debt_out = debt_out or {}
    if pre is not None:
        rows.append(dict(series=name, year=start - 1, boom_year=0, unit=unit,
                         debt_out=pre.get("debt_out"), cum_debt=pre.get("cum_debt"),
                         debt_basis=pre.get("debt_basis", ""),
                         revenue=pre.get("revenue"), revenue_basis=pre.get("revenue_basis", ""),
                         cum_revenue=None))
    cum = None
    for y in years:
        rev, rb = revenue.get(y, (None, ""))
        if rev is not None:
            cum = rev if cum is None else add(cum, rev)
            if cum_rev_extra and y in cum_rev_extra:
                cum = add(cum, cum_rev_extra[y])
        cd, db = cum_debt.get(y, (None, ""))
        rows.append(dict(series=name, year=y, boom_year=y - start + 1, unit=unit,
                         debt_out=debt_out.get(y), cum_debt=cd, debt_basis=db,
                         revenue=rev, revenue_basis=rb,
                         cum_revenue=cum if rev is not None else None))
    return rows


def row_of(rows, series, year):
    for r in rows:
        if r["series"] == series and r["year"] == year:
            return r
    raise KeyError((series, year))


def ratio_cc(rows, series, year):
    r = row_of(rows, series, year)
    return div(r["cum_debt"], r["cum_revenue"])


def ratio_ca(rows, series, year):
    r = row_of(rows, series, year)
    return div(r["cum_debt"], r["revenue"])


def write_csv(folder, rows):
    path = os.path.join(folder, "cumulative_estimate.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in rows:
            line = [r["series"], r["year"], r["boom_year"]]
            for q in ("debt_out", "cum_debt", "revenue", "cum_revenue"):
                t = r.get(q)
                line += ["", "", ""] if t is None else ["%.4f" % t[0], "%.4f" % t[1], "%.4f" % t[2]]
            line += [r["debt_basis"], r["revenue_basis"], r["unit"]]
            w.writerow(line)
    return path


def read_cumulative(folder):
    """Read a cumulative_estimate.csv back into row dicts with interval tuples."""
    out = []
    with open(os.path.join(folder, "cumulative_estimate.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = dict(series=r["series"], year=int(r["year"]), boom_year=int(r["boom_year"]),
                     debt_basis=r["debt_basis"], revenue_basis=r["revenue_basis"], unit=r["unit"])
            for q in ("debt_out", "cum_debt", "revenue", "cum_revenue"):
                d[q] = None if r[q] == "" else (float(r[q]), float(r[q + "_low"]), float(r[q + "_high"]))
            out.append(d)
    return out


# ---------------------------------------------------------------- markdown
def f(x, nd=None):
    a = abs(x)
    if nd is None:
        nd = 0 if a >= 1000 else 1 if a >= 10 else 2
    return "{:,.{nd}f}".format(x, nd=nd)


def fr(t, ratio=False):
    """central (low-high); ' to ' when the low bound is negative."""
    if t is None:
        return "n/a"
    c, l, h = t
    sep = " to " if l < 0 else "\u2013"
    if ratio:
        if c == 0 and l == 0 and h == 0:
            return "0"
        nd = 1 if abs(c) >= 10 else 2 if abs(c) >= 0.1 or c == 0 else 3
        return "%s (%s%s%s)" % (f(c, nd), f(l, nd), sep, f(h, nd))
    if abs(l - c) < 1e-9 and abs(h - c) < 1e-9:
        return f(c)
    a = max(abs(c), abs(l), abs(h))
    nd = 0 if a >= 1000 else 1 if a >= 10 else 2
    return "%s (%s%s%s)" % (f(c, nd), f(l, nd), sep, f(h, nd))


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def series_table(rows, series, debt_label="Cumulative net debt since boom start"):
    """Year-by-year table for one series (used in every cumulative_estimate.md)."""
    hdr = ["Year", "Boom year", "Debt outstanding", debt_label,
           "Revenue in year", "Cumulative revenue", "Cumulative debt / cumulative revenue",
           "Cumulative debt / revenue in year", "Debt outstanding / revenue in year",
           "Debt basis", "Revenue basis"]
    out = []
    for r in rows:
        if r["series"] != series:
            continue
        b = r["boom_year"]
        out.append([r["year"], b if b > 0 else "0 (pre-boom)", fr(r["debt_out"]), fr(r["cum_debt"]),
                    fr(r["revenue"]), fr(r["cum_revenue"]),
                    fr(div(r["cum_debt"], r["cum_revenue"]), True) if b > 0 else "n/a",
                    fr(div(r["cum_debt"], r["revenue"]), True) if b > 0 else "n/a",
                    fr(div(r["debt_out"], r["revenue"]), True),
                    r["debt_basis"] or "n/a", r["revenue_basis"] or "n/a"])
    return md_table(hdr, out)


def sensitivity_table(build, params, lines, targets):
    """lines: [(estimate id, description, param key)]; targets: [(label, fn(rows) -> interval)].
    Recomputes each target's central value with one estimate moved to its low
    and to its high end, all other estimates at their central value."""
    base_rows = build(params)
    hdr = ["Estimate", "What is varied", "Central", "Low end", "High end"]
    for lab, _ in targets:
        hdr += [lab + ": central", "at low end", "at high end", "change"]
    out = []
    for eid, desc, key in lines:
        c, l, h = params[key]
        row = [eid, desc, "%.4g" % c, "%.4g" % l, "%.4g" % h]
        for _, fn in targets:
            b = fn(base_rows)[0]
            p = dict(params)
            p[key] = (l, l, h)
            lo = fn(build(p))[0]
            p[key] = (h, l, h)
            hi = fn(build(p))[0]
            a, z = min(lo, hi), max(lo, hi)
            pct = "none" if b == 0 or (abs(a - b) < 1e-12 and abs(z - b) < 1e-12) else \
                "%+.0f%% to %+.0f%%" % ((a / b - 1) * 100, (z / b - 1) * 100)
            nd = 3 if abs(b) < 0.1 else 2
            row += [f(b, nd), f(lo, nd), f(hi, nd), pct]
        out.append(row)
    return md_table(hdr, out)


def write_md(folder, text):
    with open(os.path.join(folder, "cumulative_estimate.md"), "w", encoding="utf-8") as fh:
        fh.write(text.rstrip() + "\n")


def cite(row):
    """Short source reference for a data.csv row."""
    return "%s %s, %s" % (row["year"], row["metric"], row["source"])


class Picker:
    """Wraps pick() and remembers every data.csv row used, for the inputs table."""

    def __init__(self, folder):
        self.rows = load(folder)
        self.used = []

    def __call__(self, year, metric, must, must_not=(), fs=None, prefix=None, use=""):
        v, r = pick(self.rows, year, metric, must, must_not, fs, prefix)
        key = (r["year"], r["metric"], r["scope"])
        if key not in [k for k, _, _ in self.used]:
            self.used.append((key, r, use))
        return v

    def inputs_table(self):
        """One line per distinct data.csv series used (years collapsed)."""
        groups = {}
        order = []
        for (year, metric, scope), r, use in self.used:
            g = (metric, scope, r["source"], r["source_url"], use)
            if g not in groups:
                groups[g] = []
                order.append(g)
            groups[g].append(int(year))
        out = []
        for g in order:
            ys = sorted(groups[g])
            span = str(ys[0]) if len(ys) == 1 else ("%d\u2013%d" % (ys[0], ys[-1]) if ys[-1] - ys[0] == len(ys) - 1
                                                    else ", ".join(str(y) for y in ys))
            metric, scope, src, url, use = g
            sc = scope if len(scope) <= 150 else scope[:147] + "..."
            out.append([use, span, "`%s`" % metric, sc.replace("|", "/"),
                        "[%s](%s)" % (src.replace("|", "/"), url) if url.startswith("http") else src.replace("|", "/")])
        return md_table(["Used for", "Years", "data.csv metric", "data.csv scope (identifies the row)", "Source"], out)
