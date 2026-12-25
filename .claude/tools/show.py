#!/usr/bin/env python3
"""Read one part of a page or notes file cheaply. Read-only: never writes.

  python .claude/tools/show.py FILE               outline: blocks, line ranges, sizes
  python .claude/tools/show.py FILE faq           one block as clean text + line numbers
  python .claude/tools/show.py FILE faq custom    several blocks
  python .claude/tools/show.py FILE head          title, meta, canonical, JSON-LD types
  python .claude/tools/show.py FILE faq --html    real markup, icons shortened (to check structure)
  --max N   characters printed in total (default 8000; the cut is announced)

HTML blocks: section id, or h2 id / words of the h2. Blog posts: intro, each h2, faq
(older posts: article, faq). Markdown: words of the heading.
Text output is simplified: copy exact strings for an edit from --html or the file itself.
"""
import html, re, sys

sys.stdout.reconfigure(encoding="utf-8")


def html_blocks(lines):
    """(start, end, key, title) for every section/aside that has an id or a label."""
    out, stack = [], []
    for n, line in enumerate(lines, 1):
        for m in re.finditer(r"<(/?)(section|aside)\b([^>]*)>", line):
            if m[1]:
                if stack:
                    start, attrs = stack.pop()
                    sid = re.search(r'(?<![\w-])id="([^"]+)"', attrs)
                    lab = re.search(r'aria-labelledby="([^"]+)"', attrs)
                    body = "\n".join(lines[start - 1:n])
                    h = re.search(r"<h[12][^>]*>(.*?)</h[12]>", body, re.S)
                    title = clean(h[1]) if h else ""
                    if sid or lab or "hero" in attrs:
                        key = sid[1] if sid else lab[1] if lab else "hero"
                        out.append((start, n, key, title))
            else:
                stack.append((n, m[3]))
    return sorted(out + article_blocks(lines))


def article_blocks(lines):
    """Blog posts: the intro and each h2 inside <article class="... article">, then the FAQ card."""
    start = next((n for n, l in enumerate(lines, 1) if re.search(r'<article\b[^>]*\barticle"', l)), None)
    if not start:
        return []
    end = next((n for n in range(start, len(lines) + 1) if "</article>" in lines[n - 1]), len(lines))
    marks = [(start, "intro", "Intro")]
    for n in range(start, end + 1):
        line = lines[n - 1]
        if re.search(r'class="card faq"', line):
            marks.append((n, "faq", "FAQ"))
        elif marks[-1][1] != "faq":
            for m in re.finditer(r"<h2\b([^>]*)>(.*?)</h2>", line):
                sid = re.search(r'(?<![\w-])id="([^"]+)"', m[1])
                marks.append((n, sid[1] if sid else "h2", clean(m[2])))
    if len({m[0] for m in marks}) < len(marks):  # older posts: the whole article sits on one line
        marks = [(start, "article", "Whole article")] + [m for m in marks if m[1] == "faq"]
    ends = [max(n, m[0] - 1) for n, m in zip([x[0] for x in marks], marks[1:])] + [end]
    return [(n, e, k, t) for (n, k, t), e in zip(marks, ends)]


def md_blocks(lines):
    heads, fence = [], False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"(#+)\s+(.*)", line)
        if m:
            heads.append((n, len(m[1]), m[2]))
    out = []
    for i, (n, lvl, t) in enumerate(heads):
        end = next((x[0] - 1 for x in heads[i + 1:] if x[1] <= lvl), len(lines))
        out.append((n, end, "#" * lvl, t))
    return out


def clean(s):
    s = re.sub(r"<svg\b.*?</svg>|<!--.*?-->|<script\b.*?</script>", "", s, flags=re.S)
    s = re.sub(r'<a\b[^>]*?href="([^"]*)"[^>]*>', r"[\1] ", s)
    s = re.sub(r'<img\b[^>]*?src="([^"]*)"[^>]*>',
               lambda m: "{img %s | %s} " % (m[1], (re.search(r'alt="([^"]*)"', m[0]) or ["", ""])[1]), s)
    s = re.sub(r"<(?:h\d|p|li|div|summary|tr|dt|dd)\b[^>]*>", " / ", s)
    s = re.sub(r"<[^>]*>", " ", s)
    s = re.sub(r"\s+", " ", html.unescape(s))
    return re.sub(r"(?:/ )+", "/ ", s).strip(" /")


def squeeze(s):
    """Shorten embedded scripts and very long attributes (route-map coordinates), keeping line count."""
    s = re.sub(r"(<script\b[^>]*>)(.*?)(</script>)",
               lambda m: f"{m[1]}...{len(m[2])} chars{m[3]}" + "\n" * m[2].count("\n") if len(m[2]) > 300 else m[0],
               s, flags=re.S)
    return re.sub(r"""(=)(["'])([^"'<>]{1500,})\2""", lambda m: f'="...{len(m[3])} chars"', s)


def short_html(s):
    s = re.sub(r"<svg\b.*?</svg>", "<svg/>", s, flags=re.S)
    return re.sub(r"data:[\w/+.-]+;base64,[\w+/=]+", "data:...", s)


def head(text):
    h = text.split("</head>")[0]
    rows = re.findall(r"<title>.*?</title>|<meta\b[^>]*(?:description|robots|og:title|og:image\")[^>]*>"
                      r"|<link\b[^>]*canonical[^>]*>", h, re.S)
    rows.append("JSON-LD types: " + ", ".join(dict.fromkeys(re.findall(r'"@type"\s*:\s*"([^"]+)"', text))))
    return rows


def main(a):
    cap, raw = 8000, "--html" in a
    if "--max" in a:
        i = a.index("--max")
        cap = int(a[i + 1])
        del a[i:i + 2]
    a = [x for x in a if x != "--html"]
    if not a or a[0] in ("-h", "--help"):
        return print(__doc__)
    text = open(a[0], encoding="utf-8").read()
    lines = text.split("\n")
    is_html = a[0].lower().endswith((".html", ".htm"))
    blocks = html_blocks(lines) if is_html else md_blocks(lines)
    if len(a) == 1:
        for s, e, k, t in blocks:
            print(f"{s}-{e}  {k}  {t[:90]}  ({sum(map(len, lines[s-1:e]))} chars)")
        return
    out, missing = [], []
    for want in a[1:]:
        w = want.lower()
        if is_html and w == "head":
            out += ["== head"] + head(text)
            continue
        hit = ([b for b in blocks if is_html and b[2].lower() == w]
               or [b for b in blocks if w in b[3].lower()])
        if not hit:
            missing.append(want)
            continue
        s, e, k, t = hit[0]
        out.append(f"== {k} {t} (lines {s}-{e})")
        if len(hit) > 1:
            out.append("   also matches: " + "; ".join(f"{b[0]} {b[3][:50]}" for b in hit[1:6]))
        body = "\n".join(lines[s - 1:e])
        if is_html:
            body = squeeze(body)
        if is_html and not raw:  # icons can span lines: keep the line count when dropping them
            body = re.sub(r"<svg\b.*?</svg>", lambda m: "\n" * m[0].count("\n"), body, flags=re.S)
        for n, line in enumerate(body.split("\n"), s):
            line = (short_html(line) if raw else clean(line)) if is_html else line
            if line.strip():
                out.append(f"{n}: {line}")
    res = "\n".join(out)
    print(res[:cap])
    if len(res) > cap:
        print(f"\n[cut: {cap} of {len(res)} chars shown; ask for a smaller block or --max {len(res)}]")
    if missing:
        sys.exit("not found: " + ", ".join(missing) + " (run without a block name for the outline)")


main(sys.argv[1:])
