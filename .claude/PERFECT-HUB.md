# The Perfect Hub (destination) page: blueprint

**Model page:** `destinations/fes.html` (reworked, owner-confirmed and committed 2026-11-29). Other finished hubs: Marrakech, Merzouga, Agadir, Rabat, Chefchaouen, Ouarzazate, Essaouira, Casablanca (research files `.claude/research/<city>-hub-research-*.md`).
**Read with:** `OWNER-PROFILE.md` section 4 (shared business rules) and, for research and copy, the `morocco-seo-content` skill. Tours-from-city pages (`tours/morocco-tours-from-<city>.html`) are a different page type: the Marrakech one is their template.
**Owner rules:** rework existing hubs only, never invent a new destination or tour. Content rewrites: the skill's process (brief, full page, one review). Design changes: one section at a time.

## 1. Job and intent
A hub is the **pillar** of its city cluster: it serves "want to go" searches (`<city> tours`, `things to do in <city>`, `<city> travel guide`, `how many days in <city>`, `<city> to <place>`). It answers the traveller's planning questions fast, then sends them to the best-fit tour, day trip or blog guide. It links down to every tour, day trip and activity for that city and to the best blog posts, and every one of those links back.

## 2. Section order (model: Fes)
Names are SEO-driven: each `h2` reads like the question or the search the traveller types (the Fes model uses "Why Fes?", "How Many Days in Fes?", "How Are You Arriving in Fes?", "Fes Month by Month", "Fes FAQ"). Sections vary by city; keep the ones the research supports and drop the rest (no section only to hold keywords).

| # | Block | Notes |
|---|---|---|
| 1 | Hero | h1 = city + script line that says what makes it special; 4 key facts (short values) |
| 2 | **Why <City>?** | 2-line answer first, then what to expect; the quick-answer facts |
| 3 | **Featured start** | the one service most visitors need first (Fes: guided medina tour, one featured card) |
| 4 | **Best desert tours / multi-day tours from <City>** | 3 `.htour` cards, "View all" per OWNER-PROFILE |
| 5 | **Day trips from <City>** | 3-4 cards |
| 6 | **How many days in <City>?** | one, two, three, four+ days, each a short plan with links |
| 7 | **How are you arriving?** | from the nearby cities, by plane, by train: practical, with the transfer we offer |
| 8 | **<City> month by month** | seasons, heat, events, Ramadan/Eid where it matters |
| 9 | **Things to do** | compact list linking to guides and tours, not 6 big cards |
| 10 | **Why visit with us** | 6 trust items (pricing, always private, no shop stops, local guides, free cancellation, 24/7) |
| 11 | **<City> FAQ** | 6 questions from research, last = "How do I book and pay?" |
| 12 | Enquiry form | send an enquiry |
| 13 | Combine strip + closing banner | "Want <City> in a longer tour?" + page-specific banner title |

Tables of quick answers are allowed on hubs (unlike tours). Keep the intro to 2 lines, answers to 3 lines, phone paragraphs 2-3 lines (`.m-paras`), no mobile scrollbars.

## 3. Technical
- Title, meta, h1, keyword spots, alts and internal links follow the skill. JSON-LD: `CollectionPage`/`ItemList` + `BreadcrumbList` + `FAQPage` (optional entity markup, identical to the visible FAQ) + `TravelAgency` as already present. Valid and parsed.
- Keep URL, canonical, hreflang, sitemap. Header and footer links to a hub change only by script after the owner confirms.
- Check 1366×768, 768 and 375; no sideways scroll.
- After finishing: log one Done paragraph in `.claude/PROGRESS.md`; list "owner to confirm" items (distances, train times, prices).
