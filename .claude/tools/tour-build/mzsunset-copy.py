# Rewrites the copy of tours/merzouga-sunset-camel-ride.html from the approved brief
# (.claude/research/merzouga-sunset-camel-ride-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-sunset-camel-ride.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-sunset-camel-ride.html'
TITLE = 'Merzouga Sunset Camel Ride: Private Erg Chebbi Dunes Trip'
META = ('Private Merzouga sunset camel ride: 45 minutes into the Erg Chebbi dunes, sunset from a high ridge, '
        'sandboarding and the ride back. No camp night needed.')
H1 = 'Merzouga Sunset Camel Ride'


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
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="Merzouga sunset camel ride, camel ride in Merzouga, Merzouga sunrise camel ride, Merzouga camel ride price, Erg Chebbi camel ride">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="Camels crossing the dunes at a pink Sahara sunset"', 'alt="Merzouga sunset camel ride: a traveller in orange leads a saddled camel under a pink sky"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Private Ride in the Erg Chebbi Dunes</span></h1>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Private Camel Ride in the Merzouga Dunes</h2>', c)
    p = [paras('Our Merzouga sunset camel ride takes you into Erg Chebbi for the best light of the day.',
               'You ride for 45 minutes, climb a high ridge and watch the sun go down over the sand.'),
         paras('The ride is only for your group, with your own camel guide.',
               'You are back in the village the same evening, in time for dinner at your hotel.'),
         '<p class="dt-lead dt-lap-only">The whole outing takes about 2.5 hours. That includes 1.5 hours in the saddle, half on the way out and half on the way back. '
         'In between, you have time on the dune for photos and a few runs on a sandboard. Then the sand turns from orange to blue, and you ride home at dusk. '
         'If mornings suit you better, we do the same ride at sunrise.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + 'Camel Ride at a Glance')
rx(r'<dt>Camel ride</dt><dd>.*?</dd>', '<dt>Camel ride</dt><dd>45 min each way</dd>')
rx(r'<dt>Sandboarding</dt><dd>.*?</dd>', '<dt>Sandboarding</dt><dd>Included</dd>')

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Sunset Ride Highlights').replace('<h3>Highlights</h3>', '<h3>Sunset Ride Highlights</h3>')
    return ul(c, ['45 minutes on camelback into Erg Chebbi', 'A high ridge with a wide view of the dunes', 'Your caravan’s long shadow on the sand',
                  'Sandboard runs before the sun goes down', 'The dunes changing from orange to blue', 'A quiet ride back at dusk',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Merzouga Camel Ride Photos')
G = [('merzouga-caravan-sunset.jpg', 'Four riders on camels and their long shadows on an orange Merzouga dune', 1600, 1066),
     ('erg-chebbi-sunset-watching.jpg', 'Man in a dark turban watching the sun set over the Erg Chebbi dunes', 667, 878),
     ('sandboarding.jpg', 'Man standing on a sandboard on a dune in the evening', 1170, 1560),
     ('camel-silhouette-dune-ridge.jpg', 'Two riders and a camel guide on a dune ridge after sunset', 726, 901)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('Late afternoon', 'Meeting at Your Merzouga Hotel', 'We start around 15:45 in winter and 18:00 in summer. The exact time reaches you on WhatsApp the day before.'),
         ('Before sunset', 'Camel Ride into the Dunes', 'Your guide helps you into the saddle. Then you ride for 45 minutes, and the village slowly disappears.'),
         ('Sunset', 'Sunset and Sandboarding on the Ridge', 'You climb the last part on foot. Try the sandboard first, then sit down for the sunset.'),
         ('Dusk', 'Camel Ride Back to Merzouga', 'The return takes another 45 minutes. Put on your warm layer and look up for the first stars.'),
         ('After dark', 'Return to Your Hotel or Car', 'You arrive about one hour after sunset. The evening is still yours for dinner in the village.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Sunset Camel Ride Programme')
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
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Ride')
YES = ['1.5 hours of camel riding in total', 'A camel guide only for your group', 'Sandboards to use on the dune',
       'Meeting at your Merzouga hotel or our meeting point', 'A free parking place during the ride']
NO = ['Travel to Merzouga', 'Drinks and snacks', 'Tips, only if you wish', 'Travel insurance']
INFO = ['Leave big bags at your hotel or in the car', 'Closed shoes keep the sand out better than sandals', 'Evenings cool down fast from November to March',
        'In summer we start later, when the heat drops', 'Pregnant, or a bad back? Walk beside the camels instead']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Add something before or after the ride. We tell you the cost first, and you decide.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Ride at sunrise instead of sunset', 'Spend more time in the saddle and go further into the dunes',
        'Drive a <a href="merzouga-quad-biking.html">quad</a> or a <a href="merzouga-buggy-tour.html">buggy</a> earlier in the afternoon',
        'Stop for mint tea and dates on the sand', 'Have a private dinner on a dune after sunset',
        'Look through a telescope later, on a <a href="merzouga-stargazing-night.html">stargazing night</a>'])
    parts[1] = parts[1].replace('Is this for you?', 'Is This Camel Ride for You?')
    parts[2] = ul(parts[2], ['Hotel guests in Merzouga with a free evening', 'First-time riders and families', 'Photographers who want low, warm light'])
    parts[3] = ul(parts[3], ['Do you dream of waking up in the dunes? The <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a> adds a camp, dinner and sunrise',
        'Would you rather not ride an animal? See the desert on our <a href="merzouga-4x4-desert-day-tour.html">4×4 day tour</a>',
        'Do you still need to get here from Marrakech? The <a href="3-days-desert-tour-marrakech-to-merzouga.html">3-day Merzouga desert tour</a> includes the road, the camels and a camp'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('How much is a camel ride in Merzouga?', 'Our private sunset ride starts from €30 per person. Other rides in the village often cost €15–25. Before you compare, ask if the ride is private and how long you are in the saddle.'),
 ('Is sunset or sunrise better for a camel ride?', 'Sunset fits easily after a day on the road, and it is the popular choice. Sunrise is quieter and cooler, so we like it in summer. The route and the length are the same.'),
 ('What time does the sunset camel ride start?', 'About 1.5 hours before sunset. The sun sets around 17:15 in mid-December and 19:20 in late June. For a sunrise ride, we agree on the hour with you.'),
 ('What should we wear on a camel?', 'Long, loose trousers are the most comfortable in the saddle. Add sunglasses and a scarf against the sand. Keep your phone in a pocket that closes.'),
 ('Is there a weight limit?', 'Camels differ in size and strength. If you are a heavier rider, tell us before you book. We check with the camel team and answer you honestly. You can also walk part of the way.'),
 ('Can children ride a camel?', 'Yes. Small children sit with a parent, and the guide leads the camels at walking pace. Tell us their ages when you book. Most of them love the sandboard even more.'),
 ('Are the camels treated well?', 'We work with camel teams we know. The animals rest between rides and are never made to run. If something worries you on the day, tell your guide or message us.'),
 ('What if it is windy or cloudy?', 'Light cloud often gives the sky more colour, so we ride. In strong wind or a sandstorm we do not go out. We move your ride to sunrise or to the next evening.')]
PAY = ['<b>Tell us your date</b>, your hotel and the number of riders, by form or WhatsApp.',
       '<b>Confirm with a 20–30% deposit</b> by bank transfer. You pay the rest on the day by card or in cash (EUR, USD or MAD).']
CANCEL = 'You can cancel free of charge up to 24 hours before the ride.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Merzouga Camel Ride FAQ')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips, cards
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + 'The price depends on your date and the number of travellers.</p>')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a Sunset Camel Ride to Your Morocco Tour</h2><p>Already planning a longer trip? Tell us your dates, and we place the ride on your evening in Merzouga.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20a%20sunset%20camel%20ride%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Sunset Camel Ride</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Send us your date and the name of your hotel. We answer with the start time and the price.</p>')
rx(r'alt="Merzouga Luxury Desert Camp"', 'alt="Lit tents of a luxury desert camp in Merzouga at night"')
rx(r'alt="Merzouga 4×4 Desert Day Tour"', 'alt="White 4×4 on flat ground between low dunes and green shrubs"')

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Sunset Camel Ride', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1
open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(a), q) for q, a in FAQ if len(a) > 185])
