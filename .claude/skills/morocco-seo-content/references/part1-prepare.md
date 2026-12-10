# Part 1: Prepare (everything before a word is written)

Goal: know what the traveller searches, what Google and AI answers already show, where the gap is, and what this page must contain. Output = one research file + a brief. If a recent research file for the page already exists in `.claude/research/`, read it first and only update what is stale.

Save to `.claude/research/<page-slug>-seo-<YYYY-MM-DD>.md`. Keep it short and scannable (tables, one-line findings). Start the file with a `## Summary` block (10-20 lines: primary/secondary keywords, intent, key facts, gaps, open owner questions) so later steps read only that.

## 1.1 Inventory the site first (5 min, always)

- Does a page for this intent already exist? `grep -ril "<keyword>" tours blog destinations *.html`. **Cannibalisation check:** two pages for one intent = merge, differentiate, or point one at the other. Similar pages (3-day vs 4-day) must read differently: list the real differences.
- Which pages should link to/from the new one (hub, pillar tour, day trip, related blog posts)? Write the list now.
- Existing numbers on file: `.claude/research/*` (volumes saved, forum notes, gap reports). Reuse before spending credits.
- Existing facts about the tour (hotels, route, what was rejected): `grep` `.claude/PROGRESS.md`.

## 1.2 Define the page job

| Field | Answer |
|---|---|
| Page family | Pages / Blog |
| Intent label | want to go (hub, destination) · want to buy (tour) · want to do (activity) · want to know (blog) |
| One-sentence job | "Helps a <who> in <situation> decide/book/learn <what>" |
| Primary reader | e.g. couple from UK/US, 30-55, first Morocco trip; family; solo; students; groups; French/Spanish speakers if relevant |
| Funnel stage | discover / compare / ready to book |
| Business goal | WhatsApp enquiry / booking form / link to a tour |
| Pillar or spoke | what it supports |

## 1.3 Keyword and demand research

1. **Seeds**: 2-3 seeds the way the traveller says it (e.g. "Marrakech to Merzouga 3 day tour", "private Sahara tour from Fes").
2. **Expand** (free first): Google Autocomplete (use `google_search_autocomplete`, with a-z and question prefixes who/what/when/where/why/how/can/is/should), People Also Ask, related searches, Reddit (r/Morocco, r/travel, r/solotravel), TripAdvisor Morocco forum, Facebook groups, Quora, GetYourGuide/Viator/TripAdvisor titles and filters ("private", "small group", "from Marrakech"), competitor sitemaps and nav labels.
3. **Measure** (tools): volume, CPC, difficulty, trend. Target market first (US/UK/CA/AU, then FR/ES/DE if the page is multilingual-ready). Note when a tool reports 0 but the question is real: **long-tail natural-language queries matter for AI answers even with zero volume**.
4. **Seasonality**: Google Trends for the head term. Morocco peaks: spring (Mar-May) and autumn (Sep-Nov) for the desert; summer heat questions; winter "Sahara in December/January"; Ramadan and Eid shifts; Christmas/NYE desert camps. Plan publishing and refresh 6-8 weeks before the peak.
5. **Classify each keyword**: informational / commercial / transactional / navigational, and branded vs non-branded. Group by intent, not by wording: **one page per intent**.
6. **Pick**: 1 primary keyword (the page's job), 3-8 secondary/semantic, 5-15 questions. For a blog also pick the winnable angle: low difficulty, long-tail tied to a buying decision. Check the real strength of page-one sites (DR/authority, age, whether small sites rank). Weak top-10 = opportunity.
7. **Golden nuggets**: high commercial value + low competition + we genuinely do it. Skip keywords we cannot honestly serve (never add a stop or invent a tour).
8. **Existing page?** Pull GSC queries for it (last 3-6 months): queries at positions 8-20 with impressions are the quick wins; low CTR at good position = title/meta problem; queries we rank for that the page does not answer = missing content.

## 1.4 Read the SERP like a user (SXO)

For the primary keyword (and the top 2 secondary), search from the target country and record:
- **Page types** that rank: tour pages, aggregator listings (GetYourGuide/Viator/TripAdvisor), blog guides, hub pages, forums, video. If our planned page type does not match what Google rewards, change the plan (a blog will not beat a tour-listing SERP, and vice versa), or target a related query where it fits.
- **SERP features**: featured snippet (format: paragraph/list/table), People Also Ask (copy the exact questions), AI Overview (who is cited, what it says), videos, images, maps/local pack, "Things to do", "Top stories".
- **Top 5 results**: title formula, meta, URL, word shape, H2 list, what they all cover, what none covers, freshness, review/price display, schema present. Use Firecrawl/Serper scrape.
- **Aggregators and forums**: read recent TripAdvisor and Reddit threads for real worries, scams, prices, misunderstandings, "I wish I knew" statements. These are the raw material for Think twice, FAQ, Good to know and blog sections.

## 1.5 Competitor and gap analysis

- **First, before writing any tour (owner rule, 2026-12-06):** open the same tour (same start, end and length, or the closest one) on **tourtomorocco.com** and **moroccofabuloustravel.com** and read both pages in full: route, stops per day, times, hotels, inclusions, price display, FAQ. Note what they do better and what is missing, in the research file. Research only, never copy wording. If one of them has no matching tour, say so in the research file.
- Analyse 3-5 pages that rank + **Morocco Fabulous Travel** + one local desert operator (one at a time; no pooling).
- Record per competitor: structure, hook, proof (reviews, license, guides), price display, what is thin, what is wrong or outdated, what travellers complain about in reviews.
- Build the **gap table**: topic/question | covered by whom | our honest answer | where it goes on our page.
- **Information gain**: list 3-5 things only we can add: real route knowledge, driver-guide detail, distances and drive times, what the camp is actually like, honest trade-offs, our own photos, real traveller feedback from `reviews.html`, owner facts. Without these the page is a rewrite of page one; do not publish that.
- **Buyer question gap** (the "Big Five"): cost/what is included, problems and who it is NOT for, risk (cancellation, safety, scams, breakdowns), comparisons (vs other tour, vs shared/group, vs self-drive), alternatives (shorter/longer, other start city). Rank them by how often travellers ask.
- **Motivators and fears**: what makes them book (privacy, flexibility, local guide, sunrise/sunset, sleeping in a camp) and what scares them (scams, fake camps, long drives, motion sickness, heat/cold, solo female safety, kids, vegetarian food, no bathroom in camp).
- Gaps in routes/cities/activities become **proposals to the owner or roadmap entries**, never tours built unasked.

## 1.6 GEO and AI-answer research

- Ask the target question in ChatGPT, Perplexity, Gemini and Google AI Mode (or use OpenSEO/Mangools AI visibility). Record: who gets named, which sources are cited, what claims are repeated, what is wrong or missing about us.
- Break the head query into **fan-out sub-queries** (price, best time, safety, day-by-day, vs alternatives, what to pack, tipping). The page or its cluster should answer each in a self-contained passage.
- Note **entity facts** AI should get right: Morocco Tours Hub = local Moroccan operator, 100% private tailor-made tours, Sahara specialist, WhatsApp +212 621 460 083, site URL. Check consistency across site, GBP, TripAdvisor, socials. Mismatched names/phones weaken entity trust.
- Check robots.txt allows major AI crawlers the owner wants (do not change without asking). `llms.txt` is optional and ignored by Google Search: low priority.

## 1.7 Technical and page-health baseline (existing pages)

Quick pass before editing: title/meta lengths, one H1, heading order, canonical, hreflang, JSON-LD parses, image alt/width/height/size, internal links in/out, broken links, mobile layout (1366×768, 768, 375), load weight. Record only the problems; fix them in Part 2/3.

## 1.8 Local, off-page and distribution (record, do not act)

Note opportunities for the owner: Google Business Profile (Service-Area Business, entry cities, categories), TripAdvisor/Viator/GetYourGuide listing copy, review requests after trips, relevant directories and Moroccan tourism associations, YouTube/Reddit helpfulness, blog partners. Priority order: GBP > keyword gaps into pages > page upgrades > citations > AI visibility > backlinks. **Present them as proposals; act only with OK.**

## 1.9 The brief (end of Part 1; show it before writing)

```
Page: <path>   Family: Pages|Blog   Job: new|rebuild|refresh   Intent: <label>
Primary kw: …  | Secondary: … | Questions (PAA/forums): …
SERP verdict: page type that wins = …  | Snippet/AIO format to target = …
Top gaps we fill: 1… 2… 3…
Information gain (ours only): …
Traveller worries to answer (with solution): …
Title idea / H1 idea / URL (existing or new slug)
Sections plan (existing slots; any add/remove + intent reason)
Internal links: out … | in (pages that must link here) …
Schema: …   Images needed: …
Facts to verify (with date): …   Owner to confirm: …
Related pages to suggest to the reader: …
```

Show the brief, adjust, then go to Part 2. For small edits to an existing page, the brief can be 5 lines.
