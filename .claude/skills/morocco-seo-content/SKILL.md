---
name: morocco-seo-content
description: SEO and content-writing process for Morocco Tours Hub pages. Use whenever the owner asks to research, write, rewrite, optimise or check a tour, day trip, activity, hub/destination page or blog post for search (keywords, intent, competitors, meta, headings, FAQ, schema, internal links). Also use it to find and choose topics for new blog posts. Short process - brief, write the whole page, one owner review, final check. Not for pure design/layout work (see the PERFECT-*.md blueprints).
---

# Morocco Tours Hub: SEO and content

**Blog post or blog topic? Read `references/blog.md` now and follow it from start to end.** It covers topic, keywords, competitors, worries, brief, writing, build and checks. From this file, blog posts use only "Never bent without the owner", Voice, Keywords and Tools.

Shortened 2026-12-16 at the owner's request. Two owner approvals per page: the brief, then the full page.

| Step | What happens | Owner |
|---|---|---|
| 1. Brief | Research, a few questions to the owner, then one short page | answers, then **approves** |
| 2. Write | The whole page, checked against the checklist below | - |
| 3. Review | The owner reads the full page once, all fixes done together | **approves** |
| 4. Final check | Technical check, log, report | - |
| 5. Measure | 4-6 weeks after the page is online | chooses what to improve |

**Who owns what.** This file: research, keywords, writing, checks. The blueprint: layout and blocks (`PERFECT-TOUR.md`, `PERFECT-DAY-TRIP.md`, `PERFECT-HUB.md`). `OWNER-PROFILE.md` section 4: prices, payment, cancellation, guide, vehicle. Blog posts: `references/blog.md`.

**Judgment.** These rules are strong defaults. Leave one when you can say in one sentence what the traveller or search gains, and tell the owner. "Optimise" can mean "nothing to change": say so and why. A small edit to an existing page needs no brief: make the change, check it, report it.

**Never bent without the owner:** facts and prices, routes, nights and stops, URLs, layout and design, booking box, header and footer, rejected ideas. Outward actions too (Google Business, directories, outreach, posting, indexing requests).

## 1. Brief

Reuse `.claude/research/` first. Web reading goes to a Sonnet subagent that saves notes to a file.

1. **Baseline (existing pages).** Before changing anything, note what the page earns now: its searches, position, clicks (Search Console, last 16 months) and links from other sites. Keep the parts that answer searches it already gets. No access: write "no baseline" in the brief and go on.
2. **Overlap.** Which of our pages already target this search? One page per search intent. If two compete, give each its own angle.
3. **Keywords.** Autocomplete, People Also Ask and related searches (Serper). Pick 1 main keyword, 3-5 related terms and the real questions. Volumes: use Search Console or numbers on file. Try one volume tool once; if it fails, write "no volumes" and move on. Ask the owner for Keyword Planner data only when the numbers would change the main keyword. Never invent a volume. Note who searches: main countries, how close to booking, and which tour or hub fits.
4. **Google page one.** Which page type ranks, and what do the top results cover or miss? If the page type does not match ours, change the target.
5. **Can we win?** Look at who holds the top 10: big publishers or small local agencies, the strength of each site and the links to each page (Mangools), and how well each page answers. Give one verdict: *winnable* = target it; *too strong* = take a narrower search that passes this check; *too strong but useful to our guests* = write it to support a tour, and say that little Google traffic is expected. Without Mangools, judge from the names and pages, and mark the verdict "rough".
6. **Competitors.** The same tour (or the closest) on tourtomorocco.com and moroccofabuloustravel.com, read in full, plus 1-2 pages that rank. Route, times, hotels, inclusions, FAQ, gaps. Never copy wording.
   **Sister tours** (same start city or mostly the same route): reuse the group's research file. Read only what is new for this page: the same-length tour on those two sites, page one, and changed facts.
7. **Traveller worries.** Recent TripAdvisor and Reddit threads, reviewers' complaints.
8. **Ask the owner, before the brief.** One message with up to 8 short questions that only the owner can answer: real cases, guests' mistakes, what we do when something goes wrong, prices seen on the spot, what we advise and why. Check first that the answer is not on the site or in the notes. The answers shape the angle. Not answered: leave it out of the page and list it under "Owner to confirm".
9. **Facts.** Check fees, hours and drive times that the page will state, with the date.

Save `.claude/research/<page>-seo-<date>.md`, starting with `## Summary`. Show the owner this, on one page:

```
Page and goal | Main keyword | 3-5 related terms | Who searches | What page one shows
What the page earns now (or "no baseline") | Can we win: verdict and why
What makes this page different (from rivals and from our sister pages), including what the owner told us
Title, meta, h1, and the headings that carry a search term
Worries to answer, each with its solution or a better-fit tour
FAQ questions
Faults on the current page
Owner to confirm (only what only the owner knows)
```

## 2. Write

Write every word of the page new: all blocks, meta, alts and schema text. Reuse the layout, never a sister page's sentences. Show the finished page, not block by block, unless the owner asks for blocks. On a very long tour, save the work in parts but keep one review.

**Voice**
- "We", the local agency. Warm, simple, confident, never pushy.
- Short sentences, about 8-15 words, one idea each. No semicolon chains.
- Small real moments and checkable facts, not praise words. If a line fits any country, cut it.
- Day texts follow the day: time, named stops, one line of feeling at the big sight, then where you sleep. The owner's model: "On the second day we leave Merzouga at 08:00 for Rissani, where we explore the old traditional souk and its donkey park. We then visit a fossil workshop in Erfoud. After that the road takes us to the Todra Gorge, an awe-inspiring place with towering cliffs and stunning views. We relax, stretch our legs and enjoy the creativity of nature. From there we head toward the Dades Valley."
- Short wording when the idea is clear ("Hotel pick-up and drop-off"). Warn about trap types (fake guides, commission shops), never name a business. No medical or visa promises without an official source.
- Spelling: Marrakech, Merzouga, Erg Chebbi, Erg Chigaga, Chefchaouen, Aït Ben Haddou. Berber or Amazigh as the page already uses. Prices in EUR, costs on the way in MAD.
- Never: em dashes, exclamation marks in running copy, "unlock", "elevate", "seamless", "embark", "tapestry", "hidden gem", "look no further", "whether you're a... or a...", "it's not just X, it's Y".

**Keywords**
- Main keyword once each, naturally, in: title, h1, first 100 words, meta, hero photo alt.
- Overview, itinerary and FAQ headings each carry a real search phrase, worded differently. **No decoration in any title (owner, 2026-12-17):** h1 script line, h2, day titles, banner. Say exactly what the section holds, short, with a keyword when it fits naturally. No mood words, no list of stops after a colon. Good: "Agadir to Marrakech Itinerary in 6 Days", "Hotels in Taghazout, Essaouira and Marrakech", "Tour Highlights". Bad: "Six Days, from First Wave to Last Souk". Sister pages never share the same keyword headings; plain ones ("Tour Highlights", "What’s Included in the Tour") may repeat.
- The exact tour name goes only in the title and h1. Never "Your Private [tour name]". Never stuff or hide keywords.

## 3. Checklist, then the owner's review

**Cold read first.** Read only the finished text, top to bottom, as a traveller who has never seen our notes. Cut any fact already given above (FAQ included). After each number, ask "so what do I do?" and add the advice if it is missing. Then go through the list. Fix, then show. Name any point you could not meet.

**Copy**
1. The first screen says what the trip is and why to want it.
2. No downside in the hero, overview or key facts. Elsewhere, each downside sits next to its solution or a better-fit tour.
3. Each section answers its heading in its first lines.
4. Each fact is said once in full. Think twice and Make It Your Own share no item.
5. At least 3 things only we can say (route, real day, honest choice). Name them in the review message, each with its source (owner, tour page). Weather data, exchange rates and public dates do not count. Fewer than 3: tell the owner, never pad.
6. Sentences short, no banned words, reads unlike the sister pages.
7. Phone paragraphs 2-3 lines (overview 3-4). Laptop: one paragraph unless the text is long. FAQ answers about 3 lines.
8. Exactly 6 short key facts. Highlights end with "And much more along the way" (tours).
9. Day chips on tours: hours on the road and the night only. Day texts close in length.
10. FAQ heading contains "FAQ". Questions come from research.

**Facts**

11. Every time, fee, distance and stop is traced to the site, the owner or dated research. The rest is listed "owner to confirm".
12. Price unchanged and equal to the schema `Offer`. No tipping amounts (one exception: the tipping post), no invented reviews, stats or awards.
13. Route, nights and stops are the original ones.

**Search**

14. Title 50-60 characters, meta 140-155, both unique on the site. One h1, no skipped heading levels. (Targets, not walls.)
15. Keyword spots as above.
16. 3+ links out with clear anchors. A new page gets 2+ links in. Suggest the better-fit tour, add-on or hub.
17. JSON-LD parses and matches the visible text: `TouristTrip` + `Offer` + `FAQPage` + `BreadcrumbList` (hubs: `CollectionPage`/`ItemList`). No `AggregateRating` unless the numbers are visible. No `HowTo`.
18. Canonical, hreflang, OG and URL intact. `sitemap.xml` updated for a new page.

**Photos**

19. Hero used on no other page, a place and not a person. Every photo true to this route, with alt, width, height, and lazy loading except the hero.
20. New photos: WebP, hero 200 KB or less, others 150 KB or less. Free licence and the owner's OK. Never AI images of real places.

## 4. Final check

After the owner's fixes:
- One browser batch at 1366x768, 768 and 375: no sideways scroll, no console errors, no broken images or links, tabs point to their sections.
- Card text and title updated on pages that link here, if they changed.
- One short paragraph at the end of `.claude/PROGRESS.md`. Commit only when the owner asks.
- Report, short: what changed and why, sections added or removed, what was not checked, owner to confirm, suggested next page.

## 5. Measure

4-6 weeks after the page is online, read Search Console and compare with the baseline. Good position but few clicks: new title and meta. Position 8-20: strengthen the section that answers the query and add links to it. Searches the page does not answer: add the answer. Pages that work stay as they are.

## Once for the whole site, not per page

Seasons, AI-answer tracking (GEO writing rules for posts are in `references/blog.md`), Google Business Profile, directories, backlinks, full speed audit. Propose them to the owner as separate jobs.

## Tools

- **WebSearch:** the default for results and facts while Serper fails (error 400 on 2026-12-25). Keyword Tool gives phrases, few volumes.
- **Serper:** search, autocomplete, page text. Preferred again once it works.
- **Search Console** (through Mangools): the truth about our own pages, once it is connected and the pages are online.
- **Volumes:** Mangools, Keywords Everywhere or the owner's Keyword Planner. Estimates only. Ask for Planner data in one message: 10-30 named keywords, country, language, and the columns wanted.
- If a tool is out of credits or refuses the key, do not retry it in that session.
- Do not run the other `seo-*` and `blog-*` skills (owner, 2026-12-25). This file wins.
