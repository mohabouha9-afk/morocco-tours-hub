#!/usr/bin/env python3
"""Phone form of blog posts: paragraphs of more than 4 phone lines become 2-3 short pieces on phones.

  python .claude/tools/phone-split.py blog/FILE.html [more]           show the figures, write nothing
  python .claude/tools/phone-split.py --write blog/FILE.html [more]   split the long paragraphs

Not one word changes and the laptop view stays the same: it only adds <p class="m-paras"><span>...</span></p>,
cut between two sentences. Safe to run again. Skips the FAQ, tables, tip cards and paragraphs with a class of their own.
Run it from the site root, after the text is final.
"""
import html, re, sys

PER_LINE = 36      # characters on one phone line (375 px)
LONG = 144         # longer than this (4 lines): split
SMALL = 45         # never leave a piece shorter than this
SKIP = re.compile(r'<table.*?</table>|<div class="note-callout.*?</div></div>|<section class="card faq.*?</section>', re.S)

plain = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


def sentences(t):
    """Cut after . ? ! (or a closing tag or quote behind it), never inside a link or bold text."""
    out, depth, start = [], 0, 0
    for m in re.finditer(r"<(/?)(\w+)[^>]*>|(?<=[.?!])[”\"’)]*(?:</\w+>)*(\s+)(?=[A-ZÀ-Þ<“\"(€0-9])", t):
        if m[2]:
            if m[2] not in ("br", "img"): depth += -1 if m[1] else 1
            continue
        d = depth - len(re.findall(r"</\w+>", m[0]))
        depth = d
        if d == 0:
            out.append(t[start:m.start(3)]); start = m.end()
    return out + [t[start:]]


def split(t):
    """Best cut into 2 (or 3) pieces of similar length."""
    if len(plain(t)) <= LONG: return [t]
    s = sentences(t)
    n = len(s)
    if n < 2: return [t]
    want = 3 if len(plain(t)) > 270 else 2
    cuts = [(i,) for i in range(1, n)]
    if want == 3: cuts += [(i, j) for i in range(1, n) for j in range(i + 1, n)]
    def pieces(c):
        e = (0,) + c + (n,)
        return [" ".join(s[a:b]) for a, b in zip(e, e[1:])]
    good = [p for p in map(pieces, cuts) if min(len(plain(x)) for x in p) >= SMALL]
    return min(good, key=lambda p: (max(len(plain(x)) for x in p), len(p))) if good else [t]


def pieces_of(art):
    for m in re.finditer(r"<p(?: class=\"m-paras\")?>(.*?)</p>", SKIP.sub("", art), re.S):
        for x in (re.findall(r"<span>(.*?)</span>", m[1], re.S) if "m-paras" in m[0][:20] else [m[1]]):
            if len(plain(x)) > 14: yield plain(x)


def figures(art):
    n = [-(-len(x) // PER_LINE) for x in pieces_of(art)]
    return sum(n) / len(n), 100 * sum(x > 5 for x in n) / len(n)


def convert(art):
    def one(m):
        old = re.findall(r"<span>(.*?)</span>", m[2], re.S) if m[1] else [m[2]]
        if m[1] and re.sub(r"\s+", "", "".join(old)) != re.sub(r"\s+|</?span>", "", m[2]): return m[0]
        new = [z for x in old for z in split(x)]
        return m[0] if len(new) == len(old) else '<p class="m-paras">' + " ".join(f"<span>{x}</span>" for x in new) + "</p>"
    out, pos = [], 0
    for k in list(SKIP.finditer(art)) + [None]:
        end = k.start() if k else len(art)
        out.append(re.sub(r'<p( class="m-paras")?>(.*?)</p>', one, art[pos:end], flags=re.S))
        if k: out.append(k[0]); pos = k.end()
    return "".join(out)


if __name__ == "__main__":
    write = "--write" in sys.argv
    files = [a for a in sys.argv[1:] if a != "--write"]
    if not files: sys.exit(__doc__)
    for f in files:
        t = open(f, encoding="utf-8", newline="").read()
        m = re.search(r'<article class="detail__main article">.*?</article>', t, re.S)
        if not m: print("no article:", f); continue
        new = convert(m[0])
        assert re.sub(r"\s+", " ", plain(new)) == re.sub(r"\s+", " ", plain(m[0])), f + ": text changed"
        a, b = figures(m[0]), figures(new)
        print(f"{f}: lines {a[0]:.1f} -> {b[0]:.1f}, over 5 lines {a[1]:.0f}% -> {b[1]:.0f}%")
        if write and new != m[0]: open(f, "w", encoding="utf-8", newline="").write(t[:m.start()] + new + t[m.end():])
