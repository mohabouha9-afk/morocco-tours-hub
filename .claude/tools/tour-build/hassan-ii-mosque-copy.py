# One-off copy script for tours/hassan-ii-mosque-casablanca-city-tour.html (2026-12-22).
# Rewrites the text on the existing markup (layout, route map and price kept), new hero photo,
# FAQPage rebuilt from the visible FAQ, BreadcrumbList added. Do not re-run on the finished page.
import re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "tours/hassan-ii-mosque-casablanca-city-tour.html"
FES = (ROOT / "tours/fes-medina-guided-tour.html").read_text(encoding="utf-8")
s = P.read_text(encoding="utf-8")
URL = "https://moroccotourshub.com/tours/hassan-ii-mosque-casablanca-city-tour.html"

def sub1(pat, rep, flags=re.S):
    global s
    s2, n = re.subn(pat, lambda m: rep(m) if callable(rep) else rep, s, count=1, flags=flags)
    assert n == 1, pat[:80]
    s = s2

def section(sid):
    m = re.search(r'<section class="dt-block" id="%s".*?</section>' % sid, s, re.S)
    assert m, sid
    return m

def svgs(chunk):
    return re.findall(r"<svg.*?</svg>", chunk, re.S)

# ---------------- copy
OLD_TITLE = "Hassan II Mosque &amp; Casablanca City Tour | Private Half Day with a Local Guide"
TITLE = "Hassan II Mosque Tour &amp; Casablanca City Tour, Private"
META = ("Private Hassan II Mosque tour with a local guide: the visit inside, then the old medina, "
        "Art Deco downtown and the Habous. Hotel, port or airport pick-up.")
HERO_IMG = "casablanca-mosque-blue-hour.webp"
HERO_ALT = "The Hassan II Mosque lit up above the Atlantic at blue hour, the heart of our Hassan II Mosque tour"
H1 = "Hassan II Mosque Tour &amp; Casablanca City Tour"
H1_SCRIPT = "Private half day with a local guide"
CRUMB = "Hassan II Mosque Tour"
TABS = [("overview", "Overview"), ("programme", "Itinerary"), ("included", "What’s Included"),
        ("custom", "Options"), ("reviews", "Reviews"), ("faq", "FAQ"), ("others", "You May Also Like")]

OV_H2 = "Visit the Hassan II Mosque and Casablanca in Half a Day"
OV_P = [
    "This Hassan II Mosque tour takes you inside the largest mosque in Morocco, then around the city that grew beside it. "
    "A local guide and a private car stay with you all morning.",
    "Visits inside follow set times, and we plan your morning around one. "
    "After the mosque we drive to the old medina, the white Art Deco downtown and the Habous quarter. "
    'Staying longer? Our <a class="sdh-link" href="../destinations/casablanca.html">Casablanca travel guide</a> has the rest of the city.',
]
# (label, value, icon source: index in this page's glance or "fes:<label>")
GLANCE = [("Times", "08:30 to about 13:30", 0), ("Mosque visit", "Inside, about 1 hour", 1),
          ("Mosque ticket", "140 MAD, paid on site", "fes:Entry fees"), ("Sights", "Medina, Art Deco, Habous", 2),
          ("Guide", "Local guide included", 4), ("Cancellation", "Free up to 24 h before", 5)]
HI_H3 = "Tour Highlights"
HIGHLIGHTS = [
    ("Prayer hall:", "carved cedar, marble and a roof that slides open to the sky"),
    ("Ablution hall:", "the stone fountains under the prayer hall"),
    ("The esplanade:", "the 210 m minaret above the Atlantic waves"),
    ("Old medina:", "Bab Marrakech and the cannons of the Sqala"),
    ("Downtown:", "Art Deco façades around Place Mohammed V"),
    ("Habous quarter:", "arcades, olive stalls and almond pastries"),
]

PR_H2 = "Casablanca City Tour Itinerary, Hour by Hour"
PROG = [
    ("08:30", "Pick-up at your hotel, port or airport",
     "Your guide and driver wait in the lobby, at the port gate or at arrivals. We confirm the time on WhatsApp the day before."),
    ("09:00", "Guided visit inside the Hassan II Mosque",
     "Your guide buys the tickets and tells you the story first. A mosque guide then leads you through the prayer hall and the ablution hall, for about 45 to 60 minutes."),
    ("10:15", "The esplanade and the minaret",
     "Back outside, you cross the vast square to the sea wall. Waves break on the rocks below, and the minaret rises above you. Time for photos."),
    ("10:45", "Old medina and the Sqala bastion",
     "A short walk through the old medina, in by Bab Marrakech. It ends at the Sqala, an 18th-century sea bastion with its cannons still facing the port."),
    ("11:30", "Art Deco downtown and Place Mohammed V",
     "We drive past white 1920s and 1930s buildings with carved balconies. Short stops at Place Mohammed V, the Central Market and the Sacré-Cœur cathedral."),
    ("12:15", "Habous quarter and the Corniche",
     "Arcaded lanes from the 1930s, olive stalls and almond pastries near the Royal Palace gates. Then lunch on the Corniche, or back to your hotel at about 13:30."),
]

IN_H2 = "What’s Included and the Mosque Ticket"
INCLUDED = ['Private air-conditioned car and driver all morning (see <a href="../index.html#fleet">our fleet</a>)',
            "Local professional guide",
            "Pick-up and drop-off at your hotel, the port or the airport",
            "Your guide queues for the mosque tickets",
            "Water in the car"]
NOT_INCLUDED = ["Mosque ticket (price below)", "Lunch", "Tips"]
GOOD = ["Cover shoulders, upper body and knees: shorts and sleeveless tops are refused",
        "Shoes come off inside, and you carry them in a bag given at the door",
        "Women need no headscarf, but a light scarf is handy",
        "Video cameras are not allowed inside the mosque",
        "Wheelchair or stroller? Tell us and we plan around the steps",
        "The order of the city stops can change with the mosque time"]
COSTS = [("Hassan II Mosque:", "140 MAD per adult (residents and foreign students 70 MAD, children over 6: 30 MAD, under 6 free)"),
         ("Lunch:", "about €10 to €15, grilled fish on the Corniche or a café downtown"),
         ("All other sites are free", ""),
         ("Tips:", "up to you"),
         ("Cash:", "bring dirhams for the mosque ticket")]
MAP_NOTE = ("The mosque, the old medina, downtown and the Habous are a few minutes apart by car. "
            "The Corniche is about 5 km along the ocean.")

CU_H2 = "Layover, Cruise and Afternoon Options"
CU_LEAD = "The tour is private, so the plan follows your flight, your ship or your hotel. Tell us what you need when you book."
OPTIONS = ["Afternoon tour with the 15:00 mosque visit (16:00 from mid-March to mid-September)",
           "Layover tour: pick-up at arrivals, drop-off for your next flight",
           "Cruise tour: we meet you at the port gate and bring you back before all-aboard",
           "Add the Museum of Moroccan Judaism",
           "Lunch at Rick’s Café (from 12:00, booking advised)",
           "Child seats on request"]
GREAT = ["Your first or last day in Morocco",
         "Cruise passengers and long layovers",
         "Architecture: the mosque and Art Deco downtown"]
THINK = ['Starting a longer trip here? Our <a href="7-day-morocco-tour-from-casablanca.html">7-day tour from Casablanca</a> visits the mosque on day 1',
         'Driving on to Marrakech today? Our <a href="casablanca-to-marrakech-transfer.html">Casablanca to Marrakech transfer</a> can stop at the mosque',
         'Looking for busy souks? The <a href="marrakech-medina-guided-tour.html">Marrakech medina tour</a> is all about them']

FQ_H2 = "Hassan II Mosque Tour FAQ"
STEPS = ('<ol class="dt-steps"><li><b>Send your date</b> and your hotel, flight or ship, with the form or on WhatsApp.</li>'
         '<li><b>Pay a small deposit</b> to confirm. The rest is paid on the day, in cash or by card.</li></ol>'
         '<p>Cancellation is free up to 24 hours before the tour.</p>')
FAQ = [
    ("What are the Hassan II Mosque visit times?",
     "<p>Visits for non-Muslims run at set times. From mid-September to mid-March they start at 09:00, 10:00, 11:00, 12:00 and 15:00, Saturday to Thursday. "
     "From mid-March to mid-September there is a 16:00 visit too. Our tour uses the 09:00 visit.</p>"),
    ("Can we visit on a Friday or during Ramadan?",
     "<p>Yes. On Fridays the visits start at 09:00, 10:00 and 15:00, plus 16:00 in summer. "
     "In Ramadan they move to 09:00, 10:00, 11:00 and 14:00, and to 09:00 and 14:15 on Fridays. Send us your date and we plan around them.</p>"),
    ("How long is the Hassan II Mosque tour?",
     "<p>The visit inside takes about 45 to 60 minutes with the mosque guide. "
     "Our whole tour lasts about 5 hours, from 08:30 to about 13:30, with the city sights.</p>"),
    ("What should I wear to the Hassan II Mosque?",
     "<p>Cover your shoulders, upper body and knees. Shorts and sleeveless tops are refused at the door. "
     "Women need no headscarf. Shoes come off inside, so socks are a good idea.</p>"),
    ("How much are Hassan II Mosque tickets, and where do we buy them?",
     "<p>An adult ticket costs 140 MAD, with lower prices for children and students (see Costs on the day). "
     "Tickets are sold at the desk by the mosque, and your guide queues for them. "
     "A private visit for up to 10 people costs 2,200 MAD.</p>"),
    ("Can we do the tour on a layover?",
     "<p>Yes, with about 7 hours or more between flights. Mohammed V airport is about 35 km from the mosque, 45 to 60 minutes by road. "
     "We meet you at arrivals and bring you back 3 hours before a long-haul flight.</p>"),
    ("Can we do it from a cruise ship?",
     "<p>Yes. We meet you at the port gate, and the mosque is about 10 minutes away by car. "
     "We plan the visit time around your ship and bring you back well before all-aboard.</p>"),
    ("Can we see the mosque at sunset?",
     "<p>Yes. Choose the afternoon tour with the 15:00 visit, or 16:00 in summer, and end on the esplanade in the evening light. "
     "The mosque is lit up at night, so a later photo stop is easy to add.</p>"),
    ("Is Casablanca worth a day?",
     "<p>Half a day suits most travellers. The mosque is the reason to come, and the medina, downtown and the Habous fill the morning. "
     'With a full day, add Rabat, about an hour away: see our <a href="rabat-private-city-tour.html">Rabat city tour</a>.</p>'),
    ("Will we stop at shops?",
     "<p>No. You can buy olives or pastries in the Habous if you like. Nobody takes you to a shop you did not ask for.</p>"),
    ("How do I book and pay?", STEPS),
]

BOOK_LABEL = "Private guided tour from"
BOOK_NOTE = "The price depends on your date and the number of travellers."
MBAR = "Hassan II Mosque Tour"
CTA_H2 = "Book Your Hassan II Mosque Tour"
CTA_SUB = "Send us your date and your hotel, flight or ship. We plan the morning around the mosque visit."
CTA_IMG = ('<img class="hcta__bg" src="/assets/images/casablanca-hassan-ii-sunset.webp" '
           'alt="The Hassan II Mosque and its minaret at sunset over the Atlantic in Casablanca" width="1200" height="900" loading="lazy">')

# ---------------- head
s = s.replace(OLD_TITLE, TITLE)
assert s.count(TITLE) == 3, s.count(TITLE)  # <title>, og:title, twitter:title
OLD_META = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
assert s.count(OLD_META) >= 3
s = s.replace(OLD_META, META)
s = s.replace("assets/images/casablanca.webp", "assets/images/" + HERO_IMG)  # og:image, hero, JSON-LD image

# ---------------- hero + tabs
sub1(r'(<div class="page-hero__bg"><img src="/assets/images/%s" alt=")[^"]*(" )width="\d+" height="\d+"' % re.escape(HERO_IMG),
     lambda m: m.group(1) + HERO_ALT + m.group(2) + 'width="1200" height="900"')
sub1(r'<h1>.*?</h1>', '<h1>%s<span class="script">%s</span></h1>' % (H1, H1_SCRIPT))
sub1(r'(<nav class="breadcrumb">.*?<span>)[^<]*(</span></nav>)', lambda m: m.group(1) + CRUMB + m.group(2))
sub1(r'(<div class="wrap dtnav__in">\s*).*?(\s*</div></nav>)',
     lambda m: m.group(1) + "".join('<a href="#%s">%s</a>' % t for t in TABS) + m.group(2))

# ---------------- overview
ov = section("overview").group(0)
gl = re.search(r'<dl class="dt-glance">.*?</dl>', ov, re.S).group(0)
own = svgs(gl)
fesgl = re.search(r'<dl class="dt-glance">.*?</dl>', FES, re.S).group(0)
fes_ic = {dt: svg for svg, dt in re.findall(r'(<svg.*?</svg>)<dt>(.*?)</dt>', fesgl, re.S)}
def glance_item(lbl, val, ic):
    svg = fes_ic[ic[4:]] if isinstance(ic, str) else own[ic]
    return "<div>%s<dt>%s</dt><dd>%s</dd></div>" % (svg, lbl, val)
new_gl = '<dl class="dt-glance">' + "".join(glance_item(*g) for g in GLANCE) + "</dl>"
hi = re.search(r'<ul class="dt-ticks">.*?</ul>', ov, re.S).group(0)
tick = svgs(hi)[0]
more = re.search(r'<li class="dt-high__more">.*?</li>', hi, re.S).group(0)
new_hi = '<ul class="dt-ticks">' + "".join('<li>%s<span><b>%s</b> %s</span></li>' % (tick, a, b) for a, b in HIGHLIGHTS) + more + "</ul>"
no = ov.replace(gl, new_gl).replace(hi, new_hi)
no = re.sub(r'(<h2 class="dt-h2" id="dt-ov">).*?</h2>', lambda m: m.group(1) + OV_H2 + "</h2>", no)
leads = re.findall(r'<p class="dt-lead">.*?</p>', no, re.S)
assert len(leads) == 2
no = no.replace(leads[0], '<p class="dt-lead">%s</p>' % OV_P[0]).replace(leads[1], '<p class="dt-lead">%s</p>' % OV_P[1])
no = re.sub(r'(<div class="dt-card dt-high">\s*<h3>).*?</h3>', lambda m: m.group(1) + HI_H3 + "</h3>", no)
s = s.replace(ov, no)

# ---------------- programme
pr = section("programme").group(0)
cards = re.findall(r'<li><span class="dt-prog__n".*?</details></li>', pr, re.S)
assert len(cards) == 6
np_ = pr
for c, (t, h, p) in zip(cards, PROG):
    nc = re.sub(r'(<span class="dt-prog__t">).*?(</span><h3>).*?(</h3>)', lambda m: m.group(1) + t + m.group(2) + h + m.group(3), c, flags=re.S)
    nc = re.sub(r'<p>.*?</p>', lambda m: "<p>%s</p>" % p, nc, flags=re.S)
    np_ = np_.replace(c, nc)
np_ = re.sub(r'(<h2 class="dt-h2" id="dt-pr">).*?</h2>', lambda m: m.group(1) + PR_H2 + "</h2>", np_)
s = s.replace(pr, np_)

# ---------------- included
inc = section("included").group(0)
def fill_box(chunk, cls, texts):
    m = re.search(r'(<div class="dt-card dt-inc__box %s"><h3>[^<]*</h3><ul>)(.*?)(</ul></div>)' % cls, chunk, re.S)
    ic = svgs(m.group(2))[0]
    return chunk.replace(m.group(0), m.group(1) + "".join("<li>%s<span>%s</span></li>" % (ic, t) for t in texts) + m.group(3))
ni = fill_box(inc, "dt-inc__box--yes", INCLUDED)
ni = fill_box(ni, "dt-inc__box--no", NOT_INCLUDED)
ni = fill_box(ni, "dt-inc__box--info", GOOD)
cm = re.search(r'(<div class="dt-card dt-costs"><h3>Costs on the day</h3><ul class="dt-ticks">)(.*?)(</ul></div>)', ni, re.S)
cic = svgs(cm.group(2))[0]
ni = ni.replace(cm.group(0), cm.group(1) + "".join(
    '<li>%s<span><b>%s</b>%s</span></li>' % (cic, a, (" " + b) if b else "") for a, b in COSTS) + cm.group(3))
ni = re.sub(r'(<h2 class="dt-h2" id="dt-in">).*?</h2>', lambda m: m.group(1) + IN_H2 + "</h2>", ni)
ni = re.sub(r'(<p class="dt-map__note">.*?</svg><span>).*?(<a href)', lambda m: m.group(1) + MAP_NOTE + " " + m.group(2), ni, flags=re.S)
s = s.replace(inc, ni)

# ---------------- make it your own
cu = section("custom").group(0)
nc = re.sub(r'(<h2 class="dt-h2" id="dt-cu">).*?</h2>', lambda m: m.group(1) + CU_H2 + "</h2>", cu)
nc = re.sub(r'<p class="dt-lead">.*?</p>', lambda m: '<p class="dt-lead">%s</p>' % CU_LEAD, nc, flags=re.S)
om = re.search(r'(<ul class="dt-ticks dt-ticks--2">)(.*?)(</ul>)', nc, re.S)
oic = svgs(om.group(2))[0]
nc = nc.replace(om.group(0), om.group(1) + "".join("<li>%s<span>%s</span></li>" % (oic, t) for t in OPTIONS) + om.group(3))
nc = fill_box(nc, "dt-inc__box--yes", GREAT)
nc = fill_box(nc, "dt-inc__box--info", THINK)
s = s.replace(cu, nc)

# ---------------- faq
fq = section("faq").group(0)
items = re.findall(r'<details class="hfaq-item".*?</details>', fq, re.S)
tmpl_ic = re.search(r'<span class="hfaq-item__ic" aria-hidden="true">.*?</span>', items[0], re.S).group(0)
new_items = ['<details class="hfaq-item"%s><summary><h3>%s</h3>%s</summary><div class="hfaq-item__a">%s</div></details>'
             % (" open" if i == 0 else "", q, tmpl_ic, a) for i, (q, a) in enumerate(FAQ)]
nf = re.sub(r'(<h2 class="dt-h2" id="dt-fq">).*?</h2>', lambda m: m.group(1) + FQ_H2 + "</h2>", fq)
nf = re.sub(r'(<div class="hfaq__list dt-faq">\s*).*(\s*</div>\s*</section>)',
            lambda m: m.group(1) + "\n          ".join(new_items) + m.group(2), nf, flags=re.S)
s = s.replace(fq, nf)

# ---------------- booking box + phone bar
sub1(r'(<p class="dt-book__label">).*?</p>', lambda m: m.group(1) + BOOK_LABEL + "</p>")
sub1(r'(<p class="dt-book__note dt-book__note--price">).*?</p>', lambda m: m.group(1) + BOOK_NOTE + "</p>")
sub1(r'Up to 24 hours before the trip\.', "Up to 24 hours before the tour.")
sub1(r'(<p class="dt-mbar__txt"><b>).*?(</b>)', lambda m: m.group(1) + MBAR + m.group(2))

# ---------------- banner
sub1(r'<img class="hcta__bg"[^>]*>', CTA_IMG)
sub1(r'(<h2 id="hcta-title">).*?</h2>', lambda m: m.group(1) + CTA_H2 + "</h2>")
sub1(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + CTA_SUB + "</p>")

# ---------------- schema
def strip(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip().replace(" .", ".").replace(" ,", ",").replace(" :", ":")
def plain(h):
    return strip(h).replace("&amp;", "&")
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}
sub1(r'<script type="application/ld\+json">\s*\{\s*"@context"\s*:\s*"https://schema.org"\s*,\s*"@type"\s*:\s*"FAQPage".*?</script>',
     '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False, separators=(",", ":")))
m = re.search(r'<script type="application/ld\+json">(\s*\{\s*"@context"\s*:\s*"https://schema.org"\s*,\s*"@type"\s*:\s*"TouristTrip".*?)</script>', s, re.S)
tt = json.loads(m.group(1))
tt["name"] = plain(H1)
tt["description"] = META
for li, (t, h, p) in zip(tt["itinerary"]["itemListElement"], PROG):
    li["item"]["name"] = h
assert tt["offers"]["price"] == "60"
s = s.replace(m.group(1), json.dumps(tt, ensure_ascii=False, separators=(",", ":")))
bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://moroccotourshub.com/"},
    {"@type": "ListItem", "position": 2, "name": "Casablanca", "item": "https://moroccotourshub.com/tours/morocco-tours-from-casablanca.html"},
    {"@type": "ListItem", "position": 3, "name": CRUMB, "item": URL}]}
if '"@type":"BreadcrumbList"' not in s:
    s = s.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(bc, ensure_ascii=False, separators=(",", ":")), 1)

P.write_bytes(s.encode("utf-8"))
print("ok")
