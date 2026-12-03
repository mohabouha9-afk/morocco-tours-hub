# About page research — 2026-12-02

Sources: live scrape of 8 competitor About pages (live, scraped 2026-12-02), NN/g About-Us research (snippets), 5 "how to vet a Morocco operator" guides, Reddit/Tripadvisor forum threads (search snippets). No OpenSEO credits used. Page keywords are brand/trust intent, so no volume data was pulled.

## 1. Role of the About page
- Not a "history" page. For a stranger abroad it is the **verification page**: "who takes my deposit, are they real, are they licensed, do they run the trip themselves or resell it?"
- NN/g: visitors open About to decide whether to engage; they want real photos of real people, authenticity, transparency, content from happy customers.
- Morocco-specific worries (vetting guides, forums): no verifiable licence number; brand-only sites with stock-photo "team" and no names; resellers who subcontract; deposit to a personal account; "or similar" hotels; reviews only on own site; pressure to pay fast; fake/unlicensed guides.
- Job of the page, in order: (1) prove we are real and accountable, (2) show we run the trips ourselves, (3) show how it works and what happens if something goes wrong, (4) give independent proof, (5) hand over to WhatsApp / quote.

## 2. Questions the page must answer (ranked by how often they decide the booking)
1. Who is behind this? Name, face, story. (Founder named, traceable.)
2. Are you licensed? Legal name, licence, registered office. Check in the Ministry of Tourism agency directory.
3. Are you the local operator or a reseller? Own team, own drivers, accredited guides, authorised vehicles.
4. Who will actually be with me? Named driver-guide, languages, replacement policy.
5. Can I trust you with a deposit? Payment terms (20-30% bank transfer, balance on arrival), written quote, cancellation, named hotels.
6. What do other travellers say, outside your own site? Tripadvisor/Google links, recent reviews.
7. What happens after I write to you? Steps and reply time.
8. What if something goes wrong on the road? 24/7 WhatsApp, named contact.
9. Safety/comfort: vehicles, insurance, solo women, families.
10. Why you and not the 50 others? (Lowest: values/mission.)

## 3. Competitor findings
| Site | What its About page does | Takeaway |
|---|---|---|
| Open Doors Morocco | 3 co-founders + 7 guides, each with photo, own profile page and life story; promise; reviews link; "since 2014" | Deepest humanising. Strongest trust, but heavy to build. |
| marruecostours.co | Stats strip (10 yrs, 4 languages, 81 tours, 6 departure cities), first-person founder story, team grid with languages, 6 Tripadvisor review summaries each linking to source, honest "based in Rissani" | Best structure to learn from: proof with source links, languages, honest base. |
| Majesty Morocco | Founder named + year (2012), "Licensed & Insured" section (but licence "on request"), team paragraph without names, contact block | Licence section is right idea; "on request" is weak. Title targets "Founder, Team & License". |
| Safari in Morocco | Founder first name + photo, 4 promises, 4-step "How it works", 24h itinerary promise, WhatsApp | Short and clear; how-it-works step list is useful. No licence/reviews. |
| Morocco Fabulous Travel | Real family origin story (farmer father bought a 4WD, children learned English), Tripadvisor Travellers' Choice badge | Origin story is the memorable part; rest is generic and price-led. |
| The Story of Morocco | 2 named people, before/arrival/during/after support, review quotes, languages | "Before / when you arrive / during / until home" is a good frame. |
| Morocco Beauty Spots | Named co-founders with roles; table answering the 17 vetting questions | Shows operators now write to the vetting checklist. |
| Agencia Marrocos Tours (owner's reference) | Stats, mission/vision, 6 differentiators, values, why us. No names, no faces, no licence | Generic. **Our current page copies its structure and some sentences (e.g. "shortcuts of the medina… history behind every kasbah").** |

Pattern: every site claims the same five things (local, private, 24/7, fair price, authentic). The pages that stand out have named people with faces, a real origin story, a verifiable licence, and reviews linked to their source. Almost nobody explains what they do themselves vs subcontract, or shows how a booking works end to end.

## 4. Our current About page (about.html)
Order: hero, Our Story + 4 stats + "100% private" band, Our Team (4 role cards), Mission & Vision, What Makes Us Different (6 cards), Our Values (4), closing banner.
- Works: hero, stats (7+ years, 5,000+, 4.9, 24/7), story opening, closing banner.
- Weak: team cards show roles but **no names** ("Founder & Travel Designer", "Tour Manager"...), which is exactly what vetting guides call brand-only. Mission/Vision and Values are generic and interchangeable with any competitor. Six difference cards repeat the homepage trust strip and the reference site's wording. Missing: licence/legal entity, address, how it works, independent reviews, what we run ourselves, payment/cancellation reassurance, FAQ, founder story and name.
- Facts to check: footer/About say Marrakech, but the Tripadvisor listing we link is "Tour to Morocco", Casablanca. Schema has no founder, foundingDate or sameAs.

## 5. Proposed structure (owner decides, one section at a time)
1. Hero: H1 + one-line promise + stats strip (keep what works).
2. Our story: first person, founder's real name and photo, why he started, where he is from. Keep the 7+ years and the Marrakech base.
3. Who you deal with: real names, role, languages (replaces anonymous role cards). Photos only of real people.
4. What we run ourselves: own drivers, accredited guides, vehicles (4x4, minivan, Sprinter), riads/camps we know. Merge the 6 "different" cards into this, shorter.
5. How it works: 4 steps (message us, tailor-made plan and one price, small deposit, travel; balance on arrival).
6. Proof: 3 real review quotes from reviews.html + Tripadvisor link.
7. "Book with confidence" box: payment (20-30% deposit bank transfer, balance on arrival), written quote, named stays, cancellation link, 24/7 WhatsApp, licence line (only if verified).
8. Values: one short row or drop; fold responsible-travel into section 4.
9. FAQ (4-5 questions) with FAQPage JSON-LD: Are you licensed? Are you local or a reseller? Who will be my guide? How do I pay? What if I need to change something?
10. Closing banner (keep).
Mission/Vision: drop or reduce to one line. Related pages to link: reviews.html, faq.html, contact, how-to-book/terms if they exist.

## 6. SEO / AI search
- Title/meta: keep "About Us" intent plus "local", "private", "Marrakech"; add "licensed" only if true. Majesty already targets "Founder, Team & License".
- Schema: keep TravelAgency; add founder (Person), foundingDate, sameAs (Tripadvisor, Instagram), address, languages. No price.
- Intent: "is [brand] legit/reviews", "local Morocco tour operator", "who is behind". AI answers pull trust claims from About pages, so named founder + licence + dated facts are citable.

## 7. Only the owner can answer (do not guess)
1. Founder's name, photo, origin story, languages.
2. Are the 4 team cards real people (names)? Photos real? Any other team/driver-guides to show?
3. Legal company name, licence number and type (Ministry of Tourism directory), registered address in Marrakech. Can we publish them?
4. Year founded (7+ years = since about 2019?). Basis of "5,000+ travellers".
5. Tripadvisor listing is named "Tour to Morocco", Casablanca: same business? Google Business profile link?
6. Insurance, accredited guides, authorised vehicles: confirm so we may state them.
