# Rewrites the copy of tours/merzouga-stargazing-night.html from the approved brief
# (.claude/research/merzouga-stargazing-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-stargazing-night.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-stargazing-night.html'
TITLE = 'Stargazing in Merzouga: Private Sahara Telescope Night'
META = ('Private stargazing in Merzouga with a guide and a telescope. Two hours in the dark Erg Chebbi dunes, '
        'mint tea and hotel pick-up, from €45 per person.')
H1 = 'Stargazing in Merzouga'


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
    lis = re.findall(r'<li[^>]*>(<svg.*?</svg>)<span>.*?</span></li>', chunk, re.S)
    more = 'dt-high__more' in chunk
    new = ''.join(f'<li{" class=" + chr(34) + "dt-high__more" + chr(34) if more and i == len(items) - 1 else ""}>'
                  f'{lis[-1] if more and i == len(items) - 1 else lis[min(i, len(lis) - 1)]}<span>{t}</span></li>' for i, t in enumerate(items))
    return re.sub(r'(<ul[^>]*>).*?</ul>', lambda m: m.group(1) + new + '</ul>', chunk, count=1, flags=re.S)


def paras(*t):
    return '<p class="dt-lead m-paras">' + ' '.join(f'<span>{x}</span>' for x in t) + '</p>'


# head
rx(r'<title>.*?</title>', f'<title>{TITLE}</title>')
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="stargazing in Merzouga, Merzouga desert stargazing, Morocco stargazing tour, stargazing Sahara Desert, Morocco Milky Way">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="Merzouga Stargazing Night"', 'alt="Desert camp with torches lit at dusk, before a night of stargazing in Merzouga"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Private Telescope Night in the Erg Chebbi Dunes</span></h1>')
rx(r'<b>About 2 hours after dark</b>', '<b>About 2 hours</b>')
rx(r'<b>Merzouga or your hotel</b>', '<b>Your Merzouga hotel or camp</b>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Private Stargazing in the Sahara Desert</h2>', c)
    p = [paras('Stargazing in Merzouga starts where the hotel lights end.',
               'We take you a few minutes into the dark, set up a telescope on the sand and let your eyes get used to the night.'),
         paras('Then your guide shows you around the sky.',
               'You find a planet, follow a constellation and look into the telescope as long as you like. The session is only for your group.'),
         '<p class="dt-lead dt-lap-only">The dunes go black and the sky takes over. You hear the sand under your shoes and very little else. '
         'Between two looks through the telescope there is mint tea, and a story about how nomads found their way at night. '
         'It fits any evening you sleep in Merzouga, at a hotel or in a camp.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
SCOPE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M4 13.5l12-6.5 2.5 4.5-12 6z"/><path d="M12 14.5V17M12 17l-3.5 4M12 17l3.5 4"/></svg>')
FACTS = [('Start', '19:00 winter, 21:00 summer'), ('Pick-up', 'Your Merzouga hotel'), ('Telescope', 'Portable Dobsonian'),
         ('Darkest nights', 'Around the new moon'), ('Guide', 'Astronomy guide'), ('Cancellation', 'Free up to 24 h before')]
def gl(c):
    c = c.replace('id="dt-gl">At a Glance', 'id="dt-gl">Stargazing Night at a Glance')
    ic = re.findall(r'<div>(<svg.*?</svg>)<dt>', c, re.S)
    assert len(ic) == 6
    ic[2] = SCOPE
    return re.sub(r'(<dl class="dt-glance">).*?</dl>', lambda m: m.group(1) + ''.join(
        f'<div>{i}<dt>{a}</dt><dd>{b}</dd></div>' for i, (a, b) in zip(ic, FACTS)) + '</dl>', c, flags=re.S)
block('<section class="dt-top__gl"', '</section>', gl)

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Stargazing Highlights').replace('<h3>Highlights</h3>', '<h3>Stargazing Highlights</h3>')
    return ul(c, ['The craters of the moon or the rings of Saturn, up close', 'The Milky Way over the dunes on a moonless summer night',
                  'Constellations you can find again at home', 'Sky stories from nomad families', 'Mint tea and dates by the fire',
                  'Help with your night photos', 'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Erg Chebbi Photos from Sunset to Night')
G = [('desert-camp-night-dunes.jpg', 'Lit desert camp seen from above, with dark dunes all around', 706, 898),
     ('desert-camp-firepit-sunset.jpg', 'Stone fire pit at a desert camp under a red evening sky', 753, 979),
     ('luxury-camp-night.jpg', 'Lanterns along a carpet between camp tents under a black sky', 1600, 1066),
     ('sahara-sunset-camp-friends.jpg', 'Three friends on a dune above a camp as the sun goes down', 1600, 900)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('After dark', 'Pick-up at Your Hotel or Camp', 'We start at about 19:00 in winter and 21:00 in midsummer. We walk or drive a few minutes from the lights.'),
         ('First 20 minutes', 'Constellations by Eye', 'Phones go away while your eyes adjust. Your guide points out the North Star and the shapes of the season.'),
         ('Next', 'Planets and Moon Through the Telescope', 'You take turns at the eyepiece. The guide picks the best targets of that night and explains what you see.'),
         ('Then', 'Nomad Sky Stories by the Fire', 'Before roads and phones, families here crossed the desert by the stars. You hear how, over tea and dates.'),
         ('Last part', 'Night Photos and Drive Back', 'Your guide helps you set your phone or camera. After the last photo, we take you back to your door.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Merzouga Desert Stargazing: Programme After Dark')
    it = iter(STEPS)
    def f(m):
        t, h, p = next(it)
        assert len(p) <= 110, (len(p), p)
        return f'<span class="dt-prog__t">{t}</span><h3>{h}</h3>{m.group(1)}<p>{p}</p>'
    c, n = re.subn(r'<span class="dt-prog__t">.*?</span><h3>.*?</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p>', f, c, flags=re.S)
    assert n == 5
    return c
block('id="programme"', '</section>', pr)

# included
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Stargazing Price')
YES = ['Astronomy guide for your group only', 'Telescope and red-light torch', 'Pick-up and drop-off in Merzouga', 'Mint tea, dates and water',
       'Help with phone and camera settings', 'Free parking if you come by car']
NO = ['Transport to Merzouga', 'Dinner and a night in a camp', 'Other drinks', 'Tips, always up to you', 'Travel insurance']
INFO = ['Send us your dates and we tell you the moon phase', 'Eat dinner first, at your hotel or camp', 'Wear closed shoes: sand gets cold at night',
        'White torches and phone screens stay off', 'Tell us if someone cannot walk on sand']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Make the evening longer, or build a night around it. Ask us when you book, and we send you the price.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Sleep in the dunes after an <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a>',
        'Go back to a private tent at a <a href="merzouga-luxury-desert-camp.html">luxury desert camp</a>',
        'Two dark nights in a row on the <a href="merzouga-camel-trek-2-nights.html">2-night camel trek</a>',
        'Dinner on a dune before the stars come out', 'A third hour at the telescope', 'A camel ride at sunrise the next morning'])
    assert 'Is this for you?' in parts[1]
    parts[1] = parts[1].replace('Is this for you?', 'Is This Stargazing Night for You?')
    parts[2] = ul(parts[2], ['Couples who want a quiet evening alone', 'Parents with curious children', 'Drivers with their own car and a night in Merzouga'])
    parts[3] = ul(parts[3], ['Only one evening, and you want colour and light? Take the <a href="merzouga-sunset-camel-ride.html">sunset camel ride</a>',
        'Still in Marrakech, without a car? Our <a href="3-days-desert-tour-marrakech-to-merzouga.html">3-day desert tour</a> brings you to the dunes',
        'Early sleeper? See the desert by day on a <a href="merzouga-4x4-desert-day-tour.html">4x4 tour</a>'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('Which months are best to see the Milky Way in Morocco?', 'June to September. Its bright centre is then up in the evening. In spring you must wait until after midnight. Winter evenings bring Orion and a fainter Milky Way.'),
 ('Does a full moon spoil the stars?', 'It hides the faint ones, so aim for the week around the new moon. In 2027 that means 4 June, 4 July, 2 and 31 August, or 30 September. On bright nights we study the moon itself.'),
 ('What happens if clouds or dust cover the sky?', 'We check the forecast the evening before. If the sky closes, you choose the next clear night. If you have to leave, we refund your deposit.'),
 ('Do I need a telescope, or are my eyes enough?', 'Your eyes are best for constellations and the Milky Way. The telescope adds what they miss, like Saturn’s rings, Jupiter’s moons and star clusters.'),
 ('Which planets will we see?', 'It changes through the year, and some evenings have none. Give us your date and we tell you what is up. The moon, clusters and double stars fill the other nights.'),
 ('How cold is the desert at night?', 'January nights in this region drop to about 3°C, so bring a coat, hat and gloves. April and October are near 13°C. In July a light layer is enough.'),
 ('Will camp lights get in the way?', 'Not where we set up. We put a dune or some distance between you and the lamps. Your eyes then need about 20 minutes without a screen.'),
 ('Can I photograph the stars with my phone?', 'Yes, if it has a night mode. Rest it on something still and use the timer. With a camera, bring a tripod and a wide lens.'),
 ('Is stargazing in the desert good for children?', 'Yes, from the age when they can stay up late. In winter we start early enough for most of them. The moon’s craters usually win.')]
PAY = ['<b>Tell us your date</b>, your hotel and your group size, by form or WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer. You pay the rest that evening, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'Cancellation is free up to 24 hours before.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Morocco Stargazing Tour FAQ: Moon, Clouds and Season')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips
rx(r'value="Merzouga Stargazing Night"', f'value="{H1}"')
rx(r'information%20about%20the%20Merzouga%20Stargazing%20Night', 'information%20about%20stargazing%20in%20Merzouga')
rx(r'Price per person, private\. Ask us for larger groups\.', 'The price depends on your date and the number of travellers.')
rx(r'<b>Merzouga Stargazing Night</b><span>From', f'<b>{H1}</b><span>From')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a Stargazing Night to Your Morocco Tour</h2><p>Is Merzouga already on your route? Send us your plan. We pick the evening with the darkest sky.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20a%20stargazing%20night%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Stargazing Night in Merzouga</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Send us your dates and where you sleep. We reply with the moon phase and the best evening to go.</p>')

# related cards: keep the overnight trek, swap the two Marrakech tours for Merzouga siblings
def card(page, href):
    t = open(page, encoding='utf8', newline='').read().replace('\r\n', '\n')
    t = t[t.index('id="others"'):]
    return next(x for x in re.findall(r'<li><article class="htour.*?</article></li>', t, re.S) if f'href="{href}"' in x)
def ot(c):
    old = re.findall(r'<li><article class="htour.*?</article></li>', c, re.S)
    assert len(old) == 3
    c = c.replace(old[1], card('tours/merzouga-quad-biking.html', 'merzouga-sunset-camel-ride.html'))
    return c.replace(old[2], card('tours/merzouga-camel-trek-2-nights.html', 'merzouga-luxury-desert-camp.html'))
block('id="others"', '</section>', ot)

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Stargazing Night', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(plain(a)), q) for q, a in FAQ if len(plain(a)) > 185])
