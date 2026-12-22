# One-off copy script for tours/rabat-private-city-tour.html (2026-12-22).
# Rewrites the text on the existing markup (layout, route map, stops, times and price kept).
# Do not re-run on the finished page.
import re, json, html, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "tours/rabat-private-city-tour.html"
s = P.read_bytes().decode("utf-8")
assert "Royal tower, old ruins" in s, "already rewritten"
IMG = ROOT / "assets/images"
URL = "https://moroccotourshub.com/tours/rabat-private-city-tour.html"

def webp(src, dst, limit):
    im = Image.open(IMG / src).convert("RGB")
    im.thumbnail((1600, 1600))
    for q in range(82, 30, -3):
        im.save(IMG / dst, "WEBP", quality=q, method=6)
        if (IMG / dst).stat().st_size <= limit * 1024: break
    print(dst, im.size, q, (IMG / dst).stat().st_size // 1024, "KB")
    return im.size
HW, HH = webp("rabat-chellah-ruins.jpg", "rabat-chellah-ruins.webp", 200)
BW, BH = webp("rabat-hassan-tower-esplanade.jpg", "rabat-hassan-tower-esplanade-1600.webp", 150)

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

def lines(start, end, items, pat):
    """replace the text captured by pat, in order, between two markers"""
    global s
    a = s.index(start); b = s.index(end, a)
    chunk = s[a:b]; it = iter(items); found = len(re.findall(pat, chunk, re.S))
    assert found == len(items), (start, found, len(items))
    chunk = re.sub(pat, lambda m: m.group(1) + next(it) + m.group(3), chunk, flags=re.S)
    s = s[:a] + chunk + s[b:]
LI = r"(</svg><span>)(.*?)(</span></li>)"

TITLE = "Rabat City Tour: Private Half or Full Day with a Guide"
META = "Private Rabat city tour with a local guide: Chellah, Hassan Tower, the Kasbah of the Udayas and the medina. Half or full day, from Rabat or Casablanca."
rep("Rabat City Tour | Private Half or Full Day with a Local Guide", TITLE, len(re.findall(re.escape("Rabat City Tour | Private Half or Full Day with a Local Guide"), s)))
oldmeta = re.search(r'<meta name="description" content="([^"]*)', s).group(1)
s = s.replace(oldmeta, META)
s = s.replace("rabat-chellah-ruins.jpg", "rabat-chellah-ruins.webp")
rep('"name":"Rabat Private City Tour"', '"name":"Rabat City Tour"')

# hero
rep('alt="The minaret and old walls of Chellah in Rabat, with a stork nest on top" width="1600" height="1060"',
    f'alt="The minaret and Roman stones of Chellah, first stop of our half-day Rabat city tour" width="{HW}" height="{HH}"')
rep("<span>Private City Tour</span></nav>", "<span>Rabat City Tour</span></nav>")
rep('Rabat Private City Tour<span class="script">Royal tower, old ruins, blue lanes</span>',
    'Rabat City Tour<span class="script">Half or full day with a driver and local guide</span>')
rep('#start">Where You Start<', '#start">Pick-up<')
rep('#programme">Programme<', '#programme">Itinerary<')
rep('#custom">Make It Your Own<', '#custom">Options<')

# headings
for i, t in {"dt-ov": "Private Tour of Rabat, Morocco’s Capital", "dt-gl": "Rabat Tour at a Glance",
             "dt-hi": "What You See in Rabat", "dt-ga": "Photos of Rabat",
             "dt-st": "Pick-up in Rabat or Day Trip from Casablanca",
             "dt-pr": "Half-Day and One-Day Rabat Itinerary", "dt-in": "What’s Included and Entrance Fees",
             "dt-cu": "Museums, Mohammed VI Tower and Salé", "dt-fq": "Rabat City Tour FAQ",
             "hcta-title": "Book Your Rabat City Tour"}.items():
    s, n = re.subn(r'(id="%s">)[^<]*(</h2>)' % i, lambda m: m.group(1) + t + m.group(2), s); assert n == 1, i
rep("<h3>Highlights</h3>", "<h3>What You See in Rabat</h3>")
rep('<h3 class="dt-h3">Which Day Are You Coming?</h3>', '<h3 class="dt-h3">Closed Days and Friday Hours in Rabat</h3>')
rep('<h3 class="dt-h3">Route Map</h3>', '<h3 class="dt-h3">Rabat Tour Map</h3>')

# overview
lines('id="dt-ov"', "</section>", [
    "This Rabat city tour takes you to the capital’s four great sights in one easy outing. Your driver handles the roads and the parking. Your local guide walks with you and tells the story.",
    "Rabat is calm, green and close to the sea. You go from Roman stones to a royal tomb, then to blue lanes above the Atlantic. Take the half day, or the full day with lunch in town. Planning a longer stay? See our "
    '<a class="sdh-link" href="../destinations/rabat.html">Rabat travel guide</a>.'],
    r'(<p class="dt-lead">)(.*?)(</p>)')
lines('id="dt-gl"', "</section>", ["Half day 4 h 30, full day 8 h", "Chellah, tower, kasbah, medina", "Local guide, in English",
    "Easy, with some slopes", "Chellah only, 70 MAD", "Free up to 24 h before"], r"(<dd>)(.*?)(</dd>)")
lines('id="dt-hi"', "</section>", [
    "<b>Chellah:</b> a Roman town and a medieval royal cemetery inside one wall",
    "<b>Hassan Tower:</b> a giant minaret left unfinished, facing rows of broken columns",
    "<b>Mausoleum of Mohammed V:</b> carved cedar, bright tiles and guards in full dress",
    "<b>Kasbah of the Udayas:</b> a fortress gate, then lanes painted blue and white",
    "<b>Kasbah terrace:</b> surfers below, Salé across the river",
    "<b>Rue des Consuls:</b> the carpet street of the old medina",
    "And much more along the way"], LI)

# start
lines('id="dt-st"', "</section>", [
    "Staying inside the medina? We wait at the gate nearest to your riad.",
    "Send us your train time. We meet you at the station and bring you back for your return.",
    "We wait at arrivals. Your bags stay in the car while you visit.",
    "We leave at 08:30 for a full day. You have 5 to 6 hours in Rabat and are back between 17:00 and 17:30."], r"(<p>)(.*?)(</p>)")

# itinerary: texts only, times and durations untouched
PICK = "Your driver and guide meet you where you are staying, or at the station or airport. We confirm the time on WhatsApp the day before."
lines('id="plan-half"', "</ol></div>", [PICK,
    "We start at the ruins while the morning is still quiet. The path goes down past the Roman stones to the royal tombs and the garden. Look up for stork nests.",
    "A sultan planned one of the largest mosques in the world here, but it was never finished. Across the square, you step inside the marble Mausoleum of Mohammed V.",
    "We enter by the great carved gate and wander between blue and white walls. The lanes end at a wide terrace, with the river on one side and the ocean on the other.",
    "We walk along Rue des Consuls, where foreign diplomats once lived. Today it is lined with carpets, leather and lamps.",
    "We take you back to your hotel or your train. Hungry? Ask us to leave you at a good lunch address."],
    r"(</summary><p>)(.*?)(</p>)")
lines('id="plan-full"', "</ol></div>", [PICK,
    "The day opens on the wide square of the unfinished tower. Your guide explains the columns, then you visit the royal tomb. There is time for photos without hurrying.",
    "A short drive brings us to the old fortress above the river mouth. We follow the painted lanes to the terrace and stop there for the view.",
    "The medina starts beside the kasbah, so we walk there. After Rue des Consuls, we suggest a few places for lunch and you choose.",
    "The afternoon light is warm on the old walls. We walk down through the Roman town to the medieval tombs, with pauses in the shade.",
    "Choose modern Moroccan art at the museum, or the gates and square of the Royal Palace, seen from outside. You can decide on the day.",
    "We finish by the river, facing the tall Mohammed VI Tower on the Salé side. Then we drive you back, at around 17:15."],
    r"(</summary><p>)(.*?)(</p>)")
rep("Times are for a start in Rabat. From Casablanca we leave at 08:30 and shift the day to match.",
    "These times are for a start in Rabat. From Casablanca, the four main sights and lunch come first. We add the museum or palace stop if time allows.")

# included
lines('dt-inc__box--yes"><h3>Included', "</div>", [
    'Private air-conditioned car with a driver (see <a href="../index.html#fleet">our fleet</a>)',
    "English-speaking local guide for the visits", "Pick-up and drop-off in Rabat or Casablanca", "Bottled water"], LI)
lines('dt-inc__box--no"><h3>Not included', "</div>", ["Entrance fees (listed below)", "Lunch", "Tips"], LI)
lines('dt-inc__box--info"><h3>Good to know', "</div>", [
    "Shoulders and knees covered for the Mausoleum", "Flat shoes for the uneven paths at Chellah",
    "Wheelchair or stroller? We choose the flatter paths with you", "The order of visits can change to suit you"], LI)
lines('dt-costs"><h3>', "</div>", [
    "<b>Chellah:</b> 70 MAD (15 to 25 years: 50 MAD, 7 to 14: 30 MAD, under 7: free)",
    "<b>Mohammed VI Museum:</b> 60 MAD, only if you choose it", "<b>All other sites are free</b>",
    "<b>Lunch:</b> about €10–15", "<b>Tips:</b> up to you", "<b>Cash:</b> bring dirhams for the ticket desk"], LI)
lines('rc-days"', "</dl>", [
    "The Mohammed VI Museum is closed. We go to the Royal Palace gates instead, or stay longer at the kasbah.",
    "Some small medina shops close around midday prayer. We go before or after that time.",
    "Sights often close earlier. We check the hours for your date and start sooner if needed."], r"(<dd>)(.*?)(</dd>)")
rep("The sights are a few minutes apart by car.", "Only a few minutes by car between the stops.")

# options
rep("It is your private tour, so the plan moves with you. Tell us what you would like when you book.",
    "This is a private tour, so you can add a visit or change the ending. Tell us when you book.")
lines('id="dt-cu"', "<h3 class=\"dt-h3\">Is this for you?", [
    "Go up the Mohammed VI Tower for the view: about 1 hour, closed Monday, ticket booked online",
    "Add the Mohammed VI Museum to the half day", "See the jewellery museum in the kasbah (60 MAD, closed Tuesday)",
    "Cross the river to the old town of Salé", "Finish in another city, with your bags in the car", "Child seats on request"], LI)
lines('dt-fit"', "</section>", [
    "A first or last day in Morocco without crowds", "A break on the way from Casablanca to Fes or the north", "Families and slow walkers",
    'Big, busy souks are your dream? Our <a href="fes-medina-guided-tour.html">Fes medina tour</a> goes deep into them',
    'Only a morning free in Casablanca? The <a href="hassan-ii-mosque-casablanca-city-tour.html">Hassan II Mosque tour</a> stays in the city',
    'Roman ruins are your main reason? <a href="../contact.html">Ask us for Volubilis and Meknes</a> from Rabat'], LI)

# FAQ
FAQ = [
 ("Should we choose the half day or the full day?", "The half day covers the four main sights in about 4 hours 30. The full day adds lunch, more time at each stop, and the Mohammed VI Museum or the palace gates."),
 ("Can we visit Rabat as a day trip from Casablanca?", "Yes. Rabat is about 90 km away, or 1 h 15 by road. We leave at 08:30, give you 5 to 6 hours in Rabat, and bring you back between 17:00 and 17:30."),
 ("Is the train from Casablanca a good option?", "Yes, it takes about an hour. Take the train to Rabat-Ville or Agdal and we meet you there for the half day. Choose the private car if you want pick-up at your hotel, the port or the airport."),
 ("Is the driver also our guide?", "No, they are two people. The driver looks after the car. The local guide walks with you through the sights and answers your questions in English."),
 ("Can non-Muslims enter the Mausoleum of Mohammed V?", "Yes, visitors of every faith can go in, with shoulders and knees covered. It can close for official ceremonies. The Royal Palace is seen from outside only."),
 ("How much are the entrance fees in Rabat?", "On our route you pay only for Chellah: 70 MAD per adult, less for children and under-25s. The Mohammed VI Museum is 60 MAD if you add it."),
 ("Can we go up the Mohammed VI Tower?", "Yes, as an extra. The viewing deck opens Tuesday to Sunday, from 10:00 to 21:00. Tickets are sold online for a fixed time and cannot be changed or refunded, so tell us before you buy."),
 ("What happens if a sight is closed on our date?", "We check before your tour and tell you. Then we suggest another visit in its place, such as Salé or a longer walk in the kasbah."),
 ("Can we bring luggage and continue to Fes or Chefchaouen?", "Yes. Your bags stay in the car during the visits, and we can end the day in another city. Send us your route and we give you the price before you book."),
 ("Will the guide take us to shops?", "Only if you ask. You will pass craft stalls on Rue des Consuls and can stop at any you like. There is no sales visit in the plan."),
]
last = re.search(r'<details class="hfaq-item"><summary><h3>How do I book and pay\?.*?</details>', s, re.S).group(0)
tail = re.search(r"</h3>.*?</summary>", last, re.S).group(0)
newlast = last.replace("Send your request</b> with the form or on WhatsApp.", "Send your date and starting point</b> with the form or on WhatsApp.") \
    .replace("to confirm; the rest is paid on the day, in cash or by card.", "to confirm. You pay the rest on the day, in cash or by card.") \
    .replace("Cancellation is free up to 24 hours before the tour.", "You can cancel free of charge up to 24 hours before the tour.")
items = "\n".join(f'<details class="hfaq-item"{" open" if i == 0 else ""}><summary><h3>{q}{tail}<div class="hfaq-item__a"><p>{a}</p></div></details>' for i, (q, a) in enumerate(FAQ))
a = s.index('<div class="hfaq__list dt-faq">') + len('<div class="hfaq__list dt-faq">'); b = s.index(last) + len(last)
s = s[:a] + "\n" + items + "\n" + newlast + s[b:]
txt = lambda h: html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()
bk = " ".join(txt(x) for x in re.findall(r"<li>(.*?)</li>|<p>(.*?)</p>", newlast) for x in x if x)
qa = [(q, a) for q, a in FAQ] + [("How do I book and pay?", bk)]
faqld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in qa]}, ensure_ascii=False, separators=(",", ":"))
crumb = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://moroccotourshub.com/"},
    {"@type": "ListItem", "position": 2, "name": "Rabat", "item": "https://moroccotourshub.com/destinations/rabat.html"},
    {"@type": "ListItem", "position": 3, "name": "Rabat City Tour", "item": URL}]}, ensure_ascii=False, separators=(",", ":"))
s, n = re.subn(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
    lambda m: f'<script type="application/ld+json">{faqld}</script>\n<script type="application/ld+json">{crumb}</script>', s, flags=re.S); assert n == 1

# booking box and banner
rep('dt-book__label">Private trip from<', 'dt-book__label">Private guided tour from<')
s, n = re.subn(r'(dt-book__note--price">).*?(</p>)', lambda m: m.group(1) + "The price depends on your date, your starting point and the number of travellers." + m.group(2), s); assert n == 1
rep('value="Rabat Private City Tour"', 'value="Rabat City Tour"')
rep("the%20Rabat%20Private%20City%20Tour", "the%20Rabat%20City%20Tour")
rep("Up to 24 hours before the trip.", "Up to 24 hours before the tour.")
rep('src="/assets/images/erg-chebbi-caravan-sunset.jpg" alt="Camel caravan crossing the Erg Chebbi dunes at sunset" width="1800" height="1200"',
    f'src="/assets/images/rabat-hassan-tower-esplanade-1600.webp" alt="The Hassan Tower and its columns under a pink evening sky in Rabat" width="{BW}" height="{BH}"')
rep("Tell us your date and where you start; we plan the visits around them.", "Send us your date and your hotel, train or flight. We reply with the plan and the price.")
P.write_bytes(s.encode("utf-8"))

# cards use the page hero
for f in ("destinations/rabat.html", "destinations/casablanca.html"):
    p = ROOT / f; t = p.read_bytes().decode("utf-8")
    p.write_bytes(t.replace("rabat-chellah-ruins.jpg", "rabat-chellah-ruins.webp").encode("utf-8"))
p = ROOT / "sitemap.xml"; t = p.read_bytes().decode("utf-8")
t2 = t.replace("rabat-private-city-tour.html</loc><lastmod>2026-11-30", "rabat-private-city-tour.html</loc><lastmod>2026-12-22"); assert t != t2
p.write_bytes(t2.encode("utf-8"))
