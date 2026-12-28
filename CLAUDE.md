# CLAUDE.md — Morocco Tours Hub website

## Read the right file for the job (only that one)
- **SEO / content / keyword / blog work:** invoke the `morocco-seo-content` skill (short version since 2026-12-16): brief, owner approves, write the whole page, owner reviews once, final check. It outranks every other `seo-*` / `blog-*` skill. Its rules are strong defaults, not a cage.
- **New blog post or blog topic:** same skill, file `references/blog.md` (whole process, topic to finished page). Topic list: `.claude/research/blog-topics.md`. The 63 existing posts are finished: do not rewrite them.
- **Multi-day tour page:** `.claude/PERFECT-TOUR.md` + `.claude/OWNER-PROFILE.md` section 4 (shared business rules). Layout and build = the blueprint; research, keywords and copy = the skill.
- **Day trip / experience / activity page:** `.claude/PERFECT-DAY-TRIP.md` (model page `tours/marrakech-agafay-desert-day-trip.html`) + OWNER-PROFILE section 4.
- **Hub / destination page:** `.claude/PERFECT-HUB.md` (model page `destinations/fes.html`) + OWNER-PROFILE section 4.
- **Any other page or design work:** `.claude/OWNER-PROFILE.md` (owner's taste, rejected ideas, brand, design system).
- **History / a past fact** (which hotels a tour uses, saved routes, what was rejected, "owner to confirm" items): grep `.claude/PROGRESS.md` cut to 300 chars (see Token economy); entries before 2026-12-01 are in `.claude/PROGRESS-archive.md`. Never read either whole.
- **Logging:** after each finished change, add ONE short "Done/Update" paragraph at the end of `.claude/PROGRESS.md` (never in this file).
- Research notes per page: `.claude/research/`. Build scripts and map tools: `.claude/tools/` (read `tools/tour-build/README.md` first; never re-run a script on a finished page).

## The business
- **Morocco Tours Hub**, local Moroccan operator, https://moroccotourshub.com/ — 100% private, tailor-made tours: Sahara desert (our strongest identity), imperial cities, Atlas, coast, day trips and activities.
- Promise: private & customisable, local driver-guides, comfortable vehicles, small deposit + balance on arrival, transparent pricing ("what we agree on is what you pay").
- WhatsApp **+212 621 460 083** → `https://wa.me/212621460083`.

## Current phase (2026-12-16)
- [x] Homepage + global design · [x] day-trip, tour and hub blueprints · [x] all existing tours and day trips rebuilt
- [→] **New blog posts** (owner, 2026-12-28), one per session. The tours with text from before 10 December are set aside: do not propose them.
- [→] **Content & SEO phase** with the `morocco-seo-content` skill (one page at a time); missing pages (new tours, activities, hubs) are added on the existing layouts.
- [ ] Layout/design polish on chosen pages · [ ] Reviews rules pass · Keyword Planner data: the owner pastes it on request (cannot be connected) · [ ] [ ] Deploy (301 redirects for the 5 deleted experience pages).

## How to work (owner rules)
- Act as an expert in tourism, travel marketing and SEO. Copy follows the traveller's real worries and situation; every downside comes with its solution or a better-fit tour.
- **Two approvals per page (owner, 2026-12-16):** the brief, then the full page. Not block by block. New blog posts: the owner first picks the topic from a scored list.
- **Don't change for the sake of changing.** If something already works, say so and argue why. "Optimize" can mean "nothing to change".
- **No guessing.** Facts come from the site or research; when the owner says "you choose", decide from research and flag it "owner to confirm". Ask only what only the owner knows.
- Similar pages (e.g. 3-day vs 4-day desert tour) use the same layout but must read differently: show the real difference so the visitor can pick.
- Always suggest related pages that fit the reader's situation (better-fit tour, add-on activity, hub).
- Apply exactly the change asked; one page at a time (design work: one section); reuse approved patterns.
- If a research tool (OpenSEO, Firecrawl) is out of credits, don't retry it: use web search, and check `.claude/research/` first.
- **Always remind the owner when to start a new session (owner, 2026-12-16).** Say it unasked, at the end of the reply, in one of two ways:
  - *Getting long* (many big reads or screenshots): "This session is getting long. We can finish X here, then start a new one."
  - *Start a new one now* (the page is finished and the next task is another page, or a context summary has happened): "Start a new session for the next task."
  - Starting one costs about 95k tokens, so don't suggest it for a small next step. Never cut a task short for it.
- **Handoff with every "start a new one now".** Save `.claude/handoff/<page>.md` (max about 3,000 characters), then give the owner one line to paste: "Continue from .claude/handoff/<page>.md". It must hold enough to work without re-reading: page file and goal; what is done and the next step; the approved brief (main keyword, headings); facts, prices and route already checked; owner decisions and rejected ideas; phrases and photos already used; what is uncommitted; open questions; files to read only if needed.
- **When a session starts from a handoff:** read that file first and trust it. Open other files only for what the next step needs. With "where did we stop", check `ls -t .claude/handoff` before PROGRESS.md. Delete the file when the page is finished.

## Token economy (owner, 2026-12-09)
Everything that enters the session is re-read on every later turn, so keep raw material out of the main context. Quality stays the same: the facts are kept, only the raw dumps go.
- **Web research through a subagent.** Competitor pages, forum threads and SERP scrapes (Serper `webpage_scrape`, Firecrawl, web-fetch) go to a subagent (general-purpose). It saves full notes with URLs to `.claude/research/<page>.md` and returns only a structured summary (facts, keywords, headings, gaps). Short keyword/SERP lookups (search, autocomplete, Mangools) can stay in the main session.
- **Read pages and notes with `python .claude/tools/show.py FILE [block]`** (2026-12-16), not `sed`/`cat`. No block = outline with line numbers; a block (`faq`, `included`, `stay`, `head`...) = clean text; `--html` = its markup. It caps output at 8,000 characters and skips icons and the route-map data (one tour-map line holds up to 45,000 characters of coordinates; a plain `sed` of the "included" block prints it all). Works on `.md` files too, by heading. For any other command, keep output under about 8,000 characters.
- **Read each thing once.** Don't re-read a file already read this session unless it changed. Read the rules once, before writing. To avoid repeats, read only the overview, day titles and FAQ of the 1-2 closest pages.
- **PROGRESS.md (310 KB since 2026-12-01; older in PROGRESS-archive.md, 530 KB; very long lines):** always `grep -n -i "<word>" .claude/PROGRESS.md | cut -c1-300 | tail -15`, then `sed -n '<line>p'` only the one entry you need. Never print whole matching lines.
- **Research files:** each starts with a `## Summary` block (key facts, brief, open questions). Read the summary first (`sed -n '1,/^## /p'` or grep the heading), then only the sections you need.
- **Browser checks in batches:** check 1366/768/375 with one `browser_batch` (resize + one `javascript_tool` that returns all values), not one call per size and property. The script returns one compact JSON with only the values checked (e.g. `{w:375, overflowX:false, h1:"..."}`), never page text, HTML or the accessibility tree. One check per finished page, not per block or edit; no screenshot for a text-only change.
- **Text checks before screenshots.** Verify with a targeted `javascript_tool` first; `get_page_text` / `read_page` only on one section (`ref_id`), never the whole page. One screenshot only when the layout itself is the question.
- **Cheaper model for helpers.** Research subagents, SERP/competitor scrapes and browser checks run on Sonnet (`model: "sonnet"` on Agent). Briefs, writing and final review stay on the main model.
- **Lean toolset (2026-12-11, see `.claude/TOKEN-AUDIT-2026-12-11.md`).** Research tools in use: Serper (search, autocomplete, `webpage_scrape`), Mangools (claude.ai connector), Keywords Everywhere, Keyword Tool. OpenSEO, Firecrawl, Ubersuggest, RankParse are off; ask the owner before turning one back on. Extra `seo-*` skills/agents are archived in `~/.claude/_archive/`.
- **One page per session**, brief and writing together. Sister tours can follow in the same session while it is still short.

## Technical rules
- Plain static site, **no build step, no templating**: ~190 HTML pages, one `assets/css/styles.css` (tokens in `:root`), one `assets/js/main.js`.
- **Header and footer are copy-pasted into every page** → change them by script only, and confirm with the owner first.
- `styles.css` is shared: add page-scoped classes, check other pages don't break. Remove dead markup/CSS when rebuilding.
- Keep SEO plumbing intact: `<title>`, meta, canonical, hreflang, JSON-LD, `sitemap.xml`, `robots.txt`, URLs. Prices are the "From" prices already on service pages (EUR, per person, JSON-LD `Offer`; owner to confirm since commit 0954ad5, 2026-12-03). Never invent or change a price.
- **What SEO may change (owner, 2026-12-05):** section names, h1, hero facts, the 6 key facts, banner title and copy follow search intent (reported each time); layout, design, booking-box structure, header/footer, routes and prices stay. Details: OWNER-PROFILE section 4. If any rule file blocks effective SEO or content writing, fix the rule file and tell the owner.
- Semantic HTML, one `h1`; hover + focus-visible + active on every clickable; animate only `transform`/`opacity`, never `transition: all`.
- Images: real files from `assets/images/` with `alt`, `width`/`height`, `loading="lazy"` (not the hero). New photos only with free licences and the owner's OK.
- Preview: `node serve.mjs` → http://localhost:3000 (paths are root-absolute, never `file:///`). Check at 1366×768, 768 and 375 yourself; prefer text checks, one screenshot when it helps.
- Invoke the `frontend-design` skill before writing new UI.

## Secrets & git
- API keys only in `.env` (gitignored), never in pages or commits. `.env.example` = placeholder names only.
- Commit or push only when the owner asks ("save changes" = commit). On Windows use a message file with `git commit -F`.
- Original export backup: `../morocco-tours-hub-website.zip`.
