#!/usr/bin/env python3
"""Mechanical checks for one blog post. Read-only: never writes.

  python .claude/tools/check-post.py blog/FILE.html [more posts]

FAIL = must be fixed. WARN = fix or explain. It does not judge the writing.
Run from the site root.
"""
import glob, html, importlib.util, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
SITE = "https://moroccotourshub.com/"
AUDIT = ".claude/research/blog-audit-2026-12-25.md"
BANNED = ["unlock", "elevate", "seamless", "embark", "tapestry", "hidden gem", "look no further",
          "whether you're", "whether you’re", "final thoughts", "a superb choice", "something for everyone",
          "everything you need to know", "laid-back", "nestled", "bustling"]


def read(f):
    return open(f, encoding="utf-8").read()


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def squash(s):  # compare FAQ text without spacing differences around tags
    return re.sub(r"\s+", "", s)


def local(link, page):
    link = link.split("#")[0].split("?")[0]
    if link.startswith(SITE):
        return link[len(SITE):] or "index.html"
    if re.match(r"(https?:|mailto:|tel:|data:|javascript:|//)", link) or not link:
        return None
    path = link[1:] if link.startswith("/") else os.path.join(os.path.dirname(page), link)
    path = os.path.normpath(path).replace("\\", "/")
    return "index.html" if path == "." else path


def check(page, pages, merge):
    out = []
    fail = lambda m: out.append("FAIL  " + m)
    warn = lambda m: out.append("WARN  " + m)
    s = read(page)
    url, slug = SITE + page, os.path.basename(page)[:-5]
    first = lambda pat: (re.findall(pat, s, re.S) or [""])[0]
    art = first(r'<article class="detail__main article">(.*?)</article>')
    if not art:
        return ["FAIL  no article block found (is this a post?)"]
    body = text(art)

    # head
    title, desc = html.unescape(first(r"<title>(.*?)</title>")), html.unescape(first(r'<meta name="description" content="([^"]*)"'))
    if not 50 <= len(title) <= 60: warn(f"title is {len(title)} characters (50-60)")
    if not 140 <= len(desc) <= 155: warn(f"meta is {len(desc)} characters (140-155)")
    for f, t in pages.items():
        if f != page and title and f"<title>{first(r'<title>(.*?)</title>')}</title>" in t: fail(f"same title as {f}")
    if first(r'rel="canonical" href="([^"]*)"') != url: fail("canonical is not this URL")
    if first(r'property="og:url" content="([^"]*)"') != url: fail("og:url is not this URL")
    langs = re.findall(r'hreflang="[^"]*" href="([^"]*)"', s)
    if not langs or any(x != url for x in langs): fail("hreflang is missing or not this URL")

    # headings
    if len(re.findall(r"<h1\b", s)) != 1: fail("there must be exactly one h1")
    levels = [int(x) for x in re.findall(r"<h([1-6])\b", art)]
    if any(b - a > 1 for a, b in zip([1] + levels, levels)): warn("a heading level is skipped")

    # schema
    blocks = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: blocks.append(json.loads(raw))
        except ValueError as e: fail(f"JSON-LD does not parse: {e}")
    kind = {b.get("@type"): b for b in blocks if isinstance(b, dict)}
    for k in ("BlogPosting", "BreadcrumbList", "FAQPage"):
        if k not in kind: fail(f"schema {k} is missing")
    if "BlogPosting" in kind:
        main = kind["BlogPosting"].get("mainEntityOfPage")
        if (main.get("@id") if isinstance(main, dict) else main) != url: fail("BlogPosting has another URL")
    seen = [(squash(text(q)), squash(text(a))) for q, a in
            re.findall(r"<details[^>]*><summary>(.*?)</summary>(.*?)</details>", art, re.S)]
    data = [(squash(text(q["name"])), squash(text(q["acceptedAnswer"]["text"])))
            for q in kind.get("FAQPage", {}).get("mainEntity", [])]
    if seen != data: fail(f"FAQ schema differs from the visible FAQ ({len(data)} / {len(seen)} questions)")
    if not 4 <= len(seen) <= 5: warn(f"{len(seen)} FAQ questions (4-5)")

    # links
    targets = {local(h, page) for h in re.findall(r'<a\b[^>]*href="([^"]+)"', s)} - {None}
    for t in sorted(targets):
        if not os.path.exists(t): fail(f"broken link: {t}")
    ids = set(re.findall(r'\bid="([^"]+)"', s))
    for a in sorted(set(re.findall(r'href="#([^"]+)"', s)) - ids): fail(f"jump link without a target: #{a}")
    inside = {local(h, page) for h in re.findall(r'<a\b[^>]*href="([^"]+)"', art)} - {None, page}
    if len(inside) < 3: warn(f"only {len(inside)} internal links in the text (3+)")
    if not any(t.startswith(("tours/", "destinations/")) or "desert-tours" in t for t in inside): warn("no link to a tour or hub in the text")
    for t in sorted(inside):
        if t in merge: fail(f"links to a merge-list post: {t}")
    if not re.search(r'<a\b[^>]*href="https?://(?!moroccotourshub|wa\.me)', art): warn("no outside source is linked")
    back = [f for f, t in pages.items() if f not in (page, "blog.html") and f"{slug}.html" in t]
    if len(back) < 3: warn(f"only {len(back)} pages link here, besides blog.html (3+)")

    # photos
    hero = ""
    for img in re.findall(r"<img\b[^>]*>", s[s.find("<main"):] if "<main" in s else s):
        src = local((re.findall(r'\bsrc="([^"]+)"', img) or [""])[0], page)
        if not src: continue
        if not os.path.exists(src): fail(f"missing photo: {src}"); continue
        if not re.search(r"\balt=", img): fail(f"no alt: {src}")
        if not (re.search(r"\bwidth=", img) and re.search(r"\bheight=", img)): warn(f"no width or height: {src}")
        is_hero = 'fetchpriority="high"' in img
        if is_hero: hero = src
        kb = os.path.getsize(src) // 1024
        if src.startswith("assets/images/") and (img in art or is_hero) and kb > (200 if is_hero else 150): warn(f"{src} is {kb} KB")
    if hero:
        name = os.path.basename(hero)
        same = [f for f, t in pages.items() if f != page and
                any(name in i for i in re.findall(r'<img\b[^>]*fetchpriority="high"[^>]*>', t))]
        if same: warn(f"hero {name} is also the hero of {', '.join(same[:3])}")
    else: warn("no hero photo found")

    # blog index and sitemap
    blog = pages["blog.html"]
    if f'href="{page}"' not in blog: fail("no card on blog.html")
    if f'"url":"{url}"' not in blog: fail("not in the ItemList of blog.html")
    if f"<loc>{url}</loc>" not in read("sitemap.xml"): fail("not in sitemap.xml")

    # phone form: same lines per block as the optimized posts (owner, 2026-12-31)
    ps = importlib.util.spec_from_file_location("ps", os.path.join(os.path.dirname(os.path.abspath(__file__)), "phone-split.py"))
    mod = importlib.util.module_from_spec(ps); ps.loader.exec_module(mod)
    avg, over = mod.figures(art)
    if avg > 3.6 or over > 3: warn(f"phone paragraphs: {avg:.1f} lines on average (3.6 or less), {over:.0f}% over 5 lines (3% or less): run phone-split.py")

    # words
    low = body.lower()
    for w in BANNED:
        if w in low: warn(f'cut "{w}"')
    if "—" in body: fail("em dash in the text")
    if "!" in body: warn("exclamation mark in the text")
    long = [x for x in re.split(r"(?<=[.?!])\s+", text(" ".join(re.findall(r"<p\b[^>]*>(.*?)</p>", art, re.S)))) if len(x.split()) > 24]
    if long: warn(f"{len(long)} sentences over 24 words, first: {long[0][:90]}")
    return out


def index_counts(blog):
    """Counters on blog.html against the real number of cards."""
    cards = len(re.findall(r'<a class="htour__link" href="blog/', blog))
    items = len(re.findall(r'"url":"' + re.escape(SITE) + r'blog/', blog))
    said = {int(x) for x in re.findall(r'"numberOfItems":(\d+)|These (\d+) guides|All articles</span><b>(\d+)|Search (\d+) articles', blog) for x in x if x}
    if said != {cards} or items != cards:
        return [f"FAIL  blog.html: {cards} cards, {items} list entries, counters say {sorted(said)}"]
    return []


def main():
    posts = [a.replace("\\", "/") for a in sys.argv[1:]]
    if not posts: sys.exit(__doc__)
    files = [f.replace("\\", "/") for p in ("*.html", "blog/*.html", "tours/*.html", "destinations/*.html") for f in glob.glob(p)]
    pages = {f: read(f) for f in files}
    merge = {f"blog/{m}.html" for m in re.findall(r"^- ([a-z0-9-]+) -> ", read(AUDIT), re.M)} if os.path.exists(AUDIT) else set()
    bad = 0
    for p in posts:
        res = check(p, pages, merge) if p in pages else ["FAIL  file not found"]
        bad += any(r.startswith("FAIL") for r in res)
        print(p, "OK" if not res else "")
        for r in res: print("  " + r)
    res = index_counts(pages["blog.html"])
    for r in res: print(r)
    sys.exit(1 if bad or res else 0)


main()
