# obraz se nesmí roztáhnout: plátna musí mít stejný poměr stran jako displej, ať se do zkušebny přijde odkudkoliv
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let SL9_=null,slvN=0;","let SL9_=null,slvN=0;window.G={x:s=>eval(s)};")
ch=0
M="""()=>{const o={};for(const q of['#skc','#skd']){const c=document.querySelector(q);if(!c||c.hidden)continue;o[q]=[c.offsetWidth,c.offsetHeight,c.width,c.height]}const c=[...document.querySelectorAll('canvas')].find(c=>c===G.x('cv'));o.cv=[c.offsetWidth,c.offsetHeight,c.width,c.height];o.wh=[G.x('W'),G.x('H')];return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for vp in((844,390),(390,844)):
        pg=b.new_page(viewport={'width':vp[0],'height':vp[1]});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
        pg.route('**/*',lambda r:r.fulfill(body=t,content_type='text/html') if r.request.url=='http://x.test/' else r.abort())
        pg.goto('http://x.test/',wait_until='commit',timeout=60000);pg.wait_for_function("window.G",timeout=60000);pg.wait_for_timeout(1000)
        E=lambda s:pg.evaluate("s=>{G.x(s+';0')}",s)
        def mer(co):
            global ch
            pg.wait_for_function("G.x('SKO&&SKO.st')==='hra'",timeout=20000);pg.wait_for_timeout(300);m=pg.evaluate(M);d=(844,390);z=[]
            for k,v in m.items():
                a=v[2]/v[3] if len(v)==4 else v[0]/v[1]
                if abs(a-d[0]/d[1])>.06 or len(v)==4 and abs(v[0]/v[1]-a)>.06:z.append((k,v))
            ch+=bool(z or er);print('CHYBA' if z or er else 'ok   ',vp,co,z,er[:2],flush=True)
        def hraj(co):
            pg.click('#zkp .zkd2 .go' if pg.locator('#zkp .zkd2 .go').count() else '#zkp [data-zkh="1"]');mer(co);pg.click('#zkp [data-zkh="0"]')
        E("sv.tu.k=1;tut=null;sv.nov=[];sv.own.donut=1;skS().be.y_donut=1;for(const s of STR)skS().be['s_'+s.id]=1;go('menu')")
        E("go('lab')");hraj('zkušebna z menu')
        E("go('menu');detail('y','donut');go('shop');detail('y','donut');shopView();go('lab')");hraj('zkušebna z obchodu')
        E("go('vys')");pg.wait_for_timeout(300);E("go('lab')");hraj('zkušebna z výstavky')
        E("go('menu');slvPust(['y_donut'],{})");pg.wait_for_timeout(1700);mer('ukázka z menu');pg.click('[data-slb=k]');hraj('zkušebna po ukázce')
        E("go('menu');detail('y','donut');go('shop');detail('y','donut');shopView();slvPust(['y_donut'],{})");pg.wait_for_timeout(500);mer('ukázka z obchodu');pg.click('[data-slb=k]');hraj('zkušebna po nákupu')
        E("go('vys');slvPust(['y_donut'],{})");pg.wait_for_timeout(500);mer('ukázka z výstavky');pg.click('[data-slb=k]');hraj('zkušebna po ukázce z výstavky')
        E("skZ=null;go('menu');skW=0;go('sk');SK_().start(0)");mer('level z menu')
        pg.close()
    b.close()
print('CHYB',ch)
