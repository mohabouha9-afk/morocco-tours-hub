# Token audit (2026-12-11)

Measured from the last 293 session transcripts of this project. No settings were changed.

## 1. The main finding: every session starts at ~105k tokens

Context size on the **first turn** of a fresh session (before any work):

| Date | First-turn context | What changed |
|---|---|---|
| 2026-11-22 | ~32k | Clean start |
| 2026-11-23 → 12-02 | ~88-92k | claude.ai connectors added (Firecrawl, OpenSEO, Mangools, Ubersuggest, RankParse, Keyword Tool, Claude Docs...) |
| 2026-12-05 → today | ~100-108k | 9 `seo-*` skills + 8 `seo-*` agents installed 2026-12-03, Keywords Everywhere + local Mangools |

So **~75k tokens of every turn are tools and skill lists, not your website.**
Every turn re-sends the whole context. A 70-turn session re-reads the baseline 70 times.
Example: the biggest sessions today had 68-96 turns, reached 175-196k context, and re-read 10-15 million cached tokens each.

Cutting the baseline from ~105k to ~45k cuts usage by roughly 40-50% on every turn, with no quality loss.

## 2. What fills the baseline (and what we use)

Tool use in the last 15 sessions: Bash, browser, Serper (search + autocomplete), Mangools, Keywords Everywhere, Keyword Tool, Agent. Nothing else.

| Source | Loaded every session | Used recently? | Advice |
|---|---|---|---|
| **Mangools twice**: claude.ai connector AND local `mangools` server (project config) | ~95 tool names each | Yes (one of them) | Keep one. Remove the duplicate. |
| **OpenSEO twice**: claude.ai connector AND `openseo` plugin (+10 plugin skills) | ~95 tool names each + skill list | No (out of credits) | Turn off both, or keep one. |
| **Firecrawl** connector | Tools loaded in full, very long descriptions | No | Turn off. Serper `webpage_scrape` does the same job. |
| **Ubersuggest** connector | ~60 tool names | No | Turn off. |
| **RankParse** connector | ~30 tool names | No | Turn off. |
| **Keyword Tool (guest)** connector | 2 tools | Rarely | Optional. Small. |
| **Claude Docs** connector | 4 tools + long instructions | No | Turn off unless you write docs. |
| 9 user skills `seo-agentic, seo-cluster, seo-content-brief, seo-drift, seo-geo, seo-images, seo-page, seo-schema, seo-technical` | Names + descriptions | No (CLAUDE.md already says the morocco skill outranks them) | Move to an archive folder. |
| 8 user agents `seo-*` (in `~/.claude/agents`) | Listed in the Agent tool | No | Move to an archive folder. |
| claude.ai synced skills (`seo-schema:seo-schema`, `seo-page:seo-page`, `seo-geo:seo-geo`, `seo-images:seo-images`, `seo-plan`, `seo-competitor-gap-analysis`, `seo-firecrawl`, `seo-google`, `site-audit-to-social-distribution`, `ui-ux-pro-max`, `last30days`, `caveman`, `dataviz`...) | Names + descriptions | No | Turn off in claude.ai Settings > Skills. Several duplicate the local ones. |
| Serper, Keywords Everywhere, Mangools (one) | Small | Yes | **Keep.** |
| CLAUDE.md (~2k tokens) + MEMORY.md (~1k) | Yes | Yes | Keep. Already lean. |

## 3. Heavy habits inside sessions

1. **Browser checks are too big.** 21 `browser_batch` calls returned 479k characters (~23k each). Fix: the batch should return one compact JSON from `javascript_tool` (only the numbers asked), never `read_page` / `get_page_text` of the whole page.
2. **Very long sessions.** Turns 60-96 cost almost 2x turns 1-10, because the context grows from 105k to 190k. Fix: one page block per session when the block needs research + writing + browser checks; start fresh after a commit.
3. **Many side sessions.** 34 sessions on 2026-12-10. Each new session pays the full baseline once (a cache write costs more than a read). With a 45k baseline this matters much less.
4. **Model per job.** Research subagents and browser checks do not need the top model. Running them on Sonnet (`model: "sonnet"` on Agent) saves limit; the writing stays on Opus. Owner to decide.
5. **PROGRESS.md is 770 KB.** It is not auto-loaded, so it is safe, but each grep still returns noise from old entries. Optional: move entries older than 2026-12-01 to `PROGRESS-archive.md`.
6. `.claude/tools/` (5 MB of finished build scripts) is never loaded. No token cost. Keep as history.

## 4. Who can change what

- **I can do (local files):** remove the duplicate local `mangools` server from the project config; move the 9 `seo-*` skills and 8 `seo-*` agents to `~/.claude/_archive/` (reversible); disable the `openseo` plugin in `~/.claude/settings.json`; add the browser-check and Sonnet rules to CLAUDE.md; archive old PROGRESS entries.
- **Only you can do (claude.ai account):** claude.ai > Settings > Connectors: turn off Firecrawl, OpenSEO, Ubersuggest, RankParse, Claude Docs (and the Mangools connector if we keep the local one). claude.ai > Settings > Skills: turn off the unused synced skills. You can turn any of them back on in one click when a task needs it.

## 5. All instruction files (read and tell me what to update)

Auto-loaded every session:
- `CLAUDE.md` (7.8 KB) — project rules
- `~/.claude/projects/.../memory/MEMORY.md` (3.4 KB) — memory index
- `~/.claude/settings.json` — plugins on/off
- `~/.claude.json` (project section) — local MCP servers: `mangools`, `keywords-everywhere`; global: `serper`

Loaded when the task needs them:
- `.claude/OWNER-PROFILE.md` (12 KB)
- `.claude/PERFECT-TOUR.md` (21 KB)
- `.claude/PERFECT-DAY-TRIP.md` (16 KB)
- `.claude/PERFECT-HUB.md` (4 KB)
- `.claude/skills/morocco-seo-content/SKILL.md` (15 KB)
- `.claude/skills/morocco-seo-content/references/part1-prepare.md` (9 KB)
- `.claude/skills/morocco-seo-content/references/part2-write.md` (15 KB)
- `.claude/skills/morocco-seo-content/references/part3-revise.md` (7.5 KB)
- `.claude/tools/tour-build/README.md`
- `.claude/launch.json` — preview server

Memory files (`C:\Users\hay info\.claude\projects\C--Users-hay-info-Downloads-my-business-moroccotourshub\memory\`), loaded on recall:
tour-playbook, day-trip-blueprint, day-trip-key-facts, tour-key-facts, highlights-and-more, selling-tone-top-of-page, tour-costs-and-map-rules, tour-research-first, think-twice-alternatives, keep-original-routes, unique-hero-photos, merzouga-activities-crosslink, no-mobile-scrollbars, no-mobile-text-walls, no-long-paragraphs-desktop, finished-pages-status, next-task-tours-from-city-pages (largest, 4.2 KB), keyword-planner-manual, content-writing-means-every-word, itinerary-day-meta-distance-overnight-only, tour-writing-voice-and-competitor-check, deep-keyword-research-before-writing, faq-heading-says-faq, one-block-per-turn, short-sentences.

Reference only (grep, never read whole):
- `.claude/PROGRESS.md` (770 KB) — history log
- `.claude/research/` (1.3 MB) — research notes per page
- `.claude/tools/` (5 MB) — build scripts and map tools

User-level extras (candidates to archive):
- `C:\Users\hay info\.claude\skills\seo-*` (9 folders)
- `C:\Users\hay info\.claude\agents\seo-*.md` (8 files)
