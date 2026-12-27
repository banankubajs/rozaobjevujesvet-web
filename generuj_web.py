import os,html
OUT='.'
STORE='https://play.google.com/store/apps/details?id=cz.roza.objevujesvet'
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
.policy{max-width:760px}
.get{text-align:center;margin:18px 0}
.btn{display:inline-block;background:#24803a;color:#fff;font-weight:bold;font-size:1.25rem;text-decoration:none;padding:14px 30px;border-radius:999px;box-shadow:0 4px 12px rgba(0,0,0,.2)}
.btn:hover,.btn:focus{background:#1b6b2e}'''
T={
'cs':dict(lang='cs',title='Róza objevuje svět',other='en/',otherlbl='English',
 lead='Hra pro nejmenší děti od 3 let. Róza si každý den vyzkouší jiné povolání: zmrzlinářku, hasičku, kavárnici, prodavačku, veterinářku a jeřábnici. Hra se ovládá jednoduše prstem a dítě nemusí umět číst.',
 jobs='Šest povolání',caps=['Zmrzlinářka','Hasička','Veterinářka','Jeřábnice','Kavárnice','Prodavačka'],
 more='Domeček, farma a ZOO',moretxt='O víkendu má Róza volno: hraje si se zvířátky v domečku, stará se o zvířata na farmě nebo jde do ZOO. Tlačítko Hrát začne dnešním dnem a každý den v týdnu přinese něco jiného.',
 par='Pro rodiče',parl=['Bez reklam a bez odkazů ven z aplikace.','Zmrzlinářka a Jeřábnice jsou zdarma, celou hru odemkne jeden nákup chráněný kontrolou pro dospělé.','Hraje se bez internetu a bez registrace, hra nesbírá osobní údaje.','Rodičovský časovač: když čas vyprší, dítě v klidu dohraje kolo a obrazovka se setmí na „Čas na pauzu“.','Čeština a angličtina, skutečné zvuky zvířat, žádný spěch a žádné prohrávání.','Na telefonu i tabletu s Androidem, hraje se na šířku.'],
 get='Kde hru najdete',gettxt='Hra je ke stažení na Google Play pro telefony a tablety s Androidem.',btn='Stáhnout na Google Play',
 contact='Kontakt',privacy='Zásady ochrany soukromí',privfile='zasady-ochrany-soukromi.html',terms='Podmínky použití',termsfile='podminky-pouziti.html',copy='© 2026 Jakub Průcha. Všechna práva vyhrazena.',
 who='Jakub Průcha, IČO 30384567, podnikatel zapsaný v živnostenském rejstříku<br>Sídlo: Nýřanská 1294/38, 323 00 Plzeň',home='Zpět na hlavní stránku'),
'en':dict(lang='en',title='Róza discovers the world',other='../',otherlbl='Česky',
 lead='A game for the youngest children, aged 3 and up. Every day Róza tries a different job: ice cream seller, firefighter, barista, shop assistant, vet and crane operator. The game is played simply with a finger, and children do not need to know how to read.',
 jobs='Six jobs',caps=['Ice cream seller','Firefighter','Vet','Crane operator','Barista','Shop assistant'],
 more='House, farm and zoo',moretxt='On the weekend Róza has time off: she plays with her animal friends at home, looks after the animals on the farm or visits the zoo. The Play button starts with today, and each day of the week brings something new.',
 par='For parents',parl=['No ads and no links out of the app.','The ice cream seller and the crane operator are free; a single purchase behind a grown-up check unlocks the whole game.','Played offline and without registration; the game collects no personal data.','Parent timer: when time is up, the child calmly finishes the round and the screen turns to night with "Time for a break".','English and Czech, real animal sounds, no rush and no losing.','For Android phones and tablets, played in landscape.'],
 get='Where to get it',gettxt='The game is available on Google Play for Android phones and tablets.',btn='Get it on Google Play',
 contact='Contact',privacy='Privacy policy',privfile='privacy.html',terms='Terms of use',termsfile='terms.html',copy='© 2026 Jakub Průcha. All rights reserved.',
 who='Jakub Průcha, company ID (IČO) 30384567, a sole trader in the Czech Trade Register<br>Registered address: Nýřanská 1294/38, 323 00 Plzeň, Czech Republic',home='Back to the main page'),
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
    btn=f'<p class="get"><a class="btn" href="{STORE}">{t["btn"]}</a></p>'
    b=f'''<p class="lead">{html.escape(t['lead'])}</p>
{btn}
<img class="banner" src="{pre}img/banner-{l}.jpg" alt="{html.escape(t['title'])}">
<h2>{t['jobs']}</h2><div class="grid">{g}</div>
<h2>{t['more']}</h2><p>{html.escape(t['moretxt'])}</p>
<h2>{t['par']}</h2><div class="card"><ul>{''.join('<li>'+html.escape(x)+'</li>' for x in t['parl'])}</ul></div>
<h2>{t['get']}</h2><p>{t['gettxt']}</p>{btn}
<h2>{t['contact']}</h2><p>{t['who']}<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>'''
    return page(t,b,t['title'],pre)
PCS='''<h2>Zásady ochrany soukromí</h2><p><b>Platné od 24. 12. 2026</b></p>
<p>Hru „Róza objevuje svět“ vytvořil Jakub Průcha. Hra je určena pro malé děti a autor bere ochranu jejich soukromí vážně.</p>
<p><b>Jaké údaje hra sbírá:</b> žádné. Hra sama nesbírá, neodesílá ani nesdílí žádné osobní údaje dětí ani dospělých. Nepoužívá reklamy, analytické nástroje, sledování ani cookies. Jedinou službou třetí strany v aplikaci je Google Play, přes který se celá hra kupuje. Nevyžaduje registraci ani přihlášení.</p>
<p><b>Oprávnění a internet:</b> aplikace nežádá o přístup k fotoaparátu, mikrofonu, poloze ani kontaktům. Hraje se bez internetu, připojení je potřeba jen pro nákup. Knihovna Google Play pro nákupy přidává do aplikace oprávnění k nákupům a k internetu a může společnosti Google odesílat technické (diagnostické) údaje o fungování nákupů. Autor k nim nemá přístup.</p>
<p><b>Co se ukládá jen v zařízení:</b> hra si přímo v telefonu nebo tabletu pamatuje nastavení (jazyk, zvuk, rodičovský časovač), potvrzení podmínek a to, kde je dítě ve hře. Tato nastavení nikdy neopouštějí zařízení a autor k nim nemá přístup. Smažou se odinstalováním aplikace.</p>
<p><b>Nákup v aplikaci:</b> část hry je zdarma a celou hru lze odemknout jedním jednorázovým nákupem. K nákupu se dítě nedostane omylem, chrání ho kontrola pro dospělé. Platbu zpracovává Google Play podle svých <a href="https://policies.google.com/privacy?hl=cs">zásad ochrany soukromí</a>. Hra se od Google Play v zařízení dozví jen to, jestli je celá hra koupená, a uloží si to v zařízení. Platební údaje hra nevidí a neukládá. Autor vidí v přehledu prodejů Google Play jen údaje o objednávce, které mu Google zpřístupní.</p>
<p><b>Odkazy:</b> hra neobsahuje reklamy ani odkazy na jiné stránky.</p>
<p><b>Zabezpečení:</b> nastavení hry je uložené v úložišti, které Android chrání před ostatními aplikacemi. Komunikace s Google Play je šifrovaná. K e-mailům a k přehledu objednávek má přístup jen autor.</p>
<p><b>Hlášení o pádech:</b> kdo má v Androidu zapnuté sdílení údajů o používání a diagnostice, od toho může Google sbírat technické údaje o pádech a rychlosti aplikace. Autor je vidí bez jména uživatele, například podle verze Androidu a modelu zařízení. Sdílení jde vypnout v nastavení Androidu.</p>
<p><b>Jak dlouho se údaje drží:</b> nastavení hry do odinstalování. E-maily autor smaže po vyřízení. Údaje o objednávkách drží jen po dobu, kterou vyžadují daňové a účetní zákony.</p>
<p><b>Vaše práva (GDPR):</b> když autorovi napíšete nebo hru koupíte, zpracovává jako správce váš e-mail, obsah zprávy a údaje o objednávce, které mu zpřístupní obchod. Slouží k vyřízení dotazu (oprávněný zájem) a k daním a účetnictví (zákonná povinnost). Údaje neprodává. E-mailovou schránku a Google Play provozuje Google, který může údaje zpracovávat i mimo EU podle svých zásad. Máte právo na přístup k údajům, opravu, výmaz, omezení zpracování, přenositelnost a námitku, stačí napsat na e-mail níže. Stížnost můžete podat u Úřadu pro ochranu osobních údajů (<a href="https://uoou.gov.cz">uoou.gov.cz</a>).</p>
<p><b>Děti:</b> hra nesbírá osobní údaje dětí. Hra je v souladu se Zásadami Google Play pro rodiny.</p>
<p><b>Tato webová stránka</b> nepoužívá cookies ani analytické nástroje.</p>
<p><b>Změny:</b> nová verze zásad bude zveřejněna na této stránce s novým datem.</p>
<p><b>Kontakt:</b> <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a></p><p><a href="./">Zpět na hlavní stránku</a></p>'''
PEN='''<h2>Privacy policy</h2><p><b>Effective date: 24 December 2026</b></p>
<p>The game "Róza discovers the world" (Czech title "Róza objevuje svět") was created by Jakub Průcha. The game is made for young children and the author takes their privacy seriously.</p>
<p><b>What data the game collects:</b> none. The game itself does not collect, transmit or share any personal data of children or adults. It contains no ads, analytics, tracking or cookies. The only third-party service in the app is Google Play, which is used to buy the whole game. No registration or sign-in is needed.</p>
<p><b>Permissions and internet:</b> the app does not ask for access to the camera, microphone, location or contacts. The game is played offline; a connection is needed only for the purchase. The Google Play library for purchases adds the billing and internet permissions to the app and may send Google technical (diagnostic) data about how purchases work. The author has no access to it.</p>
<p><b>What is stored only on the device:</b> the game remembers its settings (language, sound, parent timer), the confirmation of the terms and the child's place in the game on the phone or tablet itself. This data never leaves the device and the author has no access to it. It is deleted when the app is uninstalled.</p>
<p><b>In-app purchase:</b> part of the game is free and the whole game can be unlocked with a single one-time purchase. A grown-up check keeps children from buying by accident. The payment is processed by Google Play under its <a href="https://policies.google.com/privacy?hl=en">privacy policy</a>. On the device, Google Play only tells the game whether the whole game has been bought, and the game remembers this on the device. The game never sees or stores payment details. In the Google Play sales overview the author sees only the order details Google makes available.</p>
<p><b>Links:</b> the game has no ads and no links to other websites.</p>
<p><b>Security:</b> the game settings are kept in storage that Android protects from other apps. Communication with Google Play is encrypted. Only the author has access to the e-mails and the order overview.</p>
<p><b>Crash reports:</b> if sharing of usage and diagnostics data is turned on in Android, Google may collect technical data about crashes and speed of the app. The author sees it without the name of the user, for example by Android version and device model. Sharing can be turned off in the Android settings.</p>
<p><b>How long data is kept:</b> the game settings until the game is uninstalled. The author deletes e-mails once they are dealt with. Order details are kept only as long as tax and accounting laws require.</p>
<p><b>Your rights (GDPR):</b> when you write to the author or buy the game, the author is the controller of your e-mail address, the content of your message and the order details the store makes available. They are used to answer you (legitimate interest) and for taxes and accounting (legal obligation). The data is never sold. The mailbox and Google Play are run by Google, which may process data outside the EU under its own policy. You have the right of access, rectification, erasure, restriction, portability and objection; just write to the e-mail below. You can lodge a complaint with the Czech Office for Personal Data Protection (<a href="https://uoou.gov.cz">uoou.gov.cz</a>) or the authority in your country.</p>
<p><b>Children:</b> the game does not collect personal data from children. The game complies with the Google Play Families policy.</p>
<p><b>This website</b> uses no cookies or analytics.</p>
<p><b>Changes:</b> a new version of this policy will be posted on this page with a new date.</p>
<p><b>Contact:</b> <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a></p><p><a href="./">Back to the main page</a></p>'''
TCS='''<h2>Podmínky použití</h2><p><b>Platné od 24. 12. 2026</b></p>
<p><b>Kdo hru nabízí:</b> hru „Róza objevuje svět“ vytvořil a nabízí Jakub Průcha, podnikatel zapsaný v živnostenském rejstříku, IČO 30384567, se sídlem Nýřanská 1294/38, 323 00 Plzeň, Česká republika. Kontakt: <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a>.</p>
<p><b>Pro koho hra je:</b> hra je určena pro děti od 3 let. Malé děti by si měly hrát pod dohledem rodiče nebo jiné dospělé osoby. Doporučujeme hrát v kratších časových úsecích a dělat přestávky; k tomu slouží rodičovský časovač ve hře. Rodič odpovídá za to, jak a jak dlouho dítě zařízení používá.</p>
<p><b>Souhlas rodiče:</b> s podmínkami souhlasí za dítě rodič nebo jiný zákonný zástupce. Potvrdí to při prvním spuštění hry. Nákup smí provést jen dospělý.</p>
<p><b>Zdraví a epilepsie:</b> malá část lidí může mít při sledování blikajícího světla nebo obrazovky epileptický záchvat, i když ho dřív nikdy neměla. Hra je klidná a rychlému blikání se vyhýbá, úplně ale riziko vyloučit nejde. Má-li dítě nebo někdo v rodině epilepsii, poraďte se před hraním s lékařem. Při závrati, poruše vidění, záškubech nebo zmatenosti hru hned vypněte a vyhledejte lékaře.</p>
<p><b>Licence:</b> stažením hry získáváte nevýhradní právo hru používat pro osobní, nekomerční účely. Hra, její grafika, zvuky a texty jsou chráněny autorským právem. Není dovoleno hru kopírovat, upravovat, prodávat ani dále šířit. Není dovoleno hru zpětně překládat ani rozebírat její kód. To vše platí, pokud zákon výslovně nedovoluje jinak.</p>
<p><b>Hra zdarma a odemčení celé hry:</b> základní část hry je zdarma. Zbytek hry je možné odemknout jednorázovým nákupem v aplikaci. Nákup je chráněn rodičovským zámkem, nejde o předplatné a neopakuje se. Nákup zpracovává Google Play podle svých podmínek; cena včetně DPH je uvedena v Google Play před potvrzením nákupu. Odemčení platí pro účet Google, ze kterého byl nákup proveden, a lze jej obnovit po přeinstalování hry. V zemích Evropského hospodářského prostoru kupujete od společnosti Google Commerce Limited podle <a href="https://play.google.com/intl/cs_cz/about/play-terms/">podmínek Google Play</a>. Vrácení peněz se řídí <a href="https://support.google.com/googleplay/answer/15576634?hl=cs">pravidly Google Play</a>.</p>
<p><b>Odpovědnost:</b> hru poskytujeme tak, jak je, a snažíme se, aby fungovala bez chyb. Nemůžeme zaručit, že bude fungovat na každém zařízení. Nic v těchto podmínkách neomezuje práva, která vám jako spotřebiteli dává zákon.</p>
<p><b>Aktualizace a platnost:</b> hru můžeme aktualizovat, opravovat a měnit. Kdyby některá část podmínek neplatila, ostatní platí dál.</p>
<p><b>Reklamace a spory:</b> s problémem nebo reklamací se obraťte na uvedený e-mail. Spotřebitel může spor řešit i mimosoudně u České obchodní inspekce (<a href="https://coi.gov.cz/informace-o-adr/">coi.gov.cz/informace-o-adr</a>). Tyto podmínky se řídí právem České republiky; spotřebitelům zůstává ochrana, kterou jim dává právo státu, kde žijí.</p>
<p><b>Změny:</b> nová verze podmínek bude zveřejněna na této stránce s novým datem.</p><p><a href="./">Zpět na hlavní stránku</a></p>'''
TEN='''<h2>Terms of use</h2><p><b>Effective date: 24 December 2026</b></p>
<p><b>Who offers the game:</b> the game "Róza discovers the world" (Czech title "Róza objevuje svět") is created and offered by Jakub Průcha, a sole trader registered in the Czech Republic, company ID (IČO) 30384567, registered address Nýřanská 1294/38, 323 00 Plzeň, Czech Republic. Contact: <a href="mailto:jakubpruchaa@gmail.com">jakubpruchaa@gmail.com</a>.</p>
<p><b>Who the game is for:</b> the game is made for children aged 3 and up. Young children should play under the supervision of a parent or another adult. We recommend short play sessions with breaks; the parent timer in the game helps with this. Parents are responsible for how and how long the child uses the device.</p>
<p><b>Parental consent:</b> a parent or legal guardian accepts these terms on behalf of the child. They confirm it when the game is started for the first time. Only an adult may make the purchase.</p>
<p><b>Health and epilepsy:</b> a small number of people may have an epileptic seizure when looking at flashing lights or a screen, even if they have never had one before. The game is calm and avoids rapid flashing, but the risk cannot be ruled out completely. If your child or anyone in the family has epilepsy, ask a doctor before playing. In case of dizziness, altered vision, twitching or confusion, stop the game at once and see a doctor.</p>
<p><b>Licence:</b> by downloading the game you receive a non-exclusive right to use it for personal, non-commercial purposes. The game, its graphics, sounds and texts are protected by copyright. You may not copy, modify, sell, redistribute, decompile or reverse engineer the game unless the law expressly allows it.</p>
<p><b>Free game and full unlock:</b> the basic part of the game is free. The rest of the game can be unlocked with a one-time in-app purchase. The purchase is protected by a parental gate; it is not a subscription and does not repeat. The purchase is processed by Google Play under its terms; the price including VAT is shown in Google Play before you confirm. The unlock applies to the Google account used for the purchase and can be restored after reinstalling the game. In the European Economic Area you buy from Google Commerce Limited under the <a href="https://play.google.com/about/play-terms/">Google Play terms</a>. Refunds follow the <a href="https://support.google.com/googleplay/answer/15576634?hl=en">Google Play rules</a>.</p>
<p><b>Liability:</b> the game is provided as is and we do our best to make it work without errors. We cannot guarantee it will work on every device. Nothing in these terms limits the rights you have as a consumer under the law.</p>
<p><b>Updates and validity:</b> we may update, fix and change the game. If any part of these terms is not valid, the rest still applies.</p>
<p><b>Complaints and disputes:</b> please send any problem or complaint to the e-mail above. Consumers in the Czech Republic can also use out-of-court dispute resolution at the Czech Trade Inspection Authority (<a href="https://coi.gov.cz/en/information-about-adr/">coi.gov.cz/en/information-about-adr</a>). These terms are governed by Czech law; consumers keep the protection given by the law of the country where they live.</p>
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
