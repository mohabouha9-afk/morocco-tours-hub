# One-off copy script for tours/casablanca-to-marrakech-transfer.html (2026-12-22).
# Rewrites the text on the existing markup (routes, map, table kept). Do not re-run on the finished page.
import re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "tours/casablanca-to-marrakech-transfer.html"
FES = (ROOT / "tours/fes-airport-transfer.html").read_text(encoding="utf-8")
s = P.read_text(encoding="utf-8")
URL = "https://moroccotourshub.com/tours/casablanca-to-marrakech-transfer.html"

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
TITLE = "Casablanca to Marrakech Transfer | Airport & City, Both Ways"
META = "Casablanca to Marrakech transfer by private car, €130 per car. About 3 hours by motorway, name sign at Mohammed V airport, tolls included, both ways."
HERO_ALT = "Handcart in a red-walled Marrakech medina lane, where our Casablanca to Marrakech transfer ends at your riad door"
H1 = "Casablanca to Marrakech Transfer"
H1_SCRIPT = "Private Car from Mohammed V Airport or the City, Both Ways"

OV_H2 = "Private Transfer from Casablanca Airport to Marrakech"
OV_P = [
    ["Our Casablanca to Marrakech transfer is a private car with a local driver, from Mohammed V airport or your Casablanca hotel to your door in Marrakech.",
     "It takes about three hours on the motorway, at a price agreed before you fly."],
    ["Most long-haul flights land in Casablanca, not Marrakech. Your driver follows your flight and waits in arrivals with your name on a sign.",
     "No train change with heavy bags, and no taxi fare to bargain after a night flight."],
    ["The same car runs the other way, from your riad to Casablanca or to your flight home.",
     'Spending a night in the city first? Read our <a class="sdh-link" href="../destinations/casablanca.html">Casablanca travel guide</a>.'],
]
# (label, value, icon source label in the current page or "fes:Price")
GLANCE = [("Drive", "About 3 hours", "Drive"), ("Price", "€130 per car", "fes:Price"),
          ("At the airport", "Name sign in arrivals", "At the airport"), ("Late flights", "Tracked, no extra cost", "Late flights"),
          ("Tolls and fuel", "Included", "Road"), ("Cancellation", "Free up to 24 h before", "Cancellation")]

RO_H2 = "Casablanca to Marrakech by Car in Both Directions"
MAP_LABEL = "Route map: private transfer between Casablanca, Mohammed V airport and Marrakech on the A3 motorway, about 240 km"
TABLE_H3 = "How to Get from Casablanca Airport to Marrakech"
TABLE = [
    ("Train", "Cheapest, if you travel light", "About 4.5 to 5 hours",
     "Airport train to Casa Voyageurs (about 50 MAD), then a train to Marrakech (about 90 to 120 MAD, 2nd class). The wait between them can be long, and no train runs through the night. Then a taxi to your riad."),
    ("Taxi", "From the rank outside arrivals", "About 3 hours",
     "Often 400 to 700 MAD in 2026, more at night, bargained on the spot after a long flight. Ignore touts inside the terminal."),
    ("Private car", "With us", "About 3 hours, door to door",
     "€130 per car, agreed before you fly. Your driver waits however late you land and carries the bags to your riad door."),
]

PR_H2 = "How the Transfer Works"
STEPS = [
    ("Before you travel", "Send your flight or address",
     "Send your flight number, or your pick-up address and time. The evening before, we send your driver’s name and phone number on WhatsApp."),
    ("At Mohammed V airport", "Your name on a sign in arrivals",
     "Your driver waits in the arrivals hall after customs. We follow your flight, so a delay or a slow passport queue costs nothing extra."),
    ("In Casablanca", "Or pick-up at your hotel",
     "We also collect you from your hotel, the port or Casa Voyageurs station. Want to see the Hassan II Mosque first? We stop there before the motorway."),
    ("On the A3", "Three hours of easy motorway",
     "The A3 toll motorway runs flat and straight to Marrakech, with no mountain bends. We stop at a rest area for coffee or the toilet whenever you ask."),
    ("Arriving in Marrakech", "To your hotel or riad door",
     "Cars cannot drive into the medina lanes. Your driver parks at the nearest gate and walks with you and the bags to the riad door."),
    ("The other way", "Marrakech to Casablanca or your flight",
     "We collect you at your riad gate or hotel. For a flight home, we time the drive so you reach the airport with 3 hours to spare."),
]

IN_H2 = "What the Transfer Includes"
YES = ['Private air-conditioned car and driver (see <a href="../index.html#fleet">our fleet</a>)',
       "Meeting in arrivals, or pick-up at your hotel, port or station",
       "Flight tracking and free waiting for late flights",
       "Motorway tolls, fuel and parking",
       "Drop-off at your hotel, riad, station or airport",
       "Help with the bags to your riad door",
       "Bottled water in the car"]
NO = ["Meals and drinks on the way", "Hassan II Mosque ticket, if you stop", "Tips for the driver, up to you"]
INFO = ["Casablanca traffic is heaviest on weekdays, 7–9 am and 4–7 pm. We plan around it",
        "Send your flight number, not only the landing time",
        "Tell us about child seats and big luggage when you book",
        "Surfboards, bikes or golf bags? We send a bigger car"]

CU_H2 = "Stops and Onward Trips"
CU_LEAD = "Tell us when you book. We plan the stop or the next leg with you."
EXTRAS = ['The Hassan II Mosque on the way, or our <a href="hassan-ii-mosque-casablanca-city-tour.html">Casablanca city tour</a> first',
          "The coast road by El Jadida and its Portuguese old town",
          "Straight on to Essaouira, Agadir or the Agafay desert",
          'Your first morning in Marrakech: our <a href="marrakech-medina-guided-tour.html">medina guided tour</a>',
          'More than a transfer: our <a href="6-day-casablanca-to-marrakech-tour.html">6-day Casablanca to Marrakech tour</a>',
          'Another city, like Rabat or Fes? We drive between any two, or see our <a href="morocco-tours-from-casablanca.html">tours from Casablanca</a>']

FQ_H2 = "FAQ: Casablanca to Marrakech by Private Car"
FAQ = [
    ("How long is the drive from Casablanca airport to Marrakech?",
     "<p>About 2 h 45 from Mohammed V airport, and about 3 hours from Casablanca city. It is 225 to 245 km of toll motorway. Add 20 minutes for a coffee stop.</p>"),
    ("Is there a train from Casablanca airport to Marrakech?",
     "<p>Not a direct one. You take the airport train to Casa Voyageurs, then a second train to Marrakech. With the wait between them, plan on 4.5 to 5 hours, then a taxi to your riad.</p>"),
    ("How much is a taxi from Casablanca airport to Marrakech?",
     "<p>Grand taxis at the airport rank bargain the fare, often 400 to 700 MAD in 2026, and more at night. Agree the price before the bags go in the car.</p>"),
    ("Is the price per person or per car? Are tolls included?",
     "<p>Per car: €130 for up to 3 travellers. Tolls, fuel and parking are included. For a bigger group we send a minivan, so ask us for the price.</p>"),
    ("What if my flight is late or lands at night?",
     "<p>Your driver still waits. We follow your flight, so the pick-up moves with the real landing time. We meet every flight, day or night, and the motorway is quiet after dark.</p>"),
    ("Can we stop at the Hassan II Mosque on the way?",
     '<p>Yes. Guided visits inside last about an hour, at set times, with fewer on Fridays and in Ramadan. The ticket is 140 MAD. Your bags stay locked in the car with the driver.</p>'),
    ("We fly home from Casablanca. When do we leave Marrakech?",
     "<p>Usually about 6 hours before departure. That is about 3 hours on the road with a short stop, and 3 hours at the airport. For an early flight we leave in the night, so send us your flight time.</p>"),
    ("How do I book and pay?",
     '<ol class="dt-steps"><li><b>Send your request</b> with the form or on WhatsApp: date, flight or pick-up place, and destination.</li><li><b>Pay a small deposit</b> to confirm. The rest is paid to your driver, in cash or by card.</li></ol><p>Cancellation is free up to 24 hours before.</p>'),
]

CTA_H2 = "Book Your Private Car from Casablanca"
CTA_SUB = "Send your flight number or your hotel, and the date. We reply on WhatsApp with your driver and the time."

# ---------------- head
s = s.replace("Casablanca to Marrakech Transfer | Private Driver, Both Ways", TITLE)
old_meta = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
s = s.replace(old_meta, META)

# ---------------- hero
sub1(r'(<div class="page-hero__bg"><img src="/assets/images/marrakech-medina-cart.jpg" alt=")[^"]*', lambda m: m.group(1) + HERO_ALT)
sub1(r'<h1>.*?</h1>', '<h1>%s<span class="script">%s</span></h1>' % (H1, H1_SCRIPT))
sub1(r'<small>Format</small><b>Private car</b>', '<small>Drive</small><b>About 3 hours</b>')

# ---------------- overview
ov = section("overview").group(0)
ICONS = {}
for m in re.finditer(r'<div>(<svg.*?</svg>)?\s*<dt>(.*?)</dt>', ov, re.S):
    pass
items = re.findall(r'<div>.*?</div>', re.search(r'<dl class="dt-glance">(.*)</dl>', ov, re.S).group(1), re.S)
for it in items:
    ICONS[re.search(r'<dt>(.*?)</dt>', it).group(1)] = (svgs(it) or [""])[0]
fes_ov = re.search(r'<dl class="dt-glance">(.*?)</dl>', FES, re.S).group(1)
for it in re.findall(r'<div>.*?</div>', fes_ov, re.S):
    ICONS["fes:" + re.search(r'<dt>(.*?)</dt>', it).group(1)] = (svgs(it) or [""])[0]
tmpl = items[0]
def glance_item(lbl, val, ic):
    t = tmpl.replace(svgs(tmpl)[0], ICONS[ic]) if svgs(tmpl) else tmpl
    t = re.sub(r'<dt>.*?</dt>', '<dt>%s</dt>' % lbl, t)
    return re.sub(r'<dd>.*?</dd>', '<dd>%s</dd>' % val, t)
new_ov = ov
new_ov = re.sub(r'(<h2 class="dt-h2" id="dt-ov">).*?</h2>', lambda m: m.group(1) + OV_H2 + "</h2>", new_ov)
paras = "\n          ".join('<p class="dt-lead m-paras">' + " ".join("<span>%s</span>" % x for x in p) + "</p>" for p in OV_P)
new_ov = re.sub(r'(?:<p class="dt-lead">.*?</p>\s*)+', lambda m: paras + "\n          ", new_ov, count=1, flags=re.S)
new_ov = re.sub(r'(<dl class="dt-glance">).*(</dl>)', lambda m: m.group(1) + "".join(glance_item(*g) for g in GLANCE) + m.group(2), new_ov, flags=re.S)
s = s.replace(ov, new_ov)

# ---------------- routes
ro = section("routes").group(0)
nr = re.sub(r'(<h2 class="dt-h2" id="dt-ro">).*?</h2>', lambda m: m.group(1) + RO_H2 + "</h2>", ro)
nr = nr.replace("<li>A7 motorway south</li>", "<li>A3 motorway south</li>").replace("<li>A7 motorway north</li>", "<li>A3 motorway north</li>")
nr = nr.replace("Route map: private transfer between Casablanca, Mohammed V airport and Marrakech on the A7 motorway, about 240 km", MAP_LABEL)
nr = nr.replace('<h3 class="dt-h3">Train, Taxi or Private Car?</h3>', '<h3 class="dt-h3">%s</h3>' % TABLE_H3)
rows = "\n                ".join('<tr><th scope="row">%s<small>%s</small></th><td>%s</td><td>%s</td></tr>' % r for r in TABLE)
nr = re.sub(r'(<tbody>\s*).*?(\s*</tbody>)', lambda m: m.group(1) + rows + m.group(2), nr, flags=re.S)
nr = nr.replace("About 3 h on the A7 motorway", "About 3 h on the A3 motorway")
assert "A7" not in nr
s = s.replace(ro, nr)

# ---------------- programme
pr = section("programme").group(0)
lis = re.findall(r'<li><span class="dt-prog__n".*?</li>', pr, re.S)
assert len(lis) == len(STEPS)
npr = re.sub(r'(<h2 class="dt-h2" id="dt-pr">).*?</h2>', lambda m: m.group(1) + PR_H2 + "</h2>", pr)
for li, (t, h, p) in zip(lis, STEPS):
    nl = re.sub(r'(<span class="dt-prog__t">).*?(</span>)', lambda m: m.group(1) + t + m.group(2), li, count=1)
    nl = re.sub(r'<h3>.*?</h3>', '<h3>%s</h3>' % h, nl, count=1)
    nl = re.sub(r'<p>.*?</p>', '<p>%s</p>' % p, nl, count=1)
    npr = npr.replace(li, nl)
s = s.replace(pr, npr)

# ---------------- included
inc = section("included").group(0)
ni = re.sub(r'(<h2 class="dt-h2" id="dt-in">).*?</h2>', lambda m: m.group(1) + IN_H2 + "</h2>", inc)
def fill_box(chunk, cls, texts):
    box = re.search(r'<div class="dt-card dt-inc__box %s">.*?</ul></div>' % cls, chunk, re.S).group(0)
    li = re.search(r'<li>.*?</li>', box, re.S).group(0)
    ic = (svgs(li) or [""])[0]
    new = "".join("<li>%s<span>%s</span></li>" % (ic, t) for t in texts)
    return chunk.replace(box, re.sub(r'<ul>.*</ul>', '<ul>%s</ul>' % new, box, flags=re.S))
ni = fill_box(ni, "dt-inc__box--yes", YES)
ni = fill_box(ni, "dt-inc__box--no", NO)
ni = fill_box(ni, "dt-inc__box--info", INFO)
ni = re.sub(r'\s*<div class="dt-card dt-costs">.*?</ul></div>', "", ni, flags=re.S)
s = s.replace(inc, ni)

# ---------------- extras
cu = section("custom").group(0)
nc = re.sub(r'(<h2 class="dt-h2" id="dt-cu">).*?</h2>', lambda m: m.group(1) + CU_H2 + "</h2>", cu)
nc = re.sub(r'<p class="dt-lead">.*?</p>', '<p class="dt-lead">%s</p>' % CU_LEAD, nc, flags=re.S)
tick = svgs(cu)[0]
nc = re.sub(r'(<ul class="dt-ticks dt-ticks--2">).*?(</ul>)', lambda m: m.group(1) + "".join("<li>%s<span>%s</span></li>" % (tick, e) for e in EXTRAS) + m.group(2), nc, flags=re.S)
s = s.replace(cu, nc)

# ---------------- faq
fq = section("faq").group(0)
items = re.findall(r'<details class="hfaq-item".*?</details>', fq, re.S)
tmpl_ic = re.search(r'<span class="hfaq-item__ic" aria-hidden="true">.*?</span>', items[0], re.S).group(0)
new_items = []
for i, (q, a) in enumerate(FAQ):
    new_items.append('<details class="hfaq-item"%s><summary><h3>%s</h3>%s</summary><div class="hfaq-item__a">%s</div></details>' % (" open" if i == 0 else "", q, tmpl_ic, a))
nf = re.sub(r'(<h2 class="dt-h2" id="dt-fq">).*?</h2>', lambda m: m.group(1) + FQ_H2 + "</h2>", fq)
nf = re.sub(r'(<div class="hfaq__list dt-faq">\s*).*(\s*</div>\s*</section>)', lambda m: m.group(1) + "\n          ".join(new_items) + m.group(2), nf, flags=re.S)
s = s.replace(fq, nf)

# ---------------- banner
sub1(r'(<h2 id="hcta-title">).*?</h2>', lambda m: m.group(1) + CTA_H2 + "</h2>")
sub1(r'(<p class="hcta__sub">).*?</p>', lambda m: m.group(1) + CTA_SUB + "</p>")

# ---------------- schema
def strip(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip().replace(" .", ".").replace(" ,", ",")
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}
sub1(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
     '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False, separators=(",", ":")))
m = re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"TaxiService".*?)</script>', s, re.S)
ts = json.loads(m.group(1))
ts["name"] = H1
ts["description"] = META
s = s.replace(m.group(1), json.dumps(ts, ensure_ascii=False, separators=(",", ":")))
bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://moroccotourshub.com/"},
    {"@type": "ListItem", "position": 2, "name": "Tours from Casablanca", "item": "https://moroccotourshub.com/tours/morocco-tours-from-casablanca.html"},
    {"@type": "ListItem", "position": 3, "name": "Transfer to Marrakech", "item": URL}]}
if '"@type":"BreadcrumbList"' not in s:
    s = s.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(bc, ensure_ascii=False, separators=(",", ":")), 1)

P.write_text(s, encoding="utf-8")
print("ok")
