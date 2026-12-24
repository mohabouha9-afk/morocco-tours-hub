# Rewrites the copy of tours/merzouga-4x4-desert-day-tour.html from the brief
# (.claude/research/merzouga-4x4-tour-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-4x4-desert-day-tour.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-4x4-desert-day-tour.html'
TITLE = 'Merzouga 4x4 Tour: Full Day Around the Erg Chebbi Dunes'
META = ('Merzouga 4x4 tour around Erg Chebbi: a private full day with nomad tea, Gnawa music in Khamlia, the old Mfis mines '
        'and sandboarding. One price per car.')
H1 = 'Merzouga 4x4 Tour'
OLD = 'Merzouga 4×4 Desert Day Tour'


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
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="Merzouga 4x4 tour, Merzouga 4x4 excursion, Merzouga 4x4 desert tour, Erg Chebbi 4x4, Merzouga jeep tour">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="A white 4×4 on a sandy track between low desert dunes"', 'alt="White car on a Merzouga 4x4 tour, parked between low dunes and desert shrubs"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Private Full Day Around Erg Chebbi</span></h1>')
rx(r'<span>4×4 Day Tour</span></nav>', '<span>4x4 Tour</span></nav>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Private 4x4 Day Around Erg Chebbi</h2>', c)
    p = [paras('Our Merzouga 4x4 tour shows you who lives behind the dunes.',
               'You drink tea with a nomad family, hear Gnawa drums in Khamlia and walk through an empty mining village.'),
         paras('The car is only for your group, with room for four.',
               'Your driver-guide knows the tracks and the families, so you can sit back and watch the desert change colour.'),
         '<p class="dt-lead dt-lap-only">Most visitors see the sand at sunset and leave the next morning. This day is for the other side of Erg Chebbi. '
         'The ground turns from orange to black, then a tent appears where you thought nobody lived. There is no group to wait for. '
         'Stay longer where you like it, and finish the day on a sandboard.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + '4x4 Tour at a Glance')
rx(r'<dt>Vehicle</dt><dd>.*?</dd>', '<dt>Vehicle</dt><dd>Private 4x4, up to 4 people</dd>')
rx(r'<dt>Stops</dt><dd>.*?</dd>', '<dt>Main stops</dt><dd>Nomads, Mfis, Khamlia</dd>')

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">4x4 Tour Highlights').replace('<h3>Highlights</h3>', '<h3>4x4 Tour Highlights</h3>')
    return ul(c, ['A glass of mint tea under a nomad family’s tent', 'Dark stony desert, right next to orange sand', 'The silent houses of the Mfis miners',
                  'Drums and iron castanets in Khamlia', 'Dayet Srij lake, with flamingos in a wet year', 'Sandboarding down a high dune',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Photos of the 4x4 Route')
G = [('4x4-dune-drive.jpg', 'Black 4x4 driving along the foot of an orange dune', 701, 869),
     ('nomad-tent-tea.webp', 'Traveller and guide with a glass of tea in a nomad tent', 800, 1067),
     ('khamlia-gnawa.jpg', 'Four Gnawa musicians in white playing in Khamlia village', 1600, 1066),
     ('merzouga-magic.webp', 'Traveller walking below a high curved dune near Merzouga', 1170, 1463)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('9:00', 'Pick-up at Your Merzouga Hotel or Camp', 'Your driver-guide meets you at the door. The evening before, we confirm the time on WhatsApp.'),
         ('Morning', 'Nomad Family and Black Desert', 'We leave the road and stop for tea in a family tent. Then we cross a plain covered with dark stones.'),
         ('Late morning', 'Mfis Mines and the Empty Village', 'Miners dug lead here in the French years. Walk between the empty houses and look back at the dunes.'),
         ('Midday', 'Lunch in a Village or with Nomads', 'Pick a small restaurant or a simple family meal, about €10. Then rest in the shade while the sun is high.'),
         ('Afternoon', 'Khamlia Music and Dayet Srij Lake', 'Musicians play for you in their own house in Khamlia. Next is the lake, when the rain has filled it.'),
         ('About 16:00', 'Sandboarding, Then Back to Your Hotel', 'Climb a high dune, slide down and try again. After the last photos, we drive you back to your door.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">Merzouga 4x4 Excursion: Programme from 9:00 to 16:00')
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
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the 4x4 Price')
YES = ['Air-conditioned 4x4 for your group only (see <a href="../index.html#fleet">our fleet</a>)', 'Local driver-guide for the whole day',
       'Pick-up and drop-off in Merzouga', 'Tea with the nomad family', 'The music visit in Khamlia', 'Sandboards, water and fuel']
NO = ['Lunch, about €10', 'Soft drinks and coffee on the way', 'Tips, always up to you', 'Travel insurance']
INFO = ['Tracks are bumpy: ask for a slower pace', 'Wear closed shoes for the mines', 'Bring a scarf, sunglasses and sun cream',
        'Ask before you photograph people', 'Child seats on request']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">Swap a stop or add one. Tell us before the day, and we check the time and the cost.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['A <a href="merzouga-sunset-camel-ride.html">camel ride at sunset</a> to close the day',
        'A night in the dunes with an <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a>',
        'Rissani souk on a Sunday, Tuesday or Thursday', 'The palm grove of Hassilabied, on foot',
        'Fossil workshops in Erfoud, only if you ask', 'More time in one place and one stop less'])
    assert 'Is this for you?' in parts[1]
    parts[1] = parts[1].replace('Is this for you?', 'Is This 4x4 Tour for You?')
    parts[2] = ul(parts[2], ['Travellers with a second day in Merzouga', 'Families and friends who fill one car', 'People who want to meet locals, not only see sand'])
    parts[3] = ul(parts[3], ['Want to hold the wheel yourself? Take our <a href="merzouga-buggy-tour.html">buggy tour</a> or a <a href="merzouga-quad-biking.html">quad</a>',
        'Pregnant, or a bad back? Skip the tracks and bake bread at our <a href="merzouga-medfouna-cooking-class.html">medfouna class</a>',
        'Only one evening free? Choose a <a href="merzouga-stargazing-night.html">stargazing night</a>'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('Is the price per person or per 4x4?', 'Per 4x4. You pay €140 for the car and driver-guide, for one to four people. If you are five or more, we add a second car and give you the total first.'),
 ('Does the 4x4 drive over the big dunes?', 'No. We drive around them, on sandy tracks and stony plains. You go up the high sand on foot, with a board under your arm.'),
 ('What happens during the nomad family visit?', 'You sit in the tent, drink tea and ask what you like. Your guide translates. We bring tea, sugar or bread, as is the custom. It is not a show, and nobody sells you anything.'),
 ('Can we see flamingos at Dayet Srij lake?', 'Sometimes. They came back in March 2025, after good rain. The lake is often dry in summer and autumn. When it is, we give the time to another stop.'),
 ('What is the Gnawa music of Khamlia?', 'It is spiritual music for drums, castanets and voice. The ancestors of these families came from south of the Sahara, many of them as slaves. The songs keep that memory.'),
 ('Is a half-day 4x4 tour enough?', 'Three to four hours cover the nomads, Khamlia and the dunes. For Mfis, the black desert and the lake, you need the full day. Ask us for the half-day price.'),
 ('Is the 4x4 day good for children?', 'Yes. The drives between stops are short. Children like the goats and the sandboard best. Send us their ages, so the right seats are in the car.'),
 ('Can we do the tour in summer?', 'Yes, with a different rhythm. We leave earlier, take a long break at midday and go back out when it cools down. The car has air conditioning.'),
 ('Can we ride camels at sunset on the same day?', 'Yes. Camels leave about 15:45 in winter and 18:00 in summer. In winter we finish the 4x4 day earlier, so you reach them in time.')]
PAY = ['<b>Send us the date</b>, your hotel and how many you are, by form or WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer. The rest is due on the day, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'Cancellation is free up to 24 hours before the tour.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Merzouga 4x4 Tour FAQ: Price, Stops and Children')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips
rx(rf'value="{OLD}[^"]*"', f'value="{H1}"')
rx(r'<span class="dt-book__per">per 4×4</span>', '<span class="dt-book__per">per 4x4</span>')
rx(r'Fixed price per 4×4 for up to 4 travellers\.', 'Fixed price per 4x4 for up to 4 travellers.')
rx(r'<b>Merzouga 4×4 Day Tour</b><span>From €140 per 4×4</span>', '<b>Merzouga 4x4 Tour</b><span>From €140 per 4x4</span>')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a 4x4 Day to Your Morocco Tour</h2><p>Coming to Merzouga on a longer route? Send us your plan, and we add the extra day where it fits.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20a%20Merzouga%204x4%20day%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your 4x4 Day in Merzouga</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Send us your date and where you sleep. Your driver-guide picks you up there in the morning.</p>')
rx(r'alt="Medfouna Cooking Class in Merzouga"', 'alt="Woman baking flat bread over a fire"')
rx(r'alt="Merzouga Buggy Tour"', 'alt="Dune buggy throwing up sand"')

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('4x4 Tour', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(plain(a)), q) for q, a in FAQ if len(plain(a)) > 185], 'left:', s.count(OLD))
