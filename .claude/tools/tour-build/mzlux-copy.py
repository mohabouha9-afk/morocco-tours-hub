# Rewrites the copy of tours/merzouga-luxury-desert-camp.html from the approved brief
# Later hand edits (2026-12-24): stray hero fact removed, programme and FAQ texts shortened, BreadcrumbList added.
# (.claude/research/merzouga-luxury-camp-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html
import json
import re

P = 'tours/merzouga-luxury-desert-camp.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')

TITLE = 'Merzouga Luxury Desert Camp: Private Tent and Camel Ride'
META = ('Spend a private night at a Merzouga luxury desert camp: your own bathroom, hot shower, '
        'dinner by the fire and a sunset camel ride or 4×4 to camp.')


def one(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


def rx(pat, new, n=1):
    """Replace exactly n matches; `new` is a plain string or a function."""
    global s
    s, c = re.subn(pat, new if callable(new) else (lambda m: new), s, flags=re.S)
    assert c == n, (c, pat[:90])


def h2(hid, text):
    rx(r'(<h2[^>]*id="%s"[^>]*>).*?</h2>' % hid, lambda m: m.group(1) + text + '</h2>')


def ticks(start, items):
    """Rewrite the first <ul> after `start`, keeping the icon already used in that list."""
    global s
    assert s.count(start) == 1, start
    i = s.index(start)
    a = s.index('<ul', i)
    b = s.index('</ul>', a)
    block = s[a:b]
    icon = re.search(r'<svg.*?</svg>', block, re.S).group(0)
    head = block[:block.index('>') + 1]
    s = s[:a] + head + ''.join('<li>%s<span>%s</span></li>' % (icon, t) for t in items) + s[b:]


# ---- head
rx(r'<title>.*?</title>', '<title>%s</title>' % TITLE)
rx(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % META)
for a in ('property="og', 'name="twitter'):
    rx(r'<meta %s:title" content="[^"]*">' % a, '<meta %s:title" content="%s">' % (a, TITLE))
    rx(r'<meta %s:description" content="[^"]*">' % a, '<meta %s:description" content="%s">' % (a, META))

# ---- hero
one('alt="Luxury desert tents lit up at night in the dunes"',
    'alt="Merzouga luxury desert camp at night, with lanterns along a red carpet between the tents"')
one('Hotel comfort, Sahara silence', 'Private Night in the Erg Chebbi Dunes')
one('<b>Overnight, sunset to morning</b>', '<b>One night, sunset to 9:00</b>')
one('<b>Merzouga or your hotel</b>', '<b>Merzouga village or your hotel</b>')

# ---- overview, facts, highlights
h2('dt-ov', 'A Private Night in an Erg Chebbi Luxury Camp')
rx(r'(<h2 class="dt-h2" id="dt-ov">.*?</h2>).*?(\n\s*</section>)', lambda m: m.group(1) + '''
        <p class="dt-lead">Sleep in a Merzouga luxury desert camp with a real bed and a hot shower inside your own tent. You ride in by camel as the sun sets behind you. Prefer not to ride? A 4×4 takes you instead.</p>
        <p class="dt-lead">Dinner is served in camp, and Berber drums follow around the fire. Before breakfast you walk up a dune and watch the first light reach the sand.</p>
        <p class="dt-lead dt-lap-only">This night is for travellers who come to Merzouga on their own, by rental car, bus or plane. You keep your route, and we take care of everything from late afternoon to the next morning. Before you pay a deposit, we write down the name of your camp, what your tent has and the full price. You know where you will sleep before you leave home.</p>''' + m.group(2))
h2('dt-gl', 'Camp Night at a Glance')
FACTS = [('Meeting', '1.5 h before sunset'), ('Way to camp', 'Camel or 4×4'), ('Bathroom', 'Private, in your tent'),
         ('Heating', 'In winter'), ('Meals', 'Dinner and breakfast'), ('Cancellation', 'Free up to 24 h before')]
it = iter(FACTS)
i, j = s.index('<dl class="dt-glance">'), s.index('</dl>')
gl, c = re.subn(r'<dt>.*?</dt><dd>.*?</dd>', lambda m: '<dt>%s</dt><dd>%s</dd>' % next(it), s[i:j])
assert c == 6, c
s = s[:i] + gl + s[j:]
h2('dt-hi', 'Camp Highlights')
one('<h3>Highlights</h3>', '<h3>Camp Highlights</h3>')
ticks('<h3>Camp Highlights</h3>', [
    'Sunset seen from the back of a camel', 'A private bathroom a few steps from your bed',
    'Hot dinner in the desert', 'Berber drums around the fire', 'A dark sky full of stars on clear nights',
    'First light over Erg Chebbi', 'And much more along the way'])

# ---- gallery
h2('dt-ga', 'Merzouga Camp Photos')
one('alt="9-Day Morocco Honeymoon Tour from Marrakech"', 'alt="Luxury camp of white tents beside the Erg Chebbi dunes, seen from above"')
one('alt="A private bathroom inside a luxury desert tent"', 'alt="Freestanding bathtub in a luxury tent with a window onto the dunes"')
one('<img src="/assets/images/luxury-camp-lantern-path.jpg" alt="A lantern-lit path through a luxury desert camp at night" width="800" height="600" loading="lazy">',
    '<img src="/assets/images/desert-camp-firepit-sunset.jpg" alt="Stone fire pit with cushioned seats and camp tents under an orange sunset" width="753" height="979" loading="lazy">')
one('<img src="/assets/images/desert-camp-lanterns.jpg" alt="Lanterns at a desert camp near Merzouga" width="1600" height="1067" loading="lazy">',
    '<img src="/assets/images/desert-camp-night-dunes.jpg" alt="Lit desert camp below dark dunes and a starry sky" width="706" height="898" loading="lazy">')

# ---- programme
h2('dt-pr', 'Your Overnight Camp Programme')
STEPS = [
    ('Meeting Point in Merzouga', 'We meet around 15:45 in winter and 18:00 in summer, about 1.5 hours before sunset. The exact time comes by WhatsApp the day before. Leave your car and large bags with us and bring one small bag.'),
    ('Sunset Camel Ride or 4×4', 'Your camel guide leads you over the sand and stops on a high ridge for the sunset. If someone in your group prefers the 4×4, you meet again at the camp.'),
    ('Check-In at the Luxury Tent', 'The team welcomes you with mint tea and shows you your tent. There is time to shower, change and charge your phone before dinner.'),
    ('Dinner and Berber Music', 'Dinner starts with soup or salads. A tagine or couscous follows, then fruit and pastries. The drums come out by the fire and stop around 23:00 in winter, or midnight in summer.'),
    ('Sunrise over Erg Chebbi', 'Set an alarm and climb the dune closest to camp. The sand changes from grey to orange in a few minutes. Want to sleep in? Nobody will wake you.'),
    ('Breakfast and Return to Merzouga', 'Shower, eat breakfast and pack without rushing. A camel or 4×4 brings you back to your car around 9:00, so the whole day is still ahead.')]
it2 = iter(STEPS)


def step(m):
    t, p = next(it2)
    return m.group(1) + '<h3>' + t + '</h3>' + m.group(2) + '<p>' + p + '</p></details>'


rx(r'(<span class="dt-prog__t">[^<]*</span>)<h3>[^<]*</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p></details>', step, 6)

# ---- included
h2('dt-in', 'What’s Included in Your Camp Night')
ticks('<h3>Included</h3>', [
    'One night in a private luxury tent', 'Bed made up with linens and blankets',
    'En-suite toilet, hot shower and towels', 'Heating in winter', 'Sockets to charge phones and cameras',
    'Camel ride with a guide, or a 4×4 to camp', 'Dinner and breakfast', 'Sandboards to borrow', 'Free parking in Merzouga'])
ticks('<h3>Not included</h3>', ['Your journey to Merzouga', 'Drinks', 'Tips, which are up to you', 'Travel insurance'])
ticks('<h3>Good to know</h3>', [
    'The plan is flexible: tell us what you prefer', 'Winter nights fall to 0–5 °C: pack a warm jacket and hat',
    'Hot water is limited: keep showers short', 'A small torch helps on the dune before sunrise',
    'Light sleeper? Ask for a tent far from the fire'])

# ---- camp
h2('dt-st', 'Our Luxury Camp in Merzouga')
rx(r'(<h2 class="dt-h2" id="dt-st">.*?</h2>\s*)<p class="dt-lead">.*?</p>',
   lambda m: m.group(1) + '<p class="dt-lead m-paras"><span>Many camps near Merzouga have almost the same name, so we tell you exactly which one is yours.</span> <span>This is the camp we book first, and the reasons we chose it.</span></p>')
rx(r'<tbody><tr><th scope="row">(<a [^>]*>Desert Luxury Camp</a>)</th>.*?</tbody>',
   lambda m: '<tbody><tr><th scope="row">' + m.group(1) + '</th><td>About 34 m², with a flushing toilet and hot shower</td><td>Heaters, night air conditioning and solar power by day</td></tr></tbody>')
rx(r'<p class="dt-acc__note">.*?</p>',
   '<p class="dt-acc__note">If it is full, we suggest a camp of the same level and you decide. Not sure you need luxury? Read our <a href="../blog/luxury-vs-standard-desert-camp.html">luxury vs standard camp comparison</a>.</p>')

# ---- make it your own / fit
rx(r'(id="dt-cu">Make It Your Own</h2>\s*)<p class="dt-lead">.*?</p>',
   lambda m: m.group(1) + '<p class="dt-lead">Add one of these before or after your night. We give you the price first.</p>')
ticks('id="dt-cu">', [
    'A table for two on the dunes', 'A birthday, honeymoon or proposal set-up',
    'A <a href="merzouga-stargazing-night.html">stargazing session with a telescope</a>',
    'A <a href="merzouga-quad-biking.html">quad ride</a> or <a href="merzouga-buggy-tour.html">buggy drive</a> before you check in',
    'A <a href="merzouga-4x4-desert-day-tour.html">4×4 day tour around the dunes</a> after breakfast',
    'A <a href="merzouga-transfers.html">private transfer to Fes or Marrakech</a> after breakfast'])
one('<h3 class="dt-h3">Is this for you?</h3>', '<h3 class="dt-h3">Is a Luxury Camp Right for You?</h3>')
ticks('<h3>Great for</h3>', [
    'Couples on a honeymoon or an anniversary', 'Anyone who wants their own shower and toilet',
    'Families who need proper beds'])
ticks('<h3>Think twice if</h3>', [
    'Is the price too high? The <a href="merzouga-desert-camp-camel-ride.html">Merzouga camp with camel ride</a> also has standard and deluxe tents',
    'Do you want dunes with very few people? Go to our <a href="erg-chigaga-luxury-desert-camp.html">Erg Chigaga camp</a>',
    'No car and starting in Marrakech? Take the <a href="3-days-desert-tour-marrakech-to-merzouga.html">3-day desert tour from Marrakech</a>'])

# ---- FAQ
h2('dt-fq', 'Merzouga Luxury Camp FAQ')
FAQ = [
    ('What makes a Merzouga camp luxury?',
     'The bathroom. It must be inside your tent and used only by you. We also look for hot water, a proper bed, heating and sockets. “Luxury” is not an official rating here, so always ask what the tent has.'),
    ('Where is the camp in the dunes?',
     'In Erg Chebbi, the dunes beside Merzouga. Camps stand in different spots, and some are close to a road. We send you the location of yours before you pay a deposit.'),
    ('Is the tent heated in winter?',
     'Yes, we book heated tents from December to February. Desert Luxury Camp uses electric or gas heaters. Canvas cools faster than a hotel room, so ask for extra blankets if you feel the cold.'),
    ('Is there air conditioning in summer?',
     'Desert Luxury Camp has it at night. In July and August the days can pass 40 °C and a tent stays warm late. Tell us your month, and we confirm the air conditioning and any extra cost in writing. For cooler nights, come between October and April.'),
    ('Can we go to the camp without a camel?',
     'Yes. A 4×4 can take you instead. You can also ride in at sunset and drive back in the morning. Tell us which you prefer when you book.'),
    ('Does the camp have Wi-Fi?',
     'Desert Luxury Camp has no Wi-Fi. Send your messages and save your maps in Merzouga village first. You can still charge your phone in the tent.'),
    ('Can we drink alcohol at the camp?',
     'The camp does not sell it. You may bring your own bottle, and the team gives you glasses. Buy it before you reach Merzouga.'),
    ('Can the camp cook vegetarian or gluten-free food?',
     'Yes, with notice. Tell us about any diet or allergy when you book, and we pass it to the cook. Simple meals for children are possible too.'),
    ('Is a luxury camp good for children?',
     'Yes. They can sandboard, play on the sand and go to bed when they are tired. Your bathroom is in the tent, so nobody walks across the camp at night. Send us their ages and we ask for the right beds.'),
    ('What if there is a sandstorm?',
     'Strong wind is possible, most often in spring. We check the weather that afternoon. If riding is not safe, you go by 4×4 and dinner is served inside. The camel ride can move to the morning if the wind drops.'),
    ('Should we stay one night or two?',
     'One night gives you the sunset, the stars and the sunrise. Stay two if you drove all day to get here. For two nights deeper in the sand, see our <a href="merzouga-camel-trek-2-nights.html">2-night camel trek</a>.'),
]
items = re.search(r'(<div class="hfaq__list dt-faq">\n)(.*?)(\n\s*</div>\n\s*</section>)', s, re.S)
ic = re.search(r'<span class="hfaq-item__ic".*?</span>', items.group(2), re.S).group(0)
row = '          <details class="hfaq-item"%s><summary><h3>%s</h3>%s</summary><div class="hfaq-item__a">%s</div></details>'
rows = [row % (' open' if k == 0 else '', q, ic, '<p>%s</p>' % a) for k, (q, a) in enumerate(FAQ)]
rows.append(row % ('', 'How do I book and pay?', ic,
    '<ol class="dt-steps"><li><b>Send your date</b> with the form or on WhatsApp, and tell us how you arrive.</li>'
    '<li><b>Pay a 20–30% deposit</b> by bank transfer. The rest is paid on the day, in cash (EUR, USD or MAD) or by card.</li></ol>'
    '<p>Cancellation is free up to 24 hours before your night.</p>'))
s = s[:items.start(2)] + '\n'.join(rows) + s[items.end(2):]

# ---- booking note, closing blocks
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>',
   lambda m: m.group(1) + 'The price depends on your date, your camp and the number of travellers.</p>')
one('>All things to do in Merzouga</a>', '>All Merzouga activities</a>')
h2('dtl-comb', 'Add a Merzouga Camp Night to Your Morocco Tour')
rx(r'(id="dtl-comb">[^<]*</h2>)<p>.*?</p>', lambda m: m.group(1) + '<p>Tell us your cities and dates. We plan the drive to the desert and book the camp on the right night.</p>')
one('I\'d%20like%20to%20add%20a%20day%20trip%20to%20my%20Morocco%20tour.', 'I\'d%20like%20to%20add%20a%20Merzouga%20camp%20night%20to%20my%20Morocco%20tour.')
h2('hcta-title', 'Book Your Luxury Camp in Merzouga')
rx(r'<p class="hcta__sub">.*?</p>', '<p class="hcta__sub">Send us your date and how you are arriving. We check the camp and send you the full price.</p>')

# ---- JSON-LD, built from the visible text
plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))


def ld(m):
    d = json.loads(m.group(1))
    if d['@type'] == 'TouristTrip':
        d['description'] = META
        for li, (t, _) in zip(d['itinerary']['itemListElement'], STEPS):
            li['item']['name'] = t
    elif d['@type'] == 'FAQPage':
        qa = [(q, plain(a)) for q, a in FAQ] + [('How do I book and pay?',
            'Send your date with the form or on WhatsApp, and tell us how you arrive. Pay a 20–30% deposit by bank transfer. '
            'The rest is paid on the day, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before your night.')]
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]
    else:
        return m.group(0)
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'


s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('ok', len(META), len(TITLE))
