# Part 3: Revise (quality gate, then report and monitor)

Never skip this part. Read the finished page as the traveller, then as Google, then as an AI answer engine. Fix, re-check, report. Mark what could not be verified.

## 3.1 Traveller read (does it help and convince?)

- First screen: is the page's job clear in 5 seconds? Is the answer/promise visible without scrolling far?
- Does each of the Part 1 worries get an answer, with the solution beside any downside?
- Is anything said twice? Anything vague that could be a number or name? Anything that fits any tour in any country (cut or make specific)?
- Do sibling pages read differently (3-day vs 4-day, Marrakech vs Fes start)? Is the better-fit tour or add-on suggested for this reader?
- Pages: intros max 2 lines, answers max 3 lines, phone paragraphs 2-3 lines. Blog: paragraphs 2-3 sentences, heading every 200-300 words.
- Tone check: warm "we", no pushy language, no anti-slop words, no em dashes, no exclamation marks in body copy. Read aloud the intro and CTA.

## 3.2 Fact check (never ship a guess)

- Every distance, time, fee, hours, schedule, route stop, camp detail, policy: traced to the site, owner, or research with date. List anything unverified as **owner to confirm**.
- Price shown = the price already on the page; Offer matches it. No tipping amounts. No invented reviews, ratings, awards, certifications, author credentials.
- Spelling of place names consistent with the site. Official rules (parks, visas, health) linked to the source.
- Compare against current top results for stale or contradicted facts.

## 3.3 On-page SEO checklist

| Check | Pass condition |
|---|---|
| Title | 50-60 chars, primary keyword near front, unique |
| Meta | 140-155 chars, keyword, benefit + soft CTA, unique |
| H1 | exactly one, matches intent and keyword |
| Headings | no skipped levels; keyword in at least 2 H2s, naturally |
| Keyword spots | once each: title, H1, first 100 words, URL, meta, 2+ H2s, first image alt, closing line; no stuffing |
| Semantic coverage | expected entities present; no filler lists |
| Internal links | 3+ out with descriptive anchors; 2+ new inbound links added from other pages; no orphan; no broken |
| External links | official/authority only; blog: one per checkable claim, usually 3-8, no quota |
| Images | real, unique hero, alt, width/height, lazy except hero, WebP preferred, new/replaced hero 200 KB or less and others 150 KB or less, file names descriptive (existing larger files: propose, do not bulk re-encode) |
| Canonical / hreflang / OG / Twitter | present, correct URL, image exists |
| URL | existing slug unchanged; new slug short, hyphenated, descriptive |
| Cannibalisation | no other page targets the same intent; if so, differentiated and cross-linked |
| Intent match | page type matches what the SERP rewards (Part 1.4) |

## 3.4 Schema validation

- Every JSON-LD block parses (`JSON.parse` or validator). Run `seo-schema` skill or Google Rich Results Test + validator.schema.org on the final page.
- Types per Part 2: Pages = `TouristTrip` + `Offer` + `FAQPage` + `BreadcrumbList`; Blog = `BlogPosting` + `FAQPage` + `BreadcrumbList`. Values match visible content (price, FAQ text, dates, images).
- No `AggregateRating`/`Review` unless the numbers are real and visible on the page.
- Note honestly: Google retired FAQ rich results for all sites on 2026-05-07. `FAQPage` stays only as optional entity markup on a visible FAQ, never promised as a rich result. Never use `HowTo`.
- When a helper (`seo-page`, `seo-schema`, `blog-seo-check`) flags a word-count minimum or a "thin" page, judge by intent coverage and information gain; do not pad.

## 3.5 GEO / AI-readiness

- Each major section answers its heading in its first lines and stands alone.
- Facts are quotable: units, conditions, dates. Lists/tables where choices exist.
- Entity details (name, phone, URL, what we are) match the rest of the site.
- Run the target question in an AI engine or `seo-geo`/OpenSEO visibility check; compare what is cited and what is wrong about us; note the follow-up (do not chase it blindly).

## 3.6 Technical and layout check

- `node serve.mjs`, then check 1366×768, 768 and 375 (text checks first, one screenshot if useful). No horizontal overflow, no mobile scrollbars, sticky booking box fits at 1366×768, hover/focus-visible/active on clickables, animations only `transform`/`opacity`.
- Console: no errors. Network: no 404s for images/CSS/JS. Links: internal links resolve (script a quick check).
- Performance sanity: image weight, lazy loading, no layout shift (width/height). Use `seo-technical` or PageSpeed/Lighthouse when the change is heavy.
- Dead markup and unused CSS removed. `styles.css` change scoped and other pages checked.
- `sitemap.xml` updated for new/removed URLs; robots.txt untouched unless the owner asked.
- Run `seo-drift` style comparison for edits to existing pages when useful: nothing SEO-critical (title, canonical, schema, headings) regressed unintentionally.

## 3.7 Harmony check (site-level)

- Wording consistent with related pages (names, durations, inclusions, camp types, prices).
- Hub ↔ tour ↔ day trip ↔ blog links two-way where they should be. Related-page suggestions fit the reader's situation.
- Nothing contradicts `.claude/PERFECT-*.md`, OWNER-PROFILE.md section 4 or earlier decisions in PROGRESS.md (grep when unsure).
- Renamed sections: tab-bar label, section `id` and scroll-spy still match; sibling pages do not share identical h2 sets; key facts still exactly 6 and short.

## 3.8 Fix loop

For each failed check: fix → re-run that check → note it. Do not "improve" passing parts. If a rule here conflicts with an owner rule, the owner rule wins and the conflict is reported.

## 3.9 Report to the owner (short)

```
Page: <path> | Family | Job
Researched: primary kw, SERP verdict, top gaps, competitors read (research file path)
Changed: bullet list (what and why, search-intent reason)
Sections added/removed (so you can revert): …
Validated: schema ✓, links ✓, images ✓, mobile ✓ …  (say what was NOT checked)
Owner to confirm: …
Beyond the skill: anything added or done differently from the guidance, with the one-line reason
Suggested next: related page / add-on / blog post to write
Outward-facing proposals (not done): GBP, listings, outreach …
```

Then add one short "Done/Update" paragraph at the end of `.claude/PROGRESS.md`. Commit only if the owner says "save changes" (message file with `git commit -F`). If the session is long (finished page plus another task, a context summary, many big files), say so plainly and give a one-line handoff.

## 3.10 After publish: monitor and refresh (schedule, propose to owner)

- **Day 3-7**: URL Inspection in GSC; if not indexed, owner-approved indexing request (and IndexNow/Bing).
- **Week 4**: GSC impressions, clicks, CTR, average position, queries; compare with the Part 1 targets. Low CTR at good position = rewrite title/meta. Rank 8-20 = strengthen the section matching the query, add internal links, add a missing PAA answer.
- **Week 8-12**: AI visibility re-check, new PAA/forum questions, competitor changes, seasonal refresh before the peak.
- **Refresh triggers**: position drop, outdated fact, new competitor format, price/route change, new photos, new related page to link.
- Keep a single running line per page in the research file: date checked, position, action.
- Measurement stays honest: GSC and GA4 for results; tool estimates for trends only.
