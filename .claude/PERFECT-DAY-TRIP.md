# The Perfect Day Trip page — blueprint

**Model page:** `tours/marrakech-agafay-desert-day-trip.html` (owner-approved sample, 2026-11-13).
**Research behind it:** `.claude/research/day-trip-page-research.md` (round 1 = what tourists worry about, round 2 = top-ranking pages for Aït Ben Haddou, Essaouira, Ouzoud, Ourika, Atlas, compared to those worries).
**Use this file** to build every new day-trip, experience or activity page so it matches the model (all existing day trips are already rebuilt to it). Also read `OWNER-PROFILE.md` section 4 (business rules shared with tours). For research, keywords and copy run the `morocco-seo-content` skill first; its editable-vs-fixed list says what SEO may change.

---

## 1. Why the page is ordered this way
A visitor answers five questions, in this order. The page follows them:
1. **Do I want this?** → photos and highlights early (desire comes first).
2. **What exactly happens, and what will it cost me?** → programme, included, costs on the day.
3. **Is it right for me?** → Make It Your Own, then "Is this trip for you?".
4. **Did people like it?** → reviews, right before the decision.
5. **What could go wrong?** → FAQ, then act (booking box always reachable).

## 2. Page order (top to bottom)
**Section names are SEO-driven (owner, 2026-12-05).** The names below are default roles. Each `h2` may carry the search term and intent where it reads naturally (e.g. "Programme" → "Agafay Day Trip Programme: Hour by Hour", "What's Included" → "What's Included in the Price"); the tab-bar label stays short and points to the same `id`. The h1, script line, hero facts and the closing-banner title may be optimised the same way. Layout, markup and block order do not change.

| # | Block | What it does | Markup |
|---|---|---|---|
| 1 | Hero | Photo, gold MARRAKECH chip, h1 + script line, 4 facts: Duration, Pick-up, Format: Private, Availability | `section.page-hero.dt-hero`, `ul.dt-facts` |
| 2 | Tab bar (sticky) | Overview · Gallery · Programme · What's Included · Make It Your Own · Reviews · FAQ · Other Day Trips | `nav.dtnav` |
| 3 | **Overview** | 2 short paragraphs → **6 key facts** → Highlights card (5–6 ticks) | `#overview`, `dl.dt-glance` (3×2, 2×3 phones), `.dt-high` |
| 4 | **Gallery** | 4 real photos of THIS place (never another region) | `#gallery`, `.dt-gal--4` |
| 5 | **Programme** | 5–6 timed steps, each title + ~2 lines of practical info, open/close, first open; drive times inside the steps | `#programme`, `ol.dt-prog.dt-prog--acc` (`<details>` per step) |
| 6 | **What's Included** | 3 boxes: Included / Not included / Good to know → **Costs on the day** → **Day Trip Map** (title + map + 1-line note) | `#included`, `.dt-inc`, `.dt-costs`, `h3.dt-h3` + `.dt-map` + `.dt-map__note` |
| 7 | **Make It Your Own** | 1 line + 6 options (2-col ticks) → **Is this trip for you?** (Great for / Think twice if, with links to the better-fit tour) | `#custom`, `.dt-ticks--2`, `h3.dt-h3` + `.dt-inc.dt-fit` |
| 8 | **Reviews** | 4.9 from 5,000+ travellers + Read more reviews link + 3 review cards (swipe row on phones) | `#reviews`, `.dt-revs__sum`, `.dt-revs .hrev-card` |
| 9 | **FAQ** | 5–6 questions, first open, only things not answered above. **Owner (2026-11-13): the FAQ does NOT have to match Agafay; pick each trip's questions from its own research (Reddit, TripAdvisor, top pages)** | `#faq`, `.hfaq-item`; booking answer = `ol.dt-steps` |
| side | **Booking box** (sticky on laptop) | "Private day trip" / **Book Your Date** / price note / 2 trust lines / form → WhatsApp / Ask on WhatsApp / phone | `aside.dt-aside#book`, `.dt-book` |
| 10 | Other Day Trips | Laptop/tablet: title → **"View all day trips" text link above the cards** (right-aligned, styled like "Read more reviews") → 3 cards, no button under the row. **Phones keep the original:** no link above, gold arrow link "View all day trips" at the end of the swipe row (`li.htours__end`) | `section.dt-others`, `p.dt-others__all`, `li.htours__end` |
| 11 | Help strip | "Confused or want to add a day trip to a tour?" + WhatsApp + Request a Quote | `section.dtl-combine` |
| 12 | Closing banner | "Book This Day Trip on Your Date" | `section.hcta` |
| fixed | Phone/tablet booking bar | Trip name + "Free cancellation up to 24 h" + BOOK YOUR DATE → #book; hides while the booking box is on screen | `div.dt-mbar` (≤1100px) |

## 3. Fixed content for day trips and activities (owner decisions)

Business rules shared with tours (price and booking note, trust lines, payment, cancellation, tips, guide wording, vehicle, meeting promises, fees and lunch principle) live once in `OWNER-PROFILE.md` section 4. This section holds only what is specific to day trips.

- **Key facts (owner, 2026-11-14; editable for search intent since 2026-12-05):** always exactly 6, and they are **the 6 most important facts for THAT trip**, not a fixed list: usually Pick-up/back, Drive, the main activity and its length (e.g. "Camel ride: About 1 hour at sunset"), what is included that matters (e.g. "Dinner & show: Included"), Guide, Cancellation. Drop Shopping stops / Best time when they don't matter. **Keep each value short** (2-6 words, e.g. "40 minutes from Marrakech", "Free up to 24 h before", "Local guide included"). Labels and values may be reworded to match what travellers search for.
- **Guide:** a local professional guide is ALWAYS included → key fact "Local guide included" (when it is one of the 6), Included list, FAQ "Do we need a guide…? → always included, you never pay anyone else". Never list the guide under Costs on the day.
- **Free cancellation up to 24 hours before** → key fact "Cancellation" + first sentence of the change-date FAQ.
- **No shopping stops** → key fact + FAQ "Will we stop at shops on the way?", **only on trips where a shop stop is a real risk** (long day trips). Not on short or evening experiences.
- **Lunch:** not included; give an honest approximate cost ("around €10 depending on what you eat" for Agafay) in Costs on the day and in the lunch step.
- **Entrance fees (owner, 2026-11-14): NOT included, paid on site**; list each monument under Not included / Costs on the day with its price (e.g. Bahia 100 MAD). Exception in practice: Majorelle tickets are online-only, so we buy them in advance and the guest repays on the day. (Researched: budget sellers and the reference agency exclude fees, premium private operators include them; owner chose paid on site.)
- **Reviews:** real ones only, chosen per page (section 8). Do not invent traveller types or platforms. Review rules get their own pass later.

## 4. Per-trip data to fill (one set per page)
| Field | Where it shows |
|---|---|
| Primary keyword + 3-8 secondary + search-intent label (from the skill's Part 1 brief) | title, h1, 2+ h2 names, first 100 words, FAQ questions, image alts |
| Script line, 2 overview paragraphs | hero, overview |
| Duration, pick-up time, back time | hero facts, key facts, programme |
| Drive line ("Only 40 minutes from Marrakech" / "About 3 h each way over the Tizi n'Tichka pass") | key fact "Drive" (only place it is said as a fact) |
| Best time (season) | key fact "Best time" |
| 5–6 highlights | Highlights |
| 4 photos of the real place + alt text | Gallery |
| 6 programme steps (time, title, ~2 lines incl. drive time / time at the site) | Programme |
| Included / Not included / Good to know (weather, clothing, accessibility) | What's Included |
| Costs on the day (lunch ~, drinks ~, optional extras, tips up to you, cash) | Costs on the day |
| Map marker + note ("… km, … each way") | Day Trip Map (OSM iframe, no API key, no `referrerpolicy`) |
| 6 Make It Your Own options | Make It Your Own |
| Great for (3) / Think twice if (2, each linking to the better-fit tour) | Is this trip for you? |
| 2–3 trip-specific FAQ questions (+ the fixed guide / shops / booking / change-date ones) | FAQ |
| Meta description + og/twitter + TouristTrip JSON-LD (6 itinerary steps + `Offer`, EUR) | `<head>` |

Trip-specific must-answers (from research): **Aït Ben Haddou** long day (~3–3.5 h each way, Tizi n'Tichka 2,260 m, car-sickness tip, winter snow, summer heat, entry costs inside the ksar / Atlas Studios; better-fit link = 2-day Zagora or 3-day Merzouga tour). **Essaouira** 2.5–3 h on a flat road, hours in town, wind June–August, argan stop only if asked; better fit = 3-day Marrakech & Essaouira. **Ouzoud** ~150 km / ~3 h, ~20 min of steps down and up, boat ~20 MAD, don't feed the monkeys, best March–June; better fit = Ourika (1 h). **Ourika** ~1 h, waterfall walk is a slippery scramble, village "guides" (ours is included), busy weekends, summer storms. **Atlas & Imlil** ~1.5 h, walking level, licensed guide mandatory on the Toubkal trail, layers/snow.

## 5. Writing rules learned with the owner
- Programme step texts ≈ 2 lines at laptop width. FAQ answers short.
- Honest > salesy: say what the trip is not ("stone desert, not dunes") and link to the better option.
- Keep the page compact. Section names, key facts and copy may change for SEO; design and colour changes only when asked.

## 6. Technical checklist
- Body class `site2 page-swap`; CSS lives in the "Day-trip" blocks of `styles.css` (`.dt-*`, `.dt-glance`, `.dt-fit`, `.dt-costs`, `.dt-map`, `.dt-steps`, `.dt-revs`, `.dt-mbar`).
- **Sticky booking box must fit whole at 1366×768:** `.dt-aside` max-height = 628px → keep `scrollHeight ≤ 628`. Short-laptop rule (≤860px tall) shows the price note small, hides the "Private day trip" label, and puts the 2 trust lines side by side, titles only — scoped with `.dt-book:has(.dt-book__note--price)`, so a page needs `class="dt-book__note dt-book__note--price"` on its note.
- Phone bar: `div.dt-mbar` before `a.wa-float`; `main.js` hides it while `.dt-book` is visible; aside needs `id="book"`.
- JSON-LD on every page = TravelAgency + TouristTrip (6 itinerary steps + `Offer` with the page's From price, EUR) + BreadcrumbList + FAQPage (optional entity markup, identical to the visible FAQ). No old Product blocks remain. Check every block parses.
- Test at 375 / 768 / 1366: no sideways scroll, box fits, bar shows ≤1100 and jumps to the form.

## 7. Tried and rejected (don't bring back)
- "No shopping stops" in the booking box (it is in key facts + FAQ).
- Key facts "At the camp" (time split) and "Walking" on Agafay — a time-split / walking fact may still suit long trips (Aït Ben Haddou, Ouzoud, Ourika); ask the owner first.
- FAQ "Is it a sand desert?" and "Is it suitable for families?" (answered elsewhere).
- Invented review tags (traveller type / platform).
- **Route map on every page** (owner, 2026-11-14): only pages with a real drive or route that helps people decide get the Day Trip Map, and only with real locations. Short in-town experiences (hammam, cooking class) have none; no map with made-up example pins.

## 8. Fit the page to its topic (owner, 2026-11-14: "be flexible, follow the research")
The blueprint is a starting point, not a form to fill. On every page check that each section, label and line fits what the visitor is buying:
- **Day trips (the 6 drive trips)** keep the day-trip wording: "Private day trip", "Day Trip Map", "Is this trip for you?", "Other Day Trips", banner "Book This Day Trip on Your Date".
- **Experiences (balloon, camel & dinner, quad, medina, Majorelle, food tour, hammam, cooking class)**: no "day trip" wording. Booking label "Private experience" / "Private guided tour" / "Private food tour" / "Private cooking class"; form field Experience / Tour / Class; map title "Route Map" (walks: "Walking Route"); "Is this for you?"; related cards "You May Also Like"; add-to-tour strip "Want to add this experience to a Morocco tour?"; own closing banner line (e.g. "Book Your Sunrise Flight"); booking-box aria-label "Book this experience/tour/class".
- **Services (airport transfer)**: How It Works instead of Programme, Our Vehicles, Extras, no Highlights / Is this for you? / guide fact, TaxiService JSON-LD, "Book Your Transfer".
- **Drop a section when it only repeats another** (hammam: Highlights repeated the ritual steps, removed; its programme is titled "The Ritual").
- **Map only with real places where the route helps** (none on hammam, cooking class, airport).
- **Reviews**: only real site reviews (reviews.html has 6). Desert reviews (Lukas M. Merzouga camels, Sarah L. desert camp) only on desert pages (Agafay day trip, camel & dinner, quad); every other page shows the 3 general ones (James T., Chloé D., Aisha K.).
- **Activities and experiences have no Costs box.** They recommend their sibling activities (e.g. the Merzouga activity pages recommend each other) and never repeat an item that is already in Make It Your Own.
