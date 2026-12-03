# Destinations main page: structure review — 2026-12-03

Sources: current destinations/index.html, the 12 hub pages, homepage "Our Destinations", agenciamarrocostours.com/en/destinations (owner's reference), moroccotravelexperts.com/morocco-destinations, SERP titles ("places to visit in Morocco" / "Morocco map by region").

## Current page (problems)
- Hero + one grid of 10 name-only cards + 6 long text blocks that repeat the same cities. Old inline styles.
- Missing from the grid: Agafay and Erg Chigaga & Zagora. There are **12 destination pages** (the earlier "13" counted the index).
- Homepage section says "eight cities"; menu has no Destinations item; 230 pages link to the index (breadcrumbs).

## What the others do
- Reference (Agencia Marrocos): hero, 4 trust icons, 8 cards (photo, name, 1 line, "See more"), "Not sure where to start?" WhatsApp box, closing banner. Flat list, no grouping, no help choosing.
- Morocco Travel Experts: choose by kind of trip, one line per place with who it suits, "how long should you stay" by days, "plan around your arrival city", 3 destination FAQs. Weak visually, strong at helping the decision.
- Guides that rank for "places to visit in Morocco": map plus places grouped by region.
- Gap everyone leaves: no map with drive times, no "which one for me", no link to tours by arrival city.

## Proposed structure
1. Hero (unique photo) + h1 "Explore Morocco Destinations" + one line.
2. Intro, ink style, 2 spans: 12 places, each page has private tours, day trips and things to do; pick by what you want and we link several.
3. Jump bar by region (floating, as on other pages).
4. Four region rows of 3 destination cards (photo = that hub's hero, eyebrow, 2-line text, "Best for", link). Phone: one swipe row per region.
   - Sahara & desert: Merzouga, Erg Chigaga & Zagora, Agafay
   - Imperial cities: Marrakech, Fes, Rabat
   - Atlantic coast: Essaouira, Agadir, Casablanca
   - Mountains, kasbahs & the north: Chefchaouen, Tangier, Ouarzazate & Aït Ben Haddou
5. Map (Leaflet, route-map tool): 12 pins linking to hubs, drive times from Marrakech. Optional.
6. "How long, where?" 3 rows (4-6, 7-10, 10-14 days) -> which bases fit, with links to our tours. Numbers from our own tour pages.
7. "Where do you land?" 4 cards -> tours-from pages (Marrakech, Fes, Casablanca, Tangier/Agadir).
8. FAQ 6-8 + enquiry form + FAQPage JSON-LD: Marrakech or Fes first? Agafay or Merzouga? Coast and desert in one trip? How many days? Best season? Which airport?
9. Closing banner.
Remove: the 6 text rows, inline styles, the name-only grid.

## SEO
Keep URL, canonical, hreflang. Title/meta to own "places to visit in Morocco", "Morocco destinations", "best cities to visit in Morocco" (check blog overlap). ItemList JSON-LD for the 12 cards. Add Destinations (dropdown with the 4 groups + 12 pages, parent -> index) to the header by script after owner OK; update homepage "eight cities" copy and View All button.

## Owner to confirm
Grouping (Agafay under desert, Casablanca under coast); map yes/no; days table; photos for Rabat, Agadir, Casablanca (hub heroes not found by script, check); menu change on ~190 pages.
