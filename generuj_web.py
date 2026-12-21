import os,html
OUT='.'
CSS='''*{box-sizing:border-box}body{margin:0;font-family:"Trebuchet MS",Arial,sans-serif;color:#2b2b2b;background:#eaf6ff;line-height:1.55}
header{background:linear-gradient(#9fd8ff,#d6f0ff);padding:28px 16px 18px;text-align:center}
header img.icon{width:96px;height:96px;border-radius:22px;box-shadow:0 4px 14px rgba(0,0,0,.15)}
h1{color:#ff7a1f;font-size:2.4rem;margin:.3em 0 .1em;text-shadow:0 2px 0 #fff}
.lead{max-width:760px;margin:0 auto;font-size:1.15rem}
nav{margin-top:10px}nav a{color:#1f6fb5;font-weight:bold;margin:0 8px}
main{max-width:980px;margin:0 auto;padding:18px 16px 40px}
.banner{width:100%;border-radius:18px;box-shadow:0 6px 20px rgba(0,0,0,.15);display:block}
h2{color:#2e8b3d;margin-top:1.6em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}
.grid figure{margin:0;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 3px 10px rgba(0,0,0,.1)}
.grid img{width:100%;display:block}.grid figcaption{padding:8px 12px;font-weight:bold}
ul{padding-left:1.2em}.card{background:#fff;border-radius:14px;padding:16px 20px;box-shadow:0 3px 10px rgba(0,0,0,.08)}
footer{text-align:center;color:#666;font-size:.9rem;padding:20px}footer a{color:#1f6fb5}
.policy{max-width:760px}'''
T={
'cs':dict(lang='cs',title='Róza objevuje svět',other='en/',otherlbl='English',
 lead='Hra pro nejmenší děti od 3 let. Róza si každý den vyzkouší jiné povolání: zmrzlinářku, hasičku, kavárnici, prodavačku, veterinářku a jeřábnici. Ovládá se jen ťuknutím prstem, nic se nemusí číst.',
 jobs='Šest povolání',caps=['Zmrzlinářka','Hasička','Veterinářka','Jeřábnice','Kavárnice','Prodavačka'],
 more='Domeček, farma a ZOO',moretxt='O víkendu má Róza volno: hraje si se zvířátky v domečku, stará se o zvířata na farmě nebo jde do ZOO. Tlačítko Hrát začne dnešním dnem a každý den v týdnu přinese něco jiného.',
 par='Pro rodiče',parl=['Bez reklam a bez odkazů ven z aplikace.','Funguje bez internetu, nežádá žádná oprávnění a nesbírá žádné údaje.','Rodičovský časovač: když čas vyprší, dítě v klidu dohraje kolo a obrazovka se setmí na „Čas na pauzu“.','Čeština a angličtina, skutečné zvuky zvířat, žádný spěch a žádné prohrávání.','Na telefonu i tabletu s Androidem, hraje se na šířku.'],
 get='Kde hru najdete',gettxt='Hra se připravuje pro Google Play. Brzy ji tu najdete.',
 contact='Kontakt',privacy='Zásady ochrany soukromí',privfile='zasady-ochrany-soukromi.html',terms='Podmínky použití',termsfile='podminky-pouziti.html',copy='© 2026 Jakub Průcha. Všechna práva vyhrazena.',
 home='Zpět na hlavní stránku'),
'en':dict(lang='en',title='Róza discovers the world',other='../',otherlbl='Česky',
 lead='A game for the youngest children, aged 3 and up. Every day Róza tries a different job: ice cream seller, firefighter, barista, shop assistant, vet and crane operator. Everything works with a simple tap and nothing needs to be read.',
 jobs='Six jobs',caps=['Ice cream seller','Firefighter','Vet','Crane operator','Barista','Shop assistant'],
 more='House, farm and zoo',moretxt='On the weekend Róza has time off: she plays with her animal friends at home, looks after the animals on the farm or visits the zoo. The Play button starts with today, and each day of the week brings something new.',
 par='For parents',parl=['No ads and no links out of the app.','Works offline, asks for no permissions and collects no data.','Parent timer: when time is up, the child calmly finishes the round and the screen turns to night with "Time for a break".','English and Czech, real animal sounds, no rush and no losing.','For Android phones and tablets, played in landscape.'],
 get='Where to get it',gettxt='The game is coming to Google Play soon.',
 contact='Contact',privacy='Privacy policy',privfile='privacy.html',terms='Terms of use',termsfile='terms.html',copy='© 2026 Jakub Průcha. All rights reserved.',
 home='Back to the main page'),
}
IMGS=['01-zmrzlinarka','02-hasicka','03-veterinarka','04-jerabnice','05-kavarnice','06-prodavacka']
EMAIL='jakubpruchaa@gmail.com'
def page(t,body,title,pre,policy=False):
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(t['lead'])}">
<link rel="icon" href="{pre}img/favicon.png"><style>{CSS}</style></head><body>
<header><a href="{pre if not policy else ('./' if t['lang']=='en' else './')}"><img class="icon" src="{pre}img/ikona.png" alt=""></a><h1>{html.escape(t['title'])}</h1>
<nav><a href="{t['other']}">{t['otherlbl']}</a> · <a href="{t['privfile']}">{t['privacy']}</a> · <a href="{t['termsfile']}">{t['terms']}</a></nav></header>
<main{' class="policy"' if policy else ''}>{body}</main>
<footer>{t['copy']} · <a href="mailto:{EMAIL}">{EMAIL}</a></footer></body></html>
'''
def index(t,pre):
    l=t['lang']
    g=''.join(f'<figure><img src="{pre}img/{l}-{n}.jpg" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for n,c in zip(IMGS,t['caps']))
    b=f'''<p class="lead">{html.escape(t['lead'])}</p><br>
<img class="banner" src="{pre}img/banner-{l}.jpg" alt="{html.escape(t['title'])}">
<h2>{t['jobs']}</h2><div class="grid">{g}</div>
<h2>{t['more']}</h2><p>{html.escape(t['moretxt'])}</p>
<h2>{t['par']}</h2><div class="card"><ul>{''.join('<li>'+html.escape(x)+'</li>' for x in t['parl'])}</ul></div>
<h2>{t['get']}</h2><p>{t['gettxt']}</p>
<h2>{t['contact']}</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>'''
    return page(t,b,t['title'],pre)
PCS='''<h2>Zásady ochrany soukromí</h2><p><b>Platné od 17. 12. 2026</b></p>
<p>Hru „Róza objevuje svět“ vytvořil Jakub Průcha. Hra je určena pro malé děti a autor bere ochranu jejich soukromí vážně.</p>
<p><b>Jaké údaje hra sbírá:</b> žádné. Hra nesbírá, neodesílá ani nesdílí žádné osobní údaje dětí ani dospělých. Nepoužívá reklamy, analytické nástroje, sledování, cookies ani služby třetích stran. Nevyžaduje registraci ani přihlášení.</p>
<p><b>Oprávnění:</b> aplikace nežádá žádná oprávnění (ani přístup k internetu, fotoaparátu, mikrofonu, poloze či kontaktům). Funguje zcela bez internetu.</p>
<p><b>Co se ukládá jen v zařízení:</b> hra si přímo v telefonu nebo tabletu pamatuje nastavení (jazyk, zvuk, rodičovský časovač) a to, kde je dítě ve hře. Tyto údaje nikdy neopouštějí zařízení a autor k nim nemá přístup. Smažou se odinstalováním aplikace.</p>
<p><b>Nákupy a odkazy:</b> hra neobsahuje nákupy ve hře ani odkazy, které by dítě vyvedly mimo aplikaci.</p>
<p><b>Děti:</b> protože hra žádné údaje nesbírá, nesbírá ani údaje dětí. Hra je v souladu se Zásadami Google Play pro rodiny.</p>
<p><b>Tato webová stránka</b> nepoužívá cookies ani analytické nástroje.</p>
<p><b>Změny:</b> nová verze zásad bude zveřejněna na této stránce s novým datem.</p>
<p><b>Kontakt:</b> <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a></p><p><a href="./">Zpět na hlavní stránku</a></p>'''
PEN='''<h2>Privacy policy</h2><p><b>Effective date: 17 December 2026</b></p>
<p>The game "Róza discovers the world" (Czech title "Róza objevuje svět") was created by Jakub Průcha. The game is made for young children and the author takes their privacy seriously.</p>
<p><b>What data the game collects:</b> none. The game does not collect, transmit or share any personal data of children or adults. It contains no ads, analytics, tracking, cookies or third-party services. No registration or sign-in is needed.</p>
<p><b>Permissions:</b> the app requests no permissions (no internet, camera, microphone, location or contacts access). It works completely offline.</p>
<p><b>What is stored only on the device:</b> the game remembers its settings (language, sound, parent timer) and the child's place in the game on the phone or tablet itself. This data never leaves the device and the author has no access to it. It is deleted when the app is uninstalled.</p>
<p><b>Purchases and links:</b> the game has no in-app purchases and no links that would take a child out of the app.</p>
<p><b>Children:</b> because the game collects no data, it collects no data from children. The game complies with the Google Play Families policy.</p>
<p><b>This website</b> uses no cookies or analytics.</p>
<p><b>Changes:</b> a new version of this policy will be posted on this page with a new date.</p>
<p><b>Contact:</b> <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a></p><p><a href="./">Back to the main page</a></p>'''
TCS='''<h2>Podmínky použití</h2><p><b>Platné od 21. 12. 2026</b></p>
<p><b>Kdo hru nabízí:</b> hru „Róza objevuje svět“ vytvořil a nabízí Jakub Průcha, fyzická osoba podnikající podle živnostenského zákona, IČO 30384567, Česká republika. Kontakt: <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a>. Adresa je uvedena v profilu vývojáře na Google Play.</p>
<p><b>Pro koho hra je:</b> hra je určena pro děti od 3 let. Malé děti by si měly hrát pod dohledem rodiče nebo jiné dospělé osoby. Doporučujeme hrát v kratších časových úsecích a dělat přestávky; k tomu slouží rodičovský časovač ve hře. Rodič odpovídá za to, jak a jak dlouho dítě zařízení používá.</p>
<p><b>Licence:</b> stažením hry získáváte nevýhradní právo hru používat pro osobní, nekomerční účely. Hra, její grafika, zvuky a texty jsou chráněny autorským právem. Není dovoleno hru kopírovat, upravovat, prodávat ani dále šířit, pokud to výslovně nepovoluje zákon.</p>
<p><b>Hra zdarma a odemčení celé hry:</b> základní část hry je zdarma. Zbytek hry je možné odemknout jednorázovým nákupem v aplikaci. Nákup je chráněn rodičovským zámkem, nejde o předplatné a neopakuje se. Nákup zpracovává Google Play podle svých podmínek; cena včetně DPH je uvedena v Google Play před potvrzením nákupu. Odemčení platí pro účet Google, ze kterého byl nákup proveden, a lze jej obnovit po přeinstalování hry. Vrácení peněz se řídí pravidly Google Play.</p>
<p><b>Odpovědnost:</b> hru poskytujeme tak, jak je, a snažíme se, aby fungovala bez chyb. Nemůžeme zaručit, že bude fungovat na každém zařízení. Nic v těchto podmínkách neomezuje práva, která vám jako spotřebiteli dává zákon.</p>
<p><b>Reklamace a spory:</b> s problémem nebo reklamací se obraťte na uvedený e-mail. Spotřebitel může spor řešit i mimosoudně u České obchodní inspekce (<a href="https://adr.coi.cz">adr.coi.cz</a>). Tyto podmínky se řídí právem České republiky; spotřebitelům zůstává ochrana, kterou jim dává právo státu, kde žijí.</p>
<p><b>Změny:</b> nová verze podmínek bude zveřejněna na této stránce s novým datem.</p><p><a href="./">Zpět na hlavní stránku</a></p>'''
TEN='''<h2>Terms of use</h2><p><b>Effective date: 21 December 2026</b></p>
<p><b>Who offers the game:</b> the game "Róza discovers the world" (Czech title "Róza objevuje svět") is created and offered by Jakub Průcha, a sole trader registered in the Czech Republic, company ID (IČO) 30384567. Contact: <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a>. The address is shown in the developer profile on Google Play.</p>
<p><b>Who the game is for:</b> the game is made for children aged 3 and up. Young children should play under the supervision of a parent or another adult. We recommend short play sessions with breaks; the parent timer in the game helps with this. Parents are responsible for how and how long the child uses the device.</p>
<p><b>Licence:</b> by downloading the game you receive a non-exclusive right to use it for personal, non-commercial purposes. The game, its graphics, sounds and texts are protected by copyright. You may not copy, modify, sell or redistribute the game unless the law expressly allows it.</p>
<p><b>Free game and full unlock:</b> the basic part of the game is free. The rest of the game can be unlocked with a one-time in-app purchase. The purchase is protected by a parental gate; it is not a subscription and does not repeat. The purchase is processed by Google Play under its terms; the price including VAT is shown in Google Play before you confirm. The unlock applies to the Google account used for the purchase and can be restored after reinstalling the game. Refunds follow the Google Play rules.</p>
<p><b>Liability:</b> the game is provided as is and we do our best to make it work without errors. We cannot guarantee it will work on every device. Nothing in these terms limits the rights you have as a consumer under the law.</p>
<p><b>Complaints and disputes:</b> please send any problem or complaint to the e-mail above. Consumers in the Czech Republic can also use out-of-court dispute resolution at the Czech Trade Inspection Authority (<a href="https://adr.coi.cz/en">adr.coi.cz</a>). These terms are governed by Czech law; consumers keep the protection given by the law of the country where they live.</p>
<p><b>Changes:</b> a new version of these terms will be posted on this page with a new date.</p><p><a href="./">Back to the main page</a></p>'''
os.makedirs(OUT+'/en',exist_ok=True)
open(OUT+'/index.html','w').write(index(T['cs'],''))
open(OUT+'/en/index.html','w').write(index(T['en'],'../'))
open(OUT+'/zasady-ochrany-soukromi.html','w').write(page(T['cs'],PCS,'Zásady ochrany soukromí – Róza objevuje svět',''))
open(OUT+'/en/privacy.html','w').write(page(T['en'],PEN,'Privacy policy – Róza discovers the world','../'))
open(OUT+'/podminky-pouziti.html','w').write(page(T['cs'],TCS,'Podmínky použití – Róza objevuje svět',''))
open(OUT+'/en/terms.html','w').write(page(T['en'],TEN,'Terms of use – Róza discovers the world','../'))
open(OUT+'/CNAME','w').write('rozaobjevujesvet.cz\n')
open(OUT+'/.nojekyll','w').write('')
