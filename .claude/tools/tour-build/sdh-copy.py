# sahara-desert-tours.html full copy rewrite, 2026-12-24. NEVER RE-RUN on the finished page.
import re, json, html
P = 'sahara-desert-tours.html'
URL = 'https://moroccotourshub.com/sahara-desert-tours.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')

def rx(p, r, n=1):
    global s
    f = r if callable(r) else (lambda m: r)
    s, k = re.subn(p, f, s, flags=re.S)
    assert k == n, (k, p[:80])
def L(href, t): return f'<a class="sdh-link" href="{href}">{t}</a>'
def paras(*x): return ' '.join(f'<span>{t}</span>' for t in x)
def lead(id_, title, *x):
    rx(rf'(<h2 id="{id_}">).*?</h2>\s*<p class="sdh-lead m-paras">.*?</p>',
       lambda m: f'{m.group(1)}{title}</h2>\n        <p class="sdh-lead m-paras">{paras(*x)}</p>')

TITLE = 'Morocco Sahara Desert Tours | Private Trips, 2 to 10 Days'
META = 'Compare private Sahara desert tours in Morocco by desert, days and start city. Camel ride and camp night in Merzouga, Zagora or Erg Chigaga.'
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m.group(1) + META, 3)
s = re.sub(r'(<meta (?:name|property)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + TITLE, s)

# hero and trust strip
rx(r'alt="Camel caravan crossing the Erg Chebbi dunes in the Moroccan Sahara"', 'alt="Morocco Sahara desert tours: four travellers on camels below the Erg Chebbi dunes"')
rx(r'Choose your dunes, your days, your road', 'Private trips to Merzouga, Zagora and Erg Chigaga')
rx(r'Private desert tours from 2 to 10 days, to Merzouga.*?</p>', 'Ride a camel at sunset, sleep in a desert camp and wake up to sunrise over the sand. We run 31 private tours of 2 to 10 days, from eight cities in Morocco.</p>')
for a, b in [('Your own car, never strangers.', 'Your group only, in your own car.'),
             ('The same person, first day to last.', 'With you from start to end.'),
             ('Only the places you came for.', 'No carpet shops on the way.'),
             ('Up to 24 hours before.', 'Until 24 hours before.')]:
    rx(re.escape(f'<small>{a}</small>'), f'<small>{b}</small>')

rx(r'(id="sdh-intro-title">).*?</h2>\s*<p class="m-paras">.*?</p>', lambda m: m.group(1) + 'Private Desert Tours in Morocco</h2>\n      <p class="m-paras">' + paras(
    'Our Morocco Sahara desert tours all lead to the same moment. The car stops, the road ends and the sand begins. A camel carries you to camp while the light turns orange.',
    'We are a local agency, and each trip is for your group alone. You agree the price with us before you pay anything.',
    'First choose your desert, then your days, then the city where you start.') + '</p>')

lead('sdh-best-title', 'Best Sahara Desert Tours',
     'These four are the tours our travellers book most. All of them reach the high dunes of Merzouga for one camp night.',
     'The main difference is where you finish. Go back to your first city, or cross the south and end in a new one.')

rx(r'(<h2 id="sdh-which-title">).*?</h2><p class="sdh-lead m-paras">.*?</p>', lambda m: m.group(1) + 'Which Desert in Morocco Should You Choose?</h2><p class="sdh-lead m-paras">' + paras(
    'Choose Merzouga for high dunes, and Zagora if you only have 2 days. Choose Erg Chigaga for silence and space.',
    'Agafay has no sand dunes, but you can be there in 40 minutes from Marrakech.') + '</p>')
for a, b in [('Tall dunes, the classic', 'The highest dunes'), ('Short trips from Marrakech', 'The shortest drive to a Sahara camp'),
             ('Wild and empty', 'The quietest nights'), ('One evening, no long drive', 'For a free evening in Marrakech'),
             ('9 to 10 hours (560 km); 8 hours from Fes', '9 to 10 hours, 560 km. From Fes, about 8 hours'),
             ('About 6 hours, through the Draa Valley', 'About 7 hours, 360 km, by the Draa Valley'),
             ('About 9 to 10 hours, the last 50 km off-road by 4×4', '10 to 11 hours over 2 days, with 50 km off-road by 4×4'),
             ('Erg Chebbi, golden sand up to about 150 m', 'Erg Chebbi, orange sand up to about 150 m high'),
             ('Low dunes and stony desert', 'Low dunes on a stony plain'),
             ('Remote dune sea, about 50 to 60 m', 'A wide sea of sand, far from any village'),
             ('Stony hills, no sand dunes', 'Bare stone hills, no sand')]:
    assert s.count(f'>{a}<') == 1, a
    s = s.replace(f'>{a}<', f'>{b}<')
rx(r'<p class="sdh-note">Still deciding\?.*?</p>', '<p class="sdh-note">Read more: <a href="blog/merzouga-or-zagora.html">Merzouga or Zagora</a>, and the <a href="blog/best-time-to-visit-sahara-desert.html">best time to visit the Sahara</a>.</p>')

rx(r'(<h2 id="sdh-days-title">).*?</h2>', lambda m: m.group(1) + 'How Many Days for a Sahara Tour?</h2>')
days = [('Best for a tight schedule', 'If your trip is short',
         'You ride, sleep in the dunes and see the sunrise. Both days are mostly driving. Start ' + L('tours/2-day-marrakech-to-merzouga-desert-tour.html', 'in Marrakech') + ' or ' + L('tours/2-day-fes-to-merzouga-desert-tour.html', 'in Fes') + '.'),
        ('Best for first-timers', 'If it is your first time',
         'From Marrakech, a night in the Dades Valley breaks the road before the dunes. Come ' + L('tours/3-days-desert-tour-marrakech-to-merzouga.html', 'back to Marrakech') + ' or ' + L('tours/3-day-marrakech-to-fes-desert-tour.html', 'finish in Fes') + '.'),
        ('Best for a relaxed pace', 'If you want shorter drives',
         'The ' + L('tours/4-day-marrakech-to-merzouga-desert-tour.html', '4-day round trip') + ' never drives more than about 6 hours a day. The ' + L('tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html', '4-day tour to Fes') + ' adds a full day in Merzouga. In 7 days you ' + L('tours/7-day-marrakech-erg-chigaga-merzouga-tour.html', 'visit both dune seas') + '.')]
for old, new, txt in days:
    rx(rf'<p class="sdh-for">{re.escape(old)}</p><p>.*?</p>', f'<p class="sdh-for">{new}</p><p>{txt}</p>')

# city lists
def city(id_, h, *x):
    rx(rf'(<section class="section" id="{id_}">.*?<h2>).*?</h2><p class="sdh-lead m-paras">.*?</p>', lambda m: f'{m.group(1)}{h}</h2><p class="sdh-lead m-paras">{paras(*x)}</p>')
city('from-marrakech', 'Sahara Trips from Marrakech',
     'You leave in the morning and climb the Tizi n’Tichka pass over the High Atlas. The desert starts on the other side.',
     'Eleven tours follow this road. Seven go to Merzouga, and the others go to Zagora, Erg Chigaga or two deserts in one trip.',
     'For the stops and hours, see our ' + L('desert-tours-from-marrakech.html', 'desert tours from Marrakech') + ' page.')
city('from-fes', 'Sahara Trips from Fes',
     'From Fes you reach the dunes on the first day. The road passes cedar forest, the town of Midelt and the palms of the Ziz Valley.',
     'Three of the eight tours bring you back to Fes, and five finish in Marrakech.',
     'Our ' + L('desert-tours-from-fes.html', 'desert tours from Fes') + ' page describes the drive in full.')
city('from-other', 'Sahara Trips from Other Cities',
     'You do not have to begin in Marrakech or Fes. Twelve tours start in Errachidia, Agadir, Rabat, Merzouga, Casablanca or Ouarzazate.',
     'Errachidia airport is the nearest to Merzouga, only 2 hours by car.',
     'Look at the label on each photo. It tells you if the tour comes back or ends in another city.')

# tour cards: file -> (new title or None, text)
C = {
'2-day-marrakech-to-merzouga-desert-tour': (None, 'One night in the high dunes, with two long days on the road.'),
'2-day-marrakech-to-zagora-desert-tour': (None, 'Less driving than Merzouga, and a camp among low dunes.'),
'3-day-marrakech-erg-chigaga-tour': (None, 'By 4×4 to a remote camp, then home across a dry lake.'),
'3-days-desert-tour-marrakech-to-merzouga': ('3-Day Desert Tour from Marrakech to Merzouga', 'Sleep in the Dades Valley, then in the Merzouga dunes.'),
'3-day-marrakech-to-fes-desert-tour': ('3-Day Marrakech to Fes Desert Tour', 'See the gorges and the dunes, then say goodbye in Fes.'),
'4-day-marrakech-erg-chigaga-tour': ('4-Day Marrakech to Erg Chigaga Desert Tour', 'The remote dunes, with a night in Ouarzazate on the way back.'),
'4-day-marrakech-to-merzouga-desert-tour': (None, 'Two gorges on the way out, the Draa Valley on the way back.'),
'4-day-marrakech-to-fes-desert-tour-via-merzouga': ('4-Day Marrakech to Fes Desert Tour', 'Two nights in Merzouga, with a full day around the dunes.'),
'5-day-marrakech-to-fes-sahara-desert-tour': ('5-Day Marrakech to Fes Desert Tour', 'A free day in Merzouga and a guided walk in the Fes medina.'),
'6-day-marrakech-zagora-ouzina-merzouga-tour': ('6-Day Marrakech to Zagora, Ouzina &amp; Merzouga Tour', 'By 4×4 on the old Paris–Dakar track, from Zagora to Merzouga.'),
'7-day-marrakech-erg-chigaga-merzouga-tour': ('7-Day Marrakech to Erg Chigaga &amp; Merzouga Tour', 'Both great dune seas, joined by the desert tracks of Ouzina.'),
'2-day-fes-to-merzouga-desert-tour': (None, 'Down the Ziz Valley, one night in camp and back to Fes.'),
'2-day-fes-to-marrakech-desert-tour': (None, 'Change cities in two days, with a camp night in between.'),
'3-day-fes-to-merzouga-desert-tour': (None, 'A whole day by 4×4 around the dunes between the two drives.'),
'3-day-fes-to-marrakech-desert-tour': (None, 'Sleep in the dunes first, then in the Dades Valley.'),
'4-day-fes-desert-tour': ('4-Day Fes Desert Tour', 'A full day in Merzouga, then a night at the Todra Gorge.'),
'4-day-fes-to-marrakech-desert-tour': (None, 'Dunes, gorges and kasbahs, then a free day in Marrakech.'),
'5-day-fes-to-marrakech-desert-tour': ('5-Day Fes to Marrakech Desert Tour', 'Two nights in Merzouga, then one beside Aït Ben Haddou.'),
'10-day-merzouga-desert-nomad-experience': ('10-Day Morocco Tour from Fes', 'Sleep one night with a nomad family and one in a dune camp.'),
'3-day-errachidia-to-merzouga-desert-tour': ('3-Day Errachidia to Merzouga Desert Tour', 'Land at Errachidia and see the dunes two hours later.'),
'4-day-errachidia-to-merzouga-desert-tour': ('4-Day Errachidia to Merzouga &amp; Todra Gorge', 'Two nights in Merzouga and one under the Todra cliffs.'),
'5-day-errachidia-to-marrakech-desert-tour': (None, 'Fly in close to the dunes and fly home from Marrakech.'),
'3-day-desert-tour-from-agadir': (None, 'Leave the coast, sleep at Aït Ben Haddou, then in the dunes.'),
'4-day-desert-tour-agadir-merzouga-marrakech': ('4-Day Desert Tour from Agadir to Marrakech', 'Through the Draa Valley to the dunes, back by two gorges.'),
'5-day-desert-tour-agadir-merzouga-errachidia-airport': ('5-Day Desert Tour from Agadir to Merzouga', 'A full 4×4 day in the desert, then a short drive to the airport.'),
'3-day-desert-tour-rabat-merzouga-rabat': (None, 'One camp night, then Midelt and Roman Volubilis on the way.'),
'3-day-desert-tour-rabat-merzouga-marrakech': (None, 'From the capital to the dunes, then west to Marrakech.'),
'merzouga-to-fes-tour': (None, 'Spend a night in the dunes, then ride to Fes in daylight.'),
'merzouga-to-marrakech-tour': (None, 'A camp night first, then a night in the Dades Valley.'),
'4-day-casablanca-to-merzouga-desert-tour': (None, 'Visit the Hassan II Mosque and Rabat on your way to the dunes.'),
'2-day-ouarzazate-to-merzouga-desert-tour': (None, 'Out by the Todra Gorge, home by the southern oases.'),
}
B = {  # best four: own text
'3-days-desert-tour-marrakech-to-merzouga': 'Start here if you fly in and out of Marrakech.',
'3-day-marrakech-to-fes-desert-tour': 'A new road every day, all the way to Fes.',
'3-day-fes-to-marrakech-desert-tour': 'You reach the dunes on the very first evening.',
'2-day-marrakech-to-merzouga-desert-tour': 'The quick way to the high dunes. Take 3 days if you can.',
}
ALT = {
'merzouga-dune-walk-red.jpg': 'Woman in a red dress walking up a dune ridge in Merzouga',
'desert-acacia-camels.jpg': 'Camels in the shade of an acacia tree on the stony desert plain',
'sahara-dunes-grass-tufts.jpg': 'Rippled orange dunes with tufts of desert grass',
'hero-desert-caravan.webp': 'Traveller sitting on the sand as a long camel caravan passes',
'dades-valley-red-green.jpg': 'Old kasbah above the green gardens of the Dades Valley',
'desert-mesa.jpg': 'Flat-topped mountain on the empty desert plain',
'erg-chebbi-camel-caravan-big-dune.jpg': 'Camel caravan in front of the big dune of Erg Chebbi',
'dades-red-valley.jpg': 'Red rock slopes and green trees in the Dades Valley',
'ait-ben-haddou-walk.jpg': 'Traveller in a lane below the kasbahs of Aït Ben Haddou',
'grand-desert-plateau.jpg': 'Two travellers looking over a wide desert plateau',
'camel-trek.webp': 'Camel riders in silhouette after sunset',
'merzouga-camel-ride-dunes.jpg': 'Two camel riders and their guide among the Merzouga dunes',
'sahara-caravan-ridge-golden.jpg': 'Camel caravan on a dune ridge under golden clouds',
'rissani-market-street.jpg': 'Covered street in the market of Rissani',
'desert-camp-dunes.jpg': 'Desert camp with white tents between the dunes',
'sahara-fossils-guide.jpg': 'Two men looking at fossils laid out on the desert ground',
'dades-valley-villages.jpg': 'Villages and green fields at the bottom of the Dades Valley',
'todra-gorge-walk.jpg': 'People walking under the high cliffs of the Todra Gorge',
'grand-remote-desert-hikers.jpg': 'Small group walking across a green desert plain below the mountains',
'nomad-tent-tea.jpg': 'Two travellers resting inside a nomad tent',
'khamlia-gnawa.jpg': 'Gnawa musicians in white playing in the village of Khamlia',
'dades-gorge-winding-road.jpg': 'Bends of the road in the Dades Gorge',
'tinghir-oasis-kasbahs.jpg': 'Kasbahs above the palm oasis of Tinghir',
'desert-camp-aerial-circular.jpg': 'Desert camp seen from above, with its tents in a circle',
'rissani-spice-market.jpg': 'Spice stall in the market of Rissani',
'rabat-hassan-tower-columns.jpg': 'Hassan Tower and its stone columns in Rabat',
'erg-chebbi-man-blue-gandoura.jpg': 'Man in a blue gandoura giving two thumbs up in the dunes',
'merzouga-white-camel.jpg': 'White camel and a traveller at the foot of the Merzouga dunes',
'merzouga-camel-ride-group.jpg': 'Guide in blue leading two camels across the sand in Merzouga',
'merzouga-dunes.webp': 'Woman leading a white camel below an orange dune',
'ouarzazate-taourirt.jpg': 'Taourirt Kasbah in Ouarzazate under a blue sky',
'grand-desert-camp-camel.jpg': 'Traveller stroking a camel, seen from inside a desert tent',
'luxury-camp-night.jpg': 'Red carpet and lanterns between luxury desert tents at night',
'luxury-camp-aerial.webp': 'Small desert camp of white tents seen from the air',
'agafay-aerial.jpg': 'Agafay camp with a pool, seen from the air',
'merzouga-4x4-day-tour-dunes.jpg': 'White 4×4 crossing the desert near Merzouga',
'merzouga-quad-biking.jpg': 'Riders in helmets on quads in the orange dunes',
'merzouga-buggy-dunes.jpg': 'Desert buggy turning in a cloud of sand',
'sahara-camp-night.webp': 'Desert camp with lanterns lit at dusk',
}
order, seen = [], set()
def card(m):
    a, href, mid = m.group(0), m.group(1), None
    k = href[6:-5]
    best = m.start() < s0.find('id="from-marrakech"')
    if k in C:
        t, d = C[k]
        if t: a = re.sub(r'(<h3 class="htour__title">).*?</h3>', lambda x: x.group(1) + t + '</h3>', a, flags=re.S)
        d = B[k] if best else d
        a = re.sub(r'(<p class="htour__desc">).*?</p>', lambda x: x.group(1) + d + '</p>', a, flags=re.S)
        if not best:
            seen.add(k); order.append((k, html.unescape(re.search(r'htour__title">(.*?)</h3>', a, re.S)[1])))
    elif k in X:
        t, d, facts = X[k]
        a = re.sub(r'(<h3 class="htour__title">).*?</h3>', lambda x: x.group(1) + t + '</h3>', a, flags=re.S)
        a = re.sub(r'(<p class="htour__desc">).*?</p>', lambda x: x.group(1) + d + '</p>', a, flags=re.S)
        for o, n in facts:
            assert a.count(o) == 1, (k, o); a = a.replace(o, n)
        seen.add(k)
    else: raise SystemExit(k)
    def alt(x):
        return x.group(1) + ALT[x.group(2)] + '"'
    return re.sub(r'(<img src="/assets/images/([\w.-]+)" alt=")[^"]*"', alt, a)
X = {
'merzouga-desert-camp-camel-ride': ('Overnight Camel Trek in Merzouga', 'Ride in at sunset, sleep in Erg Chebbi, ride out at sunrise.', [('Own bathroom', 'Bathroom in the tent')]),
'merzouga-luxury-desert-camp': ('Merzouga Luxury Desert Camp', 'A large tent and a real shower, for a special night.', [('Hot shower in the tent', 'Private hot shower')]),
'erg-chigaga-luxury-desert-camp': ('Erg Chigaga Luxury Camp', 'Few people come this far. At night you hear only the wind.', [('Own bathroom', 'Bathroom in the tent'), ('2 h off-road by 4×4', '2 hours off-road by 4×4')]),
'agafay-desert-camp-overnight': ('Agafay Desert Overnight', 'A camp night when you have no time for the Sahara.', [('Own bathroom', 'Bathroom in the tent'), ('Stony desert, no dunes', 'Stone hills, no dunes')]),
'merzouga-4x4-desert-day-tour': ('Merzouga 4x4 Tour', 'A full day around Erg Chebbi. Plan one more night in Merzouga.', [('Tea with a nomad family', 'Nomad family visit'), ('Gnawa music in Khamlia', 'Music in Khamlia')]),
'merzouga-quad-biking': ('Quad Biking in Merzouga', 'Drive your own quad and follow your guide over the sand.', [('Drivers 16 and over', 'Drivers from 16')]),
'merzouga-buggy-tour': ('Merzouga Buggy Tour', 'Sit side by side with seat belts on. Good for families.', [('2 seats, or a family 4', '2 or 4 seats')]),
'merzouga-stargazing-night': ('Stargazing in Merzouga', 'Look at the planets through a telescope with a guide.', [('Pairs with a camp night', 'Hotel pick-up')]),
}
s0 = s
s = re.sub(r'<article class="htour"[^>]*><a class="htour__link" href="(tours/[^"]+)">.*?</article>', card, s, flags=re.S)
assert seen == set(C) | set(X), (set(C) | set(X)) ^ seen
assert len(order) == 31

lead('sdh-camps-title', 'Desert Camps in Morocco',
     'Every tour above includes its camp night. If you travel on your own, you can also book one night with us.',
     'Merzouga is the easiest to reach, and a normal car can drive to the village. Erg Chigaga needs a 4×4 and more time. Agafay fits a short stay in Marrakech.',
     'Not sure about the level? Compare a ' + L('blog/luxury-vs-standard-desert-camp.html', 'luxury and a standard camp') + '.')

rx(r'(<h2 id="sdh-every-title">).*?</h2>', lambda m: m.group(1) + 'What’s Included in a Desert Tour</h2>')
for oh, nh, t in [('Camels at Sunset', 'Camel Ride', 'About one hour through the dunes, timed for the sunset.'),
                  ('Camps in the Dunes', 'Desert Camp Night', 'A tent with a real bed, dinner by the fire and breakfast. ' + L('#camps', 'Compare the camps')),
                  ('Sandboarding', 'Sandboarding', 'Borrow a board at the camp and slide down. It is free.'),
                  ('One Driver-Guide', 'Driver-Guide', 'One English-speaking local drives you and knows every stop.'),
                  ('Price Agreed First', 'What You Pay on the Way', 'Lunches, entrance fees and tips are extra. Each tour page lists them.'),
                  ('Comfortable Vehicles', 'Private Vehicle', 'A 4×4 or minivan with air conditioning and hotel pick-up.')]:
    rx(rf'<h3>{oh}</h3>\s*<p>.*?</p>', f'<h3>{nh}</h3>\n          <p>{t}</p>')

lead('sdh-extras-title', 'Activities to Add in the Desert',
     'These four start in Merzouga, close to the camps. A quad or buggy ride takes 1 or 2 hours, so it fits before the camels.',
     'The 4×4 tour fills a whole day. Stargazing starts after dinner, when the sky is black.',
     'Do you want more time on a camel? Ask us about the ' + L('tours/merzouga-camel-trek-2-nights.html', '2-night camel trek') + '.')
rx(r'<p class="sdh-note">On a short tour.*?</p>', '<p class="sdh-note">Choose your activity before you travel. We then fix the hours around your route.</p>')

rx(r'(<h2 id="sdh-ps-title">).*?</header>', lambda m: m.group(1) + 'Private or Shared Desert Tour?</h2>\n        <p class="sdh-lead m-paras">' + paras(
    '<b>On a private tour</b>, the car waits for you and nobody else. Leave a little later, stay longer at the gorge or skip a stop.',
    'It is the better choice for families, couples and anyone who dislikes being rushed. All 31 tours in our lists are private.') + '</p>\n        <p class="sdh-lead m-paras">' + paras(
    '<b>On a shared tour</b>, you buy one seat in a minibus. You pay less, and you may meet other travellers. The route and the hours are the same for everyone.',
    'If your budget comes first, look at our ' + L('tours/3-day-marrakech-merzouga-group-tour.html', '3-day shared tour from Marrakech') + '.') + '</p>\n      </header>')

rx(r'<h3>Already in Merzouga\?</h3><p>.*?</p>', '<h3>Already in Merzouga?</h3><p>You do not need a full tour. Book a ' + L('tours/merzouga-sunset-camel-ride.html', 'sunset camel ride') + ', a camp night or a day by 4×4, and meet us in the village.</p>')
rx(r'>Things to Do in Merzouga</a></div>\s*</div>\s*<div class="dtl-combine__box">', lambda m: m.group(0).replace('Things to Do in Merzouga', 'Merzouga Activities'))
rx(r'<h3>One free evening in Marrakech\?</h3><p>.*?</p>', '<h3>Only one evening in Marrakech?</h3><p>Ride a camel in the stone desert of ' + L('destinations/agafay.html', 'Agafay') + ', then stay for dinner and a fire show. You sleep back in Marrakech.</p>')
rx(r'>Agafay at Sunset</a>', '>Agafay Camel Ride &amp; Dinner</a>')

# enquiry + FAQ
rx(r'(<h2 id="sdh-enq-title">Send an Enquiry</h2>\s*<p class="sdh-lead m-paras">).*?</p>', lambda m: m.group(1) + paras('Give us your dates, your first city and your last one.', 'We answer with the route that fits.') + '</p>')
FAQ = [
('How far is the Sahara from Marrakech? Can we go for a day?', 'Merzouga is about 560 km away, which means 9 to 10 hours by car. Zagora takes about 7. That is too far for one day. With a single free day, go to <a href="tours/marrakech-agafay-desert-day-trip.html">Agafay</a>, a stone desert 40 minutes away.'),
('Are 2 days enough for the Sahara, or do we need 3?', 'Two days give you one camp night and one sunrise, but you sit in the car for most of both days. Three days from Marrakech feel calmer. If you hesitate, read <a href="blog/3-days-vs-4-days-marrakech-to-merzouga.html">3 or 4 days to Merzouga</a>.'),
('Do we have to ride a camel?', 'No. A 4×4 can drive you to the camp instead. Tell us before the trip, so the car is ready when you reach the dunes.'),
('Do the desert camps have private bathrooms?', 'In Merzouga, yes, in every tent. In Zagora, the standard camp has shared bathrooms. The midrange and luxury camps there have one inside the tent. Each tour page shows the choices.'),
('How cold does the desert get at night?', 'From December to February, expect about 0 to 5 °C in the dunes. You get thick blankets, and a warm jacket helps at sunrise. If you want a heater, ask us before you book and we look for a camp that has one.'),
('Can we bring our suitcases to the camp?', 'Leave them in the vehicle and take one small bag. Pack warm clothes, a scarf, a toothbrush, your medicine and a phone charger.'),
('Is a desert tour suitable for children?', 'Yes. Children under about 5 share a camel with a parent, or you go to the camp by 4×4. The <a href="tours/6-day-morocco-family-tour-marrakech-merzouga.html">6-day family tour</a> keeps the first days short. We also wrote a <a href="blog/sahara-desert-with-kids.html">guide to the Sahara with kids</a>.'),
('What if someone gets car sick?', 'The road over the High Atlas has many bends. Give that person the front seat and ask for a break at any time. The <a href="tours/4-day-marrakech-to-merzouga-desert-tour.html">4-day Merzouga round trip</a> has shorter drives each day.'),
('Will the driver take us to shops?', 'No, we do not plan shopping stops. Some routes pass the market in Rissani, and there you decide if you buy anything. If you want a carpet or argan oil, ask your driver-guide.'),
('Is the Sahara in Morocco safe to visit?', 'Yes. The main roads are paved, with police checkpoints on the way. Your driver-guide travels with you from start to end. Carry your passport, because officers sometimes ask for it.'),
('How do I book and pay?', 'Send your dates with the form or on WhatsApp. A 20–30% deposit by bank transfer confirms the tour. You pay the rest when you arrive, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.'),
]
ic = re.search(r'<span class="hfaq-item__ic">.*?</span>', s, re.S)[0]
items = '\n'.join(f'''          <details class="hfaq-item"{' open' if i == 0 else ''}>
            <summary><h3>{q}</h3>{ic}</summary>
            <div class="hfaq-item__a"><p>{a}</p></div>
          </details>''' for i, (q, a) in enumerate(FAQ))
rx(r'(<h2 id="sdh-faq-title">).*?</h2>', lambda m: m.group(1) + 'Morocco Desert Tour FAQ</h2>')
rx(r'(<div class="hfaq__list">\n).*?</details>\n(\s*</div>\s*<div class="hdest__more hfaq__more">)', lambda m: m.group(1) + items + '\n' + m.group(2))

rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Need Help Choosing a Desert Tour?</h2><p>Write to us with your flights and your number of days. We suggest one route, and tell you why.</p>')
rx(r'alt="Camel caravan crossing the Erg Chebbi dunes at sunset"', 'alt="Riders on camels along a dune crest in Erg Chebbi, under sunset clouds"')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Sahara Desert Tour</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Tell us when you come. We plan the road, the camels and the camp.</p>')

plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
def ld(m):
    d = json.loads(m.group(1))
    if d['@type'] == 'ItemList':
        d['itemListElement'] = [{'@type': 'ListItem', 'position': i, 'url': f'https://moroccotourshub.com/tours/{k}.html', 'name': n} for i, (k, n) in enumerate(order, 1)]
    elif d['@type'] == 'FAQPage':
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in FAQ]
    else: return m.group(0)
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc>\s*<lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1, n
open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(plain(a)), q[:30]) for q, a in FAQ])
