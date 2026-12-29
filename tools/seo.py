"""Turn the one-page site into static, crawlable pages: one home per language, plus topic pages."""
import json,re,shutil,sys,html,datetime,threading,http.server,functools,os
from pathlib import Path
from playwright.sync_api import sync_playwright as PW
SRC=Path(sys.argv[1]);OUT=Path(sys.argv[2]);D='https://whoarejews.com';DAY=datetime.date.today().isoformat()
LANGS=['en','he','ar','es','zh'];LN=dict(en='EN',he='עברית',ar='العربية',es='Español',zh='中文');LOC=dict(en='en_US',he='he_IL',ar='ar_AR',es='es_ES',zh='zh_CN')
HOME=dict(
 en=('Who are the Jews? Judaism explained, with sources','What Judaism is, who Jews are, how a person joins, and what the evidence says about common myths. With numbered sources you can check.'),
 he=('מי הם היהודים ומהי יהדות? הסבר עם מקורות','מהי יהדות, מי הם היהודים, איך מצטרפים, ומה אומרות הראיות על מיתוסים נפוצים. עם מקורות ממוספרים שאפשר לבדוק.'),
 ar=('من هم اليهود وما هي اليهودية؟ شرح موثّق بالمصادر','ما هي اليهودية، ومن هم اليهود، وكيف ينضم المرء إليهم، وماذا تقول الأدلة عن الخرافات الشائعة. مع مصادر مرقّمة يمكنك التحقق منها.'),
 es=('¿Quiénes son los judíos? El judaísmo, con fuentes','Qué es el judaísmo, quiénes son los judíos, cómo se entra y qué dicen las pruebas sobre los mitos más comunes. Con fuentes numeradas que puedes comprobar.'),
 zh=('犹太人是谁？什么是犹太教？有据可查的介绍','犹太教是什么，犹太人是谁，怎样成为犹太人，常见的说法是否有证据。附有可以查证的编号来源。'))
MORE=dict(en='Topics, one page each',he='נושאים, כל אחד בדף משלו',ar='موضوعات، لكل منها صفحة',es='Temas, cada uno en su página',zh='分主题阅读')
FULL=dict(en='The full site',he='האתר המלא',ar='الموقع الكامل',es='El sitio completo',zh='完整网站')
SRCH=dict(en='Sources',he='מקורות',ar='المصادر',es='Fuentes',zh='资料来源')
# slug: (sections, {lang: title})
TOP={
'who-are-the-jews':(['who'],dict(en='Who are the Jews? People, numbers and origins',he='מי הם היהודים? עם, מספרים ומוצא',ar='من هم اليهود؟ الشعب والأعداد والأصول',es='¿Quiénes son los judíos? Pueblo, cifras y orígenes',zh='犹太人是谁？人口、分布与来源')),
'what-is-judaism':(['judaism','ideas'],dict(en='What is Judaism? Beliefs and core ideas',he='מהי יהדות? אמונות ורעיונות מרכזיים',ar='ما هي اليهودية؟ المعتقدات والأفكار الأساسية',es='¿Qué es el judaísmo? Creencias e ideas centrales',zh='什么是犹太教？信仰与核心理念')),
'how-to-become-jewish':(['joining'],dict(en='How to become Jewish: conversion step by step',he='איך מתגיירים? הגיור שלב אחר שלב',ar='كيف تصبح يهوديًا؟ خطوات اعتناق اليهودية',es='Cómo hacerse judío: la conversión paso a paso',zh='怎样成为犹太人？皈依的步骤')),
'myths-about-jews':(['myths','check'],dict(en='Myths about Jews, and what the evidence says',he='מיתוסים על יהודים, ומה אומרות הראיות',ar='خرافات عن اليهود وما تقوله الأدلة',es='Mitos sobre los judíos y lo que dicen las pruebas',zh='关于犹太人的谣言与证据')),
'holocaust-denial':(['holocaust-denial'],{'en': 'Holocaust denial: how we know what happened', 'he': 'הכחשת השואה: איך יודעים מה קרה', 'ar': 'إنكار المحرقة: كيف نعرف ما حدث', 'es': 'Negación del Holocausto: cómo sabemos lo que ocurrió', 'zh': '否认大屠杀：我们如何知道真相'}),
'blood-libel':(['blood-libel'],{'en': 'Blood libel: what it is and why it is false', 'he': 'עלילת הדם: מה זה ולמה זה שקר', 'ar': 'فرية الدم: ما هي ولماذا هي كذب', 'es': 'Libelo de sangre: qué es y por qué es falso', 'zh': '血祭诽谤：它是什么，为什么是谎言'}),
'protocols-of-the-elders-of-zion':(['protocols-of-the-elders-of-zion'],{'en': 'Protocols of the Elders of Zion: the forgery explained', 'he': 'הפרוטוקולים של זקני ציון: סיפור הזיוף', 'ar': 'بروتوكولات حكماء صهيون: قصة التزوير', 'es': 'Protocolos de los Sabios de Sion: historia de una falsificación', 'zh': '《锡安长老会纪要》：一份伪造品的来历'}),
'rothschild-conspiracy-theory':(['rothschild-conspiracy-theory'],{'en': 'The Rothschild conspiracy theory: fact and legend', 'he': 'משפחת רוטשילד: העובדות והאגדה', 'ar': 'عائلة روتشيلد: الحقائق والأسطورة', 'es': 'Los Rothschild: hechos y leyenda', 'zh': '罗斯柴尔德家族：事实与传说'}),
'khazar-theory':(['khazar-theory'],{'en': 'Are Ashkenazi Jews Khazars? What the evidence says', 'he': 'האם האשכנזים הם כוזרים? מה אומרות הראיות', 'ar': 'هل الأشكناز من الخزر؟ ماذا تقول الأدلة', 'es': '¿Son jázaros los asquenazíes? Qué dicen las pruebas', 'zh': '阿什肯纳兹犹太人是哈扎尔人吗？证据怎么说'}),
'jews-from-arab-countries':(['jews-from-arab-countries'],{'en': 'Jews from Arab countries: why almost 900,000 left', 'he': 'היהודים מארצות ערב: למה עזבו כמעט 900,000', 'ar': 'يهود البلدان العربية: لماذا غادر نحو 900,000', 'es': 'Los judíos de los países árabes: por qué se fueron casi 900 000', 'zh': '阿拉伯国家的犹太人：近90万人为何离开'}),
'antisemitism-today':(['antisemitism-today'],{'en':'Antisemitism today: codes, symbols and old myths','he':'אנטישמיות היום: קודים, סמלים ומיתוסים ישנים','ar':'معاداة السامية اليوم: رموز وخرافات قديمة','es':'El antisemitismo hoy: códigos, símbolos y viejos mitos','zh':'今天的反犹主义：暗语、符号与旧谣言'}),
'why-are-jews-successful':(['success'],dict(en='Why are Jews successful? What the research shows',he='למה יהודים מצליחים? מה מראה המחקר',ar='لماذا ينجح اليهود؟ ماذا تُظهر الأبحاث',es='¿Por qué tienen éxito los judíos? Qué muestran los estudios',zh='为什么犹太人成功？研究怎么说')),
'jewish-inventions':(['inventions'],dict(en='Jewish inventors, doctors, artists and musicians',he='המצאות, תרופות, אמנות ומוזיקה: מה יהודים תרמו לעולם',ar='مخترعون وأطباء وفنانون وموسيقيون يهود',es='Inventores, médicos, artistas y músicos judíos',zh='犹太发明家、医学家、艺术家和音乐家',fr='Inventeurs, médecins, artistes et musiciens juifs',pt='Inventores, médicos, artistas e músicos judeus',it='Inventori, medici, artisti e musicisti ebrei',el='Εβραίοι εφευρέτες, γιατροί, καλλιτέχνες και μουσικοί',ja='ユダヤ人の発明家、医学者、芸術家、音楽家',ko='유대인 발명가, 의학자, 예술가, 음악가')),
'jewish-genetics':(['genetics'],dict(en='Jewish DNA: what genetic studies say about origins',he='DNA יהודי: מה אומרים מחקרי הגנטיקה על המוצא',ar='الحمض النووي لليهود: ماذا تقول الدراسات الوراثية',es='ADN judío: qué dicen los estudios genéticos',zh='犹太人的DNA：基因研究怎么说')),
'jewish-history':(['history'],dict(en='Jewish history timeline: 3,200 years in brief',he='ציר הזמן של ההיסטוריה היהודית: 3,200 שנה בקצרה',ar='التاريخ اليهودي: خط زمني لـ3200 عام',es='Historia judía: cronología de 3200 años',zh='犹太历史年表：3200年简史')),
'jewish-holidays':(['year'],dict(en='Jewish holidays and life events explained',he='חגי ישראל ומעגל החיים היהודי: הסבר קצר',ar='الأعياد اليهودية ومراحل الحياة',es='Fiestas judías y ciclo de la vida, explicados',zh='犹太节日与人生礼仪')),
'hebrew-calendar':(['calendar'],dict(en='The Hebrew calendar: how it works, and its months',he='הלוח העברי: איך הוא עובד, והחודשים',ar='التقويم العبري: كيف يعمل وما أشهره',es='El calendario hebreo: cómo funciona y sus meses',zh='希伯来历：运作方式与月份')),
'bible-and-archaeology':(['bible'],dict(en='The Hebrew Bible and archaeology: what was found',he='התנ״ך והארכיאולוגיה: מה נמצא באדמה',ar='التناخ وعلم الآثار: ماذا كشفت الحفريات',es='La Biblia hebrea y la arqueología: qué se ha hallado',zh='希伯来圣经与考古：发现了什么')),
'talmud-and-kabbalah':(['talmud'],dict(en='What are the Talmud and Kabbalah?',he='מהם התלמוד והקבלה?',ar='ما هو التلمود وما هي القبالاه؟',es='¿Qué son el Talmud y la Cábala?',zh='什么是《塔木德》和卡巴拉？')),
'judaism-christianity-islam':(['faiths'],dict(en='Judaism, Christianity and Islam: the shared root',he='יהדות, נצרות ואסלאם: השורש המשותף',ar='اليهودية والمسيحية والإسلام: الجذر المشترك',es='Judaísmo, cristianismo e islam: la raíz común',zh='犹太教、基督教与伊斯兰教的共同根源')),
'judaism-and-racism':(['racism'],dict(en='What does Judaism say about racism?',he='מה היהדות אומרת על גזענות?',ar='ماذا تقول اليهودية عن العنصرية؟',es='¿Qué dice el judaísmo sobre el racismo?',zh='犹太教如何看待种族主义？')),
'about':(['about'],dict(en='About this site and who is behind it',he='על האתר ומי עומד מאחוריו',ar='عن الموقع ومن يقف وراءه',es='Sobre este sitio y quién está detrás',zh='关于本站及其负责人')),
'questions-about-judaism':(['faq'],dict(en='Questions about Judaism: Jesus, kosher, the messiah',he='שאלות על יהדות: ישו, כשרות, משיח ועוד',ar='أسئلة عن اليهودية: يسوع والكاشير والمسيح المنتظر',es='Preguntas sobre el judaísmo: Jesús, kósher, el mesías',zh='关于犹太教的问题：耶稣、洁食、弥赛亚')),
}
DESC={'jewish-holidays':dict(en='Rosh Hashanah, Yom Kippur, Sukkot, Hanukkah, Purim, Passover and more, and the moments that mark a Jewish life, each in a few plain lines.',he='ראש השנה, יום כיפור, סוכות, חנוכה, פורים, פסח ועוד, והתחנות שמלוות חיים יהודיים. כל אחד בכמה שורות פשוטות.',ar='رأس السنة ويوم الغفران والمظال والحانوكا والبوريم والفصح وغيرها، ومحطات الحياة اليهودية، كل منها في أسطر بسيطة.',es='Rosh Hashaná, Yom Kipur, Sucot, Janucá, Purim, Pésaj y más, y los momentos que marcan una vida judía, en pocas líneas claras.',zh='犹太新年、赎罪日、住棚节、光明节、普珥节、逾越节等节日，以及犹太人生的重要时刻，用几句话讲清楚。'),
'questions-about-judaism':dict(en='Short, direct answers: pork, Jesus, heaven and hell, the messiah, Zionism, mixed marriage, women rabbis, and how to visit a synagogue.',he='תשובות קצרות וישירות: חזיר, ישו, גן עדן וגיהינום, משיח, ציונות, נישואים מעורבים, רבות נשים, ואיך מבקרים בבית כנסת.',ar='إجابات قصيرة ومباشرة: لحم الخنزير ويسوع والجنة والنار والمسيح المنتظر والصهيونية والزواج المختلط والحاخامات النساء وزيارة الكنيس.',es='Respuestas breves y directas: el cerdo, Jesús, cielo e infierno, el mesías, el sionismo, matrimonios mixtos, mujeres rabinas y cómo visitar una sinagoga.',zh='简短直接的回答：猪肉、耶稣、天堂与地狱、弥赛亚、锡安主义、通婚、女拉比，以及如何参观犹太会堂。')}
import langs6 as X6
LANGS+=X6.N
for d,x in((LN,X6.LN),(LOC,X6.LOC),(HOME,X6.HOME),(MORE,X6.MORE),(FULL,X6.FULL),(SRCH,X6.SRCH)):d.update(x)
for s,t in X6.TOP.items():TOP[s][1].update(t)
for s,t in X6.DESC.items():DESC[s].update(t)
assert all(len(v[1])==len(LANGS) for v in TOP.values()),[k for k,v in TOP.items() if len(v[1])!=len(LANGS)]
e=html.escape
def url(l,s=''):return ('/' if l=='en' else f'/{l}/')+(s+'/' if s else '')
tpl=(SRC/'index.html').read_text(encoding='utf8')
# paths work from any folder
tpl=re.sub(r'(href|src)="(fonts/|favicon|lang/|chat\.js|acc\.js)',r'\1="/\2',tpl).replace('src="img/','src="/img/').replace('="vid/','="/vid/')
styles='\n'.join(re.findall(r'<style>.*?</style>',tpl,flags=re.S))
assert '#langs button' in styles
CSS='''<style>#langs a{color:var(--pale);font:600 15px/44px var(--body);padding:0 9px;border-radius:6px;text-decoration:none}#langs a[aria-current]{background:#fff;color:var(--deep)}@media(max-width:480px){#langs a{padding:0 8px}}header b a{color:inherit;text-decoration:none}
#topics{border-top:1px solid var(--line);display:block;overflow:visible;font-size:17px}#topics ul,.srcs{margin:0}#topics ul{list-style:none;padding:0;display:grid;gap:4px 32px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}#topics a{color:var(--red);display:block;white-space:normal;line-height:1.45;text-decoration:underline;padding:10px 0;text-underline-offset:4px}
.topic h1{font-size:clamp(32px,5vw,54px)}.topic .srcs{padding-inline-start:0;list-style:none;direction:ltr;text-align:left;font-size:15px}.srcs li{padding:5px 0;overflow-wrap:anywhere}.srcs a{color:var(--red)}.srcs li:target{background:var(--tint)}.crumb{font-size:15px}.crumb a{color:inherit}.topic .fill a.r{color:#fff}</style>'''
def head(l,title,desc,slug,ld):
    u=D+url(l,slug);alts=''.join(f'<link rel="alternate" hreflang="{ "zh-Hans" if k=="zh" else k}" href="{D+url(k,slug)}">\n' for k in LANGS)
    return f'''<meta charset="utf-8">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{u}">
{alts}<link rel="alternate" hreflang="x-default" href="{D+url('en',slug)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME[l])}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}"><meta property="og:locale" content="{LOC[l]}">
<meta property="og:image" content="{D}/img/jerusalem.jpg"><meta property="og:image:width" content="1427"><meta property="og:image:height" content="785"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace('</','<\\/')}</script>
'''
NAME={}
JS=r'''([slug,secs,title])=>{const l=document.documentElement.lang,t=T[l],X=t.x,F=s=>s.replace(/\{(\d+)\}/g,(m,n)=>`<a class="r" href="#s${n}">${n}</a>`);
const w=document.createElement("div");
for(const id of secs){const c=document.getElementById(id).cloneNode(true),q=s=>c.querySelector(s);c.removeAttribute("style");
 if(c.tagName==="DETAILS"){const g=document.createElement("section");g.className="band";g.innerHTML=`<div class="in"><h2>${q("summary b").innerHTML}</h2>${q(".dpb").innerHTML}</div>`;w.append(g);continue}
 if(id==="history"){const g=document.createElement("div");g.className="fac";g.innerHTML=X.hi.i.map(x=>`<article><div><h3>${x[1]}</h3><small>${x[0]}</small></div><p>${F(x[2])}</p></article>`).join("");q("#tl").replaceWith(g);q("#ep").remove();q("#e-prev").parentElement.remove();q(".lead").remove()}
 if(id==="year"){const g=document.createElement("div");g.className="grid";g.innerHTML=X.yr.i.map(x=>`<article><h3>${x[0]}</h3><p>${F(x[1])}</p></article>`).join("");q(".wheel").replaceWith(g);q(".lead").remove()}
 if(id==="who"){const cb=q("#cb"),g=document.createElement("div");g.className="grid";g.innerHTML=[...cb.children].map((b,i)=>`<article><h3>${b.firstChild.textContent}: <bdi>${b.querySelector("span").textContent}</bdi></h3><p>${F(X.co.i[i])}</p></article>`).join("");const h=cb.parentElement;h.previousElementSibling.innerHTML=F(X.co.p.replace(/^.*?[.。]\s*/,""));h.replaceWith(g)}
 if(id==="faq")c.querySelectorAll("details").forEach(d=>{d.open=true});
 if(id==="calendar")q(".today")?.remove();
 if(id==="inventions"){c.querySelectorAll("h3").forEach(h=>h.setAttribute("aria-level","2"));c.querySelectorAll("h4").forEach(h=>h.setAttribute("aria-level","3"))}
 c.querySelectorAll('[id]:not([id^="myth-"])').forEach(x=>x.removeAttribute("id"));w.append(c)}
const h=w.querySelector("h2"),n=document.createElement("h1");n.innerHTML=h.innerHTML;h.replaceWith(n);
const used=[...new Set([...w.querySelectorAll("a.r")].map(a=>+a.textContent))].sort((a,b)=>a-b);
const lead=(w.querySelector(".lead")||w.querySelector("p")).cloneNode(true);lead.querySelectorAll(".r").forEach(a=>a.remove());
return{html:w.innerHTML,h1:n.textContent,text:lead.textContent.replace(/\s+/g," ").trim(),src:used.map(k=>[k,...SRC[k-1]]),bad:[...w.querySelectorAll('a[href^="#"]:not(.r)')].map(a=>a.outerHTML),btn:w.querySelectorAll("button,input").length}}'''
def cut(s,n):
    if len(s)<=n:return s
    c=s[:n];m=max(c.rfind(x) for x in('. ','。','؟','? '))
    return c[:m+1].strip() if m>n*.45 else c.rsplit(' ',1)[0].rstrip(',،，')+'…'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(SRC)));threading.Thread(target=sv.serve_forever,daemon=True).start()
if OUT.exists():shutil.rmtree(OUT)
shutil.copytree(SRC,OUT,ignore=shutil.ignore_patterns('.git','_headers'))
def topics(l,skip=''):return f'<nav id="topics" class="band" aria-labelledby="th"><div class="in"><h2 id="th">{MORE[l]}</h2><ul>'+''.join(f'<li><a href="{url(l,s)}">{e(v[1][l])}</a></li>' for s,v in TOP.items() if s!=skip)+'</ul></div></nav>'
def langs(l,slug):return ''.join(f'<a href="{url(k,slug)}" lang="{k}" hreflang="{k}"{" aria-current=\"page\"" if k==l else ""}>{LN[k]}</a>' for k in LANGS)
start=tpl.index('const set=(k,save)');end=tpl.index('}\n</script><script src="/chat.js">')
with PW() as p:
    b=p.chromium.launch()
    for l in LANGS:
        g=b.new_page(locale='en-US');g.goto(f'http://127.0.0.1:{sv.server_port}/index.html#{l}');g.wait_for_timeout(500)
        got=g.evaluate('''()=>{document.querySelectorAll("#main .today").forEach(x=>x.innerHTML="");const o={};for(const k of["skip","nav","h1","hl","pick","cap","main"])o[k]=document.getElementById(k).innerHTML;o.name=T[document.documentElement.lang].name;const s=x=>x.replace(/\\{\\d+\\}/g,"").replace(/<[^>]+>/g,"");o.faq=T[document.documentElement.lang].x.fq.i.map(x=>[s(x[0]),s(x[1])]);o.priv=0;return o}''')
        NAME[l]=got['name'];title,desc=HOME[l];rtl='rtl' if l in('he','ar') else 'ltr'
        n=tpl;n=re.sub(r'<html[^>]*>',f'<html lang="{l}" dir="{rtl}">',n,count=1)
        h0=n.index('<head>')+6;h1=n.index('<meta name="viewport"')
        site={"@type":"WebSite","@id":D+"/#site","url":D+"/","name":NAME[l],"alternateName":["Who Are Jews","whoarejews.com"],"inLanguage":LANGS,"publisher":{"@type":"Person","name":"Amnon Hezkiya"}}
        n=n[:h0]+head(l,title,desc,'',[site,{"@type":"WebPage","url":D+url(l),"name":title,"description":desc,"inLanguage":l,"isPartOf":{"@id":D+"/#site"}}])+n[h1:]
        n=n.replace('</head>',CSS+'</head>',1)
        n=re.sub(r'(<a id="skip"[^>]*>)',lambda m:m[1]+got['skip'],n,count=1)
        for a,c in(('<b id="name">',e(got['name'])),('<nav id="nav">',got['nav']),('<div id="langs">',langs(l,'')),('<h1 id="h1">',got['h1']),('<p id="hl">',got['hl']),('<div class="pick" id="pick">',got['pick']),('<div id="cap" aria-live="polite">',got['cap'])):
            assert n.count(a)==1,a;n=n.replace(a,a+c)
        assert n.count('<div id="main"></div></main>')==1
        n=n.replace('<div id="main"></div></main>','<div id="main">'+got['main'].replace('src="img/','src="/img/').replace('="vid/','="/vid/')+'</div>'+topics(l)+'</main>')
        # only the languages this page needs (English also feeds the assistant)
        keep={'en','en2','news','convert','made',l,l+'2'};n=re.sub(r'<script src="/lang/(\w+)\.js"></script>',lambda m:m[0] if m[1] in keep else '',n)
        i=n.index('$("langs").innerHTML=');j=n.index('const pop=',i)
        n=n[:i]+'$("langs").querySelectorAll("a").forEach(a=>a.onclick=()=>{try{localStorage.setItem("lang",a.lang)}catch(e){}});langSeen();\n'+n[j:]
        i=n.index('const set=(k,save)');j=n.index('}\n</script><script src="/chat.js">')
        n=n[:i]+'lang=document.documentElement.lang;render();if(location.hash.length>1)document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();\n'+n[j:]
        go='''<script>(()=>{const L=["he","ar","es","zh","fr","pt","it","el","ja","ko"],h=location.hash.slice(1);let k=L.includes(h)?h:"";if(!k&&h!=="en"){try{k=localStorage.getItem("lang")||""}catch(e){}if(!k)k=(navigator.languages||[]).map(x=>x.slice(0,2).replace("iw","he")).find(x=>x==="en"||L.includes(x))||""}if(L.includes(k))location.replace("/"+k+"/"+(h&&h!==k?"#"+h:""))})()</script>\n'''
        if l=='en':n=n.replace('<link rel="stylesheet"',go+'<link rel="stylesheet"',1)
        (OUT/url(l).strip('/')).mkdir(parents=True,exist_ok=True);(OUT/url(l).strip('/')/'index.html').write_text(n,encoding='utf8')
        for s,(secs,tt) in TOP.items():
            r=g.evaluate(JS,[s,secs,tt[l]]);assert not r['bad'],(l,s,r['bad']);assert not r['btn'],(l,s,r['btn'])
            ti=tt[l];de=DESC[s][l] if s in DESC else cut(r['text'],80 if l in('zh','ja','ko') else 158);u=D+url(l,s)
            ld=[{"@type":"FAQPage" if s.startswith('questions') else "AboutPage" if s=='about' else "WebPage","url":u,"name":ti,"description":de,"inLanguage":l,"dateModified":DAY,"isPartOf":{"@id":D+"/#site"}},site,{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":NAME[l],"item":D+url(l)},{"@type":"ListItem","position":2,"name":ti,"item":u}]}]
            if s.startswith('questions'):ld[0]["mainEntity"]=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in got['faq']]
            src=''.join(f'<li id="s{k}">[{k}] <a href="{e(v)}">{e(x)}</a></li>' for k,x,v in r['src'])
            src=f'<section class="band"><div class="in"><h2>{SRCH[l]}</h2><ol class="srcs">{src}</ol></div></section>' if src else ''
            body=r['html'].replace('src="img/','src="/img/').replace('="vid/','="/vid/')
            crumb=f'<p class="crumb"><a href="{url(l)}">{e(NAME[l])}</a> › {e(ti)}</p>'
            body=re.sub(r'(<div class="in">)',lambda m:m[1]+crumb,body,count=1)
            pg=f'''<!DOCTYPE html>
<html lang="{l}" dir="{rtl}"><head>{head(l,ti,de,s,ld)}<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="/fonts/fonts.css">
{styles}
{CSS}<script src="/acc.js"></script></head><body class="topic"><a id="skip" href="#content">{got['skip']}</a><header><div><b><a href="{url(l)}">{e(NAME[l])}</a></b><div id="langs">{langs(l,s)}</div></div></header>
<script>(()=>{{const e=document.getElementById("langs"),a=e.querySelector("[aria-current]"),r=a.getBoundingClientRect(),q=e.getBoundingClientRect();e.scrollLeft+=r.left+r.width/2-q.left-q.width/2}})()</script>
<main id="content" tabindex="-1">{body}{src}{topics(l,s)}</main><footer class="band"><div class="in"><p><a class="src" href="{url(l)}">{FULL[l]}</a> &nbsp; <a class="src" href="{url(l,'about')}">{e(TOP['about'][1][l])}</a></p></div></footer></body></html>'''
            pg=re.sub(r' &nbsp; <a class="src" href="[^"]*#accessibility"></a>','',pg)
            d=OUT/url(l,s).strip('/');d.mkdir(parents=True,exist_ok=True);(d/'index.html').write_text(pg,encoding='utf8')
            if l in('en','he'):print(l,s,len(ti),'|',r['h1'],'|',de)
        g.close()
    b.close()
def sm(l,s):return f'<url><loc>{D+url(l,s)}</loc><lastmod>{DAY}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{"zh-Hans" if k=="zh" else k}" href="{D+url(k,s)}"/>' for k in LANGS)+'</url>'
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+'\n'.join(sm(l,s) for s in ['',*TOP] for l in LANGS)+'\n</urlset>\n',encoding='utf8')
(OUT/'404.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title><link rel="stylesheet" href="/fonts/fonts.css"><style>body{{font:18px/1.6 Assistant,sans-serif;max-width:36em;margin:12vh auto;padding:0 20px}}a{{color:#a3123d;padding:8px}}</style></head><body><main><h1>Page not found</h1><p>'+' '.join(f'<a href="{url(k)}" lang="{k}">{LN[k]}</a>' for k in LANGS)+'</p></main></body></html>',encoding='utf8')
