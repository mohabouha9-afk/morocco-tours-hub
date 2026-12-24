# Rewrites the copy of tours/merzouga-medfouna-cooking-class.html from the approved brief
# (.claude/research/merzouga-cooking-class-seo-2026-12-24.md). Run ONCE; never re-run on the finished page.
import html, json, re
from PIL import Image

P = 'tours/merzouga-medfouna-cooking-class.html'
raw = open(P, encoding='utf8', newline='').read()
CRLF = '\r\n' in raw
s = raw.replace('\r\n', '\n')
URL = 'https://moroccotourshub.com/tours/merzouga-medfouna-cooking-class.html'
TITLE = 'Merzouga Cooking Class: Bake Berber Pizza (Medfouna)'
META = ('Private Merzouga cooking class with a local family. Knead, fill and seal your own Berber pizza, '
        'bake it in hot sand, then eat it with salad and mint tea.')
H1 = 'Merzouga Cooking Class'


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
rx(r'<meta name="keywords" content="[^"]*">', '<meta name="keywords" content="Merzouga cooking class, cooking class in Merzouga, Berber pizza cooking class, Berber pizza Merzouga, medfouna, madfouna">')
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{META}">')
for k in ('property="og:title"', 'name="twitter:title"'):
    rx(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{TITLE}">')

# hero
rx(r'alt="A Berber woman baking bread over a wood fire"', 'alt="Berber woman baking bread by a wood fire, the craft behind our Merzouga cooking class"')
rx(r'<h1>.*?</h1>', f'<h1>{H1}<span class="script">Berber Pizza Baked in the Sand</span></h1>')
rx(r'<span>Medfouna Cooking Class</span></nav>', '<span>Cooking Class</span></nav>')

# overview
def ov(c):
    c = re.sub(r'(id="dt-ov">).*?</h2>', r'\1Berber Pizza Cooking Class in Merzouga</h2>', c)
    p = [paras('In this private Merzouga cooking class you make the dish the desert is proud of.',
               'It is medfouna, a round stuffed bread that travellers call Berber pizza. A local family shows you how, in their own home.'),
         paras('Your hands do the work.', 'You knead the dough, season the filling and seal the edges. Then the bread goes under hot sand and embers.',
               'You eat it warm, with a salad you made and a pot of mint tea.'),
         '<p class="dt-lead dt-lap-only">The best minute comes near the end. The family pushes the embers aside, and a golden loaf comes out of the ground. '
         'It is brushed clean and cut like a pizza. The steam smells of onion and cumin. '
         'You leave with the recipe, so you can try it in your own oven.</p>']
    it = iter(p)
    c, n = re.subn(r'<p class="dt-lead.*?</p>', lambda m: next(it), c, flags=re.S)
    assert n == 3
    return c
block('id="overview"', '</section>', ov)

# glance + highlights
FACTS = [('Start', '10:00 or 16:00'), ('Hands-on', 'You knead, fill and seal'), ('Baking', 'Hot sand, about 40 minutes'),
         ('Meal', 'Lunch or early dinner'), ('Vegetarian', 'Yes, on request'), ('Cancellation', 'Free up to 24 h before')]
def gl(c):
    c = c.replace('id="dt-gl">At a Glance', 'id="dt-gl">Cooking Class Key Facts')
    ic = re.findall(r'<div>(<svg.*?</svg>)<dt>', c, re.S)
    assert len(ic) == 6
    return re.sub(r'(<dl class="dt-glance">).*?</dl>', lambda m: m.group(1) + ''.join(
        f'<div>{i}<dt>{a}</dt><dd>{b}</dd></div>' for i, (a, b) in zip(ic, FACTS)) + '</dl>', c, flags=re.S)
block('<section class="dt-top__gl"', '</section>', gl)

def hi(c):
    c = c.replace('id="dt-hi">Highlights', 'id="dt-hi">Class Highlights').replace('<h3>Highlights</h3>', '<h3>Class Highlights</h3>')
    return ul(c, ['Your own Berber pizza, from flour to plate', 'A desert family’s mix of spices', 'Bread lifted out of the hot sand',
                  'The high pour that gives mint tea its foam', 'A meal at the family table', 'And much more along the way'])
block('<section class="dt-top__hi"', '</section>', hi)

# gallery
rx(r'(id="dt-ga">)Gallery', lambda m: m.group(1) + 'Berber Pizza and Rissani Market Photos')
G = [('medfouna-table.jpg', 'Whole Berber pizza cut into slices on a wooden board'),
     ('medfouna-mint-tea.jpg', 'Medfouna and a silver pot of mint tea in a Berber sitting room'),
     ('medfouna-sliced.jpg', 'Slice of medfouna with onion, spices and boiled egg inside'),
     ('rissani-spice-market.jpg', 'Travellers at a spice stall in Rissani market, near Merzouga')]
def fig(f, a):
    w, h = Image.open('assets/images/' + f).size
    return f'<figure><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
rx(r'(<div class="dt-gal dt-gal--4">).*?</div>', lambda m: m.group(1) + ''.join(fig(*g) for g in G) + '</div>')

# programme
STEPS = [('10:00 or 16:00', 'Meet the Family over Mint Tea', 'We meet you in Merzouga or at your hotel. It is a short walk or drive to the house near the dunes.'),
         ('Hands-on', 'Knead the Bread Dough', 'Flour, water, yeast and salt. You work it until it is smooth, then cover it and let it rest.'),
         ('Hands-on', 'Mix the Spiced Filling', 'You chop onion and fresh herbs. Then you add minced meat, or vegetables, and the family’s spices.'),
         ('Into the sand', 'Seal and Bury the Berber Pizza', 'You close the filling between two rounds of dough. The family lays it under the hot sand and embers.'),
         ('About 40 minutes', 'Make a Salad and Pour the Tea', 'The bread bakes while you cut a fresh Moroccan salad. Then you practise pouring tea from high up.'),
         ('About 3.5 hours in', 'Eat Your Medfouna Together', 'The loaf is lifted out, brushed clean and sliced. You share it with the family, then we take you back.')]
def pr(c):
    c = c.replace('id="dt-pr">Programme', 'id="dt-pr">How the Cooking Class Works, Step by Step')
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
rx(r'(id="dt-in">)What’s Included', lambda m: m.group(1) + 'What’s Included in the Class')
YES = ['Private class with a local family', 'All ingredients, meat or vegetarian', 'The Berber pizza and salad you make', 'Mint tea and water',
       'The recipe to take home', 'Meeting in Merzouga or at your hotel']
NO = ['Transport to Merzouga', 'Soft drinks', 'Tips, always up to you', 'Travel insurance']
INFO = ['Come hungry: the loaf is filling', 'Tell us about allergies when you book', 'The meat is halal, with no pork or alcohol',
        'Wear clothes that can take some flour', 'Tie long hair back near the fire']
def inc(c):
    parts = re.split(r'(?=<div class="dt-card dt-inc__box)', c)
    assert len(parts) == 4
    return parts[0] + ul(parts[1], YES) + ul(parts[2], NO) + ul(parts[3], INFO)
block('<section class="dt-block" id="included"', '</section>', inc)

# make it your own / think twice
def cu(c):
    c = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">The kitchen is yours for the day, so change the menu or the setting. Tell us before you come, and we send you the price of any extra.</p>', c, count=1, flags=re.S)
    parts = re.split(r'(?=<div class="dt-card)', c)
    assert len(parts) == 4, len(parts)
    parts[1] = ul(parts[1], ['Buy the spices and herbs yourself at Rissani market', 'Cook a vegetable tagine as well',
        'Try a richer filling, with egg and almonds', 'Bake at your camp, before an <a href="merzouga-desert-camp-camel-ride.html">overnight camel trek</a>',
        'After the 16:00 class, go <a href="merzouga-stargazing-night.html">stargazing in the dunes</a>', 'One class for your whole group or family'])
    assert 'Is this for you?' in parts[1]
    parts[1] = parts[1].replace('Is this for you?', 'Is This Cooking Class for You?')
    parts[2] = ul(parts[2], ['Food lovers who want a dish they cannot find at home', 'Parents: children love the dough and the sand oven', 'Anyone who wants a calm half day out of the car'])
    parts[3] = ul(parts[3], ['Dreaming of tagine and a city market? Take our <a href="marrakech-cooking-class.html">Marrakech cooking class</a>',
        'Only one afternoon, and no dunes yet? Choose the <a href="merzouga-sunset-camel-ride.html">sunset camel ride</a>',
        'Want to see nomads, lake and villages? The <a href="merzouga-4x4-desert-day-tour.html">Merzouga 4x4 tour</a> covers more ground'])
    return ''.join(parts)
block('<section class="dt-block" id="custom"', '</section>', cu)

# faq
FAQ = [('What is Berber pizza?', 'A round bread stuffed with minced meat, onion, herbs and spices. Its real name is medfouna or madfouna, Arabic for “buried”. It comes from the Rissani and Merzouga area.'),
 ('Is it baked in the sand or in an oven?', 'In our class it bakes under hot sand and embers, for about 40 minutes. In Rissani, many families and bakers now use a wood oven.'),
 ('Will there be sand in my food?', 'Not in the filling, because the dough is sealed all around. The family brushes the crust before cutting. If you find a stray grain outside, just wipe it off.'),
 ('Do we cook, or do we watch?', 'You cook. You knead, chop, season and seal. The family shows each step first, and they take care of the fire and the hot sand.'),
 ('Do I need cooking experience?', 'No. If you can stir and fold, you can make it. The hardest part is sealing the edge, and the family helps with that.'),
 ('Can you make a vegetarian Berber pizza?', 'Yes. We fill it with vegetables, onion and herbs in place of meat. Ask when you book, so the family can shop for it.'),
 ('Can I join with a food allergy?', 'Write to us before you book. The dough is wheat, so it does not suit a gluten-free diet. We ask the family about anything else and give you a clear answer.'),
 ('Can children take part?', 'Yes. They can knead, fill and seal with you. Keep them close to you while the embers are hot.'),
 ('Should I choose the morning or the afternoon class?', 'The 10:00 class ends with lunch and leaves your sunset free. In summer take the 16:00 class. The heat drops as you cook, and you finish with an early dinner.'),
 ('Can I take the class during Ramadan?', 'Ask us first, because families fast until sunset and the hours can change. In 2027 Ramadan is expected from about 8 February to 9 March.')]
PAY = ['<b>Send your date</b>, morning or afternoon, and the number of cooks, by form or WhatsApp.',
       '<b>Pay a 20–30% deposit</b> by bank transfer. You pay the rest on the day, in cash (EUR, USD or MAD) or by card.']
CANCEL = 'Cancellation is free up to 24 hours before.'
def fq(c):
    ic = re.search(r'<span class="hfaq-item__ic".*?</svg></span>', c, re.S).group()
    out = ''
    for i, (q, a) in enumerate(FAQ + [('How do I book and pay?', None)]):
        body = f'<p>{a}</p>' if a else '<ol class="dt-steps">' + ''.join(f'<li>{x}</li>' for x in PAY) + f'</ol><p>{CANCEL}</p>'
        out += f'          <details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>{ic}</summary><div class="hfaq-item__a">{body}</div></details>\n'
    a = c.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">')
    b = c.rindex('</details>') + len('</details>\n')
    return (c[:a] + '\n' + out + c[b:]).replace('Frequently Asked Questions', 'Merzouga Cooking Class FAQ')
block('<section class="dt-block" id="faq"', '</section>', fq)

# booking box, strips
rx(r'value="Medfouna Cooking Class in Merzouga"', f'value="{H1}"')
rx(r'information%20about%20the%20Medfouna%20Cooking%20Class%20in%20Merzouga', 'information%20about%20the%20Merzouga%20cooking%20class')
rx(r'Price per person, private\. Ask us for larger groups\.', 'The price depends on your date and the number of travellers.')
rx(r'<b>Medfouna Cooking Class</b><span>From', f'<b>{H1}</b><span>From')
rx(r'(id="dtl-comb">).*?</p>', lambda m: m.group(1) + 'Add a Cooking Class to Your Morocco Tour</h2><p>Will your tour pass through Merzouga? Send us the plan. We fit the class into a free morning or afternoon.</p>')
rx(r"add%20a%20day%20trip%20to%20my%20Morocco%20tour", 'add%20the%20Merzouga%20cooking%20class%20to%20my%20Morocco%20tour')
rx(r'(id="hcta-title">).*?</h2>', lambda m: m.group(1) + 'Book Your Cooking Class in Merzouga</h2>')
rx(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + 'Give us your date, your hotel and meat or vegetarian. We tell the family you are coming.</p>')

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
        crumbs = [('Home', 'https://moroccotourshub.com/'), ('Merzouga', 'https://moroccotourshub.com/destinations/merzouga.html'), ('Cooking Class', URL)]
        b = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs, 1)]}
        r += '\n<script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '</script>'
    return r
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)

m = open('sitemap.xml', encoding='utf8', newline='').read()
m, n = re.subn(rf'(<loc>{re.escape(URL)}</loc><lastmod>)[^<]*', r'\g<1>2026-12-24', m); assert n == 1

open(P, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
open('sitemap.xml', 'w', encoding='utf8', newline='').write(m)
print('ok', [(len(plain(a)), q) for q, a in FAQ if len(plain(a)) > 185])
