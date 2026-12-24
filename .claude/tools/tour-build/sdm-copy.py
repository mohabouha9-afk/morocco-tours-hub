# desert-tours-from-marrakech.html full copy rewrite, 2026-12-24. NEVER RE-RUN on the finished page.
import re, json, html
P = 'desert-tours-from-marrakech.html'
BASE = 'https://moroccotourshub.com/'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')

def rx(p, r, n=1):
    global s
    f = r if callable(r) else (lambda m: r)
    s, k = re.subn(p, f, s, flags=re.S)
    assert k == n, (k, p[:90])
def lit(a, b, n=1): rx(re.escape(a), b, n)
def L(href, t): return f'<a class="sdh-link" href="{href}">{t}</a>'
def paras(*x): return ' '.join(f'<span>{t}</span>' for t in x)

T3, T3F = 'tours/3-days-desert-tour-marrakech-to-merzouga.html', 'tours/3-day-marrakech-to-fes-desert-tour.html'
T4, T4F = 'tours/4-day-marrakech-to-merzouga-desert-tour.html', 'tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html'
T2, TZ = 'tours/2-day-marrakech-to-merzouga-desert-tour.html', 'tours/2-day-marrakech-to-zagora-desert-tour.html'
T7F = 'tours/7-days-morocco-tour.html'

# head
TITLE = 'Desert Tours from Marrakech to the Sahara | 2 to 9 Days'
META = 'Private Sahara desert tours from Marrakech to Merzouga, Zagora or Erg Chigaga. Compare drive times, then return to Marrakech or finish in Fes.'
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m.group(1) + META, 3)
rx(r'(<meta (?:name|property)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + TITLE, 2)

# hero, trust strip
lit('alt="Lanterns at a desert camp near Merzouga"', 'alt="Guest in white robes at a Sahara camp, on one of our desert tours from Marrakech"')
lit('From the Red City to the dunes', 'Round trip, or one way to Fes')
lit('Private trips from 2 to 9 days, over the High Atlas to Merzouga, Zagora or Erg Chigaga. Come back to Marrakech, or cross the desert and end in Fes.',
    'Leave your riad in the morning and cross the High Atlas. Ride a camel into the dunes, eat by the fire and sleep in a desert camp. Our private tours last 2 to 9 days.')
lit('<small>At your hotel or the nearest gate.</small>', '<small>At your door or the closest gate.</small>')
lit('<small>The same person, first day to last.</small>', '<small>You keep the same one all the way.</small>')
lit('<small>Only the places you came for.</small>', '<small>Your time goes to the road and dunes.</small>')
lit('<small>Up to 24 hours before.</small>', '<small>Until the day before you leave.</small>'.replace('the day before you leave', '24 hours before you leave'))

# intro + list lead
rx(r'(id="sdm-intro-title">).*?</h2>\s*<p class="m-paras">.*?</p>', lambda m: m.group(1) + 'Private Marrakech Desert Tours</h2>\n      <p class="m-paras">' + paras(
    'Our desert tours from Marrakech start with a mountain pass and end in the sand.',
    'On the way you see clay villages, palm valleys and deep gorges.',
    'The car is yours alone, so you stop where you like.',
    'Flying home from Marrakech? Take a round trip. Going north? Finish in Fes and skip the drive back.') + '</p>')
rx(r'(<h2 id="sdm-all-title">).*?</h2><p class="tsec__lead sdm-lead m-paras">.*?</p>', lambda m: m.group(1) + 'Tours to Merzouga, Zagora and Erg Chigaga</h2><p class="tsec__lead sdm-lead m-paras">' + paras(
    'Here are our 15 private tours.',
    'Not sure where to begin? Look at the first three.',
    'One is the 3-day classic, one ends in Fes, and one takes 4 days with shorter drives.',
    'Use the buttons to filter by days, round trip or one way.') + '</p>')

# cards: name = tour page name, new line, new alt
CARDS = {
 T3: ('3-Day Desert Tour from Marrakech to Merzouga', 'Old kasbahs, the Todra Gorge and one night in the high dunes.', 'Traveller on a dune watching a long camel caravan in Merzouga'),
 T3F: ('3-Day Marrakech to Fes Desert Tour', 'One night in the dunes, then north by the Ziz Valley to Fes.', 'Kasbah above the green gardens of the Dades Valley'),
 T4: ('4-Day Marrakech to Merzouga Desert Tour', 'The calm round trip, with about 6 hours of driving at most.', 'Camel riders below a big orange dune in Erg Chebbi'),
 'tours/3-day-marrakech-erg-chigaga-tour.html': ('3-Day Marrakech to Erg Chigaga Desert Tour', 'Leave the paved road by 4×4 and sleep among empty dunes.', 'Rippled sand and tufts of grass in the Sahara dunes'),
 T2: ('2-Day Marrakech to Merzouga Desert Tour', 'The fast way to the high dunes. You leave early, at 06:00.', 'Woman walking up a dune crest near Merzouga'),
 TZ: ('2-Day Marrakech to Zagora Desert Tour', 'The palm groves of the Draa Valley, then a camp near Zagora.', 'Camels in the shade of an acacia tree on the desert plain'),
 T4F: ('4-Day Marrakech to Fes Desert Tour', 'Stay a whole day in Merzouga before you go north to Fes.', 'Red rock and a ribbon of trees in the Dades Valley'),
 'tours/4-day-marrakech-erg-chigaga-tour.html': ('4-Day Marrakech to Erg Chigaga Desert Tour', 'Zagora, Tamegroute and a remote camp, with an easier way home.', 'Flat-topped mountain in the open desert, seen from above'),
 'tours/5-day-marrakech-to-fes-sahara-desert-tour.html': ('5-Day Marrakech to Fes Desert Tour', 'The Sahara first, then the Fes medina with a local guide.', 'Visitor at a gate of the clay village of Aït Ben Haddou'),
 'tours/6-day-marrakech-zagora-ouzina-merzouga-tour.html': ('6-Day Marrakech to Zagora, Ouzina &amp; Merzouga Tour', 'Cross from Zagora to Merzouga by desert tracks, through Ouzina.', 'Two travellers looking over a wide desert plateau'),
 'tours/6-day-morocco-family-tour-marrakech-merzouga.html': ('6-Day Morocco Family Tour to Merzouga', 'Short first days, a gentle camel ride and a hotel with a pool.', 'Two people walking along a dune in Erg Chebbi'),
 'tours/7-day-marrakech-erg-chigaga-merzouga-tour.html': ('7-Day Marrakech to Erg Chigaga &amp; Merzouga Tour', 'See both big dune seas in one trip, with a camp night in each.', 'Camel riders in silhouette after sunset'),
 T7F: ('7-Day Morocco Itinerary from Marrakech to Fes', 'Two nights by the dunes, and no drive over about 6.5 hours.', 'Camel caravan on a dune under orange evening clouds'),
 'tours/9-day-morocco-honeymoon-tour-from-marrakech.html': ('9-Day Morocco Honeymoon Tour from Marrakech', 'For two: quiet riads, a luxury camp and slow days in Merzouga.', 'Couple sitting on the sand at sunset'),
 'tours/morocco-yoga-retreat-sahara-desert.html': ('9-Day Sahara Desert Yoga Retreat from Marrakech', 'Five nights in Merzouga, with yoga by the dunes every day.', 'Woman in a red dress on a Merzouga dune'),
}
def card(m):
    c = m.group(0); href = re.search(r'href="([^"]+)"', c).group(1)
    name, desc, alt = CARDS[href]
    for p, r in [(r'(<h3 class="htour__title">).*?(</h3>)', name), (r'(<p class="htour__desc">).*?(</p>)', desc), (r'(<img [^>]*alt=")[^"]*(")', alt)]:
        c, k = re.subn(p, lambda q: q.group(1) + r + q.group(2), c, flags=re.S); assert k == 1, (href, p, k)
    ORDER.append((href, html.unescape(name)))
    return c
ORDER = []
rx(r'<li data-days="[^"]*" data-way="[^"]*">.*?</article></li>', card, 15)

# route strip
lit('<h2 id="sdm-route-title">The Road to Merzouga</h2>', '<h2 id="sdm-route-title">Marrakech to Merzouga Route</h2><p class="sdm-lead">It is 560 km by the south side of the High Atlas. The 3 and 4-day round trips come home another way, by the Draa Valley. See every stop in our ' + L('blog/marrakech-to-merzouga-route-guide.html', 'Marrakech to Merzouga route guide') + '.</p>')
for a, b in [('Pick-up at 08:00', 'Pick-up from 06:00 to 08:00, by tour'), ('High Atlas pass, 2,260 m', 'The top of the road, at 2,260 m'),
             ('Clay ksar, about 3.5 h in', 'Clay village, 3.5 h from Marrakech'), ('Night 1 on 3- and 4-day tours', 'First night on 3 to 5-day tours'),
             ('A walk between the cliffs', 'A short walk below high cliffs'), ('560 km, the Erg Chebbi dunes', 'Camels wait by the dunes')]:
    lit(f'<p>{a}</p>', f'<p>{b}</p>')

# days table
lit('How Many Days to Merzouga?', '2, 3 or 4-Day Desert Tour from Marrakech?')
rx(r'<p class="sdm-days__lead">Each extra day.*?</p>', '<p class="sdm-days__lead">Take 3 days for a first trip and 4 days for a calmer one. Two days work if you accept long drives. Still between two? Compare ' + L('blog/3-days-vs-4-days-marrakech-to-merzouga.html', '3 days and 4 days to Merzouga') + '.</p>')
def row(n, get, drive, pick, links, first=False, em=''):
    return (f'          <tr{" class=\"sdm-cmp__first\"" if first else ""}>\n            <th scope="row"><b>{n}</b> days{em}</th>\n            <td class="sdm-cmp__get">{get}</td>\n'
            f'            <td>{drive}</td>\n            <td>{pick}</td>\n            <td class="sdm-cmp__go">' + ''.join(f'<a href="{h}">{t}</a>' for h, t in links) + '</td>\n          </tr>\n')
rows = (row(2, 'Camel ride, camp night and sunrise in Merzouga', '9–10 h, both days', 'Your trip is very short', [(T2, 'Back to Marrakech')])
      + row(3, '<span>+</span> The Dades Valley and the Todra Gorge', '9–10 h back to Marrakech<small>8–9 h if you end in Fes</small>', 'You are new to the Sahara', [(T3, 'Back to Marrakech'), (T3F, 'End in Fes')], True, ' <em>Good first choice</em>')
      + row(4, '<span>+</span> Shorter drives, or a full day in Merzouga if you end in Fes', 'About 6 h back to Marrakech<small>8–9 h if you end in Fes</small>', 'You want more time and less rush', [(T4, 'Back to Marrakech'), (T4F, 'End in Fes')])
      + row(5, '<span>+</span> A full day in Merzouga and a guided day in Fes', '8–9 h, into Fes', 'Fes is on your list too', [('tours/5-day-marrakech-to-fes-sahara-desert-tour.html', 'End in Fes')]))
rx(r'(<table class="dt-acc sdh-table sdm-cmp">.*?<tbody>\n).*?(        </tbody>)', lambda m: m.group(1) + rows + m.group(2))

# desert table
rx(r'(<h2 id="sdm-fit-title">).*?</h2><p class="sdm-lead">.*?</p>', lambda m: m.group(1) + 'Which Desert Is Closest to Marrakech?</h2><p class="sdm-lead">Agafay is the closest, but it is stone and not sand. For a night in the Sahara, Zagora is the shortest drive. Merzouga and Erg Chigaga are further, and their dunes are much bigger. Read ' + L('blog/merzouga-or-zagora.html', 'Merzouga or Zagora') + ' if you hesitate.</p>')
F = [('From Marrakech', '9–10 h by car', 'About 7 h by car', 'About 11 h over 2 days, the last 50 km by 4×4', '40 min by car'),
     ('What you see', 'Orange dunes, up to about 150 m', 'Low dunes and stony ground', 'A wide sea of sand', 'Bare hills, no sand'),
     ('Days you need', '3 (2 is a rush)', '2', '3', 'An evening or one night'),
     ('How busy', 'Well known, with space to walk away', 'Quiet', 'Very quiet', 'Lively in the evening'),
     ('Best for', 'A first time in the Sahara', 'A short holiday', 'Silence and wild dunes', 'One free evening')]
rx(r'(<table class="dt-acc sdh-table sdm-cmp sdm-fit__table">.*?<tbody>\n).*?(        </tbody>)', lambda m: m.group(1) + ''.join('          <tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>\n' for r in F) + m.group(2))

# included
lit('Included on Every Tour', 'What Our Marrakech Desert Tours Include')
rx(r'<p class="sdm-days__lead">Whichever desert tour.*?</p>', '<p class="sdm-days__lead">These six things come with all 15 tours. Lunches cost about €10–15 each and you choose the place. Entrance fees and tips are extra too.</p>')
INC = [('Private for your group', 'A Private Car', 'A 4×4 or minivan with air conditioning, only for your group.'),
       ('Driver-guide, your pace', 'A Local Driver-Guide', 'Speaks English, knows the road and stops when you ask.'),
       ('Pick-up in Marrakech', 'Pick-Up in Marrakech', 'At your hotel, your riad or the airport.'),
       ('A night in the desert', 'A Desert Camp Night', 'Your own tent. See ' + L('blog/luxury-vs-standard-desert-camp.html', 'luxury or standard camp') + '.'),
       ('Camel ride at sunset', 'A Sunset Camel Ride', 'Through the dunes, in the best light of the day.'),
       ('Breakfasts and dinners', 'Breakfasts and Dinners', 'Breakfast every morning, and the dinners listed on your tour.')]
for a, b, c in INC:
    rx(r'<h3>' + re.escape(a) + r'</h3><p>.*?</p>', f'<h3>{b}</h3><p>{c}</p>')

# two boxes
rx(r'<h3>Only one free evening\?</h3><p>.*?</p>', '<h3>Agafay, for One Free Evening</h3><p>Ride a camel, have dinner and watch the fire show, all 40 minutes from Marrakech. ' + L('destinations/agafay.html', 'What to do in Agafay') + '</p>')
rx(r'<h3>Starting in another city\?</h3><p>.*?</p>', '<h3>Desert Tours from Other Cities</h3><p>Landing in Fes? See our ' + L('desert-tours-from-fes.html', 'desert tours from Fes') + '. We also start in Agadir, Rabat and Errachidia.</p>')

# enquiry
rx(r'(<h2 id="sdm-enq-title">).*?</h2>\s*<p class="sdm-lead m-paras">.*?</p>', lambda m: m.group(1) + 'Send an Enquiry</h2>\n            <p class="sdm-lead m-paras">' + paras('Tell us when you arrive and where you fly home from.', 'We reply with the tour that fits your days.') + '</p>')
lit('placeholder="How many days, which desert, round trip or ending in Fes…"', 'placeholder="Your free days, your desert, back to Marrakech or on to Fes…"')

# FAQ
FAQ = [
 ('How far is the desert from Marrakech? Can we go for one day?', 'The Merzouga dunes are 560 km away, or 9 to 10 hours by car. Zagora takes about 7 hours. You need at least one night for both. For a day out, choose the ' + L('tours/marrakech-agafay-desert-day-trip.html', 'Agafay desert day trip') + ' instead.'),
 ('Is a 2-day desert tour from Marrakech worth it?', 'Yes, if you have no third day. You still get the camel ride, the camp and the sunrise. To drive less, choose the ' + L(TZ, '2-day Zagora tour') + '. It takes about 7 hours each way, against 9 to 10 for Merzouga. The dunes there are lower.'),
 ('Should we take 3 or 4 days?', 'The 3-day round trip ends with a drive of 9 to 10 hours, and you are back around 19:00. The ' + L(T4, '4-day round trip') + ' has a night in Ouarzazate on the way home. No day has more than about 6 hours of driving.'),
 ('Can we end the desert tour in Fes?', 'Yes. The 3, 4 and 5-day tours to Fes never take the same road twice. The last drive is 8 to 9 hours. The ' + L(T7F, '7-day tour to Fes') + ' cuts it in two with a night in Midelt.'),
 ('What time do you pick us up, and can you come to a medina riad?', 'It depends on the tour. The 2-day Merzouga tour leaves at 06:00, the Zagora tour at 07:30 and the 3-day Merzouga tour at 08:00. Cars cannot enter the medina lanes, so your driver-guide meets you at the gate closest to your riad.'),
 ('Is the Tizi n’Tichka road hard, and does it close in winter?', 'It is a good paved road with a lot of bends. If you get car sick, sit in front and eat lightly. We stop when you need air. Snow can close the pass for a few hours in winter. Then we wait, or we change the plan with you.'),
 ('What if one of us does not want to ride a camel?', 'That is fine. The others ride, and a 4×4 takes you to the same camp. Tell us when you book.'),
 ('What do we do with our luggage?', 'Your suitcases stay locked in the car. Pack a small bag with warm clothes and what you need for one night. You get your big bags back in the morning.'),
 ('Do you have a shared desert tour from Marrakech?', 'Yes, one. The ' + L('tours/3-day-marrakech-merzouga-group-tour.html', '3-day shared tour to Merzouga') + ' sells single seats in a minibus. It suits solo travellers. All the tours on this page are private, and that is often better value for two people or more.'),
 ('How do we book, and when do we pay?', 'Write to us with your dates. We agree the route and the price, and a 20–30% deposit by bank transfer confirms your place. You pay the rest on arrival, by card or in cash (EUR, USD or MAD). You can cancel for free up to 24 hours before.'),
]
ic = re.search(r'<span class="hfaq-item__ic">.*?</svg></span>', s[s.index('id="sdm-faq-title"'):], re.S).group(0)
items = ''.join(f'          <details class="hfaq-item"{" open" if i == 0 else ""}>\n            <summary><h3>{q}</h3>{ic}</summary>\n            <div class="hfaq-item__a"><p>{a}</p></div>\n          </details>\n' for i, (q, a) in enumerate(FAQ))
rx(r'(<h2 id="sdm-faq-title">).*?(</h2>.*?<div class="hfaq__list">\n).*?(        </div>\n        <div class="hdest__more hfaq__more">)', lambda m: m.group(1) + 'Sahara Desert Tours from Marrakech FAQ' + m.group(2) + items + m.group(3))

# closing
rx(r'(<h2 id="dtl-comb">).*?</h2><p>.*?</p>', lambda m: m.group(1) + 'Help Choosing a Marrakech Desert Tour</h2><p>How many free days do you have? Send us the number and your next city. We tell you which tour we would take.</p>')
rx(r'(<img class="hcta__bg"[^>]*alt=")[^"]*', lambda m: m.group(1) + 'Line of camels and riders on an Erg Chebbi dune in the evening')
rx(r'(<h2 id="hcta-title">).*?</h2>\s*<p class="hcta__sub">.*?</p>', lambda m: m.group(1) + 'Book Your Desert Tour from Marrakech</h2>\n      <p class="hcta__sub">Send us your dates on WhatsApp. We answer with a route and a clear price.</p>')

# JSON-LD
txt = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
dump = lambda d: '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ItemList".*?</script>', dump({"@context": "https://schema.org", "@type": "ItemList", "name": "Desert tours from Marrakech", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + h, "name": n} for i, (h, n) in enumerate(ORDER)]}))
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>', dump({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in FAQ]}))

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('ok', len(ORDER), len(FAQ))
