> **ARCHIVED 2026-12-05. Do not read for new work.** The `morocco-seo-content` skill, `OWNER-PROFILE.md` section 4 and the blueprints supersede this file. Known stale lines: image weight (now hero 200 KB, others 150 KB), FAQ rich results (retired 2026-05-07), the "rule-file edits needed" list (done).

# SEO sources vs owner rules: decisions (2026-12-03)

Compared the conflicts in `seo-content-knowledge-draft-1.md` section 17 against CLAUDE.md, OWNER-PROFILE.md, PERFECT-TOUR.md, PERFECT-DAY-TRIP.md and the git history. Default: keep the owner's rules, which were tested on the live pages. Change one only when the evidence is newer or the sources are clearly right. Everything marked "owner to confirm" is still the owner's call.

## A. Rule that CHANGED (the old rule is stale)
**Price.** CLAUDE.md, PERFECT-TOUR.md (sections 3 and 8) and PERFECT-DAY-TRIP.md (sections 3, 6, 7) still say "no price anywhere, not in JSON-LD". Commit `0954ad5` (2026-12-03) did the opposite on 121 pages: a "From €X per person" booking box, a price in the phone bar, and a JSON-LD `Offer` in EUR. The commit says "all prices are owner to confirm".
- Decision: follow the newer commit. Visible "from" price and `Offer` schema are now the practice.
- Currency stays EUR, not MAD as one source suggested. The audience is international and the pages already use EUR.
- The SEO skill must never invent or change prices. It reads the price already on the page.
- The three rule files need updating, or the next session will "fix" the prices back out.
- Keep the line "What we agree on is what you pay".

## B. Rules KEPT (the sources lose)
| Conflict | Decision | Why |
|---|---|---|
| Repeat the main keyword as much as possible | **Reject.** Place the keyword once each in: title, H1, first 100 words, URL, meta, at least 2 H2s, the first image alt and the closing line. | Owner: copy follows the traveller's worries, short text. The same sources warn against stuffing. |
| "Not AI-detectable", GQ tone, "boring English", write as "I" | **Reject.** Keep warm, professional, authentic, inspiring, and "we" as the agency. | OWNER-PROFILE section 5. Keep the useful part: the anti-slop list (no em dashes, no "unlock / elevate / seamless", concrete sentences). |
| Imitate and copy what competitors do | **Reject.** Use competitors only as research for gaps. | Owner rule 2026-11-15: never copy; research first. |
| Paragraphs of 3-4 lines | **Keep owner limits on tour, day-trip and hub pages**: intros max 2 lines, answers max 3 lines, phone 2-3 lines (`.m-paras`). | Memory and OWNER-PROFILE. |
| `/tours/marrakesh/...` URL hierarchy, "Marrakesh" | **Reject.** Keep existing flat URLs and the "Marrakech" spelling. | Rule: keep SEO plumbing and URLs intact; 301s only for deleted pages. |
| Tipping customs and amounts as "insider facts" | **Reject amounts.** Say tips are up to you. | Rule: no tipping amounts anywhere. |
| Floating ribbon CTA, extra sticky widgets, 5 CTAs | **Reject.** The sticky booking box, phone bar and closing banner already cover it. | Owner rejected extra WhatsApp buttons and clutter; compact layout. |
| Key Takeaways box and a comparison table on every page | **Reject on tours and day trips.** The 6 key facts already do this job. A table is fine on blog posts. | Owner rejected the "Private or shared" comparison table. |
| Author headshot and credentials | **Only with the owner's real details, on blog posts.** Never invented. | Rule: facts only from the owner or verified sources. |
| Review stars and `AggregateRating` in schema | **Only real, verifiable numbers.** reviews.html holds 6 reviews and the site states 4.9 from 5,000+; use only what can be shown on the page. | Rule: never invent stats or reviews. |
| WordPress, WooCommerce, Elementor, Stripe | **Ignore.** | The site is static HTML. |
| Auto-posting to LinkedIn or Reddit, YouTube, outreach emails, GBP, directories | **Do later, only with the owner's OK each time.** Never automatic. | Outward-facing; the sources also warn against fully automated outreach. |

## C. Blog posts (no owner rule exists yet) - adopt from sources, owner to confirm
- Neutral, informative tone, and the post ends with a CTA to the best-fit tour.
- Answer first (BLUF) in the first 4 lines; paragraphs of 2-3 sentences; a heading every 200-300 words; image roughly every 300 words.
- Real local specifics (distances, hours, what locals do) and counter-intuitive tips, always with the solution beside any downside (the owner's downside rule still applies).
- Cluster model: pillar page is the tour or hub page, 5-6 supporting posts link back to it; every day trip links to its multi-day tour.

## D. Source-vs-source conflicts, how I resolve them
- Meta description: 140-155 characters; title: 50-60 characters.
- Internal links: at least 3 per page, plus the cluster links; ignore the "about 20" figure.
- Schema: keep `TouristTrip` + `FAQPage` (approved) and now `Offer`. Validate every JSON-LD, since AI-written schema is often subtly wrong. My own note: Google restricted FAQ rich results to government and health sites in 2023, so keep FAQPage for clarity and AI readers, not for stars; check this before promising results.
- Images: keep owner rules (alt, width/height, lazy except hero, unique hero); add file-name and compression checks (WebP, about 400 KB or less).
- Backlinks and platforms last (competitor playbook order): Google Business Profile > keyword gaps > page upgrades > citations > AI-visibility > backlinks.
- Data: keep OpenSEO/DataForSEO and GSC; if a tool is out of credits, do not retry, use web search and `.claude/research/`.
- AI use (owner decision 2026-12-03): **Claude does everything**: collects data, finds search demand and intent, researches, writes, proofreads and checks. Every "do not use AI to write / identify intent / proofread" line in the sources is removed. What stays is quality, not authorship: facts come from research or the owner (never guessed), statistics and prices are verified, and each page carries something real (owner facts, real photos, route knowledge, honest trade-offs) instead of a rewrite of page one. Only facts that only the owner knows are asked.
- Weak claims ("30% more clicks", "20-50% error", "95% vs 80%", Google-leaks): never quote them on the site.

## E. Rule-file edits needed (not made, .claude is read-only for this session)
1. CLAUDE.md "Keep SEO plumbing intact" line: replace "No price anywhere (page or JSON-LD)" with "Prices are 'From' prices already on the page (EUR, owner to confirm); never invent or change one".
2. PERFECT-TOUR.md sections 3 and 8: "No price anywhere" and "TouristTrip (itinerary, no price)".
3. PERFECT-DAY-TRIP.md sections 3, 6, 7: "No price anywhere", "Product JSON-LD with price 45 ... TouristTrip, no price", "Showing a price / On request" under rejected.
4. OWNER-PROFILE.md section 5 and "Facts only" lines are fine as they are.

---

# Part 2: owner's new rules (pasted 2026-12-03), analysed

Two blocks pasted by the owner: "before writing (gather info)" and "rules to apply while writing". Verdicts below.

## Rejected
1. **"Condense keywords in unread spots like the footer"**: hidden or low-visibility keyword stuffing, which Google's spam policies target. It also breaks "every text has a reason", the trust goal and the "no stuffing" line in the owner's own list. The footer is copy-pasted on all 218 pages (scripted change, owner confirms first) and boilerplate carries little ranking value. Instead: write a real "Why travel with us" and "About us" with genuine content, keyword once and natural; footer links to hubs are fine.

## Allowed with limits
2. **Add or remove sections as I see fit**: allowed only for content sections (FAQ, Think twice, Make It Your Own, Good to know, blog blocks), each with a stated search-intent reason and listed in the report so the owner can revert. NOT allowed without asking: hero, tab bar, booking box, the 6 key facts, header/footer, design. (Blueprints stay fixed; "apply exactly the change asked", "show, then adjust".)
3. **One table of quick answers at the top**: on tours and day trips the 6 key facts are that table (the owner rejected a comparison table before; "say each thing once"). Apply the table to blog posts, hubs and destination pages.
4. **Adjacent topics (Erg Chebbi vs Zagora, Todra Gorge, Fes transfers, best time, camel vs 4x4)**: use existing slots only (FAQ, Think twice, Make It Your Own, Good to know, related links). Each mention must be true for that tour and link to the page that covers it. Never a new section just to hold keywords. Think twice and Make It Your Own never repeat an item. Never add a stop to a tour (owner: keep original routes).
5. **Honest trade-offs, who should skip, tourist traps**: place them in Think twice if, FAQ, Good to know and blog posts, never in the hero, overview or key facts. Name trap types (fake guides, commission shops), never businesses (legal risk), each with our alternative. Blog posts may be more explicit.
6. **Find routes, cities, activities competitors cover poorly**: gaps become proposals to the owner or entries in the content roadmap, never new tours built unasked (owner: modify existing tours, never invent).
7. **Never guess, ask if unclear**: keep the precise rule: search first, ask only what only the owner knows; "you choose" = decide from research and flag "owner to confirm".
8. **Learn from Morocco Fabulous Travel**: learn structure and wording style, never copy text.

## Adopted as new
- Research what motivates and what scares travellers, not only worries.
- Analyse competitor agencies one at a time, Morocco Fabulous Travel always included.
- Label each page by intent: want to go (hubs, destinations), want to buy (tours), want to do (activities), want to know (blog).
- Facts that change (fees, hours, prices) get a "verified on <date>" note in the research file.
- Site harmony check: orphan pages, hub and spoke links, consistent wording between related pages.
- Purpose check for every image, icon and block (fits "remove dead markup").
- Pick the matching installed skill per job (seo-schema, seo-geo, blog, openseo, seo-images...).
- Page length follows intent, with no word-count targets; owner limits (intros 2 lines, answers 3 lines) stay on tour, day-trip and hub pages.
- Language close to the reader, convincing and trust-building; blog posts neutral and ending with a CTA to the best-fit tour.

## Already covered (merge, do not repeat in the skill)
Analyse top pages first (pasted twice) · "optimizing is not changing" (pasted three times, already in CLAUDE.md) · act as an expert (CLAUDE.md) · suggest related things by the reader's situation (pasted twice, CLAUDE.md) · similar pages read differently (CLAUDE.md) · correct and up-to-date information (CLAUDE.md "no guessing").

## Where each goes
- **CLAUDE.md** (short): the section add/remove limit, the date-verified facts, the harmony check.
- **The skill**: research steps, intent labels, adjacent topics, trade-off placement, quick-answer table rule, skill selection.

---

# Part 3: Claude writes everything (owner, 2026-12-03)

- Removed all source rules that forbid or limit AI for writing, search intent, demand research or proofreading ([BG] "do not use AI to identify intent or write the post", "do not use a chatbot to correct"; [GEO] "do not write from scratch"; the human-polish and human-gate steps as requirements).
- Kept as quality rules, not AI rules: verified facts with dates, no invented prices, stats, awards or reviews, real information gain, owner confirmation only for owner-only facts (pick-up times, camps, policies).
- "Not AI-detectable" stays rejected: pages are written for the reader and quality, not to fool a detector.
- Claude owns: demand research (OpenSEO/DataForSEO, forums), intent per page, gap analysis, copy, meta, schema, FAQ, internal links, checks.
