# Blog posts (only what differs from SKILL.md)

Updated 2026-12-25, approved by the owner. **Model post:** `blog/best-things-to-do-in-merzouga.html`. Which posts, in what order, and which wait for a merge: `.claude/research/blog-audit-2026-12-25.md`.

**Job:** answer one "want to know" search better than page one does, then send the reader to the best-fit tour or hub. Inform first, never push. One query = one post.

**Before writing**
- Confirm that guides rank for the query, not tour listings.
- Read the old post and the hub or tour pages on the same subject. The post must not repeat them: link to them.
- List what only we can say. If the list is empty, tell the owner instead of writing.

## Quality minimum
A post is not ready without all of these:
1. The answer to the title in the first 2-4 lines.
2. Real numbers wherever the reader needs them: hours, km, costs in MAD or EUR, temperatures, months. A budget post without prices is a failed post.
3. At least 3 things only a local agency would know: a real departure time, where the road is slow, a market day, what we tell our guests.
4. One honest part: who should skip it, or what goes wrong, each with what to do instead.
5. One clear next step to the best-fit tour or hub.
6. Something page one does not have. Name it in the brief.

No word-count target. The post ends when the question is answered.

## Structure (adapt to the question)
1. h1 with the keyword or the question. Published and updated dates, "Morocco Tours Hub team" as author unless the owner gives a real person.
2. Intro: the answer first, then one line that shows why we know it: a detail from our own work on this subject, different in every post. Not "We are a local agency and we..." (already in 8 of 13 posts, 2026-12-26). 40-100 words.
3. Table of contents on long posts only.
4. h2s from real questions or search phrases. The first lines under each h2 answer it. Paragraphs of 2-3 sentences.
5. A table where the reader compares or chooses (options, months, costs). A photo where it shows something the text describes.
6. FAQ: 4-5 real questions the body does not already answer. Heading contains "FAQ". It is there for readers: Google stopped showing FAQ results in May 2026.
7. Closing banner with one call to action, and 2-3 related posts.

## Voice for guides
All voice rules of SKILL.md apply. In a guide we talk like a local friend who does this road every week: "we" for what we do, "you" for the reader. Give the advice, then the reason. No scene-setting before the answer.

- Good: "Leave your bed about 45 minutes before sunrise and take the nearest high ridge. Walk on the crest, where the sand is firmer."
- Bad: "Essaouira is Morocco's laid-back Atlantic gem, a fortified port town with a strong artistic and musical spirit."

The bad line fits a hundred websites and helps nobody choose. Also cut: "Final Thoughts" sections, "a superb choice", "something for everyone", "Here's everything you need to know". The examples show the tone. Never reuse them in a post.

## GEO: being quoted by AI answers
Google says its AI results need no special files, markup or writing style. The work is content that is clear, original and easy to check.
- Each section makes sense read alone: name the place ("Merzouga is 560 km from Marrakech"), not "it" or "there".
- State facts plainly with number, unit and date or season ("In December, sunset is about 17:15").
- Our own knowledge is marked as ours ("On our tours we leave at 07:30").
- One official or trusted source for each claim that can change: visas, fees, weather, law, currency. Link it.
- The same fact has the same value on every page of the site. If two pages disagree, fix or report it.
- Do not do: `llms.txt`, question-stuffed headings, text cut into tiny pieces, hidden summaries, invented statistics or quotes.

## Facts with special care
- Drive times and tour facts: take them from our finished tour pages first.
- **Tipping (owner's exception, 2026-12-25):** `blog/tipping-in-morocco.html` may give normal local amounts (cafés, restaurants, porters, parking). For our own guides and drivers it stays "tips are up to you", without a figure. Every other page: no tipping amounts.
- Health, safety, visa: official source, no promises.
- The six named reviews on the site are placeholders. Never quote them.

## Links
Up to the pillar (tour or hub), sideways to 2-3 sibling posts, and down from the pillar to the best posts. Before linking to a post, check that it is not on the merge list. Links in the text are terracotta without underline (owner, 2026-12-25): `styles.css` does it for every post, so add no link class.

**Schema:** `BlogPosting` + `BreadcrumbList`, plus `FAQPage` when the FAQ is visible (valid, but no longer earns a Google display).

**Refresh:** keep the URL. Change the modified date only when facts or advice really changed.

**Merges:** none before the owner has shown Search Console clicks and said yes. A post that gets clicks stays. Every merged URL needs a 301 at deploy, its useful facts moved, its inbound links changed and its sitemap line removed.

**Build:** static HTML in `blog/`. Copy the head, schema and layout of the model post, never its sentences or photos. Read a post with `python .claude/tools/show.py blog/FILE.html`. No markdown or frontmatter. Do not run the `blog-*` or `seo-*` plugins.
