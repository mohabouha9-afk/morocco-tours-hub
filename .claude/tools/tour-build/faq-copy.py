# One-off: writes the FAQ page copy (2026-12-24). Do not re-run after hand edits.
import re, json, html
from pathlib import Path
P = Path('faq.html'); t = P.read_text(encoding='utf-8')
TITLE = 'Morocco Tours FAQ: Booking, Sahara and Travel Questions'
META = 'Morocco tours FAQ from a local agency: how booking, deposits and pick-up work, what a private tour includes, Sahara camps, visas, money and safety.'
G = [
('How to Book a Private Morocco Tour', [
 ('How do I book a private tour in Morocco?',
  'Send us your dates and group size on WhatsApp or with our <a href="contact.html">contact form</a>. We write a plan with a fixed price, and you can change it as often as you like. A 20–30% deposit then books your dates.'),
 ('How do I pay for the tour, and can I use a card?',
  'The deposit goes by bank transfer, to the account written in your booking confirmation. You pay the rest when you arrive, by card or in cash. We take euros, US dollars and dirhams.'),
 ('Is the price per person or for the whole group?',
  'Tours, day trips and activities are priced per person. The From price on each page is for 2 travellers, and it goes down when more of you share the car. Transfers are priced per car. Once we confirm your price in writing, it does not change.'),
 ('Can I cancel and get my deposit back?',
  'Yes. Cancel up to 24 hours before the start and we return the full deposit. After that we keep the deposit, but you never owe the balance. The details are in our <a href="terms.html">terms and conditions</a>.'),
 ('Can I change my dates or route after booking?',
  'Usually, yes. We can move your dates, add a night or change a hotel. Ask early, because camps and riads fill up. If the price changes, you see the new one in writing before you agree.'),
]),
('What a Private Morocco Tour Includes', [
 ('Are your Morocco tours private or in a group?',
  'Our tours are private: only your own party is in the car. If you travel alone or like company, we also run a shared <a href="tours/3-day-marrakech-merzouga-group-tour.html">3-day group tour to Merzouga</a>. Our guide to <a href="blog/private-vs-group-tour-morocco.html">private and group tours</a> compares the two.'),
 ('Do I need a tour guide in Morocco?',
  'Not everywhere. Your English-speaking driver-guide looks after the road, the stops and the timing. In an old medina such as Fes, a local guide on foot helps a lot, because the lanes are easy to get lost in. We can book one for you.'),
 ('What is included in a private Morocco tour?',
  'The car, the fuel, your driver-guide and hotel pick-up and drop-off. Longer tours add your nights with breakfast. Desert tours add dinners, the camel ride and the camp. Lunches, drinks, entrance fees, tips, flights and insurance are extra.'),
 ('Will we stop at carpet or argan shops?',
  'Only if you ask. We make no commission stops. If you would like to see a women’s argan cooperative or a carpet workshop, tell your driver-guide and we fit it into the day.'),
 ('How long are the drives, and are there toilet stops?',
  'It depends on the route. Marrakech to Merzouga takes 9 to 10 hours, so most people split it over two days. We stop every hour or two at cafés, where you find toilets. Keep a few coins and some tissues with you. Each tour page shows the hours on the road.'),
 ('Which car do we get, and do you have child seats?',
  'Couples usually travel in a 4×4 Land Cruiser, families in a minivan and bigger groups in a Sprinter. All have air conditioning. Child seats come on request, so send us the ages. Our <a href="tours/6-day-morocco-family-tour-marrakech-merzouga.html">6-day family tour</a> keeps the days easier for children.'),
 ('Do you pick us up at the airport?',
  'Yes. We follow your flight, so a late landing costs nothing extra. We also pick you up at your hotel. If your riad is inside a medina, we meet you at the nearest gate that cars can reach.'),
]),
('Sahara Desert Tour FAQ', [
 ('How many days do I need for the Sahara from Marrakech?',
  'Three days suit most people. The dunes of Merzouga are about 560 km away, and the <a href="tours/3-days-desert-tour-marrakech-to-merzouga.html">3-day desert tour from Marrakech</a> splits the drive. Short of time? The <a href="tours/2-day-marrakech-to-merzouga-desert-tour.html">2-day tour</a> works if you accept two long days.'),
 ('Should I choose Merzouga or Agafay?',
  'Choose <a href="destinations/merzouga.html">Merzouga</a> for tall sand dunes and a night in the Sahara. Choose <a href="destinations/agafay.html">Agafay</a> if you only have an afternoon. It is a stony desert close to Marrakech, with camel rides, dinner and sunset, but no big dunes.'),
 ('Do I have to ride a camel to reach the camp?',
  'No. A 4×4 can take you to the camp instead, and your bags too. Tell us when you book. If you do ride, count about an hour at sunset, at walking pace.'),
 ('What is a night in a Sahara desert camp like?',
  'You arrive as the dunes turn orange. Dinner is served at the camp, then there is music by the fire. Away from the lamps, the sky fills with stars. We wake you for sunrise. Our guide to <a href="blog/luxury-vs-standard-desert-camp.html">luxury and standard camps</a> shows what each tent has.'),
 ('What should I bring to the desert, and where does my luggage go?',
  'Pack one small bag for the camp. Your suitcase stays locked in the car. Bring a warm layer, a scarf, sunscreen, closed shoes and a power bank. Winter nights can fall to around 3–5 °C. The full list is in <a href="blog/what-to-pack-for-morocco.html">what to pack for Morocco</a>.'),
]),
('Morocco Travel FAQ', [
 ('What documents do I need to travel to Morocco?',
  'A valid passport. UK, US, Canadian and Australian citizens need no visa for stays under 90 days. The UK asks for 3 months left on your passport after arrival, and the US advises 6. Six is the safe choice. With another passport, ask the Moroccan consulate.'),
 ('Is it safe to travel to Morocco?',
  'Most trips go without trouble. Morocco welcomed almost 20 million visitors in 2025. The usual problems are pickpockets and false guides in busy medinas. Check your government’s travel advice before you fly, and read our <a href="blog/is-morocco-safe-for-tourists.html">Morocco safety guide</a>.'),
 ('What are the best months to travel to Morocco?',
  'March to May and September to November are mild in most places. In July and August, inland cities and the desert can pass 40 °C, so go to the Atlantic coast. Our guide to the <a href="blog/best-time-to-visit-morocco.html">best time to visit Morocco</a> goes month by month.'),
 ('What money should I bring to Morocco?',
  'Bring a bank card and some euros, pounds or dollars to change. You can carry only 2,000 dirhams in or out, so get them from an ATM when you land. Hotels often take cards. Souks and small cafés want cash. See our <a href="blog/currency-used-in-morocco.html">dirham and money guide</a>.'),
 ('What should I wear in Morocco?',
  'Light, loose clothes that cover shoulders and knees work well in medinas and villages. Beach towns and hotel pools are more relaxed. Add good walking shoes and a warm layer for the evening. Our <a href="blog/what-to-wear-in-morocco.html">Morocco dress guide</a> has examples for each season.'),
 ('Can I visit Morocco during Ramadan in 2027?',
  'Yes, our tours run as usual. Ramadan should fall between about 8 February and 9 March 2027, depending on the moon. Some cafés close by day and monuments change their hours, so we plan lunch with you. After sunset the streets come alive.'),
 ('Can unmarried couples share a hotel room in Morocco?',
  'Yes, visiting foreign couples normally can. UK travel advice says the rule against unmarried couples sharing a room does not generally apply to them. If one of you is Moroccan, ask us before you book, because hotels may refuse.'),
 ('Can tourists drink alcohol in Morocco?',
  'Yes, in licensed bars, restaurants and hotels. Drinking in the street is against the law. Many small riads and local restaurants do not serve it. If a beer or a glass of wine matters to you, tell us and we choose places that have it.'),
 ('Do I need travel insurance for Morocco?',
  'We strongly recommend it, and it is not part of the tour price. Look for medical costs, a flight home and cancellation. If you plan to ride a camel or a quad, check that your policy covers it. Some European policies leave Morocco out.'),
 ('How many days do I need in Morocco?',
  'Take 7 to 10 days to see the imperial cities and the Sahara in one trip. With 12 days or more, you can add Chefchaouen and the coast. With less time, stay with Marrakech and one desert tour. Compare all our <a href="tours/index.html">Morocco tours</a> by length.'),
]),
]
IC = re.search(r'<span class="hfaq-item__ic">.*?</span>', t, re.S)[0]
esc = lambda s: s.replace('&', '&amp;')
out, first = [], True
for h2, qs in G:
    out.append(f'      <div class="faqp__group">\n        <h2 class="faqp__title">{esc(h2)}</h2>\n        <div class="hfaq__list">')
    for q, a in qs:
        out.append(f'          <details class="hfaq-item"{" open" if first else ""}>\n            <summary><h3>{q}</h3>{IC}</summary>\n            <div class="hfaq-item__a"><p>{a}</p></div>\n          </details>')
        first = False
    out.append('        </div>\n      </div>')
out.append('''      <div class="faqp__cta">
        <h2>Ask About Your Morocco Tour</h2>
        <p>Your question is not here? Send it with your dates, and we answer for your own trip.</p>''')
a, b = t.index('      <div class="faqp__group">'), t.index('        <div class="faqp__btns">')
old_title = re.search(r'<title>(.*?)</title>', t)[1]
old_meta = re.search(r'name="description" content="([^"]*)"', t)[1]
t = t[:a] + '\n'.join(out) + '\n' + t[b:]
t = t.replace(old_title, TITLE).replace(old_meta, META)
t = re.sub(r'<h1>.*?</h1>', '<h1>Morocco Tours FAQ<span class="script">Booking, Private Tours, Sahara and Travel</span></h1>', t, count=1, flags=re.S)
t = t.replace('alt="Golden Erg Chebbi sand dunes near Merzouga in the Sahara Desert"', 'alt="Erg Chebbi dunes near Merzouga, a Sahara stop on our Morocco tours"', 1)
t = t.replace('aria-label="Frequently asked questions"', 'aria-label="Morocco tours FAQ"', 1)
plain = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(x)}} for _, qs in G for q, x in qs]}
t = re.sub(r'(<script type="application/ld\+json">)\{"@context":"https://schema.org","@type":"FAQPage".*?(</script>)',
           lambda m: m[1] + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + m[2], t, count=1, flags=re.S)
P.write_text(t, encoding='utf-8', newline='')
S = Path('sitemap.xml'); s = S.read_text(encoding='utf-8')
S.write_text(re.sub(r'(faq\.html</loc><lastmod>)[\d-]+', r'\g<1>2026-12-24', s), encoding='utf-8', newline='')
