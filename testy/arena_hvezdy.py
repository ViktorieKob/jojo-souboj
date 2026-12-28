# Hvězdy po výhře: uloží se, ukážou na mapě a přežijí nové načtení? V poctivé hře i v testu, a zůstane test mimo skutečný postup?
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={azStart,azKonec,azHot,azSt,mH,mD,mAll,save,map,get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
open(D+'hv.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':395,'height':859});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort())
    def nacti():pg.goto(f'file://{D}hv.html');pg.wait_for_timeout(500)
    def hraj(i,zas,kom):pg.evaluate(f"()=>{{J.azStart({i},1);J.AZ.hit={zas};J.AZ.km={kom};J.azKonec(1)}}");pg.wait_for_timeout(1500);pg.click('#card [data-az=s]');pg.wait_for_timeout(500)
    st=lambda n:pg.evaluate("n=>JSON.stringify({mapa:J.mH()[n],svet:J.mAll((n-1)/10|0),nahore:document.querySelector('#ms').textContent.trim(),skutecne:J.azSt()[n],postup:J.azHot()})",n)
    nacti();hraj(0,1,99);print('poctivě level 1',st(1));nacti();print('po načtení',st(1))
    pg.evaluate("J.sv.tu.l=1;J.sv.t.l=1;J.save()");hraj(43,1,99);print('test level 44',st(44));nacti();print('po načtení',st(44))
    hraj(43,0,99);print('test podruhé, bez zásahu',st(44));pg.evaluate("J.sv.t.l=0;J.save()");print('test vypnutý',st(44));print('level 1 pořád',st(1));print('chyby',er);b.close()
