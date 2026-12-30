# Bez kódu je v Nastavení jen políčko. Tlačítka tvůrkyně odemkne jen její kód: python3 testovani_kod.py KÓD (do repozitáře ho nepsat)
import sys,json
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
def srv(r):
    u=r.request.url
    if 'rpc/' not in u:return r.fulfill(body=t,content_type='text/html') if '/yoyo/' in u and 'verze' not in u else r.abort()
    f=u.split('rpc/')[1];r.fulfill(json={'postup':None,'verze':0,'heslo':1,'klicu':0} if f=='nacti_yoyo' else {'verze':1} if f=='uloz_yoyo' else [] if f=='yoyo_vitrina' else {'chyba':'NESMI'})
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for tu in({},{'e':1}):
        c=b.new_context(viewport={'width':852,'height':393});pg=c.new_page();er=[];pg.on('pageerror',lambda e:'audio data' in str(e.message) or er.append(str(e.message)));c.route('**/*',srv);E=lambda s:pg.evaluate("s=>J.G(s)",s)
        pg.add_init_script("if(!localStorage.jojo7){localStorage.setItem('yoyo-ucet','%s');localStorage.setItem('jojo7','%s')}"%(json.dumps({'id':'A','k':'k','m':'Hrac'}),json.dumps({'ver':4,'auk':1,'aid':'A','tu':tu,'sk':{'v':2,'be':{'s901':1,'s902':1}}})));pg.goto('https://test.github.io/yoyo/',wait_until='commit');pg.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=30000)
        E("settings()");ok(pg.locator('#code').count()==1 and pg.locator('#card [data-a=tcard]').count()==0,'jen políčko na kód',tu)
        pg.fill('#code','spatny');pg.click('#cf button');pg.wait_for_timeout(1500);ok(pg.locator('#card [data-a=tcard]').count()==0,'špatný kód nic neodemkne')
        pg.fill('#code',sys.argv[1]);pg.click('#cf button');pg.wait_for_timeout(1500);ok(pg.locator('[data-vk=otevri],[data-dl=kk]').count()==2,'kód tvůrkyně odemkne obě tlačítka');ok(E("$('#ned').hidden")==(not tu) or not tu,'editor zůstal na svém kódu')
        E("settings()");pg.click('#card [data-a=tcard]');ok(pg.locator('[data-dl=kk]').count()==1,'Testování jde z Nastavení otevřít znovu')
        E("sv.tu.c=1;prep('c');testCard()");pg.click('[data-dl=vt]');pg.wait_for_timeout(400);ok(pg.locator('#card [data-a=tcard]').count()==0 and E("sv.coins<9e6&&!sv.bk&&!!sv.tu.e")==bool(tu),'zamknutí schová Testování, půjčené coiny zmizí, editor zůstane jak byl')
        if tu:
            pg.screenshot(path='/tmp/w9/vyp.png');pg.click('[data-dl=ve]');pg.wait_for_timeout(400);ok(E("$('#ned').hidden&&!sv.tu.e") and pg.locator('[data-dl=ve]').count()==0,'editor jde vypnout')
            pg.reload(wait_until='commit');pg.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=30000);E("go('menu')");ok(E("$('#ned').hidden&&!sv.tu.e"),'a po načtení zůstane vypnutý')
        for e in er:ok(False,e)
        c.close()
    # kódy patří účtu: přepnutí, návrat, odhlášení, hra bez účtu
    c=b.new_context(viewport={'width':852,'height':393});pg=c.new_page();er=[];pg.on('pageerror',lambda e:'audio data' in str(e.message) or er.append(str(e.message)));c.route('**/*',srv);E=lambda s:pg.evaluate("s=>J.G(s)",s)
    pg.add_init_script("if(!localStorage.jojo7){localStorage.setItem('yoyo-ucet','%s');localStorage.setItem('jojo7','%s')}"%(json.dumps({'id':'A','k':'k','m':'Hrac'}),json.dumps({'ver':4,'auk':1,'aid':'A','tu':{'e':1,'c':1},'coins':50,'sk':{'v':2,'be':{'s901':1,'s902':1}}})));pg.goto('https://test.github.io/yoyo/',wait_until='commit');pg.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=30000)
    vid=lambda:E("go('menu');!$('#ned').hidden")
    def ucet(n):E(f"acc={{id:'{n}',k:'k{n}',m:'Hrac{n}'}};lset(AK,acc);napoj();webSync();0");pg.wait_for_timeout(2500);E("$('#dar').hidden=true;0")
    ok(vid(),'stávající odemčení zůstalo účtu, který je přihlášený');E("prep('c');0");ucet('B');ok(not vid() and E("!sv.tu.c&&!sv.t.c&&sv.coins<9e6"),'druhý účet nemá nic odemčené ani půjčené')
    E("sv.tu.o=1;save()");ucet('A');ok(vid() and E("!sv.tu.o&&!!sv.tu.c&&sv.coins===50"),'první má svoje kódy i coiny zpátky',E('JSON.stringify([sv.coins,sv.tu])'));E("$('#card').hidden=true;settings()");pg.click('[data-dl=ve]');ucet('B');ok(E("!!sv.tu.o"),'druhému zůstal jeho kód');E("sv.tu.e=1;save()");ucet('A');ok(not vid(),'vypnutí platí jen pro jeden účet')
    ucet('B');E("odhlas()");pg.wait_for_timeout(3000);ok(not vid() and E("!acc&&!Object.keys(sv.tu).length"),'po odhlášení není nic odemčené');ucet('B');ok(vid(),'po přihlášení je zpátky')
    for e in er:ok(False,e)
    b.close()
print('CHYB',ch)
