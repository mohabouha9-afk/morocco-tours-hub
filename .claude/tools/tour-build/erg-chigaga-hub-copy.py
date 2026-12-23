# One-off copy rewrite of destinations/erg-chigaga-zagora.html (2026-12-23). Do not re-run on the finished page.
import re,json,html,sys
P='destinations/erg-chigaga-zagora.html'
h=open(P,encoding='utf8',newline='').read()
if 'BreadcrumbList' in h: sys.exit('already done')
def sub(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]); h=h.replace(a,b)
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,lambda m:b,h,flags=re.S); assert c==n,(c,p)
def attr(s): return html.escape(s,quote=True)
T='Erg Chigaga and Zagora Desert: Private Tours and Guide'
D='Plan a private trip to Erg Chigaga and the Zagora desert: 2 to 7 day tours, how to get there from Marrakech, which dunes to choose and when to go.'
rx(r'<title>.*?</title>',f'<title>{T}</title>')
for k in('name="description"','property="og:description"','name="twitter:description"'): rx(k+r' content="[^"]*"',f'{k} content="{D}"')
for k in('property="og:title"','name="twitter:title"'): rx(k+r' content="[^"]*"',f'{k} content="{T}"')
rx(r'name="keywords" content="[^"]*"','name="keywords" content="Erg Chigaga, Zagora desert, Erg Chigaga desert tours, Zagora or Erg Chigaga, how to get to Erg Chigaga, things to do in Zagora"')
# hero
sub('alt="A nomad tent below the mesas of the southern desert"','alt="Nomad tent on the stony plains of the Erg Chigaga and Zagora desert region"')
sub('<span class="script">The quiet south of the Sahara</span>','<span class="script">Private desert tours in southern Morocco</span>')
rx(r"(?<=color:rgba\(255,255,255,\.9\)\">).*?(?=</p>)",'Sleep near the palm groves of Zagora, or go by 4×4 to the wide, quiet dunes of Erg Chigaga. We pick you up in Marrakech and plan the days around you.')
for t,a,b in[('Always private','Just your group, never strangers.','Only you and your group.'),('Free cancellation','Up to 24 hours before.','Up to 24 hours before.')]:
    sub(f'<b>{t}</b><small>{a}</small>',f'<b>{t}</b><small>{b}</small>')
sub('<b>4×4 into the dunes</b><small>Your car and driver all the way.</small>','<b>4×4 to Erg Chigaga</b><small>The same car from Marrakech.</small>')
sub('<b>Local guide included</b><small>Drivers who know the tracks.</small>','<b>Local driver-guide</b><small>With you every day.</small>')
# intro
rx(r'(?<=id="ec-intro-title">).*?</h2>.*?(?=</div>\s*</div></section>)','''Where Are Zagora and Erg Chigaga?</h2>
        <p>Both are in southern Morocco, at the end of the Draa Valley. Zagora is a palm oasis town about 360 km from Marrakech, around 7 hours on the road. You cross the High Atlas and can stop at <a class="sdh-link" href="../destinations/ouarzazate.html">Aït Ben Haddou</a> on the way. Erg Chigaga, also spelled Erg Chegaga, lies further south. The paved road ends at M’Hamid, and a 4×4 track of about 50 km leads to the dunes.</p>
        <p>Have 2 days? Sleep in the desert near Zagora. Have 3 or 4 days? Sleep in the Erg Chigaga dunes. With 6 or 7 days you can add Merzouga too.</p>
      ''')
# tours
sub('Zagora &amp; Erg Chigaga Tours</h2>','Erg Chigaga and Zagora Desert Tours</h2>')
def card(i,old,new,desc,alt=None):
    global h
    a=h.index(f'id="{i}"'); b=h.index('</li>',a); c=h[a:b]
    assert old in c,(i,old)
    c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda m:m[1]+new+m[2],c)
    c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda m:m[1]+desc+m[2],c,flags=re.S)
    if alt: c=re.sub(r'(<img [^>]*?alt=")[^"]*',lambda m:m[1]+attr(alt),c)
    h=h[:a]+c+h[b:]
card('ec-zagora2','2-Day','2-Day Marrakech to Zagora Desert Tour','One night in the desert when time is short. We stop at Aït Ben Haddou, follow the Draa palms and ride camels at sunset.','Camels beside an acacia tree on the desert plain')
card('ec-chigaga3','3-Day','3-Day Marrakech to Erg Chigaga Desert Tour','The quickest way to the big dunes. You sleep in Zagora, then in Erg Chigaga, and drive home over the Iriqui lake bed.','Sand dunes with tufts of desert grass')
card('ec-chigaga4','4-Day','4-Day Marrakech to Erg Chigaga Desert Tour','The same dunes with an easier return. A night in Ouarzazate cuts the long drive home in two.','Flat-topped mountain above the desert plain')
card('ec-camp','Luxury Camp','Erg Chigaga Luxury Camp','For travellers already in the south. We meet you in M’Hamid and take you by 4×4 to a tent with its own bathroom.')
card('ec-ouzina6','6-Day','6-Day Marrakech to Zagora, Ouzina &amp; Merzouga Tour','Zagora and Merzouga in one trip. Old Paris–Dakar tracks take you to the ochre dunes of Ouzina on the way.','Wide desert plateau in southern Morocco')
card('ec-both7','7-Day','7-Day Marrakech to Erg Chigaga &amp; Merzouga Tour','No need to choose. You spend one camp night in the tall dunes of Merzouga and one in Erg Chigaga.','Camel trek crossing the Sahara dunes')
sub('/assets/images/sahara-dunes-grass-tufts.jpg','/assets/images/sahara-dunes-grass-tufts.webp')
# table
rx(r'(?<=<tbody>).*?(?=</tbody>)','''
            <tr><th scope="row"><a href="../tours/2-day-marrakech-to-zagora-desert-tour.html">Zagora</a><small>One quick desert night</small></th><td>About 7 hours (360 km), all paved</td><td>Low dunes on a stony plain</td><td><a href="../tours/2-day-marrakech-to-zagora-desert-tour.html">2 days</a></td></tr>
            <tr><th scope="row"><a href="../tours/3-day-marrakech-erg-chigaga-tour.html">Erg Chigaga</a><small>Space and silence</small></th><td>About 11 hours over 2 days, the last 50 km by 4×4 track</td><td>Wide sand sea, dunes about 50 to 60 m</td><td><a href="../tours/3-day-marrakech-erg-chigaga-tour.html">3 days</a></td></tr>
            <tr><th scope="row"><a href="merzouga.html">Merzouga</a><small>The tallest dunes</small></th><td>9 to 10 hours (560 km), all paved</td><td>Erg Chebbi, dunes up to about 150 m</td><td><a href="../tours/3-days-desert-tour-marrakech-to-merzouga.html">3 days</a> (2 possible)</td></tr>
          ''')
rx(r'(?<=<p class="sdh-note">).*?(?=</p>)','Still not sure? Read our <a href="../blog/merzouga-or-zagora.html">Merzouga or Zagora</a> comparison, or see <a href="../sahara-desert-tours.html">all our Sahara desert tours</a>.')
# card grids: keep the icons, replace the text in order
def grid(hid,title,cards):
    global h
    a=h.index(f'id="{hid}"'); b=h.index('</section>',a); c=h[a:b]
    c=re.sub(r'(id="%s">).*?(</h2>)'%hid,lambda m:m[1]+title+m[2],c)
    it=iter(cards)
    c,n=re.subn(r'<h3>.*?</h3>(\s*)<p>.*?</p>',lambda m:(lambda x:f'<h3>{x[0]}</h3>{m[1]}<p>{x[1]}</p>')(next(it)),c,flags=re.S)
    assert n==len(cards),(hid,n); h=h[:a]+c+h[b:]
grid('ec-way','Things to Do in Zagora and the Draa Valley',[
('Ksar Tissergate','An old earthen village about 8 km north of Zagora, with a museum of daily life in the Draa. We add it on request.'),
('Draa Valley Palm Groves','Date palms and clay kasbahs line the road from Agdz to Zagora. Ask your driver to stop, and walk under the trees.'),
('Tamegroute Library and Pottery','Handwritten Qurans and green-glazed bowls in one village, 18 km south of Zagora. A stop on our 3, 4 and 7-day tours.'),
('Zagora Town and Market','See the famous “52 days to Timbuktu” sign. The big market is on Wednesday and Sunday, so tell us if you want to catch it.'),
('Tinfou Dunes','A small group of dunes about 25 km south of Zagora, close to the road. We can add a short stop on request.'),
('Lake Iriqui','A wide, cracked lake bed west of Erg Chigaga, usually dry. We cross it by 4×4 on the way home to Marrakech.')])
grid('ec-get','How to Get to Erg Chigaga',[
('From Marrakech','Day 1 is about 7 hours to Zagora. Day 2 is 2 hours to M’Hamid, then the 4×4 track. One car and one driver do it all on our <a class="sdh-link" href="../tours/3-day-marrakech-erg-chigaga-tour.html">3-day tour</a>.'),
('From M’Hamid','Come to M’Hamid with your own car. We meet you there and drive about 50 km of track, around 2 hours, to your <a class="sdh-link" href="../tours/erg-chigaga-luxury-desert-camp.html">camp in Erg Chigaga</a>.'),
('From Merzouga','A 4×4 day on the old rally tracks links Merzouga’s side of the desert to Zagora. It is part of our <a class="sdh-link" href="../tours/7-day-marrakech-erg-chigaga-merzouga-tour.html">7-day tour</a> and our <a class="sdh-link" href="../tours/13-day-tangier-to-marrakech-tour.html">13-day tour from Tangier</a>.')])
grid('ec-why','Why Book Your Desert Tour With Us',[
('Transparent Pricing','What we agree on is what you pay. You see what is included before you book.'),
('Always Private','The car, the driver-guide and the timing are yours alone.'),
('A Real 4×4 for Erg Chigaga','You keep the same car from Marrakech to the dunes. No change of vehicle in M’Hamid.'),
('No Surprise Shop Stops','Sellers can be insistent in Zagora. Your driver-guide is with you, and we visit a shop only if you ask.'),
('Free Cancellation','Plans change. Cancel free of charge up to 24 hours before.'),
('Local Team 24/7','We are a Moroccan agency. Write to us on WhatsApp in English, day or night.')])
# faq
cz='<a class="sdh-link" href="%s">%s</a>'
F=[
('Zagora or Erg Chigaga: which one should we choose?','Choose Zagora if you have 2 days. You sleep among low dunes, about 7 hours from Marrakech by paved road. Choose Erg Chigaga if you have 3 days or more. It is a wide sand sea, and only a 4×4 gets you there.'),
('Is Zagora the real Sahara?','Zagora is on the edge of the Sahara. The land here is wide and stony, with low dunes near the camps. If you dream of sand in every direction, take one more day and sleep in Erg Chigaga.'),
('How many days do we need?','One night near Zagora takes 2 days from Marrakech. Erg Chigaga takes 3 days, or '+cz%('../tours/4-day-marrakech-erg-chigaga-tour.html','4 days')+' with a shorter drive home. Zagora with Merzouga takes 6 days. Erg Chigaga with Merzouga takes 7.'),
('How do we get to Erg Chigaga from Marrakech?','Drive about 7 hours to Zagora, then 2 hours to M’Hamid, where the paved road ends. The last 50 km are a desert track for 4×4 only. We split the trip over 2 days, and the 4×4 is included in our tours from Marrakech.'),
('Can we come by car or bus?','Yes, for most of the way. A normal car can reach M’Hamid, and buses run from Marrakech to Zagora. Check the timetable before you travel. For the last part, we take you by 4×4 from M’Hamid to the '+cz%('../tours/erg-chigaga-luxury-desert-camp.html','camp')+'.'),
('How rough is the 4×4 ride?','You feel the bumps on the stony plains, and the sand is softer near the dunes. It takes about 2 hours, or up to 3 in soft sand. We drive slowly and stop when you like. If you have a bad back, choose '+cz%('merzouga.html','Merzouga')+', with paved road all the way.'),
('When is the best time to visit Zagora and Erg Chigaga?','October to April. Nights can drop close to freezing from December to February, so bring warm layers. From June to August the days can pass 40 °C. In those months '+cz%('essaouira.html','Essaouira')+' on the coast is a cooler choice.'),
('Can we fly to Zagora?','Zagora has a small airport with a few flights a week through Casablanca. Times change, so check with the airline first. Send us your flight and we plan the tour around it. By road you also see the High Atlas and the Draa Valley.'),
('Can we visit the Tamegroute library?','Usually yes, when its keeper is there to open the door. You see old handwritten Qurans, and photos are not allowed inside. The shrine next to it is for Muslims only. The pottery workshops nearby are open to visitors.'),
('Erg Chigaga or Merzouga?','Merzouga has the taller dunes, up to about 150 m, and an easy paved road. It also has far more camps. Erg Chigaga has lower dunes, about 50 to 60 m, and more silence. Our '+cz%('../tours/7-day-marrakech-erg-chigaga-merzouga-tour.html','7-day tour')+' visits both.'),
('How do I book and pay?','Send your dates on WhatsApp or with the form on the tour page. A 20–30% deposit by bank transfer confirms the trip. You pay the rest on arrival, in cash (EUR, USD or MAD) or by card. Cancellation is free up to 24 hours before.')]
m=re.search(r'<details class="hfaq-item" open>.*?</details>',h,re.S); tpl=m[0]
def item(i,q,a):
    t=re.sub(r'<h3>.*?</h3>',lambda _:f'<h3>{q}</h3>',tpl); t=re.sub(r'<div class="hfaq-item__a"><p>.*?</p></div>',lambda _:f'<div class="hfaq-item__a"><p>{a}</p></div>',t,flags=re.S)
    return t if i==0 else t.replace(' open>','>',1)
ind=re.search(r'\n([ \t]*)<details class="hfaq-item" open>',h)[1]
a=m.start(); b=h.rindex('</details>',a,h.index('hfaq__more',a))+len('</details>')
h=h[:a]+('\n'+ind).join(item(i,q,x) for i,(q,x) in enumerate(F))+h[b:]
sub('Erg Chigaga &amp; Zagora FAQ</h2>','Erg Chigaga and Zagora FAQ</h2>')
plain=lambda s:html.unescape(re.sub('<[^>]+>','',s))
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
B='https://moroccotourshub.com/'
U=B+'destinations/erg-chigaga-zagora.html'
faq=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(q),"acceptedAnswer":{"@type":"Answer","text":plain(x)}} for q,x in F]})
bc=J({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B},{"@type":"ListItem","position":2,"name":"Destinations","item":B+"destinations/index.html"},{"@type":"ListItem","position":3,"name":"Erg Chigaga & Zagora","item":U}]})
il=[(re.search(r'href="\.\./(tours/[^"]+)"',c)[1],plain(re.search(r'htour__title">(.*?)</h3>',c)[1])) for c in re.findall(r'<li id="ec-.*?</li>',h,re.S)]
assert len(il)==6
lst=J({"@context":"https://schema.org","@type":"ItemList","name":"Erg Chigaga and Zagora desert tours","itemListElement":[{"@type":"ListItem","position":i+1,"url":B+u,"name":n} for i,(u,n) in enumerate(il)]})
rx(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"ItemList".*?</script>',lst)
rx(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"FAQPage".*?</script>',faq+'\n'+bc)
# blog, combine, banner
sub('Read Before You Go</h2>','Sahara Desert Guides</h2>')
sub('The two deserts you can reach from Marrakech, side by side.','Drive, dunes and days compared.')
sub('Heat, cold nights and sand winds, month by month.','What the weather is like each month.')
sub('Tents, bathrooms, dinner and what to pack for the night.','What a night is like and what to pack.')
sub('What changes between camps: tents, bathrooms, food and the price.','What you get for the higher price.')
rx(r'(?<=id="dtl-comb">).*?</p>','Add Zagora or Erg Chigaga to a longer tour</h2><p>Tell us your route in Morocco. We find the right days for the desert and book the nights.</p>')
sub('alt="Camels and an acacia tree in the desert near Zagora"','alt="Camels resting by an acacia tree in the Moroccan desert"')
sub('Plan Your Trip to Erg Chigaga</h2>','Plan Your Erg Chigaga Trip</h2>')
rx(r'(?<=<p class="hcta__sub">).*?(?=</p>)','Send us your dates and the number of days you have. We suggest the desert that fits.')
open(P,'w',encoding='utf8',newline='').write(h)
s=open('sitemap.xml',encoding='utf8',newline='').read()
s,n=re.subn(r'(erg-chigaga-zagora\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-23',s); assert n==1
open('sitemap.xml','w',encoding='utf8',newline='').write(s)
