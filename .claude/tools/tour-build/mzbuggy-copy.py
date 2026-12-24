# Rewrites the copy of tours/merzouga-buggy-tour.html from the approved brief
# (.claude/research/merzouga-buggy-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-buggy-tour.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-buggy-tour.html'
TITLE = 'Merzouga Buggy Tour: Private Dune Drive for Two or Four'
META = ('Merzouga buggy tour in the Erg Chebbi dunes: a private 1 or 2-hour drive with seat belts, helmets and a guide in front. '
        'Two seats, or four for families.')
H1 = 'Merzouga Buggy Tour'
OLD = 'Merzouga Buggy Tour in the Erg Chebbi Dunes'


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
    lis = re.findall(r'<li>(<svg.*?</svg>)<span>.*?</span></li>', chunk, re.S)
    new = ''.join(f'<li>{lis[min(i, len(lis) - 1)]}<span>{t}</span></li>' for i, t in enumerate(items))
    return re.sub(r'(<ul[^>]*>).*?</ul>', lambda m: m.group(1) + new + '</ul>', chunk, count=1, flags=re.S)


def paras(*t):
    return '<p class="dt-lead m-paras">' + ' '.join(f'<span>{x}</span>' for x in t) + '</p>'


# head
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="Merzouga buggy tour, Merzouga dune buggy, Erg Chebbi buggy, Merzouga buggy price, buggy rental Merzouga">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="A buggy throwing up sand on the dunes"', 'alt="Dune buggy like those on a Merzouga buggy tour, throwing up a wall of sand"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Private Dune Drive with 2 or 4 Seats</span></h1>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Dune Buggy Drive in Erg Chebbi</h2>', c)
    p = [paras('Our Merzouga buggy tour is a drive you share.',
               'One of you takes the wheel, the other rides alongside, and the dunes of Erg Chebbi fill the windscreen frame.'),
         paras('Take one hour for the dunes and the high viewpoint.',
               'Take two and we add nomad tea and the lake of Dayet Srij when it holds water.'),
         '<p class="dt-lead dt-lap-only">Only your own group follows the guide. You buckle up, try the pedals on level ground, then turn toward the dunes. '
         'The engine pulls, the nose lifts, and for a second you see only sky. At the viewpoint we stop so everyone can climb out and take photos. '
         'Families can ask for a buggy with four seats.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + 'Buggy Ride at a Glance')
rx(r'<dt>Times</dt><dd>.*?</dd>', '<dt>Start</dt><dd>Morning or late afternoon</dd>')
rx(r'<dt>Buggy ride</dt><dd>.*?</dd>', '<dt>Buggy ride</dt><dd>1 or 2 hours</dd>')

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Buggy Ride Highlights').replace('<h3>Highlights</h3>', '<h3>Buggy Ride Highlights</h3>')
    return ul(c, ['Two seats next to each other, one shared drive', 'Slopes of soft orange sand in Erg Chebbi', 'A long view from a high dune',
                  'Children from 5 come along, belted in', 'A nomad tent and a glass of tea (2 hours)', 'Dayet Srij lake after good rain (2 hours)',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Dune Buggy Photos')
G = [('merzouga-buggy-sunset.jpg', 'Four-seat dune buggy with its lights on, crossing red dunes at dusk', 1000, 1500),
     ('merzouga-buggy-driver.jpg', 'Buggy driver with helmet, seat belt and roll bar', 1600, 1063),
     ('erg-chebbi-double-rainbow.jpg', 'Wheel tracks on the Erg Chebbi dunes under a double rainbow', 960, 1280),
     ('merzouga-srij-lake-sunset.jpg', 'Sunset over the water of Dayet Srij lake near Merzouga', 720, 1280)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('Morning or late afternoon', 'Meeting at the Buggy Base or Your Hotel', 'Start near 9:00, or two hours before the sun goes down. A WhatsApp message the day before confirms it.'),
         ('Before the drive', 'Belts, Helmets and First Turns', 'The guide checks every belt and explains the pedals. The driver makes a few easy turns on level ground.'),
         ('On the dunes', 'Buggy Drive in the Erg Chebbi Dunes', 'The lead buggy opens the track and you keep a safe gap behind. Need a slower pace? Just say so.'),
         ('Viewpoint', 'Photo Stop on a High Dune', 'Engines off. You see waves of sand on one side and the stony plain toward Algeria on the other.'),
         ('2-hour ride only', 'Nomad Tea and Dayet Srij Lake', 'We sit down for tea in a nomad tent, then drive to the lake. In dry years, the guide picks another stop.'),
         ('After the drive', 'Back to the Base or Your Hotel', 'You are back one or two hours after setting off. Shake out your scarf and look through the photos.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Buggy Ride Programme: 1 or 2 Hours')
    it = iter(STEPS)
    def f(m):
        t, h, p = next(it)
        assert len(p) <= 110, (len(p), p)
        return f'<span class="dt-prog__t">{t}</span><h3>{h}</h3>{m.group(1)}<p>{p}</p>'
    c, n = re.subn(r'<span class="dt-prog__t">.*?</span><h3>.*?</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p>', f, c, flags=re.S)
    assert n == 6
    return c
block('id="programme"', '</section>', pr)

# included
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Buggy Price')
YES = ['Your buggy with 2 seats, or 4 on request', 'Fuel for the whole drive', 'A local guide in the lead buggy',
       'Helmets and goggles for everyone', 'A briefing and first turns on level ground', 'Tea in a nomad tent on the 2-hour ride']
NO = ['The journey to Merzouga', 'Drinks other than the tea', 'Tips, if you wish to give one', 'Your own travel insurance']
INFO = ['The driver brings a valid driving licence', 'Wear a scarf and clothes that can get dusty', 'Put your camera in a closed bag between stops',
        'In summer we drive early or late', 'Ask us for the damage terms before you book']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Add one of these to your drive. We fit the times together and tell you the cost first.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Buggy in the morning, <a href="merzouga-sunset-camel-ride.html">camels at sunset</a>',
        'A night at a <a href="merzouga-luxury-desert-camp.html">luxury desert camp</a> after the drive',
        'Medfouna for lunch, baked at our <a href="merzouga-medfouna-cooking-class.html">cooking class</a>',
        'A sandboard on the back for one steep slope', 'A visit to the Gnawa musicians of Khamlia', 'Three hours at the wheel instead of two'])
    assert 'Is this for you?' in parts[1]
    parts[1] = parts[1].replace('Is this for you?', 'Is This Buggy Ride for You?')
    parts[2] = ul(parts[2], ['Couples who want one adventure together', 'Parents with children of 5 and older', 'First-time drivers on sand who like a seat belt'])
    parts[3] = ul(parts[3], ['Does each of you want to drive? With <a href="merzouga-quad-biking.html">quad biking</a>, every adult has a machine',
        'Pregnant, or a bad back? The bumps are too hard. Try a <a href="merzouga-stargazing-night.html">stargazing night</a>',
        'Only visiting Marrakech? Our <a href="agafay-desert-buggy-tour.html">Agafay buggy ride</a> starts from your hotel there'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('Is the buggy price per person or per buggy?', 'Per person, from €80. Before you book, we give you the total for your buggy and the 2-hour price. Many local offers quote one price per buggy, so always compare totals.'),
 ('Do I need a driving licence for a buggy in Merzouga?', 'Yes, on our rides the driver carries a valid car licence. Bring the original. You do not need any experience on sand.'),
 ('How old must the driver and passengers be?', 'The driver is 18 or older. Passengers can join from 5, if the helmet and belt fit them well. Two parents with two children can ask for four seats.'),
 ('Can a buggy roll over on the dunes?', 'It can, if you turn hard or cross a steep slope sideways. That is why you stay in the guide’s track, at the guide’s speed. The roll bar and belts are there to protect you.'),
 ('Can we swap drivers during the ride?', 'Yes, at a stop, if the guide agrees. The second driver also needs to be 18 with a licence. Tell us at the start, so you both practise.'),
 ('Is one hour in a buggy enough?', 'For most people, yes. You get the dunes, the viewpoint and time for photos. Choose two hours if you also want to meet a nomad family and see the lake side of Merzouga.'),
 ('Do buggies climb the big dune of Erg Chebbi?', 'The guide chooses the slopes each day, by the wind and the softness of the sand. You do stop on a high dune, but we do not promise the highest one.'),
 ('Is a morning or a sunset buggy ride better?', 'Choose morning to keep your evening free. Choose the late ride for warm colours. It starts around 15:00 in December and 17:30 in late June.'),
 ('What should we wear for the sand and dust?', 'Old clothes that cover your arms, and shoes that stay on. Tie a scarf over your nose and mouth. We have the goggles. Leave jewellery and loose hats at the hotel.')]
PAY = ['<b>Tell us your date</b>, how many people, and one hour or two. Use the form or WhatsApp.',
       '<b>Send a 20–30% deposit</b> by bank transfer. Pay the rest on the day, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'You can cancel for free up to 24 hours before the drive.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Merzouga Buggy FAQ: Price, Licence and Safety')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips, cards
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + 'The price depends on your date, the length of the drive and the number of travellers.</p>')
rx(rf'value="{OLD}"', f'value="{H1}"')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a Buggy Drive to Your Morocco Tour</h2><p>Already planning a route through the Sahara? Tell us your days, and we place the buggy where it fits best.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20a%20Merzouga%20buggy%20drive%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Dune Buggy Drive</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Send your date and the number of seats. We answer with the total price for your buggy.</p>')
rx(r'alt="2-Night Camel Trek in Merzouga"', 'alt="Guide on foot in front of a camel caravan in the Merzouga dunes"')
rx(r'alt="Merzouga Sunset Camel Ride"', 'alt="Camel and traveller in the Sahara under a pink evening sky"')

# structured data
plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
def ld(m):
    d = json.loads(m.group(1))
    if d['@type'] == 'TouristTrip':
        d['name'], d['description'] = H1, META
        assert len(d['itinerary']['itemListElement']) == len(STEPS)
        for it, (_, h, _) in zip(d['itinerary']['itemListElement'], STEPS):
            it['item']['name'] = h
    elif d['@type'] == 'FAQPage':
        qa = FAQ + [('How do I book and pay?', ' '.join(PAY) + ' ' + CANCEL)]
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in qa]
    else:
        return m.group(0)
    r = '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '</script>'
    if d['@type'] == 'FAQPage':
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Buggy Tour', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(plain(a)), q) for q, a in FAQ if len(plain(a)) > 185], 'left:', s.count(OLD))
