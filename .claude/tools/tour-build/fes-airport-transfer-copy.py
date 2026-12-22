# One-off copy script for tours/fes-airport-transfer.html (2026-12-22).
# Rebuilds the text blocks on the approved Marrakech transfer markup; schema built from the same text.
import re, json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "tours/fes-airport-transfer.html"
M = (ROOT / "tours/marrakech-airport-transfer.html").read_text(encoding="utf-8")
s = P.read_text(encoding="utf-8")

def section(src, sid):
    m = re.search(r'\s*<section class="dt-block" id="%s".*?</section>' % sid, src, re.S)
    assert m, sid
    return m

def svgs(chunk):
    return re.findall(r"<svg.*?</svg>", chunk, re.S)

# ---- icons from the approved model page
ov = section(M, "overview").group(0)
GL = dict(zip(re.findall(r"<dt>(.*?)</dt>", ov), svgs(ov)))
pr = section(M, "programme").group(0); PLUS = svgs(pr)[0]
inc = section(M, "included").group(0)
YES = svgs(re.search(r"dt-inc__box--yes.*?</div>", inc, re.S).group(0))[0]
NO = svgs(re.search(r"dt-inc__box--no.*?</div>", inc, re.S).group(0))[0]
INFO = svgs(re.search(r"dt-inc__box--info.*?</div>", inc, re.S).group(0))[0]
TICK = svgs(section(M, "custom").group(0))[0]
FQIC = svgs(section(M, "faq").group(0))[0]

def paras(*parts):
    return '<p class="m-paras">' + " ".join("<span>%s</span>" % p for p in parts) + "</p>"

# ---- copy
H1_SCRIPT = "Private Car from Saiss Airport to the Medina and Ville Nouvelle"
META = "Fes airport transfer from Saiss Airport (FEZ) to your riad or hotel. €25 per car, name sign in arrivals, flight tracked and a porter to your riad door."
HERO_ALT = "Carved wooden doorway in the Fes medina, the old city our Fes airport transfer reaches"

OV_H2 = "Private Transfer from Fes Saiss Airport to Your Riad"
OV_P = [
    ["Our Fes airport transfer meets you at Saiss Airport (FEZ) and drives you to your riad or hotel in a private car.",
     "Your driver follows your flight and waits in arrivals with your name on a sign. The price is agreed before you land, day or night."],
    ["Staying in the old medina? It has no streets for cars, and its lanes are hard to read after dark.",
     "We stop at the gate nearest your riad and walk with you to the door, with a porter for the bags."],
]
GLANCE = [("Drive", "20–35 min"), ("Price", "€25 per car"), ("Meeting point", "Name sign in arrivals"),
          ("Delays", "Flight tracked, free"), ("Riads", "Walked to your door"), ("Cancellation", "Free up to 24 h before")]

PR_H2 = "How We Get You from Fes Airport to the Medina"
STEPS = [
    ("When you book", "Send your flight and riad details",
     ["We need your flight number, your landing time and the name of your riad or hotel.",
      "Add the riad’s phone number if you have it. The day before, we send you your driver’s name and WhatsApp number."]),
    ("Landing at Saiss", "We follow your flight",
     ["If the plane lands early or late, your driver sees it and changes the pick-up time.",
      "Take your time at passport control and the baggage belt. Nobody leaves without you."]),
    ("Arrivals hall", "Find your name on a sign",
     ["Your driver waits as you walk out of customs, holding a sign with your name.",
      "Need dirhams first? The hall has bank and exchange counters, and your driver waits while you use one."]),
    ("20–35 min", "Drive from the airport into Fes",
     ["The airport is about 15 km south of the city, across the flat Saiss plain.",
      "Hotels in the Ville Nouvelle come first, about 20 minutes away. The medina walls are a little further on."]),
    ("At the medina gate", "Walk with us to your riad",
     ["Cars cannot enter the Fes medina, so we stop at the gate closest to your riad.",
      "A porter takes your bags on a cart, and we walk with you to the door. At night, where phone maps often fail, this walk matters most."]),
    ("Your last day", "Back to Saiss Airport",
     ["We collect you 3 hours before your flight, at your hotel or at the gate nearest your riad.",
      "The day before, we check the departure time with you on WhatsApp."]),
]

IN_H2 = "What the Transfer Includes"
YES_L = ['A private air-conditioned car and driver, for your group only (see <a href="../index.html#fleet">our fleet</a>)',
         "A name sign in the arrivals hall",
         "Flight tracking, and free waiting if you land late",
         "A porter’s cart and the walk to your riad door",
         "Room for 2 suitcases and 1 carry-on per person"]
NO_L = ["Tips for the driver or the porter (up to you)",
        "Extra luggage beyond 2 suitcases and 1 carry-on per person (small supplement)",
        "Stops on the way that you did not book"]
INFO_L = ["Send the riad’s phone number, so we can tell them when you land",
          "Morocco keeps UTC+0 all year since September 2026, so check the hour on your phone",
          "For a riad deep in the medina, we tell you the gate and the length of the walk in advance",
          "Tell us how many large bags you have, so we send the right car"]

CU_H2 = "Extras and Onward Trips from Fes"
CU_LEAD = "Ask for any extra when you book. If one changes the price, we tell you before you confirm."
CU_L = ["Child or baby seat, with the age of each child",
        "A minivan or roof box for a group or big luggage",
        "A hotel outside central Fes, with the drive time agreed first",
        'A direct drive to Chefchaouen, Meknes or <a href="fes-middle-atlas-ifrane-azrou-day-trip.html">Ifrane</a>',
        "Help buying a local SIM card at the airport",
        'Your first day out: <a href="fes-volubilis-meknes-day-trip.html">Volubilis and Meknes</a> or <a href="fes-to-chefchaouen-day-trip.html">Chefchaouen</a>']

FQ_H2 = "FAQ: Getting from Fes Airport to the City"
FAQ = [
    ("How do I get from Fes airport to the medina?",
     ["You can take a grand taxi, bus 16 or a private transfer. The airport is about 15 km away, 20 to 35 minutes by car.",
      "Every option ends at a medina gate, because cars cannot go inside. A transfer adds the walk to your riad door."]),
    ("How much is a taxi from Fes airport?",
     ["Travel guides from 2025 and 2026 quote about 150 MAD per grand taxi by day, and up to 200 to 250 MAD at night.",
      "Agree the price before you get in. The taxi stops at a gate, usually Bab Boujeloud, and finding the riad is up to you."]),
    ("Is there a bus from Fes airport to the city?",
     ["Yes. Bus 16 costs about 4 MAD and runs roughly every 30 minutes during the day.",
      "It ends at the train station, not the medina, and the stops show no timetable. With big bags or a late flight, a car is easier."]),
    ("Is the price per car or per person?",
     ["Per car. €25 covers up to 3 travellers and their bags.",
      "For a larger group or a lot of luggage, we send a minivan and give you the price first."]),
    ("What if my flight lands late at night or very early?",
     ["We meet every flight, at any hour, for the same price.",
      "Your driver tracks the real landing time, so a delay costs you nothing extra."]),
    ("Can you take me to a riad deep in the medina?",
     ["Yes. We stop at the closest gate, such as Bab Boujeloud, Bab Guissa or Bab Ftouh, and a porter takes the bags.",
      "We walk with you to the door. If a stranger offers to show you the way, a polite no thank you is enough."]),
    ("How early should I leave for my flight from Fes?",
     ["We pick you up 3 hours before departure.",
      "Send us your flight number again, and we confirm the pick-up time the day before."]),
    ("How do I book and pay for the transfer?",
     ["Send your flight number, landing time and riad name with the form or on WhatsApp. A small deposit confirms the car.",
      "You pay the rest on the day, in cash or by card. Cancellation is free up to 24 hours before."]),
]

BANNER_SRC, BANNER_ALT = "/assets/images/fes-medina-narrow-alley.webp", "A narrow lane in the Fes medina, like the walk we make with you to your riad"
BANNER_SUB = "Send your flight number and the name of your riad. We meet you at Saiss Airport."

# ---- build blocks
def block_overview():
    gl = "".join('<div>%s<dt>%s</dt><dd>%s</dd></div>' % (GL[k if k in GL else "Riads"], k, v) for k, v in GLANCE)
    ps = "\n".join('          <p class="dt-lead m-paras">' + " ".join("<span>%s</span>" % x for x in p) + "</p>" for p in OV_P)
    return ('\n        <section class="dt-block" id="overview" aria-labelledby="dt-ov">\n'
            '          <h2 class="dt-h2" id="dt-ov">%s</h2>\n%s\n          <dl class="dt-glance">%s</dl>\n        </section>' % (OV_H2, ps, gl))

def block_programme():
    li = []
    for i, (t, h, p) in enumerate(STEPS, 1):
        li.append('            <li><span class="dt-prog__n" aria-hidden="true">%d</span><details class="dt-prog__card"%s><summary><span class="dt-prog__t">%s</span><h3>%s</h3><span class="dt-prog__ic" aria-hidden="true">%s</span></summary>%s</details></li>'
                  % (i, " open" if i == 1 else "", t, h, PLUS, paras(*p)))
    return ('\n        <section class="dt-block" id="programme" aria-labelledby="dt-pr">\n'
            '          <h2 class="dt-h2" id="dt-pr">%s</h2>\n          <ol class="dt-prog dt-prog--acc">\n%s\n          </ol>\n        </section>' % (PR_H2, "\n".join(li)))

def ul(items, ic):
    return "<ul>" + "".join("<li>%s<span>%s</span></li>" % (ic, x) for x in items) + "</ul>"

def block_included():
    return ('\n        <section class="dt-block" id="included" aria-labelledby="dt-in">\n'
            '          <h2 class="dt-h2" id="dt-in">%s</h2>\n          <div class="dt-inc">\n'
            '            <div class="dt-card dt-inc__box dt-inc__box--yes"><h3>Included</h3>%s</div>\n'
            '            <div class="dt-card dt-inc__box dt-inc__box--no"><h3>Not included</h3>%s</div>\n'
            '            <div class="dt-card dt-inc__box dt-inc__box--info"><h3>Good to know</h3>%s</div>\n'
            '          </div>\n        </section>' % (IN_H2, ul(YES_L, YES), ul(NO_L, NO), ul(INFO_L, INFO)))

def block_custom():
    return ('\n        <section class="dt-block" id="custom" aria-labelledby="dt-cu">\n'
            '          <h2 class="dt-h2" id="dt-cu">%s</h2>\n          <p class="dt-lead">%s</p>\n'
            '          <div class="dt-card"><ul class="dt-ticks dt-ticks--2">%s</ul></div>\n        </section>'
            % (CU_H2, CU_LEAD, "".join("<li>%s<span>%s</span></li>" % (TICK, x) for x in CU_L)))

def block_faq():
    it = []
    for i, (q, a) in enumerate(FAQ):
        it.append('          <details class="hfaq-item"%s><summary><h3>%s</h3><span class="hfaq-item__ic" aria-hidden="true">%s</span></summary><div class="hfaq-item__a">%s</div></details>'
                  % (" open" if i == 0 else "", q, FQIC, paras(*a)))
    return ('\n        <section class="dt-block" id="faq" aria-labelledby="dt-fq">\n'
            '          <h2 class="dt-h2" id="dt-fq">%s</h2>\n          <div class="hfaq__list dt-faq">\n%s\n          </div>\n        </section>' % (FQ_H2, "\n".join(it)))

for sid, fn in [("overview", block_overview), ("programme", block_programme), ("included", block_included),
                ("custom", block_custom), ("faq", block_faq)]:
    m = section(s, sid)
    s = s[:m.start()] + fn() + s[m.end():]

# ---- hero
s = s.replace('<img src="/assets/images/fes-medina.jpg" alt="Fes medina entrance near Bab Boujeloud" width="1200" height="800"',
              '<img src="/assets/images/fes-medina.jpg" alt="%s" width="1170" height="1560"' % HERO_ALT, 1)
s, n = re.subn(r'(<h1>)(.*?)(</h1>)', r'\1Fes Airport Transfer<span class="script">%s</span>\3' % H1_SCRIPT, s, count=1, flags=re.S); assert n
s, n = re.subn(r'(<small>Drive</small><b>)[^<]*(</b>)', r'\g<1>20–35 minutes\2', s, count=1); assert n

# ---- meta
for attr in ['name="description"', 'property="og:description"', 'name="twitter:description"']:
    s, n = re.subn(r'(<meta %s content=")[^"]*(")' % re.escape(attr), lambda m: m.group(1) + META + m.group(2), s, count=1); assert n, attr

# ---- banner
s, n = re.subn(r'<img class="hcta__bg" src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',
               '<img class="hcta__bg" src="%s" alt="%s" width="1280" height="1920"' % (BANNER_SRC, BANNER_ALT), s, count=1); assert n
s, n = re.subn(r'(<p class="hcta__sub">)[^<]*(</p>)', r'\g<1>%s\2' % BANNER_SUB, s, count=1); assert n

# ---- schema: one TaxiService + FAQPage + BreadcrumbList
def strip(x): return html.unescape(re.sub(r"<[^>]+>", "", x))
URL = "https://moroccotourshub.com/tours/fes-airport-transfer.html"
taxi = {"@context": "https://schema.org", "@type": "TaxiService",
        "offers": {"@type": "Offer", "url": URL, "priceCurrency": "EUR", "price": "25", "availability": "https://schema.org/InStock",
                   "priceSpecification": {"@type": "UnitPriceSpecification", "priceCurrency": "EUR", "price": "25",
                                          "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitText": "car"}}},
        "name": "Fes Airport Transfer",
        "description": "Private Fes airport transfer from Saiss Airport (FEZ) for €25 per car, up to 3 people. Your driver tracks your flight, meets you in arrivals and walks you to your riad door.",
        "url": URL, "areaServed": ["Fes", "Fes Saiss Airport"], "image": "https://moroccotourshub.com/assets/images/fes-medina.jpg",
        "provider": {"@type": "TravelAgency", "name": "Morocco Tours Hub", "url": "https://moroccotourshub.com", "telephone": "+212 621 460 083"}}
faq = {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(" ".join(a))}} for q, a in FAQ]}
crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://moroccotourshub.com/"},
    {"@type": "ListItem", "position": 2, "name": "Day Trips", "item": "https://moroccotourshub.com/day-trips.html"},
    {"@type": "ListItem", "position": 3, "name": "Fes Airport Transfer", "item": URL}]}
def ld(o): return '<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False, separators=(",", ":"))
blocks = re.findall(r'<script type="application/ld\+json">.*?</script>\n?', s, re.S)
keep = [b for b in blocks if '"TravelAgency","name"' in b[:120]]
assert len(keep) == 1
first = s.index(blocks[0])
for b in blocks: s = s.replace(b, "", 1)
s = s[:first] + keep[0] + "\n".join([ld(taxi), ld(faq), ld(crumb)]) + "\n" + s[first:]

P.write_bytes(s.encode("utf-8"))
print("ok", len(META), "meta chars")
