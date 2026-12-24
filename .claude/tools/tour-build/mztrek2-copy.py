# Rewrites the copy of tours/merzouga-camel-trek-2-nights.html from the approved brief
# (.claude/research/merzouga-camel-trek-2-nights-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re

P = 'tours/merzouga-camel-trek-2-nights.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-camel-trek-2-nights.html'
TITLE = '2-Night Camel Trek in Merzouga with a Nomad Camp Night'
META = ('Private 2-night camel trek in Merzouga: ride across Erg Chebbi, eat lunch with a nomad family and sleep in two camps. '
        'Your car and bags stay safe with us.')
H1 = '2-Night Camel Trek in Merzouga'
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
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="2-night camel trek Merzouga, Merzouga camel trekking, 3 day camel trek Morocco, multi-day camel trek Morocco, Erg Chebbi camel trek">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="A camel guide leading a caravan deep into the Erg Chebbi dunes" width="1200" height="800"',
   'alt="2-night camel trek in Merzouga: a guide in blue leads a line of riders over the sand" width="1300" height="866"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">3 Days by Camel in Erg Chebbi</span></h1>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Two Nights in the Erg Chebbi Dunes</h2>', c)
    p = [paras('This 2-night camel trek in Merzouga gives you a whole day inside the dunes.',
               'You sleep in a desert camp first. The next day you ride on, eat with a nomad family and spend the night in a small nomad camp.'),
         paras('The trek is private, and one camel guide stays with you from start to finish.',
               'You carry only a small bag. We look after your car and your luggage in Merzouga.'),
         '<p class="dt-lead dt-lap-only">You ride for about 6 hours in total, spread over three days. The longest day has 3 hours in the saddle, with lunch and a long rest in the middle. '
         'This leaves time to do very little. You drink tea, walk barefoot on the sand and wait for the evening light. '
         'On the third morning you ride back to Merzouga, take a shower and continue your trip.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
rx(r'(id="dt-gl">)At a Glance', lambda m: m.group(1) + 'Trek at a Glance')
rx(r'<dt>Camel trek</dt><dd>.*?</dd>', '<dt>Camel riding</dt><dd>About 6 hours in total</dd>')
rx(r'<dt>Nights</dt><dd>.*?</dd>', '<dt>Nights</dt><dd>Desert camp, nomad camp</dd>')

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">2-Night Trek Highlights').replace('<h3>Highlights</h3>', '<h3>2-Night Trek Highlights</h3>')
    return ul(c, ['Two sunsets and two sunrises in Erg Chebbi', 'A full day in the dunes by camel', 'Lunch at the tent of a nomad family',
                  'Two different camps, one comfortable and one simple', 'An evening by the fire at the nomad camp', 'One camel guide for the whole trek',
                  'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Camel Trek Photos')
G = [('erg-chebbi-camel-caravan-big-dune.jpg', 'Small camel caravan in front of a high orange dune in Erg Chebbi', 960, 1280),
     ('nomad-tent-erg-chebbi.jpg', 'Nomad family’s tent on the plain, with the dunes behind it', 941, 718),
     ('camel-dune-ridge.jpg', 'Guide on foot leading two riders along the top of a dune', 1170, 780),
     ('camel-silhouettes-sunrise.jpg', 'Dark outlines of camel riders with raised arms against a pale sky', 887, 858)]
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(
    f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>' for f, a, w, h in G) + '</div>')

# programme
STEPS = [('Day 1, afternoon', 'Meeting in Merzouga', 'We meet around 15:45 in winter or 18:00 in summer. You leave the car and pack a small soft bag.'),
         ('Day 1, sunset', 'Camel Ride to the Desert Camp', 'The first ride takes about 1.5 hours. We stop on a high dune for the sunset, then dinner waits at the camp.'),
         ('Day 2, morning', 'Camel Trek across Erg Chebbi', 'After sunrise and breakfast we ride for about 2 hours. Get down and walk whenever your legs ask for it.'),
         ('Day 2, midday', 'Lunch with a Nomad Family', 'We eat and drink mint tea in a nomad family’s tent. Then we rest in the shade until the sun is lower.'),
         ('Day 2, evening', 'Night in the Nomad Camp', 'One more hour by camel brings us to the nomad camp. We watch the sunset and have dinner by the fire.'),
         ('Day 3, morning', 'Sunrise and Ride Back to Merzouga', 'After breakfast we ride back in 1.5 to 2 hours. You arrive around 10:30, and a shower is ready for you.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">3-Day Camel Trek Itinerary')
    it = iter(STEPS)
    def f(m):
        t, h, p = next(it)
        assert len(p) <= 112, (len(p), p)
        return f'<span class="dt-prog__t">{t}</span><h3>{h}</h3>{m.group(1)}<p>{p}</p>'
    c, n = re.subn(r'<span class="dt-prog__t">.*?</span><h3>.*?</h3>(<span class="dt-prog__ic".*?</summary>)<p>.*?</p>', f, c, flags=re.S)
    assert n == 6
    return c
block('id="programme"', '</section>', pr)

# included
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the 2-Night Trek')
YES = ['A camel for each person on all three days', 'One camel guide for the whole trek', 'Night 1 in the desert camp you choose', 'Night 2 in a simple nomad camp',
       'Two dinners, two breakfasts and lunch on day 2', 'Water and mint tea on the way', 'Sandboards for the dunes', 'A room in Merzouga for your bags and your shower', 'Parking in Merzouga during the trek']
NO = ['The journey to Merzouga', 'Soft drinks at the camp', 'Tips, if you want to give one', 'Travel insurance']
INFO = ['Pack one soft bag, because it rides on the camel', 'Bring a power bank for your phone', 'Take a head torch for the nomad camp', 'You need sunscreen, sunglasses and a scarf on day 2',
        'Pack warm clothes for the night from November to March', 'Do you have a bad back? A 4×4 can take you between the camps']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# nights
def st(c):
    c = c.replace('id="dt-st">Your Nights', 'id="dt-st">Desert Camp and Nomad Camp')
    c, n = re.subn(r'<p class="dt-lead">.*?</p>', lambda m: paras('The first night is comfortable. You have your own tent with a bathroom inside.', 'Choose one of these three levels when you book.'), c, count=1, flags=re.S); assert n == 1
    for a, b in (('Berber tent with a private bathroom', 'Plain Berber tent, own bathroom'), ('Larger tent with a private bathroom', 'Bigger tent, own bathroom'), ('Spacious tent with shower and toilet', 'Large tent, own shower and toilet')):
        assert c.count(f'<td>{a}</td>') == 1, a
        c = c.replace(f'<td>{a}</td>', f'<td>{b}</td>')
    c, n = re.subn(r'<p class="dt-acc__note">.*?</p>', lambda m: '<p class="dt-acc__note">When a camp has no free tent, we suggest a similar one. The second night is simple: Berber tents, mattresses, thick blankets and a shared toilet. '
        'There is no shower. If you want your own bathroom again, we take you back to the first camp for night 2.</p>', c, flags=re.S); assert n == 1
    return c
block('<section class="dt-block" id="stay"', '</section>', st)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">The trek is only for your group, so we can change it. Tell us your ideas, and we send you the new price.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Stay a third night and ride further', 'Choose a luxury tent for the first night',
        'Cook a <a href="merzouga-medfouna-cooking-class.html">medfouna</a>, the stuffed bread of the desert', 'Drive a <a href="merzouga-quad-biking.html">quad bike</a> after the trek',
        'Look at the planets on a <a href="merzouga-stargazing-night.html">stargazing night</a>', 'Arrange a <a href="merzouga-transfers.html">transfer</a> to your next city'])
    parts[1] = parts[1].replace('Is this for you?', 'Is a 2-Night Trek Right for You?')
    parts[2] = ul(parts[2], ['Travellers who want a slow day without a car', 'Walkers, campers and photographers', 'Drivers with three free days in Merzouga'])
    parts[3] = ul(parts[3], ['Is one night in the dunes enough for you? Choose our <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a>',
        'Do you want to meet nomads without hours in the saddle? Our <a href="merzouga-4x4-desert-day-tour.html">4×4 day tour</a> does it by car',
        'Do you need a ride from Marrakech? The <a href="4-day-marrakech-to-merzouga-desert-tour.html">4-day Merzouga tour</a> has the road and a camp night'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('Is a second night in the desert worth it?', 'Yes, if you like slow days. With one night you arrive at dusk and leave in the morning. With two, you see the dunes at every hour and reach a second camp.'),
 ('What do we do all day on day 2?', 'You ride for 2 hours in the morning and 1 hour in the late afternoon. In between come lunch, tea and a long rest with the nomad family. Bring a book or a pack of cards.'),
 ('How many hours do we ride each day?', 'About 1.5 hours on day 1 and 3 hours on day 2. The way back on day 3 takes 1.5 to 2 hours. No single ride is longer than about 2 hours.'),
 ('Will I be sore after three days on a camel?', 'A little, most of all in the thighs. Padded cycling shorts under your trousers help. The long lunch break helps too, and so does walking part of each ride.'),
 ('Is there a toilet or shower at the nomad camp?', 'There is a simple shared toilet, but no shower. Bring wet wipes and a small towel. You had a bathroom the night before, and you can shower in Merzouga after the trek.'),
 ('Can we charge our phones on the trek?', 'The nomad camp has no electricity. Charge everything before we leave and bring a power bank. Tell your family that you may be offline for a day.'),
 ('Can we do the trek in summer?', 'Yes, but July days often pass 40 °C. We ride early and late, and rest from about 12:00 to 16:00. October to April is much easier. In July and August we prefer one night for most guests.'),
 ('How cold are the nights in the dunes?', 'In December and January, nights are often around 5 °C or colder. Bring a warm hat, thick socks and a jacket. Both camps have heavy blankets. By April the nights are mild.'),
 ('Can children join the 2-night trek?', 'It suits older children who already enjoy riding. For small children, three days is long. One night at the desert camp is a better choice. Tell us their ages, and we advise you.'),
 ('What if one of us wants to stop riding?', 'You can walk next to the guide, or go to the next camp by 4×4. If you already have a doubt, tell us before you book. We plan the car and give you the price.')]
PAY = ['<b>Send us your dates</b>, the number of riders and your camp level, by form or WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer to confirm. The rest is due on the day, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'Cancellation is free up to 24 hours before the trek.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Merzouga Camel Trekking FAQ')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips, cards
rx(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + 'The price depends on your date, your first camp and the number of travellers.</p>')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add the 2-Night Trek to Your Morocco Tour</h2><p>Is Merzouga one stop on a longer route? We plan the days before and after the trek too.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20the%202-night%20camel%20trek%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your 2-Night Camel Trek</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Tell us when you reach Merzouga and how many of you will ride. We answer with a plan and a price.</p>')
rx(r'alt="Merzouga Luxury Desert Camp"', 'alt="Lit tents of a luxury desert camp in Merzouga at night"')
rx(r'alt="Merzouga Sunset Camel Ride"', 'alt="Traveller in orange with a saddled camel under a pink sky"')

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('2-Night Camel Trek', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1
open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(a), q) for q, a in FAQ if len(a) > 190])
