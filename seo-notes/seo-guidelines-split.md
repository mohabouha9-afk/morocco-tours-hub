> **ARCHIVED 2026-12-05. Do not read for new work.** The `morocco-seo-content` skill, `OWNER-PROFILE.md` section 4 and the blueprints supersede this file. Known stale lines: image weight (now hero 200 KB, others 150 KB), FAQ rich results (retired 2026-05-07), the "rule-file edits needed" list (done).

# SEO guidelines split: shared vs blog-only vs tours/services-only (2026-12-04)

Built from `seo-content-knowledge-draft-1.md` and `seo-rules-decisions.md` (decisions already applied: owner rules win, Claude writes everything, no invented facts). This is the input for the skill. The skill will have one shared core plus one short module per page type.

Page types: **Pages** = tours, day trips, activities, hubs, destination pages (money and intent-to-go pages). **Blog** = informational articles.
Optimisation depth differs: pages are fixed blueprints, optimised inside existing slots; blog posts are written from scratch around one query.

---

## 1. SHARED: apply to blog posts AND tours/services

### Research before writing
- Research first, no copies: keywords, real top-5 SERP (titles, snippets, headings), forums (Reddit r/Morocco, TripAdvisor), People Also Ask, Autocomplete. Output goes to `.claude/research/`.
- Competitors are used only to find gaps and what travellers ask, never copied (Morocco Fabulous Travel always analysed, one agency at a time).
- Label each page by intent: want to go (hubs, destinations) / want to buy (tours) / want to do (activities) / want to know (blog). One page per intent, no near-duplicate keyword pages.
- Check the intent match by reading what Google already shows for the keyword; the page type must match.
- Research what motivates and what scares travellers (not only worries).
- Data tools: OpenSEO/DataForSEO/GSC for numbers; AI numbers (volume, KD) are never trusted alone; if a tool is out of credits, do not retry, use web search and `.claude/research/` first.
- Facts that change (fees, hours, prices) get a "verified on <date>" note in the research file. No guessing: ask only what only the owner knows; "you choose" = decide from research and flag "owner to confirm".

### On-page placement (the same for every page)
- Main keyword **once each** in: title, H1, first 100 words, URL (existing URLs stay), meta description, at least 2 H2s, first image alt, closing line. No stuffing, no hidden or footer keywords.
- Title 50-60 characters, keyword near the front. Meta description 140-155 characters, keyword, a reason to click, no clickbait.
- One H1; headings in order (H1, H2, H3, no skipped levels).
- Semantic coverage: include the entities a real expert would mention (e.g. dunes, camels, Erg Chebbi, 4x4, camp, Berber) so the page does not look shallow.
- Slug: short, descriptive, matches the keyword.

### Internal linking
- At least 3 internal links per page plus the cluster links. No orphan pages.
- Always suggest the related page that fits the reader's situation (better-fit tour, add-on activity, hub).
- Day trips link to their multi-day tour; supporting pages link back to the pillar.
- Descriptive anchors; consistent wording between related pages (site harmony check).

### Images
- Real files from `assets/images/`; descriptive file name with hyphens; natural `alt` describing the image; `width`/`height`; `loading="lazy"` except the hero; WebP, about 400 KB or less.
- Hero unique across the site; every image, icon and block has a purpose (remove dead markup).
- Free licences only, with the owner's OK.

### Copy quality and voice
- Warm, professional, authentic, "we" as the agency; copy follows the traveller's real worries.
- Every downside comes with its solution or a better-fit tour.
- Anti-slop: no em dashes, no "unlock / elevate / seamless / in today's fast-paced world / it's not just X, it's Y", no placeholder text; short, concrete, specific sentences; active voice.
- Real local specifics (distances, hours, what locals do), counter-intuitive but true tips. Never invented stats, awards, reviews or prices. Weak claims ("30% more clicks") never published.
- No tipping amounts (say tips are up to you). Name trap types (fake guides, commission shops), never businesses.
- Answer first (BLUF): the short answer comes before the context; each section answers its own heading at once and stands alone (helps featured snippets and AI answers).
- Sensory, scene-based writing where it helps, with honest trade-offs.

### Schema and technical (shared)
- JSON-LD valid and checked (Rich Results Test, schema.org validator); AI-written schema is often subtly wrong. Types: `BreadcrumbList`, `FAQPage` where there are visible FAQs (for clarity and AI readers, not for rich-result promises), `Organization`/`LocalBusiness` already on site.
- Keep canonical, hreflang, sitemap, robots, Open Graph intact; add new URLs to `sitemap.xml`.
- Mobile first, fast, no broken links; short mobile paragraphs (`.m-paras`), no mobile scrollbars.
- Check against the real top results after writing, then request indexing / IndexNow only with owner OK.

### GEO / AI answers (shared)
- Facts stated plainly and once, with sources for anything checkable; entity names spelled consistently ("Marrakech", "Merzouga", "Chefchaouen").
- Question-shaped headings and short direct answers; natural-language long-tail questions, even when the tool says zero volume.
- Information gain: each page carries something real (owner facts, route knowledge, real photos, honest trade-offs), not a rewrite of page one.

### Process rules (shared)
- Optimising can mean "nothing to change": argue it. Apply exactly the change asked, one page or section at a time.
- Report every content section added or removed, with the search-intent reason, so the owner can revert.
- Log a short "Done/Update" paragraph in `.claude/PROGRESS.md` after each finished change.
- Outward-facing actions (GBP, directories, Reddit/LinkedIn/YouTube posts, outreach, link building) only with the owner's OK each time, never automatic.

---

## 2. BLOG ONLY: do not apply to tours, day trips, activities or hubs

- **Role**: want-to-know intent, top of funnel. Neutral, informative tone; does not try to convince. Ends with a clear CTA to the best-fit tour or hub.
- **Topic choice**: pick topics competitors missed or cover poorly; sources are PAA, Reddit, forums, Autocomplete, GSC queries at positions 11-20, Answer Socrates question lists. Formats: "X vs Y", "best X for Y", myths, "how to", "is it worth it". Winnable fights: low-difficulty long-tail tied to a buying decision (check the real DR of page-one sites).
- **Cluster model**: pillar = the tour or hub page; 5-6 supporting posts (what to pack for the Sahara, Agafay vs Merzouga, what to expect at a camp) all link back to the pillar. Complementary posts inside one topic. Plan with `seo-cluster`.
- **Structure**: intro 150-200 words written last (hook, empathy, promise, transition); H2s from PAA and real questions; a heading every 200-300 words; paragraphs of 2-3 sentences; bullets and numbered lists; bold key ideas sparingly; image, chart or quote roughly every 300 words; conclusion 100-150 words with CTA.
- **Blocks allowed here (rejected on tour pages)**: Key Takeaways box (about 5 bullets) at the top, comparison tables, table of contents, FAQ section of 4-5 questions with short answers, colour-coded callouts for safety warnings and insider tips, previous/next posts, related posts.
- **Trade-offs and traps**: may be more explicit than tour pages (who should skip, tourist traps by type, what not to do), each with our alternative.
- **Author box**: only with the owner's real details; never invented.
- **External links**: at least 3 external links to authoritative sources (official park rules, Ministry of Tourism, visa); on pages these are used sparingly.
- **Freshness**: update popular posts with new data; "sleeper content" refresh; date shown.
- **Headline types**: how-to, "7 ways", "reasons you are not achieving X", question as title.
- **Off-page**: guest posts, HARO, broken-link outreach, YouTube and forum distribution all start from blog content; always owner-approved.
- **Prompt set** (outline, intro, FAQ, meta, title, image prompts, gap analysis) belongs to the blog workflow; `blog` and `seo-content-brief` skills fit here.
- **Schema**: `Article`/`BlogPosting` with author and dates, `FAQPage`, `BreadcrumbList`.
- **Length**: follows intent; no word-count targets.

---

## 3. TOURS / SERVICES ONLY: do not apply to the blog

- **Fixed blueprints**: `.claude/PERFECT-TOUR.md`, `.claude/PERFECT-DAY-TRIP.md`. SEO fits inside existing slots (FAQ, Think twice, Make It Your Own, Good to know, related links). New sections only with an intent reason and a report; never touch hero, tab bar, booking box, the 6 key facts, header or footer without asking.
- **Role**: want-to-buy / want-to-do / want-to-go intent; the page convinces and shows proof (real reviews, route, included/not included, cancellation).
- **Limits**: intros max 2 lines, answers max 3 lines, phone 2-3 lines; 6 key facts replace any takeaways box or comparison table.
- **Prices**: the "From" price already on the page (EUR, per person), `Offer` in JSON-LD; never invent or change one; keep "what we agree on is what you pay". Owner to confirm.
- **Schema**: `TouristTrip` (itinerary) + `Offer` + `FAQPage` + `BreadcrumbList`; `AggregateRating`/`Review` only with real, visible numbers (reviews.html, site claim 4.9 from 5,000+).
- **Routes**: keep original routes; never add stops, move nights or invent tours. Competitor gaps become proposals or content-roadmap entries.
- **Adjacent topics** (Erg Chebbi vs Zagora, Todra Gorge, camel vs 4x4, best time): only in existing slots, each true for that tour and linked to the page that covers it; Think twice and Make It Your Own never repeat an item.
- **Think twice if**: 3 short worry questions leading to a tour or service; honest trade-offs live here, never in hero, overview or key facts.
- **Similar pages read differently**: 3-day vs 4-day desert tour use the same layout but show the real difference.
- **Conversion**: sticky booking box, phone bar, closing banner already cover CTAs; no floating ribbon, extra WhatsApp buttons or 5-CTA framework.
- **Trust**: reviews with names and countries, cancellation, deposit + balance on arrival, local driver-guides.
- **Hubs and destination pages**: tables of quick answers allowed (unlike tours); the hub is the pillar of the cluster and links to every tour and day trip.
- **Local SEO side**: Google Business Profile, citations, TripAdvisor/Viator/GetYourGuide listings serve the money pages; later, owner-approved; priority order GBP > keyword gaps > page upgrades > citations > AI visibility > backlinks.

---

## 4. Where the grey zone landed (so you can challenge it)
| Item | Placed | Why |
|---|---|---|
| FAQ + FAQPage schema | Shared | Both have visible FAQs; tours keep answers at 3 lines |
| Comparison table | Blog + hubs | Owner rejected it on tours |
| Key Takeaways box | Blog + hubs | Tours already have 6 key facts |
| Cluster / pillar linking | Shared rule, planned from blog | Blog feeds the tours; tours link out to hubs |
| Trade-offs, tourist traps | Shared principle, explicit on blog | Tours keep them in Think twice / FAQ only |
| Meta/title/keyword placement | Shared | Identical rules |
| External links | Blog (3+), pages sparingly | Blog needs authority sources; pages stay on-site focused |
| Tone | Shared warm "we"; blog neutral, tours persuasive | Blog informs, tours sell |
| Hub tables | Hubs | Hub is informational plus navigational |
