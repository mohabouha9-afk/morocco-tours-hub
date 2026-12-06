---
name: morocco-seo-content
description: Full SEO + GEO + content-writing process for Morocco Tours Hub pages. Use whenever the owner asks to research, write, rewrite, optimise or check a tour, day trip, activity, hub/destination page or blog post for search (keywords, intent, SERP, competitors, meta, headings, FAQ, schema, internal links, AI-answer readiness). Runs in three parts - 1 Prepare (data, keywords, analysis), 2 Write (rules and style per page type), 3 Revise (quality gate). Not for pure design/layout work or multi-day tour structure (see PERFECT-TOUR.md).
---

# Morocco Tours Hub: SEO + GEO + content skill

One process, three parts, two page families. Always run the parts in order. Never skip Part 1 or Part 3.

| Part | File to read | Goal |
|---|---|---|
| 1. Prepare | `references/part1-prepare.md` | Data, keywords, intent, SERP, competitors, gaps, brief |
| 2. Write | `references/part2-write.md` | Rules and style for the page type, then build the copy |
| 3. Revise | `references/part3-revise.md` | Check, fix, validate, report, log, monitor |

Read only the part you are in. Part 2 has two modules: **Pages** (tours, day trips, activities, hubs, destinations) and **Blog**. Read only the one that matches.

## Guidelines, not a cage (owner rule, 2026-12-04)

Everything in this skill and its references is a **strong default, not a script**. Apply it with judgment and add your own SEO, GEO and writing expertise wherever it makes the page better for the traveller and for search: a better angle, a missing section idea, a smarter keyword, a clearer structure, a check the skill does not list, a rule that does not fit this page.

- **Follow the guidance by default.** Deviate only when you can name the reason in one sentence (what the traveller or search gains).
- **Say it when you deviate or add.** List it in the final report under "Beyond the skill" so the owner can accept or revert. Small refinements (wording, ordering, an extra check) need no ceremony.
- **Numbers are targets, not walls** (title 50-60, meta 140-155, paragraph length, link counts, image weights): a 62-character title that reads better is fine; a forced cut that loses meaning is not.
- **If the skill is wrong or outdated** (Google changes, new SERP format, better method), do the right thing, tell the owner, and propose the fix to the skill.
- **Still fixed, never bent without the owner:** facts and prices (never invented), no copying competitors, owner-only facts confirmed with the owner, outward-facing actions (GBP, outreach, posting, indexing), the fixed page parts listed under "Editable vs fixed" below, existing URLs and SEO plumbing, the owner's brand voice and rejected ideas.

## Editable vs fixed on Pages (owner rule, 2026-12-05)

The owner wants search intent to win wherever it does not break layout, facts or the business rules. **You may change, with the reason reported:**
- **Section names**: every `h2` (and its tab-bar label, which stays short and keeps the same `id`). Name sections for the search term and the question the traveller asks ("Day-by-Day Itinerary", "What's Included in the Price", "How Many Days in Fes?"). No two sibling pages share an identical h2 set.
- **h1 and script line, the hero facts, the 6 key facts** (still exactly 6 and short; labels and values follow what travellers search and what sets the page apart), the closing-banner title (about 40 characters), meta, OG, FAQ, Think twice, Make It Your Own, Good to know, alts, internal links, JSON-LD.
- **Content sections** may be added or removed with a search-intent reason (listed in the report so the owner can revert).

**Fixed unless the owner asks:** layout, markup and CSS design; the booking box structure and its fixed lines (price note, trust lines); header and footer (by script, owner confirms first); URLs, routes, nights and stops; prices; the business rules in `OWNER-PROFILE.md` section 4.

## 0. First: classify the job (30 seconds)

1. **Page family**
   - **Pages** = want to go / buy / do: multi-day tour, day trip, activity, hub, destination, tours-from-city, sahara/desert landing pages. Fixed blueprints. Existing URLs.
   - **Blog** = want to know: informational article in `blog/`. Written around one query.
2. **Job type**: new page · rebuild/optimise existing · refresh old post · audit only.
3. **Optimising can mean "nothing to change."** If the page already does the job, say so and argue why. Never change for the sake of changing. Apply exactly the change asked, one page or section at a time.
4. **Which blueprint** (Pages only, read just that one, plus `OWNER-PROFILE.md` section 4 for the shared business rules): multi-day tour → `.claude/PERFECT-TOUR.md`; day trip/activity → `.claude/PERFECT-DAY-TRIP.md` (model `tours/marrakech-agafay-desert-day-trip.html`); hub/destination → `.claude/PERFECT-HUB.md` (model `destinations/fes.html`); other pages → `.claude/OWNER-PROFILE.md`. Blog model: `blog/merzouga-or-zagora.html` (layout and head; add the schema and blocks Part 2D asks for). Past facts: `grep` `.claude/PROGRESS.md`, never read it whole.
5. **Division of labour:** this skill owns research, keywords, copy and checks. The blueprint owns layout, block order and page-type content. The shared business rules live only in `OWNER-PROFILE.md` section 4. Nothing is repeated across them: if a rule seems to appear twice, the blueprint or OWNER-PROFILE version wins for layout and business facts, this skill for search and writing.

## Hard rules (all parts, all page types)

- **Facts**: from the site, the owner or verified research. Never guess. Facts that change (fees, hours, schedules) carry a "verified on <date>" note in the research file. Ask the owner only what only the owner knows (pick-up times, camps, policies); "you choose" = decide from research and flag **owner to confirm**.
- **Prices, tips, payment, reviews**: the business rules in `OWNER-PROFILE.md` section 4 apply (only the "From" price already on the page, no tipping amounts, nothing invented). Reviews and ratings only as on `reviews.html` and the site claim (4.9 from 5,000+) when shown on the page; review rules get their own pass later. No invented stats, awards, author credentials or certifications.
- **Never copy competitors.** Use them only to find gaps, structure, and what travellers ask. Before writing any tour, check the same tour on tourtomorocco.com and moroccofabuloustravel.com first (owner rule, 2026-12-06; see part 1, 1.5).
- **Keep SEO plumbing intact**: `<title>`, meta, canonical, hreflang, JSON-LD, `sitemap.xml`, `robots.txt`, URLs. Existing flat URLs and the spelling "Marrakech" stay. 301s only for deleted pages.
- **Do not touch** layout, design, the booking box structure, header or footer without asking (see "Editable vs fixed"). Header/footer change by script only, after the owner confirms.
- **Outward-facing actions** (Google Business Profile, directories, Reddit/LinkedIn/YouTube posts, outreach, link building, indexing requests, IndexNow submissions) only with the owner's OK each time. Never automatic.
- **Research tools** (connected): KeywordTool.io, Keywords Everywhere, Mangools, OpenSEO, Serper, Google Trends, Firecrawl, GSC. DataForSEO is not connected; Google Keyword Planner will be added later. If a tool is out of credits, do not retry it: use web search and check `.claude/research/` first. Never put API keys in pages or commits.
- **Never keyword-stuff** and never hide keywords (footer, tiny text). One natural placement each in the required spots, then write for the traveller.

## Tool map (use the best available, fall back down the list)

| Need | First choice | Fallback |
|---|---|---|
| Real SERP, PAA, related searches | `mcp__serper__google_search`, `google_search_autocomplete` | WebSearch (extended mode for niche facts) |
| Volume, CPC, difficulty | KeywordTool.io (Google Ads data), Keywords Everywhere, Mangools KWFinder, OpenSEO `research_keywords`; **Google Keyword Planner via the owner (manual, see below)** | `.claude/research/` files already saved, Google Trends for relative demand |
| Seasonality / trend | Google Trends MCP | Mangools `kwfinder_get_keyword_trends` |
| Competitor page text | Firecrawl scrape, Serper `webpage_scrape` | WebFetch |
| Own performance (after publish) | GSC via Mangools `gsc_search_analytics` / OpenSEO | GA4 via OpenSEO |
| AI answers visibility | OpenSEO AI visibility, Mangools AI Search Watcher, `seo-geo` skill | manual query in ChatGPT/Perplexity/Gemini |
| Schema | `seo-schema` skill | Rich Results Test + schema.org validator by hand |
| Images | `seo-images` skill | manual check of alt/width/height/size |
| Blog briefs/outlines | `blog`, `seo-content-brief`, `seo-cluster` skills | this skill's Part 1 brief |
| Intent/layout mismatch | `seo-sxo` skill | manual SERP page-type read |

**Keyword Planner by hand (owner, 2026-12-05):** the owner has a Google Ads account and cannot connect it to Claude, but can paste Keyword Planner data on request (keyword ideas, monthly search volume, competition). At the end of Part 1 step 1.3, once the seed and candidate keywords are chosen, ask the owner for the Planner data in one short message: the exact keyword list (10-30), the country and language to select, and the columns wanted (avg monthly searches, 3-month and yearly change, competition, top-of-page bid). Keyword Planner has no keyword difficulty (its "competition" is advertiser competition), so take difficulty from Mangools or OpenSEO. Run the connected tools first, ask only for the keywords that decide the primary keyword, and record the pasted numbers in the research file with the date and the country selected.

Search numbers from tools are estimates (20-50% off): use them for ranking opportunities, trends and relative size, not as promises. GSC is the ground truth for the site itself. AI never invents a volume.

## Precedence and companion skills (read once)

This skill is the project's source of truth. Other installed skills (`seo-*`, `blog-*`, OpenSEO) are **helpers**: use them for data, automated checks and raw output, never as the authority on rules. When a helper disagrees with this skill, the owner's rules and this skill win. Known disagreements and how they resolve:

| Helper says | This project does | Why |
|---|---|---|
| Minimum word counts (service 800, blog 1,500, pillar 2,500-4,000, "target word count" in briefs, "thin content" flags) | **No word-count minimums or targets.** Length follows intent and information gain; tour, day-trip and hub copy stays short by owner rule. A lean page is "thin" only if it lacks facts, answers or unique value. | Google does not use word count; owner wants short, useful copy |
| Hero 200 KB or less, content images 100 KB or less (`seo-images`) vs an older "400 KB" note | New or replaced images: WebP preferred, **hero 200 KB or less, others 150 KB or less**. Existing JPGs stay; a bulk re-encode is a separate performance task proposed to the owner, not done inside a copy job. | Median image on the site is about 215 KB; hero speed matters most for LCP |
| Answer passages of 130-170 words (`seo-geo`) | Blog: self-contained passages of about 60-170 words are fine. Pages: answers stay at 3 lines max (owner rule); the first lines still answer the heading. | The figure is a heuristic, not a Google rule |
| FAQPage = rich results (older synced `seo-schema`, `seo-geo`) | Google retired FAQ rich results for all sites on 2026-05-07. Keep `FAQPage` only as optional entity markup on a **visible** FAQ, identical to the page text; never promise snippets or stars; never add it where there is no visible FAQ. `HowTo` is never used. | Confirmed by Search Engine Land and Search Engine Roundtable coverage, Dec 2026 |
| "Max 1 brand mention" (`blog-*`) | Blog speaks as "we" (the local agency) and ends with a CTA to the best-fit tour; mentions stay natural, not slogans. | Owner voice rule |
| 3-8 outbound links as a guideline (`blog-seo-check`) | Blog: a link for every checkable claim, usually 3-8, never a quota. Pages: sparingly, official sources only. | Same idea, wording aligned |
| Update `dateModified` only on material change (`blog`) | Adopted. Change the modified date only when facts, route, price or advice really changed. | Date churn is a Google warning sign |
| AI-generated images, Pixabay/Unsplash stock (`blog-image`, `seo-image-gen`) | Real photos of our trips first. Free-licence stock only with the owner's OK. **Never** AI-generate or fake images of real places, vehicles, camps, guides or guests. Abstract OG/infographic art only with explicit owner consent (it is a paid call). | Trust and honesty; owner rule |
| Frontmatter/markdown platform output (`blog-*`) | The site is static HTML: blog posts are built from an existing finished post in `blog/`, not markdown. | No build step, no templating |
| Programmatic pages, brand "X vs Y" pages, e-commerce/Shopify skills | Not used (removed from this machine). Every page is hand-built; sibling pages read differently; no pages naming competitor businesses. | Owner rules, doorway-page risk |
| `llms.txt`, agent files (`seo-geo`, `seo-agentic`) | Optional, low priority; Google ignores them; only with owner OK. | No evidence of citation lift |

**Which helper for which job**

| Job | Helper | Note |
|---|---|---|
| Blog outline / brief | `blog-outline`, `seo-content-brief`, `seo-cluster` | take structure; ignore word-count targets |
| Blog post gate | `blog-seo-check`, `blog-factcheck`, `seo-content` | automated inside Part 3; our checklist is final |
| Blog refresh | `blog-rewrite` | keep owner voice; no markdown frontmatter |
| Blog topic plan | `blog-strategy`, `seo-cluster`, `seo-plan` | feeds the content roadmap; owner approves |
| Page audit | `seo-page`, `seo-technical`, `seo-drift` | single URL / technical / regression |
| Site audit | `seo-audit` | only on request; heavy |
| Schema | `seo-schema`, `blog-schema` | validate; our type choices (Part 2) win |
| Images | `seo-images` | audit only; no generation |
| AI visibility | `seo-geo`, OpenSEO AI visibility, Mangools AI Search Watcher | measure, do not chase |
| Local / GBP | `seo-local`, `seo-maps` | proposals only; owner OK before any action |
| Keyword and gap data | OpenSEO (competitor/keyword gap), Mangools KWFinder gap analysis, Keywords Everywhere, Serper | numbers are estimates |
| Search Console / PSI / CrUX | `seo-google`, Mangools GSC, OpenSEO | ground truth for own pages |
| Bing / IndexNow | `seo-bing` | submit only with owner OK |
| International | `seo-hreflang` | only when a language version is planned |
| Competitor reading | Firecrawl, Serper `webpage_scrape`, `seo-sxo` | research only, never copy |

If two helpers duplicate work (for example `seo-page` and `blog-seo-check` both check meta tags), run one, not both.

## What the owner gets at the end

A short report (format in Part 3): what was researched, what changed and why, sections added/removed, schema validated, items marked **owner to confirm**, next suggested page. Log one short "Done/Update" paragraph at the end of `.claude/PROGRESS.md`. Say plainly when the session is getting long and give a one-line handoff.
