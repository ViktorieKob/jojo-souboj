# konec levelu: výsledky, otevření balíčku, nasazení, další level, sbírka otáčená prstem, testování nemění skutečný postup
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={go,SK_,skS,skKonec,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/ko.html','w').write(t)
for vw in[(395,859),(859,395),(320,568)]:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);x=b.new_context(viewport={'width':vw[0],'height':vw[1]},has_touch=True);pg=x.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ko.html');pg.wait_for_timeout(900)
    E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    tap=lambda s:(pg.locator(s).first.tap(),pg.wait_for_timeout(350))
    E("sv.sk={v:2,po:{},pn:{},tr:{},l:{1:[1,1,1,50],2:[1,1,1,50],3:[1,1,1,50],4:[1,1,1,50]},um:{},re:{}};skL=4;skPr=1;go('sk')");pg.wait_for_timeout(400)
    E("SK_().konec();skKonec({i:4,bo:9,vse:30,zl:2,pad:1,cas:70,co:1})");pg.wait_for_timeout(2500)
    o=[E("[sv.pk.platno,scr,skHot()].join()")];tap('[data-pkz]');o.append(E("[sv.pk.platno,scr,O.ph].join()"))
    c=pg.viewport_size;pg.touchscreen.tap(c['width']/2,c['height']/2);pg.wait_for_function("J.EV(\"O.ph==='item'&&O.t>.7\")",timeout=60000)
    for _ in range(6):
        if E("O.ph")=='end':break
        pg.touchscreen.tap(c['width']/2,c['height']/2);pg.wait_for_timeout(1500)
    o.append(E("O.ph"));ne=pg.evaluate("[...document.querySelectorAll('#card button')].filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent)");o.append(ne)
    if E("document.querySelector('[data-ot]:not(:disabled)')?1:0"):tap('[data-ot]:not(:disabled)')
    o.append(E("O.L.some(q=>q.id===sv.es)"));tap('#card [data-skh="2"]');o.append(E("[scr,skP?.i].join()"))
    E("sbZ=0;sbI=0;go('sb')");pg.wait_for_timeout(400);a=E("[sbR,sbA].join()")
    r=pg.locator('#c').bounding_box();cx,cy=r['x']+r['width']/2,r['y']+r['height']/2;v=vw[1]>vw[0]
    pg.mouse.move(cx,cy);pg.mouse.down()
    for i in range(1,9):pg.mouse.move(cx+(0 if v else i*9),cy+(i*9 if v else 0))
    pg.wait_for_timeout(200);pg.mouse.up();q=E("[sbR.toFixed(2),sbA].join()");pg.wait_for_timeout(500);q2=E("[sbR.toFixed(2),sbA].join()");pg.mouse.click(cx,cy);pg.wait_for_timeout(300);o+=[a[:5],q,q2,E("sbA")]
    print(vw,o,er);b.close()
