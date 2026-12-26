# Handoff: blog second wave (2026-12-26)
**State:** first wave (16 posts) finished and approved. No second-wave post is started.
**Next step:** ask the owner which post (list: "Second wave" in `.claude/research/blog-audit-2026-12-25.md`). Suggested first: blog/tipping-in-morocco.html, because many searches seen on 2026-12-26 are about tipping guides and drivers, and most tour pages say only "tips are up to you". Then `morocco-seo-content` skill, step 1, with `references/blog.md` (tipping has its own rule there: normal local amounts yes, no figure for our own guides and drivers).
**Process that worked:** Sonnet subagent for research, up to 5 easy questions to the owner each with a fallback, brief on one page, full page, one review.
**Tools 2026-12-26:** Serper 400, Mangools and Search Console key invalid, Keywords Everywhere 0 credits. Use WebSearch and Keyword Tool (phrases only).
**Build:** copy the pattern of `.claude/tools/tour-build/private-group-copy.py` (patches best-time-morocco-build.py; never re-run). Change the hero photo pattern, dates, sitemap date, blog.html card and link texts. Hero 200 KB or less, nobody else's og:image, a place and not a person. Check at 375: paragraphs 5 lines or less, split with `mp`.
**Photos just used:** dades-red-valley-kasbahs-hero, desert-camp-dunes (banner), sahara-sunset-camp-friends-card, ait-ben-haddou-ksar-palms-card, fes-copper-pots-souk-hero.
**Facts reusable:** law 05-12: guides need a state permit (research/private-vs-group-tour-research-2026-12-26.md).
**Merges on hold** until Search Console clicks: do not link merge-list posts.
**Git:** the whole first wave is committed (2026-12-26). om.json is stray, never commit.
**Also waiting:** honeymoon-in-morocco.html owner review. All open "owner to confirm" items: `.claude/handoff/blog-index.md`.
