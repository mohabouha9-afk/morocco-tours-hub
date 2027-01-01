# Handoff: tours/3-day-fes-to-marrakech-desert-tour.html (2027-01-01)
**State:** not started. Text from before the current rules. The 2-day Fes to Marrakech is DONE and approved (2027-01-01).
**Next step:** `morocco-seo-content` skill, step 1: brief on one page, owner OK, then the whole page, one review. The owner asked for tours again on 2027-01-01, so the "older tours set aside" note no longer applies.
**Read:** `.claude/research/3-day-fes-to-marrakech-seo-2026-12-06.md` (summary), `2-day-fes-to-marrakech-seo-2027-01-01.md` (facts, sun times), `2-day-fes-to-marrakech-competitors-2027-01-01.md` (rivals, worries, snow). Check rivals only for the 3-day version, by one Sonnet subagent.
**Keep:** route, nights (camp, then Dades Valley), hotels, price, URL, map, layout, hero, header, footer.
**Seen on the page:** day 1 pick-up 07:30 with no winter hour; day 2 by Rissani, Erfoud and Todra; old headings ("Your Two Nights: Sahara Camp and Dades Valley").
**Facts:** OSRM Fes, Ifrane, Midelt, Merzouga 461 km, 8.2 h without stops. 07:30 = about 17:40 at the dunes, so 06:00 from October to March. Sunset in Merzouga: mid-Oct 17:42, Dec 17:16, Jan 17:35, Mar 18:23. Check day 2 and day 3 with OSRM, and the arrival hour in Marrakech: the flight post says 19:00 to 20:00 for the 3-day.
**Do not reuse:** headings, sentences or gallery photos of the 2-day page (ifrane-alpine-houses, barbary-macaque-cedar-forest-fig, ziz-valley-palms-viewpoint-fig, erg-chebbi-double-rainbow, desert-camp-night-dunes, ait-ben-haddou-river-view; banner dades-green-valley-kasbah-banner).
**Linked promises on the 2-day page:** the 3-day tour walks in the Todra Gorge and inside Ait Ben Haddou. Keep both true.
**Script pattern:** copy `.claude/tools/tour-build/fm2-copy.py`, never re-run it. Phone targets: overview 4 lines, day texts and FAQ 5. Use one Python script for photo searches, not a grep loop (slow on Windows).
**Tools:** Serper 400, GetYourGuide 403, Reddit blocked. WebSearch, WebFetch and Keyword Tool (phrases) work.
**After it:** 4-day Fes to Marrakech; 5-day Marrakech to Fes; Merzouga to Marrakech; 3-day Errachidia; 5-day Errachidia to Marrakech; 3-day shared tour; student tours. Also: the 2-day, 3-day and 4-day tours from Fes need the same winter pick-up line.
**Owner to confirm (2-day page):** pick-up 06:00 / 07:30; snow plan; heating and hot water per camp.
**Still open from older pages:** GMT+1 line on `tours/5-day-morocco-student-tour-from-tangier.html`; review of honeymoon-in-morocco.html; two near-identical camel heroes (see `blog-index.md`); 2-day Zagora pick-up 06:30 and return 17:00-18:00.
**Uncommitted:** the 2-day page, its script and two research files, flight-after-desert-tour.html, sitemap.xml, plus the two blog posts in `next-blog-post.md`. Leave out `om.json` and `__pycache__`.
