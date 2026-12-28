# blog.html, main blog page (2026-12-28). Applied once: never re-run on the finished page.
import re,json,html,sys
from PIL import Image
P='blog.html'; s=open(P,encoding='utf8').read()
if 'bstart' in s: sys.exit('already applied')
def sub1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
T='Morocco Travel Blog: Trip Planning Guides by Locals'
D='Morocco travel blog by a local tour agency: itineraries with drive times, Sahara guides, city sights, weather by month, real costs and packing tips.'
HERO='morocco-open-road-hero.webp'
im=Image.open('assets/images/morocco-straight-road-banner.webp').convert('RGB').crop((0,190,1372,933))
im.save('assets/images/'+HERO,quality=80,method=6); W,H=im.size
ot='Morocco Travel Blog | Morocco Tour Tips & Guides'; od='Morocco tour tips, travel guides, stories and inspiration from local experts to help you plan the perfect Morocco tour.'
print('title/desc uses',s.count(ot),s.count(ot.replace('&','&amp;')),s.count(od)); s=s.replace(ot,T).replace(od,D)
s=s.replace('https://moroccotourshub.com/assets/images/dades-rocks.jpg','https://moroccotourshub.com/assets/images/'+HERO)
sub1('<img src="/assets/images/dades-rocks.jpg" alt="Dades Valley" loading="lazy" >',f'<img src="/assets/images/{HERO}" alt="Straight open road under a wide sky, Morocco travel blog" width="{W}" height="{H}" fetchpriority="high">')
sub1('Tips, stories & inspiration','Planning guides from a local agency')
sub1('<span>All articles</span><b>62</b>','<span>All articles</span><b>63</b>'); sub1('<span>Sahara Desert</span><b>9</b>','<span>Sahara Desert</span><b>10</b>'); sub1('Search 62 articles','Search 63 articles')
for i,o,n in [('itineraries','Itineraries','Morocco Itineraries'),('sahara-desert','Sahara Desert','Sahara Desert Guides'),('cities-places','Cities &amp; Places','Places to Visit in Morocco'),('when-to-go','When to Go','When to Visit Morocco'),('planning','Planning &amp; Practical','Morocco Travel Tips'),('travel-styles','Travel Styles','Travel Guides by Traveller Type')]:
    sub1(f'<h2 id="{i}-title">{o}</h2>',f'<h2 id="{i}-title">{n}</h2>')
C={
'morocco-12-day-itinerary':'Marrakech to Casablanca in 12 days: the coast at Essaouira, a full day in the Sahara, Fes and Chefchaouen.',
'morocco-16-day-itinerary':'A 16-day loop from Casablanca, day by day: the blue north, Fes, the desert, Marrakech and Essaouira.',
'morocco-itinerary-marrakech-to-fes':'What changes between 3, 5 and 7 days on the road from Marrakech to Fes, with a night in a Sahara camp.',
'morocco-itinerary-from-casablanca':'Landing in Casablanca? See how far you can go in 7, 10 or 16 days, and the usual order of the stops.',
'morocco-itinerary-from-tangier':'Arriving by ferry or plane in the north? Routes of 5 to 14 days, one way to Marrakech or back to Tangier.',
'morocco-north-to-south-guide':'Tangier to the Sahara, region by region: what each part of the country is like and how to link them.',
'best-things-to-do-in-dades-valley':'The hairpin road, the Monkey Fingers rocks, kasbahs and gorge walks on the way to the Sahara.',
'moroccan-food-dishes-to-try':'What is in a tagine, harira or pastilla, which street food to try, and tips for eating out.',
'best-time-to-visit-marrakech':'Marrakech season by season: when long days in the souks are easy, and the hot weeks to avoid.',
'best-time-to-visit-fes':'You see Fes on foot, so the weather matters. What each season is like in the old medina.',
'best-time-to-visit-chefchaouen':'The Rif Mountains are cooler than Marrakech. The best months for the blue streets and for hiking.',
'morocco-in-january':'Sunny days in Marrakech, snow in the High Atlas and cold desert nights. What to do and what to pack.',
'morocco-in-february':'Almond blossom in the valleys, late snow in the mountains and cold nights. Where to go and what to pack.',
'morocco-in-march':'Warm days, green valleys and cool evenings in the desert. What to do and which layers to bring.',
'morocco-in-november':'Mild days, quieter sights and cooler Sahara nights. What to do, and what to pack for the evenings.',
'new-year-in-morocco':'Dinner in a Marrakech riad or a campfire in the Sahara: where to spend 31 December, and the weather.',
'how-to-plan-2-week-morocco-trip':'Seven steps to a two-week trip: where to land, which route, how long in each place, and a sample plan.',
'currency-used-in-morocco':'You can only get dirhams in Morocco. When to use cash or a card, and how to use the cash machines.',
'can-you-drink-tap-water-in-morocco':'Why most visitors choose bottled or filtered water, and what to do about ice, fruit and brushing teeth.',
'morocco-travel-guide-couples':'Riads, desert camps and quiet coast towns for two, with honeymoon advice and the best places to stay.',
'morocco-travel-guide-solo-travelers':'Safety, easy towns to start with, and how to share a desert tour when you travel alone.',
'morocco-travel-guide-students-erasmus':'Desert, surf and blue streets on a student budget: how a group splits the costs, and what to book.',
}
for f,d in C.items():
    pat=re.compile(r'(href="blog/'+re.escape(f)+r'\.html">(?:(?!</article>).)*?<p class="htour__desc">)(.*?)(</p>)',re.S)
    s,n=pat.subn(lambda m:m[1]+d+m[3],s); assert n==1,f
ST=[('best-time-to-visit-morocco','When should I go?','April and October suit every region. Other months work too, if you choose the right area.'),
('ultimate-7-day-morocco-itinerary','How many days do I need?','One week is enough for half of the country. Compare eight routes before you book a flight.'),
('merzouga-or-zagora','Which desert should I choose?','Merzouga has the high dunes and needs three days or more. Zagora fits in two.'),
('morocco-travel-budget','What will it cost?','A simple trip costs about €27 to €58 per person a day, with your room and meals.'),
('how-to-get-around-morocco','How do I get around?','Take the train between the big cities. For the desert and the mountains, take a driver.')]
start='''<section class="section bstart" aria-labelledby="bstart-title"><div class="wrap">
    <header class="hrev__head">
      <h2 id="bstart-title">Where to Start Planning Your Morocco Trip</h2>
      <p class="bstart__lead m-paras"><span>These 63 guides come from a local agency that drives these roads with its guests.</span> <span>First trip? Answer these five questions in this order. If you want one ready route, open our <a href="blog/best-morocco-itinerary-first-time-visitors.html">nine-day plan for a first visit</a>.</span></p>
    </header>
    <ol class="bstart__list">
'''+''.join(f'      <li><h3><a href="blog/{f}.html">{q}</a></h3><p>{a}</p></li>\n' for f,q,a in ST)+'''    </ol>
  </div></section>
  '''
sub1('<nav class="bcat"',start+'<nav class="bcat"')
F=[('My flights are booked. Which guides do I need?','Open the itinerary with your number of days, then the guide for your month. Read <a href="blog/what-to-pack-for-morocco.html">what to pack</a> in the last week. If you land late, do not plan a long drive for the next morning.'),
('Can you turn one of these itineraries into a private tour?','Yes. Send us your dates, your group size and the itinerary you like. We adapt the stops and the pace, then give you one price. You can also start from our <a href="tours/index.html">Morocco tours</a>.'),
('Who writes these guides?','The Morocco Tours Hub team, in Morocco. We plan private tours on the same routes, so the drive times match our tour pages.'),
('Are the prices and opening hours up to date?','We updated most guides in December 2026. The date is under each title. Fees and hours can change, so check again just before your visit.')]
ic='<span class="hfaq-item__ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></span>'
faq='''<section class="hfaq" id="faq" aria-labelledby="bfaq-title">
    <div class="wrap">
      <div class="hfaq__faq">
        <header class="hrev__head hfaq__head">
          <h2 id="bfaq-title">Morocco Trip Planning FAQ</h2>
        </header>
        <div class="hfaq__list">
'''+''.join(f'''          <details class="hfaq-item"{' open' if i==0 else ''}>
            <summary><h3>{q}</h3>{ic}</summary>
            <div class="hfaq-item__a"><p>{a}</p></div>
          </details>
''' for i,(q,a) in enumerate(F))+'''        </div>
      </div>
    </div>
  </section>
  '''
sub1('<section class="hcta"',faq+'<section class="hcta"')
sub1('Ready to Plan Your Trip?','Plan Your Morocco Trip with Us')
U='https://moroccotourshub.com/'
cards=[(m[1],html.unescape(re.sub('<.*?>','',m[2])).strip()) for m in re.finditer(r'<a class="htour__link" href="(blog/[^"]+)">.*?<h3 class="htour__title">(.*?)</h3>',s,re.S)]
assert len(cards)==63 and len(set(cards))==63,len(cards)
plain=lambda x:re.sub('<.*?>','',x)
J=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Morocco Travel Blog","description":D,"url":U+P,"mainEntity":{"@type":"ItemList","numberOfItems":63,"itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":U+f} for i,(f,n) in enumerate(cards)]}},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(a)}} for q,a in F]},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":U},{"@type":"ListItem","position":2,"name":"Blog","item":U+P}]}]
s=s.replace('</head>',''.join('<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>\n' for j in J)+'</head>',1)
open(P,'w',encoding='utf8',newline='').write(s)
c=open('assets/css/styles.css',encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in c else '\n'
css='''
/* ===== Blog page: "Where to start", five planning questions in order (text list, no cards) ===== */
.bstart { background: var(--cream); }
.site2 main > .page-hero + .bstart { padding: 48px 0 40px; }
.bstart .hrev__head { text-align: left; }
.bstart .hrev__head h2::after { margin-left: 0; }
.bstart__lead { margin: 18px 0 0; max-width: 78ch; font-size: .95rem; line-height: 1.8; color: var(--ink); }
.bstart__lead a { color: var(--gold-deep); font-weight: 600; text-decoration: underline; text-underline-offset: 3px; }
.bstart__lead a:hover { color: var(--navy); }
.bstart__list { list-style: none; counter-reset: bstart; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 0 28px; }
.bstart__list li { counter-increment: bstart; position: relative; padding-top: 14px; border-top: 1px solid var(--line); }
.bstart__list h3 { margin: 0; font-family: var(--sans); font-size: .98rem; font-weight: 600; line-height: 1.4; }
.bstart__list h3::before { content: counter(bstart) ". "; color: var(--gold-deep); }
.bstart__list h3 a { color: var(--navy); }
.bstart__list h3 a::after { content: ""; position: absolute; inset: 0; border-radius: 6px; }
.bstart__list h3 a:hover { color: var(--gold-deep); text-decoration: underline; text-underline-offset: 3px; }
.bstart__list h3 a:focus-visible { outline: none; }
.bstart__list h3 a:focus-visible::after { outline: 2px solid var(--gold); outline-offset: 2px; }
.bstart__list h3 a:active { color: var(--navy-deep); }
.bstart__list p { margin: 6px 0 0; font-size: .88rem; line-height: 1.65; color: var(--muted); }
@media (max-width: 1024px) {
  .bstart__list { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 28px; }
}
@media (max-width: 640px) {
  .site2 main > .page-hero + .bstart { padding: 36px 0 28px; }
  .bstart__lead { font-size: .9rem; }
  .bstart__list { grid-template-columns: 1fr; gap: 14px; }
  .bstart__list li { padding-top: 12px; }
}
'''
open('assets/css/styles.css','w',encoding='utf8',newline='').write(c.rstrip()+nl+css.replace('\n',nl))
x=open('sitemap.xml',encoding='utf8',newline='').read()
x,n=re.subn(r'(blog\.html</loc>\s*<lastmod>)[^<]+',r'\g<1>2026-12-28',x); print('sitemap',n)
open('sitemap.xml','w',encoding='utf8',newline='').write(x)
print(len(T),len(D),W,H)
