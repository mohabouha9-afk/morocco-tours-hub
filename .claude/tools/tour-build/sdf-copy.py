# One-off: new copy for desert-tours-from-fes.html (brief approved 2026-12-24). Never re-run on the finished page.
import re, json, html
P = 'desert-tours-from-fes.html'
s = open(P, encoding='utf8', newline='').read()
def rx(pat, rep, n=1):
    global s
    s, k = re.subn(pat, rep if callable(rep) else (lambda m: rep), s, flags=re.S)
    assert k == n, (k, pat[:90])
L = lambda h, t: f'<a class="sdh-link" href="{h}">{t}</a>'
paras = lambda *a: ' '.join(f'<span>{x}</span>' for x in a)

TITLE = 'Desert Tours from Fes to Merzouga | Private, 2 to 10 Days'
META = 'Private desert tours from Fes to the Merzouga dunes, 2 to 10 days. Compare Fes desert tours by driving hours, and end in Fes or Marrakech.'
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*', lambda m: m[1] + TITLE, 2)
rx(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*', lambda m: m[1] + META, 3)
rx(r'(<meta name="keywords" content=")[^"]*', lambda m: m[1] + 'desert tours from Fes, Fes desert tours, Sahara desert tours from Fes, Merzouga desert tour from Fes, desert tour from Fes to Marrakech, Fez desert tour')

# hero and trust bar
rx(r'(<img src="/assets/images/ziz-valley-plateau\.jpg" alt=")[^"]*', lambda m: m[1] + 'Two travellers at a wide desert viewpoint on one of our desert tours from Fes')
rx(r'(<h1>Desert Tours from Fes<span class="script">).*?</span>', lambda m: m[1] + 'To Merzouga and the Erg Chebbi dunes</span>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>', lambda m: m[1] + 'Have breakfast in Fes and watch the sun set over the Sahara. Your car crosses cedar forest, high plains and a valley full of palms. Then a camel takes you to your camp.</p>')
for b, t in [('Riad pick-up', 'We come to your hotel or medina gate.'), ('One driver-guide', 'With you for the whole trip.'),
             ('No shopping stops', 'We never take you to a sales room.'), ('Free cancellation', 'Up to 24 hours before departure.')]:
    rx(r'<b>' + b + r'</b><small>.*?</small>', f'<b>{b}</b><small>{t}</small>')

# intro
rx(r'(id="sdm-intro-title">Private Fes Desert Tours</h2>\s*<p class="m-paras">).*?</p>', lambda m: m[1] + paras(
    'All our Fes desert tours go to Merzouga, where the Erg Chebbi dunes rise to about 150 m.',
    'You travel with your own driver-guide, and nobody else joins your car.',
    'The big choice is where to finish. Come back to Fes for your flight, or carry on to Marrakech past gorges and old kasbahs.') + '</p>')

# list
rx(r'(<h2 id="sdm-all-title">).*?</h2>(<p class="tsec__lead sdm-lead m-paras">).*?</p>', lambda m: m[1] + 'Merzouga Desert Tours from Fes</h2>' + m[2] + paras(
    'Choose from eight private tours.',
    'Our travellers book the first three most: 3 days to Marrakech, 3 days with a return to Fes, and the quick 2-day trip.',
    'Sort them by length or by where they end. No time for the desert? See all our ' + L('tours/morocco-tours-from-fes.html', 'tours from Fes') + '.') + '</p>')
CARDS = [
 ('3-day-fes-to-marrakech-desert-tour', '3-Day Fes to Marrakech Desert Tour', 'Dunes on night one, then gorges and kasbahs on the way south.', 'Desert camp between the Merzouga dunes'),
 ('3-day-fes-to-merzouga-desert-tour', '3-Day Fes to Merzouga Desert Tour', 'Two nights and a full day by the dunes before you return.', 'Market street in Rissani, near Merzouga'),
 ('2-day-fes-to-merzouga-desert-tour', '2-Day Fes to Merzouga Desert Tour', 'One sunset, one camp, one sunrise. Back in Fes on day two.', 'Camel ride over the dunes at Merzouga'),
 ('2-day-fes-to-marrakech-desert-tour', '2-Day Fes to Marrakech Desert Tour', 'Sleep in the Sahara and reach Marrakech the next evening.', 'Camel caravan on a golden Sahara ridge'),
 ('4-day-fes-desert-tour', '4-Day Fes Desert Tour', 'A slow desert day, then a night at the Todra Gorge.', 'Guide showing fossils in the Sahara'),
 ('4-day-fes-to-marrakech-desert-tour', '4-Day Fes to Marrakech Desert Tour', 'Dunes, Dades Valley and Aït Ben Haddou, then a Marrakech day.', 'Villages in the Dades Valley'),
 ('5-day-fes-to-marrakech-desert-tour', '5-Day Fes to Marrakech Desert Tour', 'After day one, you never drive more than about 5 hours.', 'Walkers in the Todra Gorge'),
 ('10-day-merzouga-desert-nomad-experience', '10-Day Morocco Tour from Fes', 'A night with a nomad family and three nights in Marrakech.', 'Nomad family tent near the Erg Chebbi dunes'),
]
for f, n, d, a in CARDS:
    def card(m):
        c = m[0]
        c = re.sub(r'(<h3 class="htour__title">).*?</h3>', lambda k: k[1] + n + '</h3>', c, flags=re.S)
        c = re.sub(r'(<p class="htour__desc">).*?</p>', lambda k: k[1] + d + '</p>', c, flags=re.S)
        c = re.sub(r'(<img [^>]*alt=")[^"]*', lambda k: k[1] + a, c)
        if f.startswith('10-day'):
            c, k = re.subn(r'/assets/images/grand-remote-desert-hikers\.jpg("[^>]*) width="800" height="600"', r'/assets/images/nomad-tent-erg-chebbi.webp\1 width="941" height="718"', c); assert k == 1
        return c
    rx(r'<a class="htour__link" href="tours/' + f + r'\.html">.*?</article>', card)

# route
rx(r'<h2 id="sdm-route-title">.*?</h2>', '<h2 id="sdm-route-title">The Drive from Fes to Merzouga</h2><p class="sdm-lead">Merzouga is about 470 km from Fes. Allow 8 to 9 hours with stops. You arrive late in the afternoon, in time for the camels.</p>')
for h, t in [('Fes', 'We leave at about 07:30'), ('Ifrane', 'Coffee in a mountain town'), ('Cedar forest', 'Wild macaques: look, don’t feed'),
             ('Midelt', 'Lunch, about 200 km from Fes'), ('Ziz Valley', 'Palm groves between red cliffs'), ('Merzouga', 'Camels at the edge of the sand')]:
    rx(r'(<li class="sdm-route__stop">(?:(?!</li>).)*?<h3>)' + h + r'</h3><p>.*?</p>', lambda m: m[1] + f'{h}</h3><p>{t}</p>')

# days
rx(r'(<h2 id="sdm-days-title">).*?</h2>', lambda m: m[1] + 'How Many Days for a Fes Desert Tour?</h2>')
rx(r'(id="sdm-days-title">.*?<p class="sdm-days__lead">).*?</p>', lambda m: m[1] + 'Three days suit most first trips. The long drive is on day one, so each extra day is an easier one. Below are the hours in the car, day by day.</p>')
def day(n, em, items, facts):
    ul = ''.join(f'<li>{x}</li>' for x in items)
    dl = '\n            '.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    rx(r'<h3><b>' + str(n) + r'</b> days.*?</h3>(\s*)<ul class="sdm-day__list">.*?</ul>(\s*)<dl class="sdm-day__facts">.*?</dl>',
       lambda m: f'<h3><b>{n}</b> days {em}</h3>{m[1]}<ul class="sdm-day__list">{ul}</ul>{m[2]}<dl class="sdm-day__facts">\n            {dl}{m[2]}</dl>')
day(2, '', ['Camel ride at sunset', 'Dinner, fire and a night in camp', 'Sunrise from the top of a dune'],
    [('Choose it if:', 'You have one free night'), ('Hours, back to Fes:', '8 h, then 8 h'), ('Hours, to Marrakech:', '8 h, then 10 h')])
day(3, '<em>Good first choice</em>', ['The same night in the dunes', 'Back to Fes: nomad tea, Gnawa music and a second night', 'To Marrakech: Todra Gorge and Dades Valley'],
    [('Choose it if:', 'This is your first time in the Sahara'), ('Hours, back to Fes:', '8–9 h, 1–2 h, 8–9 h'), ('Hours, to Marrakech:', '8–9 h, 5 h, 6–7 h')])
day(4, '', ['The same night in the dunes', 'Back to Fes: a desert day and a night at the Todra Gorge', 'To Marrakech: the kasbah road and a day in the city'],
    [('Choose it if:', 'You like time to stop and walk'), ('Hours, back to Fes:', '8 h, a desert day, 4 h, 8–9 h'), ('Hours, to Marrakech:', '8–9 h, 5 h, 6–7 h, a city day')])
rx(r'<p class="sdm-daycards__more">.*?</p>', '<p class="sdm-daycards__more">Have longer? The ' + '<a href="tours/5-day-fes-to-marrakech-desert-tour.html">5-day tour to Marrakech</a> adds a full day in Merzouga. The <a href="tours/10-day-merzouga-desert-nomad-experience.html">10-day tour</a> starts with a day in Fes and drives south on day two.</p>')

# included
rx(r'(<h2 id="sdm-inc-title">).*?</h2>', lambda m: m[1] + 'What Every Tour from Fes Includes</h2>')
rx(r'(id="sdm-inc-title">.*?<p class="sdm-days__lead">).*?</p>', lambda m: m[1] + 'You get these six things on all eight tours. Lunch is not included, so you eat where you like, for about €10–15 each. Tips and entrance fees are also extra.</p>')
for a, b, c in [
  ('Private for your group', 'Your Own Car', 'An air-conditioned 4×4 or minivan. No strangers on board.'),
  ('Driver-guide, your pace', 'An English-Speaking Driver-Guide', 'Local, patient and happy to stop for a photo.'),
  ('Pick-up in Fes', 'Pick-Up in Fes', 'At your hotel, or at the gate closest to your riad.'),
  ('A night in the desert', 'A Night in an Erg Chebbi Camp', 'New to camping? Read ' + L('blog/sleeping-in-a-sahara-desert-camp.html', 'what a camp night is like') + '.'),
  ('Camel and sandboard', 'Camel Ride and Sandboard', 'About 45 minutes to 1 hour on the camel. Boards are at the camp.'),
  ('Breakfasts and dinners', 'Breakfasts and Dinners', 'Breakfast each day. Your tour page lists the dinners.')]:
    rx(r'<h3>' + a + r'</h3><p>.*?</p>', f'<h3>{b}</h3><p>{c}</p>')
rx(r'<h3>Already in Merzouga\?</h3><p>.*?</p>', '<h3>Merzouga to Fes</h3><p>Already in the south? Spend a night in the dunes, then ride north with us.</p>')
rx(r'(href="tours/merzouga-to-fes-tour\.html">)Merzouga to Fes</a></div>', lambda m: m[1] + 'See the 2-Day Tour</a></div>')
rx(r'<h3>Starting in Marrakech\?</h3><p>.*?</p>', '<h3>Desert Tours from Marrakech</h3><p>Landing in Marrakech first? Do the trip the other way and finish in Fes.</p>')
rx(r'(href="desert-tours-from-marrakech\.html">)Desert Tours from Marrakech</a></div>', lambda m: m[1] + 'See Marrakech Tours</a></div>')

# enquiry
rx(r'(<h2 id="sdm-enq-title">Send an Enquiry</h2>\s*<p class="sdm-lead m-paras">).*?</p>', lambda m: m[1] + paras('Give us your dates and the city you fly home from.', 'We suggest one tour and tell you why.') + '</p>')

# FAQ
T = 'tours/'
FAQ = [
 ('How far is Merzouga from Fes, and how long is the drive?', 'It is about 470 km. Plan 8 to 9 hours, with coffee in Ifrane, a walk in the cedar forest and lunch in Midelt. If you leave at 07:30, you reach the dunes before sunset.'),
 ('Can we visit the desert from Fes in one day?', 'No. The drive alone takes 8 hours each way, and there are no Sahara dunes closer to Fes. You need one night at least. With one free day, try the ' + L(T + 'fes-middle-atlas-day-trip.html', 'Middle Atlas day trip') + ' to Ifrane and the cedars.'),
 ('Are 2 days enough for the Sahara from Fes?', 'Yes, for one good night in the dunes. You also spend about 8 hours in the car on both days. If you can add a day, the ' + L(T + '3-day-fes-to-merzouga-desert-tour.html', '3-day round trip') + ' puts a full desert day between the two drives.'),
 ('Should we return to Fes or finish in Marrakech?', 'Look at your flight home. Flying from Fes? Take a round trip. Visiting Marrakech next? Finish there. The train takes about 7 hours and misses the south. Our 3-day tour takes you there past the Todra Gorge and Aït Ben Haddou.'),
 ('Can we split the long first day?', 'Yes. Ask us to add a night in Midelt, about halfway. It makes the tour one day longer, and we give you the new price before you book. This helps most with ' + L('blog/sahara-desert-with-kids.html', 'small children') + '.'),
 ('What happens if snow closes the road in winter?', 'It happens now and then between Azrou and Midelt, and rarely for long. Your driver-guide checks the road that morning. We then wait for it to open, or change the route with you. If you need an extra night, we agree the price first.'),
 ('Our riad is in the medina. Where do we meet, and what about bags?', 'Your driver-guide waits at the gate closest to your riad. We send you the place and time on WhatsApp the day before. In the desert, suitcases stay locked in the car and you take a small bag. They travel to Marrakech with you if you finish there.'),
 ('Do we have to ride a camel?', 'No. A 4×4 can drive you to the camp while the others ride. You all meet there for dinner. Just tell us when you book.'),
 ('Is there a bus or a train from Fes to Merzouga?', 'There is no train. One direct night bus takes 10 to 12 hours, so you cross the mountains in the dark. You must also book your camp and camels yourself. On our tours, you see the road by day.'),
 ('How do we book and pay?', 'Send us your dates on WhatsApp or by the form. Once we agree the tour, you pay a 20–30% deposit by bank transfer. You pay the rest when you arrive, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.'),
]
i0 = s.index('id="sdm-faq-title"')
ic = re.search(r'<span class="hfaq-item__ic">.*?</svg></span>', s[i0:], re.S)[0]
items = ''.join(f'          <details class="hfaq-item"{" open" if i == 0 else ""}>\n            <summary><h3>{q}</h3>{ic}</summary>\n            <div class="hfaq-item__a"><p>{a}</p></div>\n          </details>\n' for i, (q, a) in enumerate(FAQ))
rx(r'(<h2 id="sdm-faq-title">).*?(</h2>.*?<div class="hfaq__list">\n).*?(        </div>\s*<div class="hdest__more hfaq__more">)', lambda m: m[1] + 'FAQ: Desert Tours from Fes' + m[2] + items + m[3])

# closing
rx(r'(<h2 id="dtl-comb">).*?</h2><p>.*?</p>', lambda m: m[1] + 'Need Help Choosing a Tour from Fes?</h2><p>Two days or four? Round trip or Marrakech? Write to us and a person who knows this road will answer.</p>')
rx(r'(<img class="hcta__bg"[^>]*alt=")[^"]*', lambda m: m[1] + 'Camels walking in line over the Erg Chebbi dunes at sunset')
rx(r'(<h2 id="hcta-title">).*?</h2>(\s*)<p class="hcta__sub">.*?</p>', lambda m: m[1] + 'Book a Desert Tour from Fes</h2>' + m[2] + '<p class="hcta__sub">Tell us your dates and how many you are. You get a route and one full price.</p>')

# JSON-LD
txt = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
dump = lambda d: '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
C = {'@context': 'https://schema.org'}
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ItemList".*?</script>', dump({**C, '@type': 'ItemList', 'name': 'Desert tours from Fes', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'https://moroccotourshub.com/tours/{f}.html', 'name': n} for i, (f, n, *_ ) in enumerate(CARDS)]}))
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>', dump({**C, '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': txt(a)}} for q, a in FAQ]}))
open(P, 'w', encoding='utf8', newline='').write(s)
print('ok')
