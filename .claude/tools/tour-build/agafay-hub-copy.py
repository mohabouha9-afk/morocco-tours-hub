# One-off: rewrote destinations/agafay.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='destinations/agafay.html'
raw=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in raw else '\n'
h=raw.replace('\r\n','\n')
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,(b if callable(b) else (lambda m:b)),h,flags=re.S); assert c==n,(c,p[:90])
def sub(a,b,n=1):
    global h
    c=h.count(a); assert c==n,(c,a[:90]); h=h.replace(a,b)
def P(*s): return ' '.join('<span>%s</span>'%x for x in s)
def L(u,t): return '<a class="sdh-link" href="%s">%s</a>'%(u,t)
D='assets/images/'
def pic(src,alt,suffix='-card',width=900,cap=150):
    out=os.path.splitext(src)[0]+suffix+'.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
    w,g=Image.open(D+out).size; print(out,w,g,os.path.getsize(D+out)//1024,'KB')
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,alt,w,g)

# head
T='Things to Do in Agafay Desert: Camels, Quads &amp; Dinner'
M='Things to do in Agafay desert, 40 minutes from Marrakech: camel rides, quads, dinner shows and camp nights. Compare private trips and pick your day.'
sub('Things to Do in Agafay Desert: Camels, Dinner, Quads &amp; Balloons',T,3)
rx(r'Private things to do in the Agafay desert, 40 minutes from Marrakech: [^"]*?hotel pick-up\.',M,3)
rx(r'<meta name="keywords" content="[^"]*">','<meta name="keywords" content="things to do in Agafay desert, Agafay desert activities, Agafay desert or Sahara, best time to visit Agafay">')

# hero
sub('alt="A desert camp in the Agafay hills, with camels grazing beside it" width="1170" height="1560" loading="eager"','alt="Things to do in Agafay desert: a camp with a pool among the bare hills" width="1170" height="1560" loading="eager"')
rx(r'<h1>.*?</h1>','<h1>Things to Do in Agafay Desert<span class="script">Private trips from Marrakech</span></h1>')
rx(r'(<p style="max-width:640px[^>]*>).*?</p>',lambda m:m[1]+'Ride a camel at sunset, drive a quad over the pale hills or sleep in a desert camp. Agafay is 40 minutes from Marrakech, so one free evening is enough.</p>')
it=iter([('Private car','Only for you and your group.'),('Hotel pick-up','Or the nearest medina gate.'),('Six activities','From half a day to a full night.'),('Free cancellation','Up to 24 hours before.')])
def tr(m): a,b=next(it); return '<b>%s</b><small>%s</small></div>'%(a,b)
rx(r'<b>[^<]*</b><small>[^<]*</small></div>',tr,4)

# intro
rx(r'(id="ag-intro-title">).*?</div>\n  </div></section>',lambda m:m[1]+'Is the Agafay Desert Worth Visiting?</h2>\n      <p class="m-paras">'+P(
 'Yes, if you have a free evening or day in Marrakech and want wide open space.',
 'About 40 minutes after leaving the city, you are among pale, bare hills. The High Atlas runs along the horizon.')+'</p>\n      <p class="m-paras">'+P(
 'Agafay is a stone desert. People come for the silence, the big sky and the sunset.',
 'You can see it from a camel, a quad, a buggy or a balloon. Then stay for dinner by the fire, or for the night.')+'</p>\n    </div>\n  </div></section>')

# cards
sub('id="ag-todo">Things to Do in Agafay<','id="ag-todo">Agafay Desert Activities<')
C={
'ag-day':('agafay-domes.jpg','White domes of a desert camp in the Agafay hills','An hour on a camel, lunch at a camp and a pool afternoon.',['Camel ride, about 1 hour','Time by the camp pool','Sunset over the hills']),
'ag-camel':('agafay-sunset.jpg','Red chairs and a palm tree at an Agafay camp before sunset','Sunset from a camel, then dinner and a fire show at a camp.',['Sunset ride, about 1 hour','Moroccan dinner','Live music and fire show']),
'ag-night':('agafay-fire.jpg','Sparks from a fire show at night in the Agafay desert','Stay when the evening guests leave, and wake to the hills.',['Private tent with bathroom','Dinner and breakfast','Sunrise over the hills']),
'ag-quad':('agafay-quad-group.jpg','Quad bikes lined up on the Agafay plain near Marrakech','Two full hours on your own quad over the stony tracks.',['One quad per driver','Helmet and safety gear','Tea stop halfway']),
'ag-buggy':('buggy-dusty-desert-track.jpg','A yellow buggy on a dusty stone track','Sit side by side in a private buggy for one or two hours.',['2 or 4 seats','Seat belts and roll bar','Guide drives in front']),
'ag-balloon':('marrakech-balloons-agafay-sunrise.jpg','Hot air balloons over the plain near Agafay at sunrise','Float over the countryside at sunrise, then have breakfast.',['45 to 60 minutes in the air','Berber breakfast','Hotel pick-up before dawn']),
}
for k,(src,alt,desc,facts) in C.items():
    a=h.index('<li id="%s">'%k); b=h.index('</article></li>',a); s=h[a:b]
    s,c=re.subn(r'<img src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:'<img '+pic(src,alt),s); assert c==1
    s,c=re.subn(r'(<p class="htour__desc">).*?</p>',lambda m:m[1]+desc+'</p>',s); assert c==1
    f=iter(facts); s,c=re.subn(r'(<span class="htour__fact"><svg.*?</svg>)[^<]*</span>',lambda m:m[1]+next(f)+'</span>',s,flags=re.S); assert c==3
    h=h[:a]+s+h[b:]
rx(r'More ideas near Marrakech: all our (<a[^>]*>).*?</a>\s*\.',lambda m:'For valleys, waterfalls or the coast, see our '+m[1]+'day trips from Marrakech</a>.')

# text cards
def cards(hid,title,items):
    global h
    i=h.index('id="%s"'%hid); i=h.index('<h2',h.rfind('<section',0,h.index('<h2 id="%s"'%hid))); j=h.index('</section>',i); s=h[i:j]
    s=re.sub(r'(<h2 id="%s">).*?</h2>'%hid,lambda m:m[1]+title+'</h2>',s,count=1)
    g=iter(items)
    def r(m): a,b=next(g); return '<h3>%s</h3>\n          <p>%s</p>'%(a,b)
    s,c=re.subn(r'<h3>.*?</h3>\s*<p>.*?</p>',r,s,flags=re.S); assert c==len(items),(hid,c)
    h=h[:i]+s+h[j:]
Q='../tours/agafay-desert-quad-biking.html'; B='../tours/agafay-desert-buggy-tour.html'; DN='../tours/agafay-desert-camel-ride-dinner-show.html'
DT='../tours/marrakech-agafay-desert-day-trip.html'; N='../tours/agafay-desert-camp-overnight.html'; BL='../tours/marrakech-hot-air-balloon-ride.html'
cards('ag-comb','How Long to Spend in Agafay',[
 ('A Morning','Take the %s or the %s at 09:00 and be back for lunch. For the sunrise, choose the %s.'%(L(Q,'quad'),L(B,'buggy'),L(BL,'balloon'))),
 ('An Evening','Our pick for a short stay. The %s has you back by about 22:30.'%L(DN,'camel ride and dinner show')),
 ('A Full Day','Leave at 10:00 and come home after sunset. The %s is slow, with hours by the pool.'%L(DT,'Agafay day trip')),
 ('A Night','Around 22:00 the camp goes quiet. The %s has you back in Marrakech by late morning.'%L(N,'camp overnight'))])

# table
sub('id="ag-which-title">Agafay or the Sahara?</h2>','id="ag-which-title">Agafay Desert or Sahara?</h2><p class="m-paras tg-lead">'+P('Choose Agafay if you have an evening or a day.','Choose the Sahara for tall golden dunes, if you can give it two or three days.')+'</p>')
sub('<small>An evening, no long drive</small>','<small>Closest to Marrakech</small>')
sub('<td>Stony hills, no sand dunes</td>','<td>Pale stony hills, no dunes</td>')
sub('<small>Short trips from Marrakech</small>','<small>One night in the Sahara</small>')
sub('About 6 hours, through the Draa Valley','About 7 hours, through the Draa Valley')
sub('<small>Tall dunes, the classic</small>','<small>The tall dunes</small>')
rx(r'<p class="sdh-note">Want the real dunes\?.*?</p>','<p class="sdh-note">For the dunes, compare our <a href="../desert-tours-from-marrakech.html">desert tours from Marrakech</a> or <a href="../sahara-desert-tours.html">all Sahara desert tours</a>.</p>')

# getting there
cards('ag-get','How to Get to Agafay from Marrakech',[
 ('By Private Car','Agafay is about 40 km south-west of the city, around 40 minutes away. Every trip includes the car, the driver and the way back.'),
 ('From a Medina Riad','Most lanes are too narrow for a car. Your driver meets you at the nearest gate, and we send the time and place the day before.'),
 ('Pick-up Times','For dinner, around 15:30 in winter and 17:30 in summer. Quads and buggies leave at 09:00 or 15:00.')])

# season block (same block as the other hubs)
rows=[('March to May','Best time','24–29&nbsp;°C by day, 11–15&nbsp;°C at night.','Every trip works, by day or in the evening. After a wet winter, the hills can turn green in March.'),
('June to August','Hot middays','34–38&nbsp;°C by day.','Fly at sunrise, ride a quad at 09:00 or take a camel at sunset. At midday, stay by the pool.'),
('September to November','Best time','32&nbsp;°C in September, 23&nbsp;°C by November.','Good months for a night at the camp. The pools are at their best until October.'),
('December to February','Sunny days, cold nights','19–21&nbsp;°C by day, 6–8&nbsp;°C at night.','The day trip gives you the warmest hours. For dinner or a night, bring a warm jacket.')]
S='''  <section class="section tg-months fs-months" id="best-time" aria-labelledby="ag-months-title"><div class="wrap">
    <div class="head-row"><div><h2 id="ag-months-title">Best Time to Visit Agafay</h2><p class="m-paras tg-lead">%s</p></div></div>
    <div class="dt-acc-wrap">
      <table class="dt-acc sdh-table mz-months">
        <thead><tr><th scope="col">Months</th><th scope="col">Weather in Marrakech</th><th scope="col">What to do in Agafay</th></tr></thead>
        <tbody>
%s
        </tbody>
      </table>
    </div>
  </div></section>
'''%(P('Come from March to May, or from September to November. Days are warm and evenings are easy.','In summer and winter, just choose the right hour of the day.'),'\n'.join('          <tr><th scope="row">%s<small>%s</small></th><td>%s</td><td>%s</td></tr>'%r for r in rows))
sub('  <section class="happart" aria-labelledby="ag-why">',S+'  <section class="happart" aria-labelledby="ag-why">')

# why us
cards('ag-why','Private Agafay Trips with a Local Team',[
 ('Transparent Pricing','What we agree on is what you pay. We tell you before the trip what is extra, such as lunch or drinks.'),
 ('Always Private','Your car and your ride are for your group only. Balloon baskets are shared, and a private one is possible.'),
 ('No Shop Stops','We drive straight to the hills, with no argan or carpet shop on the way.'),
 ('Local Guide Included','Your guide is in the price. You do not need to hire anyone at the camp.'),
 ('Free Cancellation','Plans change. You can cancel up to 24 hours before.'),
 ('Local Team 24/7','Write to us on WhatsApp at any hour. We answer in English.')])

# FAQ
FQ=[
('Is Agafay part of the Sahara?','No. Agafay is a separate stone desert close to Marrakech, with bare hills and gravel plains. The Sahara begins on the far side of the High Atlas. To sleep near its dunes, see our %s.'%L('../desert-tours-from-marrakech.html','desert tours from Marrakech')),
('Can you sandboard in Agafay?','No, because the ground is stone and gravel. For sandboarding you need the tall dunes of %s. In Agafay, the quad and the buggy give you the speed.'%L('merzouga.html','Merzouga')),
('Can we drive to Agafay ourselves or take a taxi?','Yes. The main road is paved, but the last part to some camps can be a dirt track. With a taxi, agree the return trip and the waiting time first. On our trips, the car and the way back are included.'),
('Which Agafay activity is best with children?','The day trip is the easiest, with a slow camel ride and a pool in the warm months. A 4-seat buggy suits children from 6 years old. For the dinner show, we can serve early and have you back by about 21:00.'),
('Can we do two activities on the same day?','Yes. The easiest pair is a quad ride in the afternoon, then the camel ride and dinner. You can also fly at sunrise and have lunch by a camp pool. We agree the price of both before you book.'),
('Is Agafay too touristy?','The dinner camps can be busy around sunset. With us, the car and the camel ride stay private, and the ride lasts about an hour. If you want real quiet, stay the night. The evening guests leave around 22:00.'),
('How do I book and pay?','Choose a trip and send us your date by the form or on WhatsApp. You confirm with a 20–30% deposit by bank transfer. The rest is paid on the day, in cash or by card. Cancellation is free up to 24 hours before.')]
a=h.index('<div class="hfaq__list">'); b=h.index('</details>\n        </div>',a)+len('</details>\n')
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h[a:b],re.S)[0]
h=h[:a]+'<div class="hfaq__list">\n'+''.join('          <details class="hfaq-item"%s>\n            <summary><h3>%s</h3>%s</summary>\n            <div class="hfaq-item__a"><p>%s</p></div>\n          </details>\n'%(' open' if i==0 else '',q,ic,x) for i,(q,x) in enumerate(FQ))+h[b:]
sub('id="ag-faq-title">Agafay FAQ<','id="ag-faq-title">Agafay Desert FAQ<')

# guides
sub('id="ag-blog-title">Read Before You Go<','id="ag-blog-title">Desert and Marrakech Guides<')
G=[('merzouga-dune.jpg','Golden sand dune at Merzouga','Two Sahara deserts compared by drive, dunes and days needed.'),
('jemaa-el-fna-dusk-stalls.jpg','Food stalls of Jemaa el-Fnaa at dusk','Ideas for the hours before or after your desert trip.'),
('marrakech-medina-walk.jpg','A lane in the Marrakech medina','What each season feels like in the city.'),
('luxury-camp-night.jpg','A desert camp lit up at night','Tents, bathrooms and food at each level of camp.')]
g=iter(G); e=iter([x[2] for x in G]); a=h.index('<ul class="hblog__list">'); b=h.index('</ul>',a); s=h[a:b]
def gi(m):
    x=next(g)
    if os.path.getsize(D+x[0])<60*1024: return re.sub(r'alt="[^"]*"','alt="%s"'%x[1],m[0])
    return '<img '+pic(x[0],x[1])
s,c=re.subn(r'<img src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',gi,s); assert c==4
s,c=re.subn(r'(<span class="hblog-card__ex">)[^<]*',lambda m:m[1]+next(e),s); assert c==4
h=h[:a]+s+h[b:]

# strip and banner
rx(r'<h2 id="dtl-comb">.*?</p>','<h2 id="dtl-comb">Add Agafay to a Morocco Tour</h2><p>It fits well on your first or last night in Marrakech. We set the pick-up around your flight or your tour.</p>')
rx(r'<img class="hcta__bg" src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:'<img class="hcta__bg" '+pic('agafay-view.jpg','Two chairs facing the Agafay hills in late light','-banner',1170,200))
rx(r'<h2 id="hcta-title">.*?</h2>\s*<p class="hcta__sub">.*?</p>','<h2 id="hcta-title">Plan Your Agafay Trip</h2>\n      <p class="hcta__sub">Tell us your date and how much time you have. We suggest the trip that fits and the best pick-up time.</p>')

# schema
U='https://moroccotourshub.com/'
items=[]
for i,k in enumerate(C):
    a=h.index('<li id="%s">'%k); s=h[a:h.index('</article>',a)]
    items.append({"@type":"ListItem","position":i+1,"url":U+re.search(r'href="\.\./([^"]*)"',s)[1],"name":html.unescape(re.search(r'htour__title">(.*?)</h3>',s)[1])})
plain=lambda s:html.unescape(re.sub(r'<[^>]+>','',s))
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
crumb={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":U},{"@type":"ListItem","position":2,"name":"Destinations","item":U+"destinations/index.html"},{"@type":"ListItem","position":3,"name":"Agafay","item":U+"destinations/agafay.html"}]}
coll={"@context":"https://schema.org","@type":"CollectionPage","name":html.unescape(T),"description":M,"url":U+"destinations/agafay.html","mainEntity":{"@type":"ItemList","name":"Agafay desert activities","itemListElement":items}}
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":plain(x)}} for q,x in FQ]}
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ItemList".*?</script>',ld(crumb)+'\n'+ld(coll))
rx(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(faq))
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
s=open('sitemap.xml',encoding='utf8',newline='').read()
s,c=re.subn(r'(destinations/agafay\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert c==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s)
print('ok')
