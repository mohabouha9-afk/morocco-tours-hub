# One-off: new copy for index.html (brief approved 2026-12-24). Never re-run on the finished page.
import re, json, html, os
from PIL import Image, ImageOps
P = 'index.html'
s = open(P, encoding='utf8', newline='').read()
def rx(pat, rep, n=1):
    global s
    s, k = re.subn(pat, rep if callable(rep) else (lambda m: rep), s, flags=re.S)
    assert k == n, (k, pat[:90])
paras = lambda *a: ' '.join(f'<span>{x}</span>' for x in a)
def after(pre, text, end):  # replace text that follows a literal prefix
    rx('(' + re.escape(pre) + ').*?(?=' + re.escape(end) + ')', lambda m: m[1] + text)

# head
TITLE = 'Private Morocco Tours by a Local Agency | Morocco Tours Hub'
META = 'Private Morocco tours planned by a local agency: Sahara desert trips, imperial cities, coast and day trips, with your own driver-guide and a clear price.'
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda m: m[1] + TITLE, 2)
rx(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m[1] + META, 3)
rx(r'(<meta name="keywords" content=")[^"]*', lambda m: m[1] + 'private Morocco tours, Morocco private tour company, Morocco tours by locals, Sahara desert tours, private driver Morocco, day trips in Morocco')

# hero
after('sahara-caravan-ridge-golden.jpg" alt="', 'Camel caravan on a Sahara dune ridge near Merzouga, on one of our private Morocco tours', '"')
after('<p class="hero2__sub">', 'Desert, cities, mountains and coast', '</p>')
after('<p class="hero2__text">', 'Watch the sun set from a Sahara dune. Wake up in a riad in Fes. Tell us what you want to see, and we plan the road between.', '</p>')
for f, a in [('founder', 'Said, founder of Morocco Tours Hub'), ('team-tour-manager', 'Mostafa, tour manager'),
             ('team-driver-guide', 'Brahim, lead driver-guide'), ('team-travel-consultant', 'Youssef, travel consultant')]:
    after(f'<img src="/assets/images/{f}.jpg" alt="', a, '"')
rx(r'(<b>\+5,000</b>\s*</div>\s*<p>).*?</p>', lambda m: m[1] + 'travellers hosted so far. Meet Said, Mostafa, Brahim and Youssef, the local team behind your trip.</p>')
for b, nb, t in [('Private Tours', 'Private Tours', 'Only your own group in the car.'),
                 ('English-Speaking Guides', 'Local Driver-Guide', 'English-speaking, with you all the way.'),
                 ('Pick-up Service', 'Pick-up Included', 'At your hotel, riad or airport.'),
                 ('Flexible Payment', 'Small Deposit', 'The balance waits until you arrive.'),
                 ('Book with Confidence', 'Free Cancellation', 'Up to 24 hours before your tour.')]:
    rx(f'<strong>{b}</strong><span>.*?</span>', f'<strong>{nb}</strong><span>{t}</span>')

# section titles and intros
def head(i, title, *lead):
    rx(rf'(id="{i}">).*?</h2>(\s*<p class="[^"]*hlead[^"]*">).*?</p>', lambda m: m[1] + title + '</h2>' + m[2] + (paras(*lead) if len(lead) > 1 else lead[0]) + '</p>')
head('hrev-title', 'Reviews From Our Travellers', 'Four travellers tell you about their trip, from three days in the desert to two weeks around the country.', 'Our average rating is 4.9 out of 5.')
head('hpop-title', 'Popular Morocco Tours', 'These four trips are booked the most. Three days take you to the dunes and back. A week or more adds Fes, the kasbahs and the blue lanes of Chefchaouen.', 'Use one as a starting point. We move the dates, nights and stops to suit you.')
head('hdes-title', 'Sahara Desert Tours from Marrakech and Fes', 'All four routes reach Merzouga, where you ride a camel at sunset and sleep in a desert camp.', 'Come back to the city you left, or finish in the other one and see new country every day.')
head('hhow-title', 'How to Book a Private Morocco Tour', 'Four steps, from your first message to the day we meet. You pay nothing for the plan.')
head('hmz-title', 'Merzouga Desert Activities', 'Already on your way to Merzouga? Pick what to do by the dunes, from a two-hour ride to two nights with the camels.', 'Each one is private. You can book it alone or add it to any desert tour.')
head('happart-title', 'Why Book with a Local Morocco Tour Agency', 'You talk to the people who run your trip, before you book and on the road.', 'Here is what we promise.')
head('hexc-title', 'Day Trips in Morocco', 'Keep your hotel and see somewhere new. We run private day trips from Marrakech, Fes, Tangier, Casablanca and Merzouga.', 'Short on energy? Agafay is under an hour from Marrakech.')
head('hdest-title', 'Places to Visit in Morocco', 'Open a place to see what to do there, and which tours start or stop in it.', 'You can join several in one trip, and we work out the best order.')
head('fleet-title', 'Our Private Vehicles', 'Two of you travel well in the Land Cruiser. A family has more room in the minivan, and a bigger group takes the Sprinter.', 'All are air-conditioned.')
after('id="hfaq-title">', 'Private Morocco Tours FAQ', '</h2>')
after('id="hblog-title">', 'Morocco Travel Guides', '</h2>')
after('id="hcta-title">', 'Plan Your Private Morocco Tour', '</h2>')
after('<p class="hcta__sub">', 'Send us your dates and the places you have in mind. Your route and price come back within 1 hour.', '</p>')
after('<p class="fleet__note">', 'Are you 50 or more? We also arrange full-size coaches. Tell us your number and we plan around it.', '</p>')
for a, b in [('<dt>Travelers hosted</dt>', '<dt>Travellers hosted</dt>'),
             (' rating from<br>5,000+ travellers</span>', ' average rating<br>5,000+ travellers hosted</span>'),
             ('<p>Couples, small groups & desert</p>', '<p>Couples and desert tracks</p>'),
             ('<p>Families & small groups</p>', '<p>Families and friends</p>'),
             ('<p>Larger groups & luggage</p>', '<p>Bigger groups with bags</p>'),
             ('alt="4×4 Land Cruiser"', 'alt="Our 4×4 Land Cruiser for private desert tours"'),
             ('alt="Minivan"', 'alt="Our private minivan for family tours"'),
             ('alt="Sprinter Minibus"', 'alt="Our Sprinter minibus for group tours"'),
             ('href="tours/morocco-tours-from-casablanca.html">\n          <span class="hdest-card__media">', 'href="destinations/casablanca.html">\n          <span class="hdest-card__media">')]:
    if '\r\n' in s: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)

# booking steps
STEPS = [('Send us your dates', 'Use WhatsApp or the form. Tell us how many you are and what you want to see.'),
         ('Read your plan within 1 hour', 'You get each day in writing, with one fixed price. Ask for changes until it feels right.'),
         ('Reserve with a small deposit', 'Send 20–30% by bank transfer. We then hold your driver, car and rooms.'),
         ('Pay the balance in Morocco', 'Pay in cash or by card when you arrive. The price stays the one we agreed.')]
it = iter(STEPS)
def step(m):
    h, p = next(it); return f'{m[1]}<h3>{h}</h3>{m[2]}<p>{p}</p>'
rx(r'(<span class="hhow__num" aria-hidden="true">\d</span>\s*)<h3>.*?</h3>(\s*)<p>.*?</p>', step, 4)

# promises
for o, n, t in [('Transparent Pricing', 'Transparent Pricing', 'Your plan shows what is included and what you pay on the way.'),
                ('100% Private Tours', '100% Private Tours', 'Want ten more minutes at the viewpoint? Take them. Nobody is waiting.'),
                ('Honest Advice', 'Honest Advice', 'If your days are too full, we tell you and offer a calmer route.'),
                ('Tailor-Made Trips', 'Tailor-Made Trips', 'Change a hotel, add a night or skip a town before you book.'),
                ('English-Speaking Team', 'Help on WhatsApp 24/7', 'Write to us in English at any hour, before and during your trip.'),
                ('No Shopping Stops', 'No Shopping Stops', 'We skip the carpet and spice shops that pay commission.')]:
    rx(rf'<h3>{o}</h3>(\s*)<p>.*?</p>', lambda m, n=n, t=t: f'<h3>{n}</h3>{m[1]}<p>{t}</p>')

# agency
rx(r'(<h2 id="habout-title">).*?</h2>(\s*)<p>.*?</p>(\s*)<p>.*?</p>', lambda m: m[1] + 'Our Travel Agency in Morocco</h2>' + m[2] +
   '<p>Said was born and raised in Morocco. He started Morocco Tours Hub to show travellers the country he knows. We are <b>a small local team based in Marrakech</b>.</p>' + m[3] +
   '<p>We plan your route, choose the riads and camps, and send our own driver-guide to meet you. So the people who answer your first message also look after you on the road. <a href="about.html">Meet our team</a>.</p>')

# cards: (href, description, alt)
CARDS = [
 ('3-days-desert-tour-marrakech-to-merzouga', 'Cross the High Atlas to Aït Ben Haddou, then the Dades and Todra valleys. Ride a camel to your camp and return to Marrakech.', 'Camel caravan crossing the Sahara dunes'),
 ('7-days-morocco-tour', 'Go slowly from Marrakech to Fes. You get two nights by the Merzouga dunes, a stop in Midelt and a guided day in the old city.', 'Caravan on the Erg Chebbi dunes at sunset'),
 ('10-days-morocco-journey', 'Start by the ocean and see Rabat, Chefchaouen and Fes. Then come two nights by the dunes, the kasbah road and Marrakech.', 'Couple on the orange dunes of Merzouga'),
 ('8-day-morocco-imperial-cities-sahara-tour', 'Rabat, Meknes, Fes and Marrakech in one trip, with Roman Volubilis and a night in a Merzouga camp on the way.', 'Tiled archway in the imperial city of Meknes'),
 ('2-day-marrakech-to-merzouga-desert-tour', 'Only two days free? Cross the High Atlas, reach the big dunes for sunset and sleep in a camp. You are back the next evening.', 'Walker on the red dunes of Merzouga'),
 ('3-day-marrakech-to-fes-desert-tour', 'Leave Marrakech, see the kasbahs and gorges, sleep in the Sahara and arrive in Fes through the Ziz Valley and Ifrane.', 'Green fields and red cliffs in the Dades Valley'),
 ('3-day-fes-to-marrakech-desert-tour', 'You reach the dunes on the first evening. Todra, Dades and Aït Ben Haddou follow on the way to Marrakech.', 'Desert camp below the Merzouga dunes'),
 ('3-day-fes-to-merzouga-desert-tour', 'Two nights in the desert and a full day around Erg Chebbi by 4×4. You go home to Fes by Rissani and the Ziz Valley.', 'Market street in Rissani near Merzouga'),
 ('merzouga-desert-camp-camel-ride', 'Ride out at sunset, eat dinner in camp and listen to drums by the fire. Your tent is private, with its own bathroom.', None),
 ('merzouga-luxury-desert-camp', 'Sleep in a real bed, with a hot shower inside your tent. Reach the camp by camel or by 4×4.', 'Lights of a luxury camp in the Merzouga dunes'),
 ('merzouga-sunset-camel-ride', 'Your camel guide leads you to a high ridge for the last light. Try sandboarding before you ride back.', 'Camels in the dunes under a pink sunset'),
 ('merzouga-camel-trek-2-nights', 'Go deeper into Erg Chebbi by camel. Eat lunch with a nomad family and sleep in two different camps.', 'Camel guide leading a caravan near Merzouga'),
 ('merzouga-stargazing-night', 'Look at planets through a telescope with an astronomy guide. Mint tea, dates and nomad sky stories come with it.', 'Desert camp at night under the stars'),
 ('merzouga-quad-biking', 'Drive your own quad behind a guide and stop to sandboard. The two-hour ride adds tea with nomads.', None),
 ('merzouga-buggy-tour', 'Sit side by side and follow your guide over the dunes. Two hours give you time for the desert lake and tea.', 'Buggy on the dunes of Merzouga'),
 ('merzouga-medfouna-cooking-class', 'Fill and seal a medfouna, the stuffed Berber bread, with a local family. Bake it in hot sand and eat it together.', None),
 ('marrakech-ourika-valley-day-trip', 'Follow the river up to Setti Fatma, walk to the waterfalls and eat lunch beside the water.', None),
 ('marrakech-to-ouzoud-waterfalls-day-trip', 'Walk down through olive trees to the foot of the highest falls in Morocco. Wild macaques live along the path.', None),
 ('marrakech-to-ait-ben-haddou-day-trip', 'Drive over the Tizi n’Tichka pass to the mud-brick ksar, then on to Ouarzazate.', None),
 ('marrakech-atlas-mountains-day-trip', 'Walk among walnut trees around Imlil, below Mount Toubkal, and have lunch with the peaks in view.', None),
 ('marrakech-three-valleys-day-trip', 'Drink tea in a Berber house, cross the Kik plateau and stop at Lake Lalla Takerkoust. One loop, no road twice.', None),
 ('marrakech-to-essaouira-day-trip', 'Swap the city for sea air. Walk the ramparts, watch the blue boats and choose your fish at the port.', None),
 ('marrakech-agafay-desert-day-trip', 'Stony hills roll out below the High Atlas. Ride a camel or a quad, have lunch in camp and stay for sunset.', None),
 ('fes-to-chefchaouen-day-trip', 'A local guide walks you through the blue lanes to Ras El Maa. Then the afternoon is yours for lunch and photos.', None),
 ('fes-volubilis-meknes-day-trip', 'See Roman mosaics in the open air, the hill town of Moulay Idriss and the great gate of Meknes.', None),
 ('fes-middle-atlas-ifrane-azrou-day-trip', 'Look for macaques in the Azrou cedar forest, stroll through Ifrane and eat lunch in the mountains.', None),
 ('tangier-to-chefchaouen-day-trip', 'Two hours by car bring you to the blue city. You have about five hours there, part guided and part free.', None),
 ('tangier-day-tour-from-tarifa', 'Coming over from Spain? We meet your ferry, show you the Kasbah, Cap Spartel and the Caves of Hercules, and bring you back in time.', None),
 ('hassan-ii-mosque-casablanca-city-tour', 'Step inside the Hassan II Mosque with a guide. Then see the old medina, Art Deco streets, Habous and the seafront.', None),
]
def card(href, d, alt):
    def f(m):
        c = m[0]
        c, k = re.subn(r'(<p class="htour__desc">).*?</p>', lambda x: x[1] + d + '</p>', c, flags=re.S); assert k == 1, href
        if alt: c = re.sub(r'(<img src="[^"]*" alt=")[^"]*', lambda x: x[1] + alt, c, count=1)
        return c
    rx(rf'<a class="htour__link" href="tours/{href}\.html">.*?</a>', f)
for c in CARDS: card(*c)
# the 4x4 day stands in two rows: one text each
T44 = iter(['Circle Erg Chebbi by 4×4 in a day. Drink tea with nomads, hear Gnawa music in Khamlia and cross the black desert.',
            'Spend a full day off the tarmac around the dunes: a nomad family, the old Mfis mines and the desert lake.'])
def c44(m):
    d = next(T44)
    c = re.sub(r'(<p class="htour__desc">).*?</p>', lambda x: x[1] + d + '</p>', m[0], flags=re.S)
    return re.sub(r'(<img src="[^"]*" alt=")[^"]*', lambda x: x[1] + '4×4 on the sand near Merzouga', c, count=1)
rx(r'<a class="htour__link" href="tours/merzouga-4x4-desert-day-tour\.html">.*?</a>', c44, 2)
# blog cards
for h, t in [('morocco-desert-tours-complete-guide', 'Compare Merzouga and Zagora, camps and seasons before you choose.'),
             ('best-time-to-visit-morocco', 'What each month is like in the desert, the cities and on the coast.'),
             ('ultimate-7-day-morocco-itinerary', 'One week from Marrakech to Fes, with the Sahara in the middle.'),
             ('private-vs-group-tour-morocco', 'Cost, comfort and freedom side by side, and who each one suits.')]:
    rx(rf'(href="blog/{h}\.html">.*?<span class="hblog-card__ex">).*?</span>', lambda m, t=t: m[1] + t + '</span>')

# FAQ: visible text and schema from one list
FAQ = [
 ('How much does a private Morocco tour cost?', 'It depends on your dates, the number of days, your hotels and how many you are. The car is shared by your group, so four people pay less each than two. Each tour page shows a <a href="tours/index.html">“From” price per person</a>, and your plan gives the exact one.'),
 ('How many days do I need for Morocco?', 'Two days are enough for one night in the dunes, but Marrakech to Merzouga is about 9 hours each way. Three days break up the drive. For the cities and the Sahara together, plan 7 to 10 days.'),
 ('What is included in a private tour?', 'Your car with fuel, your driver-guide, pick-up, and on longer tours your nights with breakfast. Desert tours add dinners, the camel ride and the camp. Flights, lunches, entrance fees and tips are extra.'),
 ('How do I pay for my tour?', 'You send a 20–30% deposit by bank transfer once you are happy with the written plan. The rest is paid in Morocco, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.'),
 ('Who will be my driver and guide?', 'One English-speaking driver-guide stays with you for the whole trip. For guided visits in old cities such as Fes, a local guide joins you on foot. Your plan says where.'),
 ('Is Morocco safe for tourists?', 'Yes. Morocco welcomed close to 20 million visitors in 2025. Keep an eye on your bag in busy medinas, and say no to strangers who offer to guide you. Read your government’s travel advice before you fly.'),
 ('When is the best time to visit Morocco?', 'March to May and September to November suit most trips. Summer passes 40 °C inland, so choose the coast then. Winter days are sunny, but desert nights are cold, so bring warm layers.'),
 ('Do I need a visa for Morocco?', 'UK, US, Canadian and Australian citizens can stay up to 90 days without one. For another passport, check with the Moroccan consulate. Six months of validity is the safe choice for any passport.'),
]
m = re.search(r'(<div class="hfaq__list">\s*)(<details.*?</details>)(\s*)<details.*?(\s*</div>\s*<div class="hdest__more hfaq__more"><a class="hdest__btn" href="faq\.html">)', s, re.S)
tpl = m[2]
items = []
for i, (q, a) in enumerate(FAQ):
    x = re.sub(r'<h3>.*?</h3>', lambda _: f'<h3>{q}</h3>', tpl, flags=re.S)
    x = re.sub(r'(<div class="hfaq-item__a"><p>).*?</p>', lambda y: y[1] + a + '</p>', x, flags=re.S)
    items.append(x if i == 0 else x.replace(' open>', '>', 1))
s = s[:m.start()] + m[1] + m[3].join(items) + m[4] + s[m.end():]
plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
def ld(m):
    d = json.loads(m[2])
    if d.get('@type') == 'FAQPage':
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in FAQ]
    elif d.get('@type') == 'TravelAgency':
        d['description'] = META
        d['image'] = 'https://moroccotourshub.com/assets/images/home-hero.jpg'
        d['url'] = 'https://moroccotourshub.com/'
        d['founder'] = {'@type': 'Person', 'name': 'Said'}
    return m[1] + json.dumps(d, ensure_ascii=False) + m[3]
rx(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, 2)

# lighter photos: existing versions first, new WebP copies of our own photos where none exists
D = 'assets/images/'
def make(src, dst, w, limit):
    im = ImageOps.exif_transpose(Image.open(D + src)).convert('RGB'); im.thumbnail((w, 99999))
    for q in range(82, 40, -4):
        im.save(D + dst, 'WEBP', quality=q, method=6)
        if os.path.getsize(D + dst) <= limit * 1024: break
    print(dst, im.size, q, os.path.getsize(D + dst) // 1024)
def img(m):
    tag, src = m[0], m[1]; b, e = os.path.splitext(src)
    if 'hero2__bg' in s[max(0, m.start() - 40):m.start()]: new, w, lim = b + '-hero.webp', 1800, 190
    elif 'hcta__bg' in tag: new, w, lim = b + '-banner.webp', 1800, 150
    elif os.path.getsize(D + src) > 150000: new, w, lim = b + '-card.webp', 900, 145
    else: return tag
    if not os.path.exists(D + new): make(src, new, w, lim)
    W, H = Image.open(D + new).size
    tag = tag.replace(src, new)
    return re.sub(r'width="\d+" height="\d+"', f'width="{W}" height="{H}"', tag)
s = re.sub(r'<img[^>]*?src="/assets/images/([^"]+)"[^>]*>', img, s)
open(P, 'w', encoding='utf8', newline='').write(s)
print('ok', len(META), len(TITLE))
