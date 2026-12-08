# Part 2: Write (rules and style)

Start from the Part 1 brief. Read the module for the page family only. Invoke the `frontend-design` skill before writing new UI. Build on the existing layout; copy follows the traveller's real worries.

## A. Voice and style (all pages)

**Who speaks:** "we", the local Moroccan agency. Warm, professional, authentic, inspiring. Confident, never pushy. Pages sell with proof; blog posts inform first.

**Core principles**
1. **Answer first (BLUF).** The short answer comes before the context, in the first lines of the page and of every section. Each heading is answered immediately, in one to three sentences.
2. **Every section stands alone.** Someone (or an AI) reading only that passage gets a complete, correct answer. Repeat the subject by name instead of "it/this".
3. **One idea per sentence, active voice, short and concrete.** Distances, hours, numbers, names, sensory detail, real local specifics ("last ATM before Merzouga is in Erfoud", "arrive at camp about 30 minutes before sunset").
4. **Every downside comes with its solution or a better-fit tour.** Never raise a worry without answering it.
5. **Say each fact once in full.** No repeated claims across sections or between sibling pages. Think twice and Make It Your Own never repeat an item. Principle 2 wins where they meet: a section may restate the one fact it needs to answer its own heading, never a whole line.
6. **Information gain.** Each page carries at least three things a rewrite of page one would not have (route knowledge, honest trade-offs, our photos, real traveller feedback, owner facts).
7. **Show the reader in the scene** where it helps ("As your camel crests the last dune..."), then give the useful fact. Sensory words only when true for that place.
8. **Counter-intuitive but true advice** earns trust (skip the overrated stop, go earlier, choose the 3-day not the 2-day), always backed by a reason.
9. **Natural semantic coverage.** A real expert page mentions the entities around the topic (dunes, Erg Chebbi, camel trek, camp, 4x4, Berber hosts, kasbah, Atlas passes, drive times). Missing entities make a page look shallow.

**Itinerary day texts (owner's model, 2026-12-06):** simple and inspiring, told as "we", in the order the day happens, with a time where we have one and the real stops by name. One short line of feeling at the big sight, then move on. Owner's example: "On the second day we leave Merzouga at 08:00 for Rissani, where we explore the old traditional souk and its donkey park. We then visit a fossil workshop in Erfoud. After that the road takes us to the Todra Gorge, an awe-inspiring place with towering cliffs and stunning views. We relax, stretch our legs and enjoy the creativity of nature. From there we head toward the Dades Valley." No lists of facts, no brochure words, no long clauses.

**Vary the keyword wording (owner rule, 2026-12-06):** the exact tour name ("5-Day Marrakech to Fes Desert Tour") goes in the title and h1 only. The overview heading, FAQ heading, closing banner and lead sentence each use a DIFFERENT real search variant from the Part 1 keyword table (with its volume), never invented phrasing. Example from Mangools data: "5 days tour from marrakech to fes" (260/mo) for the overview h2, "marrakech to fes desert tour" (830) for the FAQ h2, "marrakech to fes desert trip" (120) for the banner. Never "Your Private [tour name]" as a heading, and never a heading that is only a creative line with no searched phrase in it.

**Anti-slop list (never):** em dashes; "unlock", "elevate", "seamless", "embark", "tapestry", "hidden gem" (unless it truly is), "in today's fast-paced world", "it's not just X, it's Y", "whether you're a... or a...", "look no further", empty superlatives, filler transitions, placeholder text, generic travel-brochure lines that fit any country. Vary sentence length. No exclamation marks in running copy.

**Moments, not adjectives (owner, 2026-12-05; learned from competitor reading, see `.claude/research/competitor-writing-style-2026-12-05.md`).** Sell a day with the small real moments a traveller will remember, not with praise words.
- Open each day or section with a time or an action; close it with where the traveller sleeps or what comes next.
- One concrete moment per paragraph (a welcome, a stop, a walk, a sound), one surprising checkable fact per day or section (a height, a film, a distance).
- Pair a conditional with its fallback in one line ("if there is time, otherwise the next morning").
- Show the downside once, with its fix beside it, in the section where the reader meets it.
- One short block per idea; vary sentence openings (no run of "You... You... You...").
- A moment or fact only the owner can know (welcome tea, free time, which dune) is asked in the report as "Owner to confirm", never written on a guess.

**Spelling and terms:** Marrakech, Merzouga, Erg Chebbi, Erg Chigaga, Chefchaouen, Aït Ben Haddou (match existing pages), riad, kasbah, medina, Berber/Amazigh as the page already uses. Currency EUR; local costs on the day in MAD only where a blueprint lists them.

**Never:** tipping amounts, business names in trap warnings (name the trap type: fake guides, commission shops), invented stats, "best in Morocco" claims without proof, medical/visa promises without an official source.

## B. Placement rules (all pages)

| Element | Rule |
|---|---|
| Primary keyword | **Once each** in: title, H1, first 100 words, URL (existing stays), meta description, at least 2 H2s, first image alt, closing line. Natural, not forced. |
| Title | 50-60 chars, keyword near the front, one benefit or differentiator; unique site-wide. Brand last, only if it fits. |
| Meta description | 140-155 chars, keyword, specific promise + soft CTA, no clickbait, unique. |
| H1 | One per page. Matches the page's job and the primary keyword. |
| Headings | H2 for main sections, H3 inside; no skipped levels; headings read like the question or benefit the traveller searches, not bare labels like "Overview" (owner, 2026-12-05: section names are editable; the tab-bar label stays short and keeps the same `id`). |
| Intro | Pages: max 2 lines. Blog: answer in the first 4 lines, intro written last. |
| Secondary/semantic terms | In H2/H3s, FAQ questions, alt text and body where they fit. Never listed in a block. |
| Internal links | Min 3 per page + cluster links; descriptive anchors (not "click here"); to hub, pillar tour, add-on activity, better-fit tour, related guide. Day trip → multi-day tour. Blog → pillar page + 2-3 siblings. Every new page gets at least 2 inbound links added from existing pages. |
| External links | Pages: sparingly, only official sources (park rules, ministry). Blog: a link for each checkable claim, usually 3-8, tier-1-to-3 sources only, never a quota. `rel` as the site already does. |
| Images | Real files from `assets/images/`; `alt` natural and descriptive (subject + place + action, keyword only if true); descriptive hyphenated file name for new files; `width`/`height`; `loading="lazy"` except hero; WebP preferred; new/replaced images: hero 200 KB or less, others 150 KB or less; hero unique across the site. New photos only with free licences and owner OK. |
| FAQ | Heading always contains the word "FAQ", keyword before or after it ("Errachidia to Merzouga FAQ"), never "Your Questions" (owner, 2026-12-08). Questions copied from real PAA/forum phrasing; answer in 1-3 sentences, direct first; text identical to the visible FAQ in JSON-LD. |
| Closing | One clear next step tied to the topic (WhatsApp, booking box, best-fit tour). On Pages the closing banner title (about 40 characters) is the closing line and may carry the keyword. |

## C. Module: PAGES (tours, day trips, activities, hubs, destinations)

**Job:** want to go / buy / do. Persuade with proof. Fixed blueprints: do not redesign. SEO happens inside existing slots.

**Fixed and editable:** see "Editable vs fixed on Pages" in SKILL.md. Section names, h1, hero facts, key facts and the banner title are editable for search intent; layout, the booking box structure, header, footer, routes and prices are not. The 6 key facts replace any takeaways box or comparison table on tours and day trips.

**Optimisable slots:** title/meta/OG, section names, H1, intro (max 2 lines), key facts, highlights, day-by-day or program text, costs box, Think twice (count and format per blueprint), Make It Your Own (add-ons/upgrades), Good to know, FAQ (answers max 3 lines), related links, image alts, JSON-LD, internal links.

**Page-type guidance** (counts, fixed lines and layout live in the blueprint, not here)
- *Multi-day tour* (`PERFECT-TOUR.md`): keep original route and nights; copy built from route-specific facts (drive times, stops, camp type, what a day feels like). Differentiate sibling tours (3-day vs 4-day) by naming the real difference in the intro, the tour-specific key fact and Think twice.
- *Day trip / activity* (`PERFECT-DAY-TRIP.md`): differentiate from the multi-day tour it feeds, and link to it.
- *Hub / destination* (`PERFECT-HUB.md`): informational plus navigational pillar. Quick-answer table allowed. Links to every tour, day trip and activity of the city and the best blog guides. Rework existing hubs only. *Tours-from-city pages* follow the Marrakech one.
- *Sahara/desert landing pages*: strongest identity. Answer the buyer's choice (Merzouga vs Zagora, 2 vs 3 vs 4 days, from Marrakech vs Fes) explicitly with links.

**Trade-offs and traps:** only in Think twice, FAQ and Good to know. Never in hero, overview or key facts.

**Adjacent topics** (Erg Chebbi vs Zagora, Todra Gorge, camel vs 4x4, best time, Fes transfers): only in existing slots, true for that tour, linked to the page that covers it. Never add a section just to hold keywords.

**Conversion:** the sticky booking box, phone bar and closing banner already cover CTAs. Do not add floating ribbons, extra WhatsApp buttons or more CTAs. Trust shown = real reviews, local driver-guides, deposit + balance on arrival, "What we agree on is what you pay", free cancellation as the blueprint states.

**Schema (Pages):** `TouristTrip` (itinerary) + `Offer` (From price, EUR, only the price already on the page) + `FAQPage` (identical to the visible FAQ; optional entity markup, since Google retired FAQ rich results on 2026-05-07) + `BreadcrumbList`; `TravelAgency` as already present. `AggregateRating`/`Review` only if real numbers are visible on the same page. Hubs: `CollectionPage`/`ItemList` + `BreadcrumbList` + `FAQPage` where there is a visible FAQ.

**Phone layout:** paragraphs 2-3 lines (`.m-paras`), no scrollbars.

## D. Module: BLOG

**Job:** want to know. Informative and neutral, never pushy, ends with a CTA to the best-fit tour or hub. One query, one post. The blog feeds the money pages: every post links to its pillar.

**Before outlining:** confirm the SERP page type is a guide (not a tour listing) and that we can add real information gain.

**Structure (recommended, adapt to intent)**
1. **H1** with the primary keyword or the question.
2. **Answer block**: the short answer in 2-4 lines (target the featured snippet/AI Overview), then optional **Key takeaways** (about 5 bullets) and a table of contents on long posts.
3. **Body**: H2s from PAA and real questions; a heading every 200-300 words; paragraphs of 2-3 sentences; bullets/numbered steps; comparison tables where choices exist; one image, map, chart or quote roughly every 300 words; callout boxes for safety warnings and insider tips.
4. **Honest section**: who should skip it, tourist traps by type (no business names), costs/time/season realities, each with what to do instead.
5. **FAQ**: 4-5 real questions, direct answers.
6. **Conclusion** (100-150 words): recap, the recommendation, one clear CTA to the best-fit tour/hub, 2-3 related posts, previous/next.
7. **Author/date**: published and updated dates visible. Author box only with the owner's real details; otherwise "Morocco Tours Hub team".

**Intro (write last):** hook from the reader's situation (AIDA/PAS), empathy in one line, the promise, transition. Max about 80-120 words, answer visible early.

**Content types that work for us:** route guides, "X vs Y" decisions (Merzouga vs Zagora, Agafay vs Merzouga, 3 vs 4 days), "best time", "what to pack", "is it worth it", first-timer itineraries, day-by-day trip reports, safety/scam guides, costs and budget, seasonal guides (Ramadan, summer heat, winter), city guides feeding hubs.

**Cluster discipline:** pillar = the tour/hub; 5-6 supporting posts per pillar; each links up to the pillar and sideways to siblings; pillar links down to the best posts. Plan new posts with `seo-cluster`.

**Schema (Blog):** `BlogPosting`/`Article` (headline, dates, author/publisher, image), `FAQPage` only if there is a visible FAQ (optional entity markup, no rich result), `BreadcrumbList`.

**Freshness:** date visible; refresh posts that slip (GSC position drop, outdated fact, new season) rather than publishing duplicates. Keep the URL. Change the modified date only when facts or advice really changed, never to look fresh.

**Length:** follows intent. No word-count minimums or targets from any helper skill apply. Cover the topic better than anyone, cut everything that does not serve the reader.

**Brand and CTA:** write as "we"; one clear CTA block at the end plus natural mentions where the tour is the real answer. No slogans repeated through the text.

**Output format:** static HTML in `blog/`, built from an existing finished post (copy its head, schema block and layout); no markdown or frontmatter.

## E. GEO / AI-citability checklist (build in while writing)

- First 40-60 words of each major section answer its heading completely.
- Facts stated plainly with units and conditions ("drive time about 8 h with stops; 560 km").
- Lists and tables for steps, comparisons and "what is included".
- Question-shaped H2/H3 for questions people ask chatbots; natural-language long-tail variants in FAQ.
- Entity clarity: who we are, where we operate, what we offer, spelled the same everywhere.
- Original substance (our route knowledge, photos, real traveller feedback) so there is something to cite.
- Sources for checkable claims (opening hours, park rules, climate) with date verified.
- Fast, crawlable, server-rendered HTML (the site already is).

## F. Build steps

1. Draft copy in the order of the blueprint/outline, short sections first, intro last.
2. Place keywords per section B; add alts, anchors, FAQ, schema.
3. Add internal links out and note which pages must link in.
4. Update `sitemap.xml` for new URLs; keep canonical/hreflang/OG correct.
5. Preview with `node serve.mjs` (http://localhost:3000, never `file:///`).
6. Hand to Part 3. Do not declare the page finished from Part 2.
