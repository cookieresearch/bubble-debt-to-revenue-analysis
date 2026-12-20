#!/usr/bin/env python3
"""Build html/index.html from the aggregate Markdown report.

Standard library only. The page is a single self-contained file: the charts
are inlined as SVG and the styles are embedded. Run after compute_ratios.py
and make_charts.py:

    python3 aggregate/build_html.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Bubble debt to revenue analysis.md")
OUT_DIR = os.path.join(ROOT, "html")
OUT = os.path.join(OUT_DIR, "index.html")


def inline(text):
    """Inline Markdown -> HTML: code, bold, links. Input is escaped first."""
    codes = []

    def stash(m):
        codes.append("<code>%s</code>" % html.escape(m.group(1)))
        return "\x00%d\x00" % (len(codes) - 1)

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)

    def link(m):
        label, url = m.group(1), m.group(2)
        ext = url.startswith(("http://", "https://"))
        if not ext and not url.startswith("#"):
            url = "../" + url  # repository-relative link, seen from html/
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return '<a href="%s"%s>%s</a>' % (html.escape(url, quote=True), attrs, label)

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in cells]


def load_svg(rel_path):
    with open(os.path.join(ROOT, rel_path)) as f:
        svg = f.read()
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
    # let the chart scale with the page instead of using its fixed pixel size
    svg = re.sub(r'(<svg[^>]*?) width="\d+" height="\d+"', r"\1", svg, count=1)
    return svg.strip()


def convert(lines):
    out, toc, i, n = [], [], 0, len(lines)
    pending_id = None  # an <a id="..."> line applies to the next block
    title = "Report"
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        m = re.match(r'<a id="([^"]+)"></a>\s*$', line)
        if m:
            pending_id = m.group(1)
            i += 1
            continue
        idattr = ' id="%s"' % pending_id if pending_id else ""
        # headings
        m = re.match(r"(#{1,3}) (.*)", line)
        if m:
            level, text = len(m.group(1)), m.group(2)
            if level == 1:
                title = text
            elif pending_id:
                toc.append((level, pending_id, text))
            elif level == 2:
                pending_id = "contents"
                idattr = ' id="contents"'
                toc.append((level, pending_id, text))
            out.append("<h%d%s>%s</h%d>" % (level, idattr, inline(text), level))
            pending_id = None
            i += 1
            continue
        # figure
        m = re.match(r"!\[(.*?)\]\((.*?)\)", line)
        if m:
            cap = ""
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].startswith("**Figure"):
                cap = "<figcaption>%s</figcaption>" % inline(lines[j])
                i = j
            out.append('<figure%s role="img" aria-label="%s">%s%s</figure>'
                       % (idattr, html.escape(m.group(1), quote=True), load_svg(m.group(2)), cap))
            pending_id = None
            i += 1
            continue
        # table (optionally preceded by a "**Table N.**" caption line)
        if line.startswith("**Table") and not line.startswith("**Tables**"):
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].startswith("|"):
                rows = []
                while j < n and lines[j].startswith("|"):
                    rows.append(lines[j])
                    j += 1
                out.append(table(rows, inline(line), idattr))
                pending_id = None
                i = j
                continue
        if line.startswith("|"):
            rows = []
            while i < n and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(table(rows, "", idattr))
            pending_id = None
            continue
        # block quote
        if line.startswith("> "):
            out.append("<blockquote%s><p>%s</p></blockquote>" % (idattr, inline(line[2:])))
            pending_id = None
            i += 1
            continue
        # lists (two levels of bullets, or numbered)
        if re.match(r"(- |\d+\. )", line):
            ordered = not line.startswith("- ")
            tag = "ol" if ordered else "ul"
            items = []
            while i < n and (re.match(r"(- |\d+\. |  - )", lines[i])):
                if lines[i].startswith("  - "):
                    items[-1][1].append(lines[i][4:])
                else:
                    items.append([re.sub(r"^(- |\d+\. )", "", lines[i]), []])
                i += 1
            buf = ["<%s%s>" % (tag, idattr)]
            for text, sub in items:
                inner = "<ul>%s</ul>" % "".join("<li>%s</li>" % inline(s) for s in sub) if sub else ""
                buf.append("<li>%s%s</li>" % (inline(text), inner))
            buf.append("</%s>" % tag)
            out.append("".join(buf))
            pending_id = None
            continue
        # paragraph
        out.append("<p%s>%s</p>" % (idattr, inline(line)))
        pending_id = None
        i += 1
    return title, toc, "\n".join(out)


def is_num(cell):
    return bool(re.match(r"^[\s\u2212\-+~<>]*[$£]?\d", cell)) and len(cell) < 40


def table(rows, caption, idattr):
    head = split_row(rows[0])
    body = [split_row(r) for r in rows[2:]] if len(rows) > 1 and re.match(r"^\|[\s:\-|]+\|?$", rows[1]) else [split_row(r) for r in rows[1:]]
    ncol = len(head)
    numeric = [sum(is_num(r[c]) for r in body if c < len(r)) > len(body) / 2.0 for c in range(ncol)]
    h = ["<figure class=\"tbl\"%s>" % idattr]
    if caption:
        h.append("<figcaption>%s</figcaption>" % caption)
    h.append('<div class="scroll"><table><thead><tr>')
    for c, cell in enumerate(head):
        h.append('<th%s>%s</th>' % (' class="num"' if numeric[c] else "", inline(cell)))
    h.append("</tr></thead><tbody>")
    for r in body:
        h.append("<tr>")
        for c in range(ncol):
            cell = r[c] if c < len(r) else ""
            tagname = "th" if c == 0 else "td"
            cls = ' class="num"' if numeric[c] and c else (' scope="row"' if c == 0 else "")
            h.append("<%s%s>%s</%s>" % (tagname, cls, inline(cell), tagname))
        h.append("</tr>")
    h.append("</tbody></table></div></figure>")
    return "".join(h)


CSS = """
:root{--ink:#191919;--ink2:#5f5f5f;--line:#dedede;--soft:#f6f6f4;--accent:#1b64be;--w:1180px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:16px}
body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.layout{display:grid;grid-template-columns:290px minmax(0,1fr);max-width:calc(var(--w) + 290px);margin:0 auto}
nav{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;padding:24px 18px 40px 24px;border-right:1px solid var(--line);font-size:13.5px;line-height:1.4}
nav .t{font-weight:600;margin:0 0 12px;font-size:14px}
nav ol{list-style:none;margin:0;padding:0}
nav li{margin:0}
nav a{display:block;padding:4px 8px;border-radius:5px;color:var(--ink2)}
nav a:hover{background:var(--soft);text-decoration:none;color:var(--ink)}
nav li.l2>a{color:var(--ink);font-weight:500;margin-top:6px}
nav li.l3>a{padding-left:20px}
main{padding:36px 40px 96px;min-width:0}
h1{font-size:34px;line-height:1.2;margin:0 0 20px;text-wrap:balance}
h2{font-size:24px;line-height:1.3;margin:56px 0 14px;padding-top:20px;border-top:1px solid var(--line);text-wrap:balance}
h3{font-size:18px;margin:34px 0 10px}
p,li{max-width:78ch}
ul,ol{padding-left:22px}li{margin:5px 0}
blockquote{margin:0 0 22px;padding:14px 18px;background:var(--soft);border-left:3px solid var(--accent);border-radius:0 6px 6px 0}
blockquote p{margin:0}
code{font:13px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--soft);padding:1px 5px;border-radius:4px}
figure{margin:26px 0}
figure svg{display:block;width:100%;height:auto;max-width:1090px;border:1px solid var(--line);border-radius:8px}
figcaption{font-size:14px;color:var(--ink2);margin:0 0 8px;max-width:90ch}
figure:not(.tbl) figcaption{margin:8px 0 0}
.scroll{overflow:auto;max-height:76vh;border:1px solid var(--line);border-radius:8px}
table{border-collapse:separate;border-spacing:0;font-size:13px;line-height:1.35;font-variant-numeric:tabular-nums;width:100%}
th,td{padding:6px 10px;border-bottom:1px solid #ececec;text-align:left;vertical-align:top;white-space:nowrap}
td{max-width:420px}
td:not(.num){white-space:normal;min-width:120px}
thead th{position:sticky;top:0;background:var(--soft);z-index:2;font-weight:600;white-space:normal;min-width:86px;vertical-align:bottom;border-bottom:1px solid var(--line)}
tbody th{position:sticky;left:0;background:#fff;font-weight:500;z-index:1;border-right:1px solid #ececec;white-space:normal;min-width:110px;max-width:260px}
thead th:first-child{left:0;z-index:3}
.num{text-align:right}
tbody tr:hover td,tbody tr:hover th{background:#fafaf7}
tbody tr:last-child td,tbody tr:last-child th{border-bottom:0}
:target{animation:flash 1.6s ease-out}
@keyframes flash{from{background:#fff3c4}to{background:transparent}}
.meta{color:var(--ink2);font-size:13.5px;margin:-8px 0 22px}
.repo{margin:0 0 24px;padding:12px 16px;border:1px solid var(--line);border-radius:8px;background:var(--soft);font-size:14.5px}
.repo p{margin:0;max-width:none}
nav .src{margin:18px 0 0;padding-top:14px;border-top:1px solid var(--line)}
nav .src a{color:var(--accent);font-weight:500}
@media (max-width:900px){.layout{display:block}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);max-height:46vh}main{padding:24px 18px 72px}h1{font-size:27px}}
@media print{nav{display:none}.layout{display:block}.scroll{max-height:none;overflow:visible}table{font-size:9px}th,td{white-space:normal}}
"""


REPO_URL = "https://github.com/cookieresearch/bubble-debt-to-revenue-analysis"


def main():
    with open(SRC) as f:
        lines = f.read().split("\n")
    title, toc, body = convert(lines)
    nav = ['<nav aria-label="Contents"><p class="t">Contents</p><ol>']
    for level, hid, text in toc:
        nav.append('<li class="l%d"><a href="#%s">%s</a></li>' % (level, hid, inline(text)))
    nav.append('</ol><p class="src"><a href="%s">Raw data and scripts on GitHub</a></p></nav>' % REPO_URL)
    # the body's first element is the <h1>; put the provenance line right after it
    meta = ('<p class="meta">HTML version of <a href="../Bubble%20debt%20to%20revenue%20analysis.md">'
            "Bubble debt to revenue analysis.md</a>, built by <code>aggregate/build_html.py</code>. "
            "Tables scroll sideways; every section, table and figure has an id you can link to.</p>")
    repo = ('<aside class="repo"><p><strong>All raw data is in the repository.</strong> '
            'Every figure in this report comes from the year-by-year data files, source notes and scripts at '
            '<a href="%s">github.com/cookieresearch/bubble-debt-to-revenue-analysis</a>: '
            "one folder per bubble with <code>data.csv</code> (values, ranges and sources) and <code>notes.md</code>, "
            "plus the scripts that compute the ratios and draw the charts.</p></aside>" % REPO_URL)
    body = body.replace("</h1>", "</h1>\n" + meta + "\n" + repo, 1)
    page = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n<div class=\"layout\">\n%s\n<main>\n%s\n</main>\n</div>\n</body>\n</html>\n"
            % (html.escape(title), CSS, "".join(nav), body))
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w") as f:
        f.write(page)
    print("wrote html/index.html (%d KB, %d sections in contents)" % (len(page) // 1024, len(toc)))


if __name__ == "__main__":
    main()
