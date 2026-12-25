# One-off rewrite of contact.html (2026-12-24). Never re-run on the finished page.
import re, glob, html, json, os
P='contact.html'
t=open(P,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in t else '\n'
t=t.replace('\r\n','\n')
def sub(old,new,n=1):
    global t
    assert t.count(old)==n,(t.count(old),old[:80])
    t=t.replace(old,new)

TITLE='Contact Morocco Tours Hub, Travel Agency in Marrakech'
META='Contact Morocco Tours Hub, a local travel agency in Marrakech. Send your dates by WhatsApp, phone or email and get a free private tour plan and price.'
sub('Contact | Plan Your Private Morocco Tour',TITLE,3)
sub('Contact Morocco Tours Hub to plan your private Morocco tour. Tell us your dream itinerary and we reply within 1 hour with a free quote.',META,3)
sub('A traditional riad courtyard with a tiled pool and carved arches','Tiled pool and carved arches in the courtyard of a Moroccan riad')
sub("Plan Your Trip<span class=\"script\">We'd love to hear from you</span>",'Contact Morocco Tours Hub<span class="script">Local Travel Agency in Marrakech</span>')

# quick cards
sub('Talk to Us Directly</h2>','WhatsApp, Phone and Email</h2>')
sub('<h3>Our office</h3>','<h3>Where we are</h3>')
sub('<span class="cquick-card__value">Open 24/7</span>','<span class="cquick-card__value">Marrakech, Morocco</span>')

# form
sub('Send us a message</h2>','Plan Your Trip to Morocco</h2>')
i=t.index('<p class="cform__lead">'); j=t.index('</p>',i)
t=t[:i]+'<p class="cform__lead">Fill in what you know. The button opens WhatsApp with your message ready, and you press send. No WhatsApp? Write the same details to <a href="mailto:Moroccotourshub1@gmail.com">our email</a>.'+t[j:]
sub('>Interested tour</label>','>Tour you like</label>')
sub('placeholder="e.g. April 2026"','placeholder="e.g. 12 to 18 April, or not sure"')
sub('>Travelers</label>','>Travellers</label>')
sub('placeholder="2 adults"','placeholder="e.g. 2 adults, 1 child aged 8"')
sub('placeholder="Tell us about your ideal Morocco trip..."','placeholder="Where you land, places you want to see, hotel level"')
sub('Send Message</button>','Send on WhatsApp</button>')
sub('Your details stay with us. We never share them.','We use your details only to plan your trip and never sell them. See our <a href="privacy-policy.html">privacy policy</a>.')

# tour list from the live h1 of every page
SHORT={'5-day-tangier-chefchaouen-fes-tour':'5-Day Tangier, Chefchaouen & Fes Tour',
'fes-medina-guided-tour':'Fes Medina Guided Tour','hassan-ii-mosque-casablanca-city-tour':'Hassan II Mosque & Casablanca City Tour',
'agafay-desert-buggy-tour':'Agafay Desert Buggy Tour','agafay-desert-quad-biking':'Agafay Desert Quad Biking',
'fes-middle-atlas-ifrane-azrou-day-trip':'Ifrane & Azrou Day Trip from Fes',
'marrakech-medina-guided-tour':'Marrakech Medina Guided Tour','21-day-complete-morocco-tour':'21-Day Morocco Tour from Tangier to Marrakech'}
G={k:[] for k in ('Tours from Marrakech','Tours from Fes','Tours from Casablanca and Rabat','Tours from Tangier','Tours from Agadir','Tours from Errachidia, Ouarzazate and Merzouga','Day trips and city tours','Activities and desert camps','Transfers')}
for f in glob.glob('tours/*.html'):
    s=os.path.basename(f)[:-5]
    if s=='index' or s.startswith('morocco-tours-from') or s=='morocco-student-tours': continue
    x=re.search(r'<h1[^>]*>(.*?)</h1>',open(f,encoding='utf8').read(),re.S).group(1)
    x=re.sub(r'<span class="script".*?</span>','',x,flags=re.S)
    n=SHORT.get(s) or re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
    m=re.match(r'(\d+)-Day ',n)
    if 'transfer' in s: g='Transfers'
    elif m:
        if s=='21-day-complete-morocco-tour' or s in('12-days-grand-morocco','5-day-morocco-student-tour-from-tangier','7-day-northern-morocco-tour'): g='Tours from Tangier'
        elif s=='10-day-merzouga-desert-nomad-experience': g='Tours from Fes'
        else:
            # first city named in the slug or h1 decides
            C=[('Marrakech','Tours from Marrakech'),('Fes','Tours from Fes'),('Casablanca','Tours from Casablanca and Rabat'),('Rabat','Tours from Casablanca and Rabat'),('Tangier','Tours from Tangier'),('Agadir','Tours from Agadir'),('Errachidia','Tours from Errachidia, Ouarzazate and Merzouga'),('Ouarzazate','Tours from Errachidia, Ouarzazate and Merzouga')]
            fm=re.search(r'from (\w+)',n)
            if s.startswith('merzouga'): g='Tours from Errachidia, Ouarzazate and Merzouga'
            elif fm and fm.group(1) in dict(C): g=dict(C)[fm.group(1)]
            else:
                src=n if any(c in n for c,_ in C) else s.title()
                hit=sorted((src.find(c),g2) for c,g2 in C if c in src)
                g=hit[0][1] if hit else None
                if not hit: print('CHECK',s,n); g='Tours from Marrakech'
    elif re.search(r'day-trip|day-tour-from|city-tour|guided-tour|majorelle',s): g='Day trips and city tours'
    else: g='Activities and desert camps'
    G[g].append(n)
opt=['<option>Not sure yet</option><option>Custom tour</option>']
for g,l in G.items():
    l.sort(key=lambda n:(int(re.match(r'\d+',n).group()) if re.match(r'\d+-Day',n) else 0,n))
    assert len(set(l))==len(l),g
    opt.append('<optgroup label="%s">'%g+''.join('<option>%s</option>'%html.escape(n,quote=False) for n in l)+'</optgroup>')
    print(len(l),g,'::',' | '.join(l))
t=re.sub(r'(<select id="cf-tour" name="tour">).*?(</select>)',lambda m:m.group(1)+''.join(opt)+m.group(2),t,flags=re.S)

# next steps
sub('What happens next</h2>','What Happens After You Write</h2>')
i=t.index('<ol class="cnext__steps">'); j=t.index('</ol>',i)
t=t[:i]+'''<ol class="cnext__steps">
            <li><b>Our team reads your message</b><span>We check your dates, your arrival city and the drive times. You get our answer within 1 hour.</span></li>
            <li><b>You receive a day-by-day plan</b><span>It names the stops, the nights and one price for your trip. Ask for changes until it fits.</span></li>
            <li><b>You decide</b><span>To book, you send a 20–30% deposit by bank transfer. The rest is paid on arrival, in cash or by card.</span></li>
          '''+t[j:]
sub('<b>Free planning:</b> no payment to enquire','<b>Free plan:</b> you pay nothing to ask')
sub('<b>24/7 support</b> before and during your trip','<b>24/7 support</b> in English, before and during your trip')

# place
sub('Where We Are</h2>','Our Location in Marrakech</h2>')
sub('Our team is based in Marrakech and our private tours run all over Morocco. We pick you up at your airport, hotel or riad.','Our team works from Marrakech. You do not need to come to us. Your driver meets you at your airport, hotel or riad, also in <a href="tours/morocco-tours-from-fes.html">Fes</a>, <a href="tours/morocco-tours-from-casablanca.html">Casablanca</a>, <a href="tours/morocco-tours-from-tangier.html">Tangier</a> and <a href="tours/morocco-tours-from-agadir.html">Agadir</a>.')

# FAQ
QA=[
('What should I send to get a price?','Send your travel dates, the number of travellers and the city where you land. Add the hotel level you like and any children’s ages. No dates yet? Tell us the month and how many days you have. You can also start from one of our <a href="tours/index.html">Morocco tours</a>.'),
('How fast do you reply?','Within 1 hour, by the same channel you used. WhatsApp is the quickest way to reach us. If you wrote by email and see no answer, look in your spam folder, then call us.'),
('What if I do not use WhatsApp?','Email or call us instead. You get the same plan and the same price. The form on this page opens WhatsApp, so copy your details into an email if the app is not on your phone or computer.'),
('Do I pay anything to get a plan?','No. The plan, the price and the changes are free. You pay a deposit only when you decide to book. Cancellation is free up to 24 hours before the start, as our <a href="terms.html">terms</a> explain.'),
('How far ahead should I book a Morocco tour?','For spring, autumn and New Year, write 2 to 3 months ahead. Good riads and desert camps fill first. For other dates, a few weeks is usually enough. Leaving soon? Ask us anyway, and we tell you what is still free.'),
('Can I reach you during my tour?','Yes. Your driver-guide is with you on the road, and our team answers on the same WhatsApp number day and night. For questions about the desert, money or clothes, read our <a href="faq.html">Morocco travel FAQ</a>.'),
]
ab=open('about.html',encoding='utf8').read().replace('\r\n','\n')
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',ab,re.S).group(0)
faq='''
  <section class="hfaq" aria-labelledby="hfaq-title">
    <div class="wrap">
      <div class="hfaq__faq">
        <header class="hrev__head hfaq__head">
          <h2 id="hfaq-title">Contact and Booking FAQ</h2>
        </header>
        <div class="hfaq__list">
'''+''.join('''          <details class="hfaq-item"%s>
            <summary><h3>%s</h3>%s</summary>
            <div class="hfaq-item__a"><p>%s</p></div>
          </details>
'''%(' open' if k==0 else '',q,ic,a) for k,(q,a) in enumerate(QA))+'''        </div>
      </div>
    </div>
  </section>
'''
k=t.index('  </main>'); t=t[:k].rstrip('\n')+'\n'+faq+t[k:]

# schema
U='https://moroccotourshub.com/'
strip=lambda s:re.sub('<[^>]+>','',s)
new=[{"@context":"https://schema.org","@type":"ContactPage","name":TITLE,"description":META,"url":U+"contact.html"},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":U},{"@type":"ListItem","position":2,"name":"Contact","item":U+"contact.html"}]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in QA]}]
sub('Private Morocco tours and custom Morocco tour itineraries designed by local experts — desert, imperial cities, mountains and coast.','Local travel agency in Marrakech. Private tours of the Sahara desert, the imperial cities, the Atlas Mountains and the coast.')
sub('\n\n</head>','\n'+'\n'.join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in new)+'\n</head>')
open(P,'w',encoding='utf8',newline='').write(t.replace('\n',nl))

s=open('sitemap.xml',encoding='utf8',newline='').read()
s2=re.sub(r'(contact\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-24',s); assert s2!=s
open('sitemap.xml','w',encoding='utf8',newline='').write(s2)
