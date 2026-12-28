# Handoff: blog second wave (updated 2026-12-28)
**Status:** second wave finished. All posts approved, the last two on 2026-12-28: `blog/morocco-in-december.html` and `blog/christmas-in-morocco.html` (written and checked 2026-12-28, built with `tour-build/december-christmas-copy.py`, never re-run it). **Next step:** commit the 14 posts when the owner says so (leave out `om.json` and `__pycache__`).
- Owner to confirm (fallbacks used): camp evening on 24 December and extra cost; Tichka closed plan; booking dates; Merzouga for couples and Marrakech for families; packing mistake.
- Heroes: azrou-cedar-snow-hero, marrakech-covered-souk-lamps-hero. Mass times are the 2026 list: update in December 2027.

**Process that works:** Sonnet subagent for research, up to 5 easy questions to the owner, each with a fallback, brief on one page, whole page, one review.

**Finished and approved, NOT committed (14):** December, Christmas, April, October, Morocco with kids, Tangier, Ouarzazate, Todra Gorge, 8-day itinerary, what to wear, what to pack, get around, travel tips, Sahara things to do. Offer the commit; do it only when the owner says so. `om.json` is stray, never commit it.
**Committed 2026-12-26:** tipping, safety, Marrakech, Fes, Chefchaouen, blue city, Essaouira, Casablanca, Rabat.

**Build:** copy the pattern of `.claude/tools/tour-build/sahara-things-copy.py` (it takes a finished post as shell and swaps article, head, schema, sidebar, hero, banner, blog.html card, sitemap date). Never re-run a script on a finished page.
- Check the breadcrumb and the category label by hand after the build: they keep the shell's words.
- Figures 900x600 WebP, 150 KB or less. Hero 1500x1000, 200 KB or less, a place and not a person, nobody else's og:image.
- At 375: every paragraph, list item and FAQ answer 5 lines or less (measure the `m-paras` spans). FAQ answers of about 25 words fit.
- On blog.html, never match `<p` with a loose regex: it also matches `<path`.
- Before using a local photo as hero, grep every page for its whole name family (`-wide`, `-hero`, `-1600`): minaret sunset and luxury-camp-aerial are already heroes. Few unused local landscapes are left.
- Photos: search unsplash.com in the built-in browser. Open the photo page to check the place and the free licence.

**Tools 2026-12-28:** Serper 400, Mangools and Search Console key invalid, Keywords Everywhere 0 credits. Use WebSearch and Keyword Tool (phrases only). No baseline and no volumes.

**Facts reusable:** Ramadan 2027 about 8 Feb to 9 Mar. Permanent GMT since 20 Sep 2026. Guides need a state permit (law 05-12).
**Merges on hold** until Search Console clicks: do not link merge-list posts (`.claude/research/blog-audit-2026-12-25.md`).

**Read only if needed**
- Photos already used, owner-to-confirm items and details per post: `.claude/research/blog-second-wave-history-2026-12-28.md` (long, grep it), and each post's `.claude/research/*-seo-*.md`.
- October, owner to confirm (five questions): `.claude/research/morocco-in-october-seo-2026-12-28.md`.
- April, owner to confirm (best week, wind at camel time, snow at Imlil, roses stop, booking weeks): `.claude/research/morocco-in-april-seo-2026-12-28.md`.
- Sahara post, owner to confirm: `.claude/research/things-to-do-sahara-seo-2026-12-28.md`.
- Morocco with kids, owner-to-confirm items: `.claude/research/morocco-with-kids-seo-2026-12-28.md`. The 6-day family tour page has one uncommitted line change (car sickness).
- All open items: `.claude/handoff/blog-index.md`. Also waiting: Dubai number plate in `merzouga-transfer-4x4-dunes.jpg` (replace after owner OK).
