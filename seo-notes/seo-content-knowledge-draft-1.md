> **ARCHIVED 2026-12-05. Do not read for new work.** The `morocco-seo-content` skill, `OWNER-PROFILE.md` section 4 and the blueprints supersede this file. Known stale lines: image weight (now hero 200 KB, others 150 KB), FAQ rich results (retired 2026-05-07), the "rule-file edits needed" list (done).

# SEO, GEO and content writing: first-draft knowledge list

Raw extraction from the owner's learning folder. Nothing is filtered for fit yet. Section 17 flags what conflicts with current project rules. This is the input for the skill, not the skill.

Source tags: [P] SEO prompts · [BG] blogging guidelines · [HC] hostinger/claude/github/vercel notes · [CW] Claude WordPress Prompt Pack · [FT] Using Claude and Free Tools for SEO · [GEO] Claude AI SEO and GEO Playbook · [CT] Competitor Traffic Strategy · [WF] Claude Code SEO Workflow review · [48] 48-Hour Ranking Framework · [7S] 7 strategies for AI crawlers · [TS] Tool stack and GitHub repos · [TG] Tools and GitHub skills · [BW] Blog workflow Claude/Git/Vercel · [MA] Morocco agency digital strategy · [WH] WordPress/Hostinger/Claude Code · [UK] Ultimate Keyword and SEO Prompt Collection · [HCC] How to Code with Claude · [IMG] Moz "7 tips" infographic

---

## 1. Choosing and assessing topics
- Pick something competitors missed; topics you already rank for; update your most popular posts with new data [BG].
- Topic sources: AnswerThePublic, Reddit, Facebook groups, Slack [BG].
- Change the format of existing topics: "How I went from X to Y in Z days", "Stop believing these 7 myths", "Best ... for ...", "Where [industry] is going in 2026", "X vs Y, which is better for Z?" [BG].
- Assess a topic: DR and authority of the top-ranking pages; do they match the search intent; is my site in a similar DR range or higher [BG].
- Winnable fights: avoid broad, highly competitive terms; target low-difficulty long-tail tied to a buying decision (alternatives, comparisons, reviews, hyper-specific niche problems) [48].
- Never trust a keyword-difficulty score blindly: check the real DR of page-one sites; DR 10-30 in top slots = vulnerability [48].
- Analyse keywords by: search volume, traffic potential, difficulty, business potential, search intent [HC].
- Find "golden nugget" keywords: high volume, high commercial value (CPC), low organic competition [GEO].
- Check the trend in Google Trends before committing to a long-tail topic [HC].

## 2. Search intent
- Informational ("how to", "what is", where, why), commercial ("best", review, "vs", price), transactional ("buy", discount, price), navigational (brand names) [BG].
- Content types: blog post, landing page, product page, category page. Identify content type, format and angle. Address what people expect to see [BG].
- Check intent by typing the keyword in Google; if two keywords give the exact same results, they share intent [BG].
- Build one page per intent or service, not one per keyword variant; near-duplicates risk being treated as thin or doorway content [WF].
- Group keywords by intent before building pages (e.g. emergency, service, problem, local) [WF].
- Your page must match the search intent first, otherwise it won't rank [BG].
- Claude identifies search intent and writes the pages (owner decision 2026-12-03; the [BG] "do not use AI" line is removed). Method: read the real top-5 results (titles, snippets, headings) and derive intent and content gaps from them [FT].
- Put yourself in the searcher's shoes; consider people who know nothing about your service and treat them like children [BG, HC].

## 3. Keyword research methods
- Start with 2-3 seed keywords; brainstorm like the reader; turn keywords into questions [BG].
- Google Keyword Planner: set the location to the target audience's country [BG]. Free through a Google Ads account but only broad ranges without ad spend [FT].
- Free sources: Google Autocomplete, People Also Ask, Related searches, Reddit, Quora, AnswerThePublic, Ubersuggest, Bing, Google Trends, Google Scholar, Amazon books, Answer Socrates [BG, 7S].
- Competitor keywords: read the top pages' keywords (use a VPN to search from the target country); extract from competitor sitemap (domain/sitemap_index.xml or /sitemap.xml) [BG].
- Expand each seed: long-tail, question keywords (who/what/when/where/why/how), phrases of 2+ words, other forms of the same keyword, modifiers (what, when, top, best, current year) [BG].
- Build a keyword map: find patterns and correlation between the collected keywords [BG].
- Semrush flow: Keyword Magic Tool > add difficulty and volume constraints > check intent > pick a keyword and see ideas and questions > check DR of top pages > Keyword Gap (your domain vs top domains) > Keyword Strategy Builder to cluster > "create brief" [BG].
- Ahrefs flow: Keyword Explorer > "All keyword ideas" with include filter > list the promising ones > traffic share by domain > Content Gap > Content Explorer (intitle search, filter by referring domains and traffic, "details" then "keywords") [BG].
- Travel keyword sources (free): Google Autocomplete + PAA; booking-site filters on TripAdvisor/Viator Morocco pages (small-group tours, skip-the-line, private day trips) are high-volume phrases; Reddit r/Morocco, r/travel and the TripAdvisor Morocco forum for the exact phrases travellers use (e.g. "How do I avoid getting scammed by taxis in Fes?") [HC].
- Target "zero volume" long-tail: people ask chatbots complex conversational questions; do not skip a variation because the tool says zero volume. Example shift: "best hiking shoes for women" > "best hiking shoes for women hiking through Patagonia". Use Answer Socrates to export questions grouped by how/what/are; write a thorough post per standalone query [7S].
- Convert traditional keywords into natural-language questions for GEO [CT].
- Free route: GSC + Keyword Planner + Claude intent analysis + Autocomplete/PAA [FT].
- Export GSC queries (last 3 months) and find "quick win" keywords at positions 11-20 with high impressions; rewrite titles and headings for those pages [FT].
- AI numbers are not real: Claude does not know exact volume, KD or competitor backlinks without a data feed [FT]. Validate AI-suggested keywords with Keyword Planner and Search Console [WF].
- Tool estimates can differ from real traffic by 20-50%; reliable for trends only; GSC is ground truth for your own site [FT].

## 4. Competitor analysis
- Read 2-3 top posts on the topic; note what works and what you can do better; find commonalities across top pages; check whether top pages repeat the same points [BG].
- Look at: topics all cover, writing style, target audience, keywords used, subheading structure [HC].
- Ask the chatbot for competitor weaknesses and how to beat them; do a SWOT on competitors [BG].
- Look at expert marketers' structures (Ahrefs etc.) when outlining [HC].
- Do not copy: rebuild superior, personalised versions of competitor pages [CT]. "Write like your competitors, copy the best things they did" [BG] (see conflicts, section 17).
- Treat AI competitor analysis as hypotheses to verify with real tools [WF].
- Reverse-engineer top competitor pages (up to 4 competitors): best service pages, posts, keywords, backlinks [CT].
- Keyword gap: queries competitors rank for and you do not; add to new pages or weave into existing content [CT].
- Backlink gap: sites linking to several rivals but not you [CT, FT].
- Citation hunt: search exact-match competitor phone number to find every directory; copy listings with identical NAP [CT].
- Gap-analysis prompt: "Analyze this #1 ranking article for [keyword]: its structure, semantic entities and depth. Identify 5 subtopics or user questions it fails to answer and draft an outline for a superior article." [FT]
- Heading-outline prompt: "Here is the heading outline of the #1 result for [keyword]. Analyze depth and flow, then outline a better article that covers everything and adds 3 unique angles." [FT]
- Detailed SEO Extension copies a page's H1-H6, meta description and schema; HARPA AI extracts article/video text [FT].
- Competitor analysis covers on-page only; DA, backlinks and technical SEO also drive rankings (disclaimer to keep) [P].

## 5. Outline and structure
- Headings from Google "People also ask/search for"; subheadings via Perplexity; H2s come as answers to people's questions [BG, HC].
- Identify the one problem the post solves; group keywords with the chat; identify pages to link to [BG].
- Check the AI Overview when outlining [HC].
- Outline template [P]: H1 with primary keyword (or the question); intro 150-200 words with hook and keyword; H2/H3 sections with bullets, "insert image here", "insert table here", word count per section; FAQ section (H2 + H3 questions, brief keyword answers); conclusion 100-150 words with CTA and keyword; if input is a question, put it in the title and related questions in headers like PAA.
- Outline-generator steps [P]: gather keyword + post type (infer if missing) > audience details (demographics, expertise, intent, pain points, format preferences) > keyword strategy (primary, secondary/synonyms/long-tail, placement) > outline > YMYL check > markdown output.
- YMYL: classify the topic; if YMYL add author credentials, reputable sources, disclaimers, accuracy and clear guidance [P].
- Headline types: how to achieve an outcome, "7 ways", "5 easy ways", "reasons you are not achieving X" [BG].
- Topic cluster: pillar page (major service page, e.g. Marrakech desert tours) + 5-6 supporting blog posts (what to pack for Sahara, Agafay vs Merzouga, what to expect at a luxury camp), every post links back to the tour page [HC]. Create complementary articles within the same topic [HC]. One pillar guide plus supporting posts optimised for natural-language questions [GEO].
- Frame content and titles to make others want to know about it [BG].
- Include content depth: "build more pages around that topic" [BG].

## 6. Writing rules (voice and style)
- Intro: write it last; AIDA and PAS hooks; address the issue, show empathy ("We've all been there"), promise value ("In this post you'll discover"), concise, end with a transition to the body [BG].
- Body: short paragraphs (3-4 lines in [BG]; 2-3 sentences in [HC]); bullets/numbered lists; bold key ideas sparingly; image, chart or quote every ~300 words; subheading every 200-300 words; begin paragraphs with commonly asked questions; end a paragraph with a link to the next; mention other blogs where useful [BG, HC].
- Conclusion: summarise, CTA (related tours/posts), invite to subscribe or share [BG].
- Simple and clear, no formality or academic jargon, "write as you speak"; transitional words for flow [BG, P].
- Blog posts neutral, do not try to convince; tour pages show proof [BG].
- Show experience (you tried it), expertise, authority, honesty; cite sources ("according to the study...") [P, BG].
- Be specific and show added value, not a general idea [BG, P].
- BLUF: put the short answer first; e.g. the 3 ways from Fes to Chefchaouen in the first 4 lines; answer a question in the very beginning, then support with context [HC].
- When writing a subheading, answer its question immediately, concisely [HC].
- Make every section self-contained and meaningful alone (helps AEO); one idea per short sentence; active voice [HC].
- Sensory writing: "scent of fresh mint and cumin fills the air as you navigate the labyrinth of Marrakech's souks" rather than "the souks are beautiful" [HC].
- Deictic anchoring: put the reader in the scene ("As your camel crests the final ridge of Erg Chebbi...") [HC].
- Counter-intuitive advice ("skip overrated X, go to hidden gem Y"); hyper-specific realism ("carry at least 300 dirhams in small notes; ATMs run out Sunday evenings"); "secret angle" phrases (where locals eat, the viewpoint tourists always miss) to raise dwell time [HC].
- Things generic writers don't know: exact Grand Taxi seat price, tipping customs, etiquette in mosques and Berber villages [HC].
- Use easy, comprehensible language; cover the topic better than anybody [HC].
- Label new concepts and tie them to your brand so algorithms associate them with you [HC].
- Encourage readers to comment and share [BG].
- Feed Claude the owner’s own material (transcripts, route facts, research files) so original expertise is in the text [GEO]. (The source’s "do not write from scratch" is dropped: Claude writes everything.)
- Vibewriting prompts [HC]: (1) "Interview me for an article about [topic]. Ask one question at a time like an experienced journalist. Challenge vague answers, ask for examples, keep digging... then turn the conversation into a polished article preserving my voice." (2) "I want to vibewrite a blog post about [topic]. Here's my idea... materials... type of article I'm after [link]. Start with the abstract and outline." (3) "Treat this chat as a living draft. Integrate new material, remove repetition, improve structure, point out gaps or contradictions without rewriting my ideas." (4) "Search my documentation for everything related to [topic]... draft an article that builds on existing knowledge instead of inventing new content."
- Moz 7 tips for AI content [IMG]: 1 create a training document to feed as an example; 2 provide context on goal and what the example achieves; 3 create a project (Gem/GPT) with writing guidelines and guardrails to avoid; 4 add a document of core offerings and their value so it can mention them naturally; 5 write in small sections; 6 personalise with storytelling and expert-led insight; 7 give feedback on the difference between your final version and its output and ask it to learn for future iterations.
- Brand-voice file: 2-3 real published examples, banned phrases list, sample paragraphs [HC, TG, BW].
- AI anti-slop copy rules [CW]: write like a person; no em dashes; avoid "unlock", "elevate", "seamless", "in today's fast-paced world", "it's not just X, it's Y"; short concrete specific sentences; no lorem ipsum.
- [HCC] never use placeholder text like "Lorem Ipsum" or "Beautiful day in the city"; write itineraries with precise geographic paths.
- Human-sounding workflow: AI draft > 15 minutes of human polish (story, proprietary data, chart, analogy) > AI polish for flow and grammar keeping your voice [FT].
- Tools: Hemingway, Grammarly, QuillBot (the source says not to use a chatbot to correct; dropped, Claude proofreads), word counter, read aloud, LanguageTool, Vale linting with banned words, Copyscape for originality [BG, TG, TS]. Humanizer repo and "No AI slop" skill listed [HCC, HC].

## 7. The full blog-writing prompt set (kept as templates) [P, UK, BG]
1. Main keywords: list top main keywords for [niche].
2. Seed keywords: table of 50 entries for [keyword] with search volume, difficulty, CPC, possible post topics.
3. Target keyword: at least 10 FAQs, 5-10 core keywords, 10-15 secondary/long-tail, top 20 related products (names, links, descriptions).
4. Blog content creator: structure (hook intro, body with FAQs and secondary keywords woven in, tables where useful, conclusion with CTA); style (natural casual tone, simple vocabulary, bold/italics/bullets/short paragraphs, conversational "you" and "I", vivid descriptions, subtle humour, anecdotes, authoritative yet approachable, varied sentence length "perplexity and burstiness", smooth transitions); SEO (keywords natural, keywords in headings, meta description ~155 chars with main keyword); E-E-A-T (experience, expertise, authority via credible sources/expert quotes, honest and transparent); content variety (image placement notes, tables); post type; audience, length, originality; information block (main keyword, FAQs, secondary keywords, products). The sample in [P] is already filled for "Morocco student tours". Its "GQ aesthetic" and "not AI-detectable" lines are noted in section 17.
5. Competitor Content Analysis Generator [P]: overview of the post, reasons for ranking (depth, keyword use, engagement, on-page elements), content gaps, unique-value opportunities, recommendations, on-page-only disclaimer.
6. Content Outline Generator [P] (see section 5).
7. Image Prompt Generator [P]: 3 distinct 16:9 prompts for the blog content, each with SEO file name (hyphens) and alt tag, varied sections, suggest image types.
8. Meta Description Generator [P]: 3 options, 140-150 characters, primary keyword, CTA ("Learn more", "Discover", "Find out how", "Get started"), unique angles, no clickbait.
9. Title Tag Generator [P]: 5 options, 50-60 characters, primary keyword, action verbs/numbers/questions, unique angles.
10. FAQ Generator [P]: 5 Q&As with keyword-natural answers in Markdown plus FAQPage JSON-LD.
11. Perplexity keyword chain [BG]: main keywords > long-tail > NLP-optimised/conversational > most asked questions > semantic keywords; then paste the whole conversation with: "organise into a detailed CSV with every keyword, category, volume, CPC, competition preserved, nothing omitted incl. conversational queries without volume, ready for Google Sheets."
12. Informational/commercial/transactional query generator (RentalStack example) [BG]: product description in, keyword research reasoning in tags, then lists per intent; mix short-tail (3-4 words) and long-tail (5+); include lesser-known niche queries; output unformatted lists.
13. Title prompt [BG]: "based on the competing titles found, craft 5 unique high-impact SEO-optimised titles for [topic], each tackling a different angle."
14. Ask the chatbot to find ambiguity or confusion in the article: the answers become FAQs [BG].

## 8. On-page SEO rules
- Primary keyword in: title, H1 (near the beginning), first sentence/first 100 words, URL, meta description, at least 2 H2s, image alt text, conclusion; spread across body naturally [BG, HC]. [BG] also says "repeat the main keyword as much as possible" and "condense more keywords at the bottom"; [HC] warns keyword stuffing is penalised (see section 17).
- Title tag under 60 characters, keyword at the front [HC, P].
- Meta description under 160 characters (140-155 in [P]), catchy, forces a click [HC].
- URL: short, descriptive, keyword-matching slug [BG, HC].
- Headings sequential: H1, H2, H3, H4, no skipped levels; one H1 [7S]. Validate with markdownlint [FT].
- Internal links to and from pages; "about 20" internal links in [BG]; at least 3 internal and 3 external links per post [HC]; give the chat the sitemap + outline to suggest link targets [BG]; orphan pages = no internal links; Ahrefs site-audit "internal link opportunities"; link pages with high-quality backlinks to other pages [BG].
- External links to authoritative sources for points needing explanation; official sources for visa/park rules (Moroccan Ministry of Tourism) [BG, HC].
- Programmatic internal linking: day trips/excursions link to larger multi-day tour pages [HCC]; every cluster post links to the pillar [HC].
- Previous/next posts at the end; blog posts at the bottom of key pages [BG, HC].
- Featured-snippet optimisation: 2-sentence direct definition paragraphs for FAQs ("What is the best time to visit the Sahara? ... October to May..."), BLUF, lists/tables; 4-5 FAQs at the bottom of booking pages (suitable for children? cancellation policy?) [HC].
- Every post ends with a clear bold invitation to book, tied to the topic (e.g. private Essaouira day trip CTA) [HC].
- Semantic SEO / entities: expert Sahara content should naturally include dunes, camels, Erg Chebbi, Zagora, camp, Berber, sunset, 4x4, scarf/turbans, starlit sky; missing related terms = looks shallow or AI-made [HC].
- Colour-coded callout boxes for safety warnings and local insider tips [HC].
- Layout notes: content in the middle with a table of contents on one side and related posts on the other; infographics/diagrams, original images, videos on tours; author box at the bottom with what makes you worth reading [HC].
- Napkin (and similar) to turn text walls into visuals; DALL-E for images [BG, HC].
- Always include an image under each H2 description [HC]; image roughly every 300 words [BG].
- Add schema once the post is finished; generate schema for everything [HC].
- Optimise the snippet by studying competitors' snippets; add annotations [BG].

## 9. Images and image SEO
- Rename files before upload, hyphens, descriptive (handmade-ceramic-coffee-mug.jpg); alt text describes the image naturally with target phrases, never IMG_4829 or image1.jpg [BG, HC, P].
- Example alt texts: "Group tour exploring the kasbah of Ait Benhaddou in Morocco", "Guided camel trek at sunset in Merzouga dunes, Morocco", "Comfortable air-conditioned 4x4 tour vehicle parked near Erg Chebbi dunes Morocco" [HC].
- Always give width and height attributes [BG]; 1200x675 size in [BG]; WebP, under about 400 KB, longest edge 1600px [CW]; compress with ShortPixel, Kraken, TinyPNG, Squoosh, ImageMagick/cwebp/Sharp [BG, HC, TG, TS].
- srcset for responsive scaling, lazy loading, WebP/AVIF [HCC].
- Original, real photos of real guides, vehicles, tourists; avoid generic stock [HC, HCC].
- Image alt text generation is a good sub-agent job and helps accessibility and image search [WF].
- Pexels/Unsplash free (check licences) [TG].

## 10. Schema and structured data
- Add JSON-LD in page templates; types named: Professional Service, Local Business, Course, Event, Offer [7S]; Trip/Product for tours, FAQPage, Article, BreadcrumbList, LocalBusiness, Review [HCC, WF, P].
- Embedding reviews in tour schema can show gold stars; claimed up to 30% more clicks [HC].
- The [HCC] rule includes price and priceCurrency "MAD" in schema (conflicts with project rule, section 17).
- Validate with Google Rich Results Test and Schema.org validator; AI-generated markup is often subtly wrong [7S, WF, TG].
- Use ChatGPT Search/Perplexity to analyse a page and generate JSON-LD [7S].
- Locational URL hierarchy example /tours/marrakesh/agafay-desert-sunset [HCC].

## 11. Technical SEO and site foundations
- robots.txt (check domain.com/robots.txt allows AI crawlers), XML sitemap, canonical tags, Open Graph tags, JSON-LD in layout, built into the template once not per post [WF, BW, HC].
- Submit sitemap in Google Search Console and Bing Webmaster Tools; request indexing on every new article; IndexNow/Indexing API script [7S, TS, BW].
- Bing matters: GPT Search relies heavily on Bing's index [7S].
- Page speed: PageSpeed Insights, GTmetrix, Pingdom; feed real errors to Claude, test mobile first, work in a branch, re-run to confirm; page speed is a modest ranking factor but helps conversions; slow pages make AI crawlers abandon [WF, 7S, BG].
- Mobile-friendly test; responsive; fix broken internal/external links; monthly site audit (Ahrefs, Screaming Frog free to 500 URLs) [BG, HC].
- Above-the-fold: a visible conversion offer or booking link on landing [7S].
- Ask Claude to find technical SEO issues after building, and to search the web for competitor gaps and demand before building [HC].
- Test the site for AI agents: run workflows (submit a form) through agent tools and read the logs for blockers [7S].
- Hosting: static site on GitHub + Vercel = $0, fast, no database; WordPress alternative paid and heavier [HC]. Launch checklist on publishing: tags, meta description, alt text, internal/external links, categories, responsive check, load time, broken links, sitemap update [BG].
- Keep a core rules file inside Claude so rules aren't repeated each prompt [HC].

## 12. GEO / AEO (AI search)
- SEO is the foundation of AEO; AI models are not ranking factors, what you publish is [HC].
- Top brands are not always mentioned across AI models; Google AI Overview values YouTube heavily; Perplexity mostly cites pages already ranking on Google; YouTube is a solid cited source [HC].
- AI breaks a prompt into related sub-queries, runs deep research, then synthesises [HC].
- YouTube tactics: keyword in the title, description a real summary with the keyword in the first lines, say the keyword in the video, match the format already ranking [HC, 48].
- Get brand mentioned on Reddit, Quora, niche forums, YouTube, LinkedIn [HC]; SXO: exist across many platforms; auto cross-post new articles to LinkedIn, Reddit, Facebook, Instagram, Pinterest via Make with a brand-tone GPT and generated visuals; HeyGen avatars for video if camera-shy [7S].
- Parasite multiplier: publish the page on your site + embed an original YouTube video + a natively rewritten LinkedIn Pulse article on the company page [48].
- Information gain is the filter: unique studies, proprietary first-party data, client screenshots, original expert interviews [48, FT].
- Structure for scrapers: about 5-bullet Key Takeaways box at the top, comparison tables, verified author profiles (headshot, title, social links) [48].
- GEO workflow [CT]: turn keywords into natural-language questions, query ChatGPT/Claude/Perplexity/Gemini in several tabs, study which sources they cite, claim profiles on those sites.
- GEO audit prompt (Prompt 4 in [GEO]): red/amber/green scorecard (technical, on-page, branded vs non-branded mix, AI mention frequency); test who is named instead of you for "best [service] in [location]"; Top 10 Fixes with plain-English why and fix.
- Check if traffic is over-indexed on branded search [GEO].
- Embed interactive mini-tools (calculators, wizards) instead of PDF lead magnets [7S].
- Be sceptical of Google's official advice; leaks suggest page-one factors differ from public guidance [7S].
- Repos named: claude-seo, claude-blog (AgriciDaniel), yoyothesheep/claude-skills (SEO/AEO), OpenSEO (every-app/open-seo) [HCC, TG, TS].

## 13. Conversion, CTAs and trust (content-adjacent)
- CTA congruence: bottom-funnel pages get action CTAs ("Book a call"), top-funnel guides get an educational lead magnet [48].
- 5-CTA framework: floating header ribbon, sticky sidebar widget, inline link at 15-20% down, inline link at 30-50% down, closing offer [48].
- Buyer Question Gap audit, "Big Five" worries: cost/pricing, problems/pitfalls (and who it's NOT for), risk (guarantees, cancellation, security), comparisons, alternatives; output as a ranked table [GEO]. Claim: 95% of owners think their site answers everything, 80% of consumers disagree [GEO].
- April Dunford positioning prompt: scan site, extract what/who/products/proof, flag gaps a first-time visitor can't find (pricing, timelines, alternatives), list the questions the owner must answer [GEO].
- Trust: reviews with real names/countries, TripAdvisor + Google badges below testimonials, video testimonials, trust icons, licence, free cancellation, payment icons [HC].
- Homepage structure and tour card contents (days/nights, stars, reviews, route, short description), "why choose us", "what sets us apart", custom-tour CTA, FAQ snippet, newsletter, WhatsApp float, language/currency switch [HC]. Maps even on excursions; own map [HC].
- Tourism content rules from [HCC]: day-by-day accordions with bold milestones; clear "Included / Not included" tables with distinct icons; cancellation policy prominent; Moroccan terms (riad, kasbah, medina) used accurately.

## 14. Off-page, local and distribution
- Google Business Profile as a Service-Area Business: hide private address, service area Morocco or entry points (Marrakech, Casablanca, Tangier, Fes), categories Tour Operator / Sightseeing Tour Agency / Travel Agency, descriptions in English, collect 5-star reviews from foreign accounts before they fly home [MA, CT]. Reviews: volume, recency, replies; photos, posts, consistent details [WF].
- Platforms: Viator, GetYourGuide, TourRadar, TripAdvisor (free listing under Things to Do as backlink and review anchor); register 2 top itineraries first [MA]. Local directories, Moroccan tourism associations [HC].
- NAP consistency across all citations [CT].
- Partner with bloggers/influencers (free or discounted trips for honest review + backlink) [HC, BG].
- Link building: relevance and value exchange; HARO answers short and precise; broken-link outreach; competitor-linker outreach; Wikipedia links; guest posts (search intitle:"write for us" traveling to Morocco); find gaps on other sites and offer a post; outreach email = why you're emailing (the gap you noticed) + added value; pitches under 100 words personalised; never fully automate sending; avoid link networks/PBNs [BG, FT].
- Backlinking is slow, do it last [CT].
- Measurement: Search Console, GA4, call/lead tracking [WF]. Update "sleeper content" that used to rank and still has backlinks; refresh popular posts with new data [BG].
- Suggested priority order [CT]: GBP categories > keyword gap into pages > rebuild competitor top pages better > citations > AI-visibility workflow > backlinks last.

## 15. Workflow, process and tooling
- Free data loop: GSC + Keyword Planner > competitor headings > Claude gap analysis [FT]. Weekly rhythm: Mon about 20 terms; Tue top 3 competitors' outlines; Wed turn data into prompts; Thu generate outlines/content [FT].
- Claude Project set-up: business profile, brand voice file, entity record (official name, founders, locations, socials), last GSC export, URL list from sitemap; connect live data via MCP (Composio for GA/GSC, DataForSEO, Firecrawl) [HC, GEO].
- Project instructions prompt: SEO + GEO advisor; real numbers only; rank fixes by financial payoff vs effort; read live pages first; explain jargon; build topical authority [GEO].
- Content strategy prompt: N posts per week; money-page optimisation + pillar clusters; 30-day plan by difficulty vs value matrix; a 14-week schedule in the video [GEO].
- Dashboard prompt: single-page HTML with GSC/GA clicks, top 10 queries, top pages, week-over-week trend, 30-day plan progress, weekly action items [GEO].
- Claude Code blog workflow: write MD/MDX on a branch, PR via gh, Vercel preview, human merge = approval gate; branch protection on main; CLAUDE.md with frontmatter format and rules; brand-voice.md; API keys in env only [BW].
- AI content method: give top pages and ask it to learn; guide with outline and sources; structure first then section by section; add your experience; ask it to supply resources; before generating, provide the data to rely on; use AI for featured snippets and FAQ discovery [BG].
- Tools: claude-blog (/blog write, brief, seo-check, rewrite, strategy, outline, schema; research/writer/SEO/editor agents; fact-check, cannibalization), hedgehog-core copy quality gate, blogging-with-langchain fact-check loop, storehausai/blog-engine, DataForSEO MCP (cheapest start), Semrush/SE Ranking/Ahrefs MCP (pick one), Surfer/Clearscope/NeuronWriter, Firecrawl, pytrends, Mermaid CLI, Vale, GitHub Actions + IndexNow, WordPress MCP plugins draft-only [TS, TG].
- Human gate checklist: expert quote, original example, fact check; statistics are where AI drafts go wrong [TG].
- Sub-agents in parallel for alt text, competitor analysis, content opportunities [WF].
- Prompt engineering: context + task + format/constraints; examples; action verbs; length/format; reference sources; permission to say "I don't know"; chain tasks (outline first); persona; objective bounds not vague modifiers; don't overload one prompt; iterate [HC].
- Token saving: rewrite a prompt rather than correcting; fresh chat every about 20 messages; /clear between tasks; /compact; plan mode; @file line references [HC].
- Skills named for later: skill-creator, superpowers, frontend-design, ui-ux-pro-max, last30days, caveman, humanizer, OpenSEO, Playwright CLI, Apify MCP [HCC, HC].
- Skills "to build yourself" list [HCC]: tour page writer; brand voice + Morocco content rules (spelling Chefchaouen, Merzouga); multilingual EN/FR/ES/AR with hreflang and RTL; booking flow + WhatsApp; trust/conversion; performance/accessibility; legal pages; listings and off-site SEO. Put 2-3 finished pages inside the skill as examples.
- 48-hour mindset: ship optimised content fast, collect indexing feedback, iterate; audit results via VPN + incognito [48].
- Content types to add for authority: destination guides, blog articles, email/WhatsApp templates, GBP/TripAdvisor/GetYourGuide copy [HCC].
- Marketing advice: narrative listicles to earn newsletter sign-ups and brand memory [HC].
- Site inspiration list noted by owner: discover merzouga, tourtomorocco, tours to morocco, marrakech tour company, marrakech desert trips, merzougaway.com [HC].

## 16. Items in the sources that are not SEO/content (parked)
WordPress/Elementor build prompts [CW], WordPress vs Hostinger and custom themes [WH], Hostinger > GitHub > Vercel migration, DNS records [HC], Claude setup and tool installs [HCC], Stripe availability in Morocco and payment gateways [HCC, WH]. Not extracted further because the site is already a static build.

## 17. Conflicts and risks against current project rules (decide before the skill)
1. **No price anywhere** (CLAUDE.md) vs [HCC] schema with price/MAD and [HC] tour cards with "from XX" price. Recent commit "Add researched From prices to 121 service pages" suggests this may have changed; confirm with the owner.
2. **Keyword repetition** ("repeat as much as possible", "condense more at the bottom") [BG, P] vs the keyword-stuffing warning [HC, UK] and the owner rule "copy follows the traveller's worries". Recommend natural placement only.
3. **"Not AI-detectable", "GQ aesthetic", "simple and boring English", use "I"** in the blog prompt [P, UK] conflict with the owner's brand voice and the "no AI slop" rules [CW].
4. **"Write like your competitors / imitate"** [BG] conflicts with the owner rule "research first, no copies" and [CT] "do not copy".
5. **Paragraph length** (3-4 lines [BG], 2-3 sentences [HC]) vs owner rules for short phone paragraphs.
6. **Templates already decided**: tour and day-trip pages have fixed blueprints (.claude/PERFECT-TOUR.md, PERFECT-DAY-TRIP.md), so tour-writer, homepage and card advice from [HC, HCC] is mostly already covered.
7. **Platform advice** (WordPress, WooCommerce, Elementor, Stripe) does not apply: the site is plain static HTML.
8. **Bing/IndexNow, YouTube, LinkedIn, Reddit** posting are outward-facing actions; do only with owner approval.

## 18. Coverage notes
- Text was extracted from all 19 PDFs/MD files plus the infographic. "blogging guidelines (1)" and "hostinger, claude, github and vercel" are 2.5-2.7 MB, so they probably contain screenshots whose text is not extractable here; if those images carry SEO content, name the pages to read.
- Some PDFs reproduce video summaries; their statistics (30% more clicks, 20-50% tool error, 95%/80% blind spot) are unverified claims.
