# hvězdy, laso, výbuch a ozvena: bez cíle se v levelu nespálí, ve zkušebně se ukážou; sražení nepřátelé se ve zkušebně vracejí
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1);open('/home/claude/jt/bz.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/bz.html');pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-go=lab]')?.click()");pg.wait_for_timeout(500);E=lambda s:pg.evaluate("s=>EV(s)",s)
    for kde in('level','zkusebna'):
        for a in('meteory','laso','vybuch','ozvena'):
            E("cur().ab='%s';"%a+("sv.t={l:1};skL=0;skPr=1;skZ=null;go('sk')" if kde=='level' else "skZ=null;go('lab');zkSama(1)"));pg.wait_for_timeout(700)
            if kde=='level':E("na(2)")
            r=E("(()=>{ST='hra';for(const o of nep())o.pr=9;Q.nb=99;K.st=1;krok(1/120);return (Q.nb>0?'zůstalo '+Q.nb:'spotřebováno')+' střel '+Q.sr.length})()");print(kde,a,'nabití',r)
    E("nep().forEach(o=>o.pr=.1)");pg.wait_for_timeout(5000);print('nesražení po chvíli',E("nep().map(o=>+(+o.pr||0).toFixed(1)).join()"));print(er[:3]);b.close()
