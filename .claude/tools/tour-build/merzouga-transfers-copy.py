# One-off copy script for tours/merzouga-transfers.html (2026-12-22).
# Rewrites the text on the existing markup (route cards and map kept), adds a bus/flight/car table
# in the routes block (markup from the Casablanca transfer page). Do not re-run on the finished page.
import re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "tours/merzouga-transfers.html"
FES = (ROOT / "tours/fes-airport-transfer.html").read_text(encoding="utf-8")
s = P.read_text(encoding="utf-8")
URL = "https://moroccotourshub.com/tours/merzouga-transfers.html"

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
OLD_TITLE = "Merzouga to Fes or Marrakech Transfer | Private Car with Driver"
TITLE = "Merzouga to Marrakech or Fes Transfer | Private Driver"
META = "Private Merzouga to Marrakech or Fes transfer in one day: pick-up at your hotel or desert camp, free stops on the way, €280 per car for up to 3."
HERO_ALT = "4×4 on a dune crest near Merzouga, where our Merzouga to Marrakech transfer picks you up"
H1 = "Merzouga to Marrakech or Fes Private Transfer"
H1_SCRIPT = "Private Car and Driver from Your Hotel or Camp"

OV_H2 = "Private Car from Merzouga to Fes or Marrakech"
OV_P = [
    ["Our Merzouga to Marrakech transfer is a private car with a local driver, from your hotel or desert camp to your door in Marrakech.",
     "Going north instead? The Merzouga to Fes transfer takes the road through the Ziz Valley and the Middle Atlas."],
    ["You leave after breakfast and arrive the same day.",
     "Your driver stops for photos, coffee and lunch whenever you ask, and the car is yours alone."],
    ["One price covers the car, not each seat, with fuel and stops included.",
     'Staying longer in the desert first? Our <a class="sdh-link" href="../destinations/merzouga.html">Merzouga travel guide</a> has the camps and activities.'],
]
GLANCE = [("Price", "€280 per car", "fes:Price"), ("To Fes", "About 8 hours", "To Fes"),
          ("To Marrakech", "9 to 10 hours", "To Marrakech"), ("Pick-up", "Hotel or desert camp", "Pick-up"),
          ("Stops", "Whenever you ask", "Stops"), ("Cancellation", "Free up to 24 h before", "Cancellation")]

RO_H2 = "Merzouga to Marrakech and Fes: Distance and Drive Time"
RO_TAB = "Routes and Times"
TABLE_H3 = "Bus, Flight or Private Car from Merzouga"
TABLE_HEAD = ("From Merzouga", "Time", "What to expect")
TABLE = [
    ("Bus to Fes", "Supratours, once a day", "About 10 to 11 hours",
     "About 180 to 270 MAD (2026 estimate). It usually runs overnight, so you see nothing of the road. Then a taxi from the bus station."),
    ("Bus to Marrakech", "Supratours, or two buses", "12 hours or more",
     "Often overnight or with a change on the way. The bus stops only where it must, after a short night in the camp."),
    ("Flight", "From Errachidia airport", "About 2 hours to the airport, then the flight",
     "Flights are few and not daily. A taxi from Merzouga to the airport costs about 400 to 490 MAD."),
    ("Private car", "With us", "About 8 hours to Fes, 9 to 10 to Marrakech",
     "€280 per car, agreed before the day. Pick-up at your camp, stops when you ask, drop-off at your door."),
]

PR_H2 = "How the Transfer Works"
STEPS = [
    ("The day before", "Send your camp or hotel",
     "Tell us where you sleep in Merzouga, the city you are going to and the address there. In the evening we send your driver’s name and number on WhatsApp."),
    ("About 08:00", "Pick-up after breakfast",
     "At a hotel, your driver waits at the door. At a desert camp, the camp brings you out of the dunes by camel or 4×4 to the meeting point, where the car is ready."),
    ("On the road", "Stops whenever you ask",
     "Coffee, photos or a short walk at any time. The Ziz Valley gorges are on the Fes road, the Draa Valley palm groves on the Marrakech road."),
    ("Midday", "Lunch where you choose",
     "Your driver suggests a few local places: Midelt on the way to Fes, the Draa Valley or Ouarzazate on the way to Marrakech. There is no fixed restaurant."),
    ("Late afternoon", "To your hotel or riad gate",
     "Cars cannot enter the medina lanes of Fes or Marrakech. Your driver parks at the nearest gate and walks the bags with you to the riad door."),
    ("Flight or train", "Airport or station drop-off",
     "We can end at the airport or the train station in either city. Send your departure time and we plan the start around it."),
]

IN_H2 = "What’s Included in the Transfer"
YES = ['Private air-conditioned car and driver (see <a href="../index.html#fleet">our fleet</a>)',
       "Pick-up at your hotel or the camp meeting point",
       "Stops on the way, at no extra cost",
       "Fuel and parking",
       "Drop-off at your hotel, riad gate, station or airport",
       "Help with the bags to your riad door",
       "Bottled water in the car"]
NO = ["Lunch and drinks", "Entry tickets, if you add a visit", "Tips for the driver, up to you", "A night on the way (we can book one)"]
INFO = ["Leave by 08:00 to arrive before dark",
        "The Tichka road has many bends. Take the front seat if you get car sick",
        "Tell us about child seats and big luggage when you book",
        "Going the other way? The same car drives from Fes or Marrakech to Merzouga"]

CU_H2 = "Stops and Extras on the Way"
CU_LEAD = "Tell us when you book. We plan the visit or the next leg with you."
EXTRAS = ["Aït Ben Haddou or the Todra Gorge on the Marrakech road",
          "Ifrane and the cedar forest on the Fes road",
          'A night on the way: our <a href="merzouga-to-marrakech-tour.html">3-day Merzouga to Marrakech tour</a>',
          'A night in the dunes first: our <a href="merzouga-desert-camp-camel-ride.html">desert camp and camel ride</a>',
          "Errachidia airport, Casablanca or Rabat instead of Fes or Marrakech",
          "Child and baby seats, or a bigger car for lots of luggage"]

FQ_H2 = "Merzouga Transfer FAQ"
FAQ = [
    ("How long is the drive from Merzouga to Marrakech?",
     "<p>About 560 km, or 9 to 10 hours with stops for coffee and lunch. The road crosses the High Atlas by the Tizi n’Tichka pass. We leave at about 08:00 and reach Marrakech in the early evening.</p>"),
    ("How long is the Merzouga to Fes transfer?",
     "<p>About 470 km and 8 hours with stops, by Midelt and the cedar forest near Ifrane. It is the shorter of the two roads, so you reach Fes in the late afternoon.</p>"),
    ("Is there an airport near Merzouga?",
     "<p>Yes, Errachidia, about 2 hours by road. Royal Air Maroc flies to Casablanca, and Ryanair to Marrakech on some days of the week. Check the schedule for your date. We can drop you at the airport instead of Fes or Marrakech.</p>"),
    ("Can we stop at Aït Ben Haddou, the Todra Gorge or Ifrane?",
     '<p>Yes, tell us when you book. Ifrane is on the Fes road. Aït Ben Haddou or the Todra Gorge add one to two hours to the Marrakech day, so we leave earlier. With more time, our <a href="merzouga-to-marrakech-tour.html">3-day tour to Marrakech</a> sleeps in the Dades Valley.</p>'),
    ("Is the Tizi n’Tichka pass open in winter?",
     "<p>Most days, yes. From December to March snow can close the pass, usually for a few hours, sometimes for a day or more. The Fes road can get snow near Ifrane too. We check the road before we leave, then wait or change the plan with you.</p>"),
    ("What time do you pick us up from the desert camp?",
     "<p>At about 08:00, after breakfast. The camp brings you out of the dunes by camel or 4×4, and your driver waits at the camp’s meeting point. Tell us the camp’s name when you book.</p>"),
    ("Can we catch a flight in Marrakech or Fes the same day?",
     "<p>Yes, if it leaves in the evening. We reach Fes in the late afternoon, so a flight from about 18:00 works. In Marrakech, plan a flight from about 20:00. For an earlier flight, sleep in the city the night before.</p>"),
    ("Is the price per person or per car?",
     "<p>Per car: €280 for up to 3 travellers, to Fes or to Marrakech. Fuel, parking and your stops are included. For 4 or more we send a minivan, so ask us for the price.</p>"),
    ("How do I book and pay?",
     '<ol class="dt-steps"><li><b>Send your request</b> with the form or on WhatsApp: date, camp or hotel, and destination.</li><li><b>Pay a small deposit</b> to confirm. The rest is paid to your driver, in cash or by card.</li></ol><p>Cancellation is free up to 24 hours before.</p>'),
]

CTA_H2 = "Book Your Merzouga Transfer on WhatsApp"
CTA_SUB = "Tell us your camp or hotel, the date and where you are going. We reply with your driver and the pick-up time."

# ---------------- head
assert OLD_TITLE in s
s = s.replace(OLD_TITLE, TITLE)
old_meta = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
s = s.replace(old_meta, META)

# ---------------- hero + tabs
sub1(r'(<div class="page-hero__bg"><img src="/assets/images/merzouga-transfer-4x4-dunes.jpg" alt=")[^"]*', lambda m: m.group(1) + HERO_ALT)
sub1(r'<h1>.*?</h1>', '<h1>%s<span class="script">%s</span></h1>' % (H1, H1_SCRIPT))
sub1(r'(href="#routes"[^>]*>)The Two Routes<', lambda m: m.group(1) + RO_TAB + "<")

# ---------------- overview
ov = section("overview").group(0)
ICONS = {}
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
new_ov = re.sub(r'(<h2 class="dt-h2" id="dt-ov">).*?</h2>', lambda m: m.group(1) + OV_H2 + "</h2>", ov)
paras = "\n          ".join('<p class="dt-lead m-paras">' + " ".join("<span>%s</span>" % x for x in p) + "</p>" for p in OV_P)
new_ov = re.sub(r'(?:<p class="dt-lead">.*?</p>\s*)+', lambda m: paras + "\n          ", new_ov, count=1, flags=re.S)
new_ov = re.sub(r'(<dl class="dt-glance">).*(</dl>)', lambda m: m.group(1) + "".join(glance_item(*g) for g in GLANCE) + m.group(2), new_ov, flags=re.S)
s = s.replace(ov, new_ov)

# ---------------- routes (+ comparison table)
ro = section("routes").group(0)
nr = re.sub(r'(<h2 class="dt-h2" id="dt-ro">).*?</h2>', lambda m: m.group(1) + RO_H2 + "</h2>", ro)
rows = "\n                ".join('<tr><th scope="row">%s<small>%s</small></th><td>%s</td><td>%s</td></tr>' % r for r in TABLE)
table = ('\n          <h3 class="dt-h3">%s</h3>\n          <div class="dt-acc-wrap">\n            <table class="dt-acc sdh-table cmk-table">\n'
         '              <thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead>\n'
         '              <tbody>\n                %s\n              </tbody>\n            </table>\n          </div>\n        </section>') % ((TABLE_H3,) + TABLE_HEAD + (rows,))
nr = re.sub(r'\s*</section>$', lambda m: table, nr)
s = s.replace(ro, nr)

# ---------------- programme
pr = section("programme").group(0)
lis = re.findall(r'<li><span class="dt-prog__n".*?</li>', pr, re.S)
assert len(lis) == len(STEPS), len(lis)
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
assert "dt-costs" not in ni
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
new_items = ['<details class="hfaq-item"%s><summary><h3>%s</h3>%s</summary><div class="hfaq-item__a">%s</div></details>' % (" open" if i == 0 else "", q, tmpl_ic, a) for i, (q, a) in enumerate(FAQ)]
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
sub1(r'<script type="application/ld\+json">\s*\{\s*"@context"\s*:\s*"https://schema.org"\s*,\s*"@type"\s*:\s*"FAQPage".*?</script>',
     '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False, separators=(",", ":")))
m = re.search(r'<script type="application/ld\+json">(\s*\{\s*"@context"\s*:\s*"https://schema.org"\s*,\s*"@type"\s*:\s*"TaxiService".*?)</script>', s, re.S)
ts = json.loads(m.group(1))
ts["name"] = H1
ts["description"] = META
s = s.replace(m.group(1), json.dumps(ts, ensure_ascii=False, separators=(",", ":")))
bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://moroccotourshub.com/"},
    {"@type": "ListItem", "position": 2, "name": "Merzouga", "item": "https://moroccotourshub.com/destinations/merzouga.html"},
    {"@type": "ListItem", "position": 3, "name": "Transfers", "item": URL}]}
if '"@type":"BreadcrumbList"' not in s:
    s = s.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(bc, ensure_ascii=False, separators=(",", ":")), 1)

P.write_text(s, encoding="utf-8")
print("ok")
