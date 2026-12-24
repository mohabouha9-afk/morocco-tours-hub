# Rewrites the copy of tours/merzouga-desert-camp-camel-ride.html from the approved brief
# Later hand edits (2026-12-24): hero script line, bus FAQ and one overview sentence.
# (.claude/research/merzouga-camp-camel-ride-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-desert-camp-camel-ride.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-desert-camp-camel-ride.html'
TITLE = 'Overnight Camel Trek in Merzouga with a Desert Camp Night'
META = ('Book a private overnight camel trek in Merzouga: ride into Erg Chebbi at sunset, sleep in a desert camp, '
        'eat by the fire and see sunrise on the dunes.')
H1 = 'Overnight Camel Trek in Merzouga'


def rx(pat, new):
    global s
    n = len(re.findall(pat, s, re.S))
    assert n == 1, (n, pat[:90])
    s = re.sub(pat, (lambda m: new(m)) if callable(new) else (lambda m: new), s, flags=re.S)


def block(start, end, fn):
    global s
    a = s.index(start); b = s.index(end, a)
    s = s[:a] + fn(s[a:b]) + s[b:]


def ul(chunk, items):
    """Refill one <ul>, keeping each item's own icon."""
    lis = re.findall(r'<li>(<svg.*?</svg>)<span>.*?</span></li>', chunk, re.S)
    new = ''.join(f'<li>{lis[min(i, len(lis) - 1)]}<span>{t}</span></li>' for i, t in enumerate(items))
    return re.sub(r'(<ul[^>]*>).*?</ul>', lambda m: m.group(1) + new + '</ul>', chunk, count=1, flags=re.S)


def paras(*t):
    return '<p class="dt-lead m-paras">' + ' '.join(f'<span>{x}</span>' for x in t) + '</p>'


# head
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="overnight camel trek Merzouga, overnight camel ride Merzouga, Merzouga desert camp, Merzouga overnight camp, Erg Chebbi camp">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="Camels in the Erg Chebbi dunes at dusk"', 'alt="Overnight camel trek in Merzouga: a saddled camel and a traveller in orange on the Erg Chebbi dunes"')
rx(r'<span>Desert Camp &amp; Camel Ride</span></nav>', '<span>Overnight Camel Trek</span></nav>')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">One Night in an Erg Chebbi Desert Camp</span></h1>')
rx(r'<b>Overnight, sunset to morning</b>', '<b>One night, back about 9:00</b>')
rx(r'<b>Merzouga or your hotel</b>', '<b>Merzouga or your hotel there</b>')
rx(r'<a href="#stay">Your Camp</a>', '<a href="#stay">Camps</a>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1One Night in the Merzouga Desert</h2>', c)
    p = [paras('An overnight camel trek in Merzouga starts late in the afternoon, when the shadows grow long on the sand.',
               'You ride into Erg Chebbi, watch the sunset from a ridge and sleep in a desert camp.'),
         paras('Come with your own car, by bus or in the middle of a longer trip.',
               'We look after the rest: the camels, the guide, your tent, dinner and breakfast.'),
         '<p class="dt-lead dt-lap-only">The trek fits easily between two travel days. You meet us about 1.5 hours before sunset and return around 9:00, '
         'so the next day is free for Todra Gorge, Fes or more time in Merzouga. You also choose your tent: standard, deluxe or luxury. '
         'The ride and the sunrise are the same at every level. We agree on the camp and the full price with you before you pay anything.</p>']
    it = iter(p)
    return re.sub(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
block('id="overview"', '</section>', ov)

# glance
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + 'Camel Trek at a Glance')
rx(r'<dt>Camel ride</dt><dd>.*?</dd>', '<dt>Camel ride</dt><dd>About 1 hour to camp</dd>')
rx(r'<dt>Tent</dt><dd>.*?</dd>', '<dt>Tent</dt><dd>Private, 3 levels</dd>')

# highlights
def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Overnight Trek Highlights').replace('<h3>Highlights</h3>', '<h3>Overnight Trek Highlights</h3>')
    return ul(c, ['A camel ride in the last light of the day', 'Sunset from a high ridge in Erg Chebbi', 'Mint tea when you reach the camp',
                  'Dinner, drums and songs by the fire', 'Stars above your tent on a clear night', 'Sunrise from the top of a dune',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Camel and Camp Photos')
G = [('grand-desert-camp-camel.jpg', 'A decorated camel seen through the doorway of a Merzouga desert camp tent', 896, 1120),
     ('merzouga-camel-ride-group.jpg', 'Camel guide in blue walking ahead of two riders in the Merzouga dunes', 1300, 866),
     ('desert-camp-dunes.jpg', 'White tents and red carpets of a desert camp beside the dunes', 1600, 900),
     ('erg-chebbi-dune-walkers.jpg', 'Two people walking down the ridge of a large dune in Erg Chebbi', 1280, 720)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('Afternoon', 'Meeting and Free Parking in Merzouga', 'Meet us around 15:45 in winter or 18:00 in summer. Park, pack a small bag and say hello to your camel guide.'),
         ('Sunset', 'Camel Ride into Erg Chebbi', 'You spend about an hour in the saddle. Your guide walks in front and stops on a ridge for the sunset.'),
         ('Dusk', 'Arrival at the Desert Camp', 'Drink a glass of mint tea and leave your bag in the tent. There are sandboards if you still have energy.'),
         ('Evening', 'Dinner and Drums by the Fire', 'Dinner is salads, a tagine and fruit. Afterwards the team plays Berber songs, and you are welcome to join in.'),
         ('Dawn', 'Sunrise from the Dunes', 'We wake you about 30 minutes before sunrise. Climb a dune, sit down and watch the sand change colour.'),
         ('About 9:00', 'Breakfast and Return to Your Car', 'After breakfast you go back to Merzouga by camel or 4×4. Your car or driver is waiting there.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Overnight Camel Ride Programme')
    it = iter(STEPS)
    def f(m):
        t, h, p = next(it)
        return f'<span class="dt-prog__t">{t}</span><h3>{h}</h3>{m.group(1)}<p>{p}</p>'
    c, n = re.subn(r'<span class="dt-prog__t">.*?</span><h3>.*?</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p>', f, c, flags=re.S)
    assert n == 6
    return c
block('id="programme"', '</section>', pr)

# included
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Overnight Trek')
YES = ['Sunset camel ride to the camp', 'Return to Merzouga by camel or 4×4', 'Your own camel guide', 'A private tent with its own bathroom',
       'Dinner, breakfast, mint tea and water', 'Sandboards at the camp', 'Free parking while you are at camp']
NO = ['Transport to Merzouga', 'Soft drinks and alcohol', 'Tips, always up to you', 'Travel insurance']
INFO = ['Wear long trousers: the saddle rubs bare legs', 'Bring a scarf for the sun, the wind and the sand',
        'From December to February, add a warm jacket and a hat', 'In summer the ride waits for the cooler evening',
        'Young children ride with a parent', 'Pregnant, or a bad back? Go to camp by 4×4', 'For the darkest sky, choose a date near the new moon']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# camps
def st(c):
    c = c.replace('id="dt-st">Your Camp', 'id="dt-st">Standard, Deluxe and Luxury Camps in Merzouga')
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: paras('Pick the tent that suits your budget. The bathroom is inside your tent at all three levels.',
               'We send you the camp’s location before you pay a deposit.'), c, flags=re.S)
    c = c.replace('Berber tent with a private bathroom', 'Simple Berber tent with a private bathroom').replace('Spacious tent with shower and toilet', 'Large tent with a hot shower and toilet')
    return re.sub(r'(<p class="dt-acc__note">).*?</p>', lambda m: m.group(1) + 'If your camp is full, we offer another one of the same level and you decide. '
                  'Want the most comfort? See our <a href="merzouga-luxury-desert-camp.html">luxury camp night</a>.</p>', c, flags=re.S)
block('<section class="dt-block" id="stay"', '</section>', st)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Tell us what you would like to add. You get the price before you say yes.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['A <a href="merzouga-quad-biking.html">quad ride</a> or <a href="merzouga-buggy-tour.html">buggy tour</a> on the same afternoon',
        'A telescope evening with our <a href="merzouga-stargazing-night.html">stargazing night</a>',
        'A second day of riding on the <a href="merzouga-camel-trek-2-nights.html">2-night camel trek</a>',
        'A birthday or proposal dinner on a dune', 'A pick-up at Errachidia airport, or a <a href="merzouga-transfers.html">transfer to Merzouga</a>'])
    parts[1] = parts[1].replace('Is this for you?', 'Is an Overnight Camel Trek Right for You?')
    parts[2] = ul(parts[2], ['Self-drivers with one night in Merzouga', 'Couples and friends who want a night outdoors', 'Families: slow camels and a bathroom in the tent'])
    parts[3] = ul(parts[3], ['Are you in Marrakech without a car? Our <a href="3-days-desert-tour-marrakech-to-merzouga.html">3-day tour to Merzouga</a> includes the drive',
        'Is Fes your starting point? The <a href="4-day-fes-desert-tour.html">4-day Fes desert tour</a> brings you here and back',
        'Do you prefer to sleep in a hotel? Take the <a href="merzouga-sunset-camel-ride.html">sunset camel ride</a> without the camp'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('How long is the camel ride?', 'About an hour from Merzouga to the camp, at walking pace. The stop for the sunset comes on top. In the morning you ride back the same way or take a 4×4.'),
 ('Is the camel ride uncomfortable?', 'The saddle is firm, and you feel it after a while. Lean back when the camel stands up, and let your legs hang loose. You can get down and walk with the guide for a stretch, or go by 4×4.'),
 ('Do we steer the camel ourselves?', 'No. Your guide leads the camels on foot, tied one behind the other. You hold the handle and enjoy the view. You need no riding experience.'),
 ('What if we arrive after sunset?', 'Message us as soon as you know. A 4×4 can take you to the camp in the dark, and we give you the price before you book. You can also sleep in the village and ride the next evening.'),
 ('Can we come to Merzouga by bus?', 'Yes. The Supratours bus from Marrakech usually arrives around 20:00 to 21:00, so sleep in the village and ride the next day. The night bus from Fes arrives early in the morning, in time for the same evening. Check the times before you buy a ticket.'),
 ('Where do we leave the car and luggage?', 'Your car stays at our meeting point in Merzouga, free of charge. Leave the big bags inside and take one small bag to the camp. Keep passports, money and medicine with you.'),
 ('Which tent level should we choose?', 'Choose standard if you come mainly for the ride and the dunes. Deluxe gives you a larger tent. Luxury is best for a special occasion. Our <a href="../blog/luxury-vs-standard-desert-camp.html">camp comparison</a> shows the differences.'),
 ('How cold is the camp in winter?', 'From December to February, nights fall to about 0–5 °C. The tents have thick blankets. If you want a heater, tell us before you book and we suggest a camp that has one.'),
 ('Can I book for one person?', 'Yes. You have your own guide and your own tent, even alone. The price depends on the date and the tent, so ask us for the solo price first.'),
 ('How far ahead should we book?', 'As early as you can for Christmas, New Year and Easter. At quieter times, ask us even the day before. We check the camp and answer you honestly.')]
PAY = ['<b>Send your date</b> and tent level with the form or on WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer. The rest is paid on the day, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'Cancellation is free up to 24 hours before your night.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'            <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Overnight Camel Trek FAQ')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + 'The price depends on your date, your camp and the number of travellers.</p>')
rx(r'value="Merzouga Desert Camp &amp; Sunset Camel Ride"', f'value="{H1}"')
rx(r"I'd%20like%20information%20about%20the%20Merzouga%20Desert%20Camp%20%26%20Sunset%20Camel%20Ride%20in%20Merzouga\.", "I'd%20like%20information%20about%20the%20Overnight%20Camel%20Trek%20in%20Merzouga.")
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add an Overnight Camel Trek to Your Morocco Tour</h2><p>Send us your route. We find the right night for the desert and arrange the drive there and back.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20an%20overnight%20camel%20trek%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Camel Trek and Camp Night</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Tell us your date, your tent level and how you reach Merzouga. We reply with the full price.</p>')

# structured data
plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
def ld(m):
    d = json.loads(m.group(1))
    if d['@type'] == 'TouristTrip':
        d['name'], d['description'] = H1, META
        for it, (_, h, _) in zip(d['itinerary']['itemListElement'], STEPS):
            it['item']['name'] = h
    elif d['@type'] == 'FAQPage':
        qa = FAQ + [('How do I book and pay?', ' '.join(PAY) + ' ' + CANCEL)]
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in qa]
    else:
        return m.group(0)
    r = '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
    if d['@type'] == 'FAQPage':
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Overnight Camel Trek', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok')
