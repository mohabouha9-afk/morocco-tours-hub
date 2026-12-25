# Reviews page copy, 2026-12-24. Run once, never re-run. The six review cards and stats are left untouched (owner: later).
import re, json, html
TA='https://www.tripadvisor.com/Attraction_Review-g293732-d23113025-Reviews-Tour_to_Morocco-Casablanca_Casablanca_Settat.html'
t=open('reviews.html',encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in t else '\n'; t=t.replace('\r\n','\n')
a=open('about.html',encoding='utf8').read()
before=t[t.index('<div class="stat-row rv-stats">'):t.index('<section class="hcta"')]
def one(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n)
T='Morocco Tours Hub Reviews | Private Morocco Tour Company'
D='Looking for Morocco Tours Hub reviews? Find our TripAdvisor listing, learn how to check a Morocco tour company and see what you get in writing first.'
print(len(T),len(D))
t=t.replace('Reviews | Morocco Tour Traveler Stories',T)
t=t.replace('Read reviews from travelers who booked a private Morocco tour with Morocco Tours Hub. Real people, real Morocco tour experiences.',D)
one('What Our Travelers Say<span class="script">Real people, real journeys</span>','Morocco Tours Hub Reviews<span class="script">Private desert, city and family tours</span>')
one('alt="A desert camp lit up at night among the dunes"','alt="Desert camp lit at night in the dunes, Morocco Tours Hub reviews"')
one('Ready to Write Your Own Story?','Plan Your Private Morocco Tour')
one('Join 5,000+ travellers who explored Morocco with us.','Send us your dates and ideas. We reply with a route and a price in writing.')
i=a.index('id="avalues-title"'); sec=a[a.rindex('<section',0,i):a.index('</section>',i)+10]
icons=re.findall(r'<span class="avalue__ic">(<svg.*?</svg>)</span>',sec,re.S); assert len(icons)==4
cards=[('Read the Newest Reviews','Sort them by date. Look for the route, the camp and the month of the trip.'),
('Check a Second Site','Do not stop at the company’s own website. Look on TripAdvisor and in travel forums too.'),
('Ask One Precise Question','Try “How long is the drive on day two?” A local team knows the road and can tell you.'),
('Compare the Written Offer','Check the hotels, the meals and the costs you pay yourself. A low price can leave these out.')]
check='<section class="section avalues" aria-labelledby="rcheck-title">\n    <div class="wrap">\n      <div class="head-row"><div><h2 id="rcheck-title">How to Check a Morocco Tour Company</h2></div></div>\n      <ul class="avalues__list">\n'
for ic,(h,p) in zip(icons,cards): check+=f'        <li class="avalue">\n          <span class="avalue__ic">{ic}</span>\n          <h3>{h}</h3>\n          <p>{p}</p>\n        </li>\n'
check+='      </ul>\n    </div>\n  </section>\n  '
faq=[('Where can I read Morocco Tours Hub reviews?',f'On <a href="{TA}" target="_blank" rel="noopener">TripAdvisor</a>. Open our listing and put the newest reviews first. Travellers write there themselves, and we cannot edit their words.'),
('Why is your TripAdvisor listing called “Tour to Morocco”?','Tour to Morocco is our name on TripAdvisor. Morocco Tours Hub is the name of this website. It is the same team. You can meet us on the <a href="about.html">About page</a>.'),
('What should I look for in a Morocco desert tour review?','Look for the name of the dunes, the hours on the road and the camp. “Sahara” can mean the high dunes near Merzouga or a stop much closer to Marrakech. Our <a href="sahara-desert-tours.html">Sahara desert tours</a> name the dunes on every route.'),
('Is it safe to book with a local Morocco tour company?','Yes, when everything is in writing. We send the route, the hotels and the final price first. A 20–30% deposit then confirms a multi-day tour. Cancel 24 hours or more before the start and you get it back. Read the <a href="terms.html">full terms</a>.'),
('Can I talk to you before I book?','Yes. Write to us on <a href="https://wa.me/212621460083" target="_blank" rel="noopener">WhatsApp</a> or use the <a href="contact.html">contact page</a>. Ask about the drive, the camp or the food. You can change the plan as often as you like before booking.'),
('Can I leave a review after my tour?','Yes, please do, good or bad. Post it on TripAdvisor in your own words. If something is wrong during the trip, tell us the same day. We can still put it right while you are here.')]
j=a.index('id="hfaq-title"'); fs=a[a.rindex('<section',0,j):a.index('</section>',j)+10]
fic=re.search(r'<span class="hfaq-item__ic">.*?</span>',fs,re.S)[0]
items=''.join(f'          <details class="hfaq-item"{" open" if n==0 else ""}>\n            <summary><h3>{q}</h3>{fic}</summary>\n            <div class="hfaq-item__a"><p>{x}</p></div>\n          </details>\n' for n,(q,x) in enumerate(faq))
f='<section class="hfaq" aria-labelledby="hfaq-title">\n    <div class="wrap">\n      <div class="hfaq__faq">\n        <header class="hrev__head hfaq__head">\n          <h2 id="hfaq-title">Morocco Tour Company Reviews FAQ</h2>\n        </header>\n        <div class="hfaq__list">\n'+items+'        </div>\n        <div class="hdest__more hfaq__more"><a class="hdest__btn" href="tours/index.html">See All Morocco Tours</a></div>\n      </div>\n    </div>\n  </section>\n  '
one('<section class="hcta"',check+f+'<section class="hcta"')
ld=[{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://moroccotourshub.com/"},{"@type":"ListItem","position":2,"name":"Reviews","item":"https://moroccotourshub.com/reviews.html"}]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',x)}} for q,x in faq]}]
k=t.index('</script>',t.index('application/ld+json'))+9
t=t[:k]+''.join('\n<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>' for o in ld)+t[k:]
assert before==t[t.index('<div class="stat-row rv-stats">'):t.index('<section class="section avalues"')]
open('reviews.html','w',encoding='utf8',newline='').write(t.replace('\n',nl))
s=open('sitemap.xml',encoding='utf8',newline='').read(); o='reviews.html</loc><lastmod>2026-11-09'; assert s.count(o)==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s.replace(o,'reviews.html</loc><lastmod>2026-12-24'))
for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S): json.loads(m)
print('ok')
