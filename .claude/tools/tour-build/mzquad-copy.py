# Rewrites the copy of tours/merzouga-quad-biking.html from the approved brief
# (.claude/research/merzouga-quad-biking-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-quad-biking.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-quad-biking.html'
TITLE = 'Quad Biking in Merzouga: Private Erg Chebbi Dunes Ride'
META = ('Quad biking in Merzouga on your own quad: a private 1 or 2-hour ride over the Erg Chebbi dunes '
        'with a guide in front, safety gear and sandboarding.')
H1 = 'Quad Biking in Merzouga'
OLD = 'Quad Biking in the Merzouga Dunes'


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
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="quad biking in Merzouga, Merzouga quad tour, Merzouga ATV tour, Merzouga quad price, Erg Chebbi quad">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="Quad bikes on the Erg Chebbi dunes at Merzouga"', 'alt="Quad biking in Merzouga: four riders in helmets on the orange sand of Erg Chebbi"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Private Ride in the Erg Chebbi Dunes</span></h1>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Private Quad Tour in the Erg Chebbi Dunes</h2>', c)
    p = [paras('Quad biking in Merzouga starts where the village ends and the sand begins.',
               'You drive your own quad over the dunes of Erg Chebbi, behind a guide who knows the way.'),
         paras('Choose one hour for the ridges and the sandboard.',
               'Choose two to go further and drink tea with a nomad family.'),
         '<p class="dt-lead dt-lap-only">The ride is private, so nobody else sets your pace. Beginners start slowly on flat sand. '
         'Then the guide leads you up the first slopes. On top, we switch off the engines and look out over the dunes. '
         'We bring the sandboards, the helmets and the goggles. You bring closed shoes and a bit of courage.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + 'Quad Ride at a Glance')
rx(r'<dt>Drivers</dt><dd>.*?</dd>', '<dt>Drivers</dt><dd>From 16, beginners welcome</dd>')
rx(r'<dt>Gear</dt><dd>.*?</dd>', '<dt>Gear</dt><dd>Helmet, goggles and scarf</dd>')

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Quad Ride Highlights').replace('<h3>Highlights</h3>', '<h3>Quad Ride Highlights</h3>')
    return ul(c, ['A quad of your own on real Sahara sand', 'The climb over the Erg Chebbi ridges', 'A photo stop on a high dune',
                  'Sandboard runs halfway through the ride', 'Mint tea with a nomad family on the 2-hour ride', 'Low, golden light if you ride late in the day',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Merzouga Quad Photos')
G = [('quad-merzouga.webp', 'Three quad riders in a line heading for the Merzouga dunes', 2240, 1260),
     ('erg-chebbi-dunes-wide.jpg', 'The Erg Chebbi dunes seen from the flat desert at their foot', 887, 499),
     ('sandboarding.jpg', 'Sandboarder on a dune slope at the end of the day', 1170, 1560),
     ('quad-erg-chebbi-ripples.jpg', 'Quad rider coming down a rippled Erg Chebbi dune in low light', 889, 881)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('Morning or afternoon', 'Meeting at the Quad Base or Your Hotel', 'Ride around 9:00, or about 2 hours before sunset. We confirm the time on WhatsApp the day before.'),
         ('Before the ride', 'Safety Briefing and Practice', 'You put on the gear and learn the throttle and brakes. Then you practise on flat sand until it feels easy.'),
         ('On the dunes', 'Quad Ride over the Erg Chebbi Ridges', 'Your guide goes first and picks the safest line. You follow in the same tracks and stop on top for photos.'),
         ('Halfway', 'Sandboarding Stop', 'Park the quads and carry a board up the slope. Slide down as often as your legs allow.'),
         ('2-hour ride only', 'Palm Oasis and Nomad Tea', 'With two hours, we continue to a palm oasis. A nomad family pours mint tea and tells you about life here.'),
         ('After the ride', 'Return to the Base or Your Hotel', 'You hand back the helmet and empty the sand from your shoes. The rest of the day is free.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Merzouga Quad Tour Programme')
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
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Quad Price')
YES = ['One quad for each adult, with fuel', 'A guide on the ride, only for your group', 'Helmet, goggles and a scarf against the sand',
       'Safety briefing and practice time', 'Sandboards for the stop on the dune', 'Mint tea with nomads on the 2-hour ride']
NO = ['Your trip to Merzouga', 'Cold drinks', 'Tips, always up to you', 'Travel insurance']
INFO = ['Wear long trousers and shoes that close', 'From June to September, ride early or late in the day', 'Keep phones and cameras in a zipped pocket',
        'Children sit behind an adult driver', 'Not suitable in pregnancy or with back problems']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Change the ride or build a full day around it. You get the price of each extra before you say yes.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Ride longer, to the far side of the dunes', 'Swap the quads for a <a href="merzouga-buggy-tour.html">buggy with two seats</a>',
        'Go on to Khamlia for Gnawa music', 'Have your guide film you on the dunes',
        'Sleep in the dunes on an <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a>',
        'Finish the evening with <a href="merzouga-stargazing-night.html">stargazing by telescope</a>'])
    assert 'Is this for you?' in parts[1]
    parts[1] = parts[1].replace('Is this for you?', 'Is This Quad Ride for You?')
    parts[2] = ul(parts[2], ['Beginners who want a guide close by', 'Couples and friends who like some speed', 'Families with teenagers of 16 or more'])
    parts[3] = ul(parts[3], ['Do you want silence in the dunes? The <a href="merzouga-sunset-camel-ride.html">sunset camel ride</a> has no engines',
        'Would you rather not drive? On our <a href="merzouga-4x4-desert-day-tour.html">4×4 day tour</a>, the driver does the work',
        'Are you staying in Marrakech? <a href="agafay-desert-quad-biking.html">Agafay quad biking</a> is only 40 minutes away'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('How much is quad biking in Merzouga?', 'Our private ride starts from €45 per person. We tell you the 2-hour price before you book. Some local prices are per quad, for two people sharing, so check that when you compare.'),
 ('Should I book one hour or two?', 'One hour is enough for the ridges, the photos and the sandboard. Take two if you want to go deeper and stop for tea. If the sand is new to you, one hour already feels like a workout.'),
 ('Is quad biking on the dunes safe for beginners?', 'A quad can tip over on soft slopes, so the guide matters. You practise first, keep your helmet on and stay in the guide’s tracks. Go slowly. You can ask for an easier route at any time.'),
 ('Do I need a driving licence for a quad?', 'We do not ask for one on this guided ride. If you have never driven before, tell us when you book. We plan more practice time. Our buggy is different: its driver needs a licence.'),
 ('How old do you have to be to ride a quad?', 'You can drive from 16. Children from about 8 ride behind an adult. For younger children, our <a href="merzouga-buggy-tour.html">buggy tour</a> has seats with belts, from 5 years old.'),
 ('Does travel insurance cover quad biking?', 'Not always. Some policies leave quads out, or ask you to pay extra. Read yours before you travel, and ask your insurer if it is not clear.'),
 ('What is the best time of day for a quad ride?', 'Go in the morning if you also want camels at sunset. Go late in the day for warm light and long shadows. In summer, we avoid the hours around midday.'),
 ('What should I wear on a quad in the desert?', 'Trousers, closed shoes and a top with long sleeves. Glasses are easier than contact lenses. In winter, add a windproof jacket, because the air feels cold when you ride.'),
 ('Is a quad or a buggy better in Merzouga?', 'Take a quad if everyone wants to drive. Take a buggy if you prefer to sit side by side, with a belt and a roll bar.')]
PAY = ['<b>Send your date</b>, the number of quads and one or two hours, by form or WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer. The balance is due on the day, by card or in cash (EUR, USD or MAD).']
CANCEL = 'Plans change: cancelling is free up to 24 hours before the ride.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Quad Biking in Merzouga FAQ')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips, cards
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + 'The price depends on your date, the length of the ride and the number of travellers.</p>')
rx(rf'value="{OLD}"', f'value="{H1}"')
rx(r'Quad%20Biking%20in%20the%20Merzouga%20Dunes', 'quad%20biking%20in%20Merzouga')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a Quad Ride to Your Morocco Tour</h2><p>Is Merzouga one stop on a longer route? Send us your plan, and we find the right morning or afternoon for the quads.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20a%20Merzouga%20quad%20ride%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Merzouga Quad Ride</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Tell us the day, the number of riders, and one hour or two. We reply with the price.</p>')
rx(r'alt="2-Night Camel Trek in Merzouga"', 'alt="Camel guide leading a caravan across the Merzouga dunes"')
rx(r'alt="Merzouga Sunset Camel Ride"', 'alt="Traveller and camel under a pink sunset sky in the Sahara"')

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Quad Biking', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1

# the page's name on the cards that link here: prepared first, written only if every page matches
out = {}
for f in ('destinations/merzouga.html', 'index.html', 'tours/merzouga-4x4-desert-day-tour.html', 'tours/merzouga-buggy-tour.html', 'tours/merzouga-medfouna-cooking-class.html'):
    t = open(f, encoding='utf8', newline='').read()
    u = t.replace(f'htour__title">{OLD}<', f'htour__title">{H1}<').replace(f'"name":"{OLD}"', f'"name":"{H1}"')
    u = u.replace(f'alt="{OLD}"', 'alt="Quad riders in helmets on the orange Merzouga dunes"')
    assert u != t, f
    out[f] = u
    print(f, t.count(OLD), '->', u.count(OLD))
out[P] = s.replace('\n', '\r\n') if CRLF else s
out['sitemap.xml'] = m
for f, t in out.items():
    open(f, 'w', encoding='utf8', newline='').write(t)
print('ok', [(len(plain(a)), q) for q, a in FAQ if len(plain(a)) > 185], 'left:', s.count(OLD))
