# honička prstem: z hlavní stránky dovnitř, skok, konec; prohra uloží rekord a diamanty, půjčené věci ne; hlavní kód zapne vše
from playwright.sync_api import sync_playwright
import sys
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/hd.html','w').write(t)
for vw in[(395,859),(859,395)]:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);x=b.new_context(viewport={'width':vw[0],'height':vw[1]},has_touch=True);pg=x.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/hd.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s);T=lambda s,w=500:(pg.locator(s).first.tap(),pg.wait_for_timeout(w))
    P=lambda s,w:(lambda q:(pg.touchscreen.tap(q['x']+q['width']/2,q['y']+q['height']/2),pg.wait_for_timeout(w)))(pg.locator(s).bounding_box())
    o=[];T('#menu [data-ak]');o.append(E("scr+' '+document.querySelector('#card [data-hon]').disabled"));T('#card [data-go=menu]')
    E("sv.sk={v:2,po:{},pn:{},tr:{},l:{1:[1,1,1,9],2:[1,1,1,9]},um:{},re:{}};go('menu')");T('#menu [data-ak]');T('#card [data-hon="1"]',900);o.append(E("SK_().st+' '+(SK_().t.P.x>2)+' '+document.querySelector('#hom').textContent"));P('#skj',120);o.append(E("SK_().t.P.y>.7"))
    E("SK_().hon.n=2;SK_().hon.d=3;sv.ar.z=5;SK_().hon.D=2");pg.wait_for_timeout(300);P('#skp',300);o.append(E("SK_().hon.n+' '+sv.ar.z"));E("SK_().hon.D=40");pg.wait_for_timeout(700);o.append(E("SK_().st+' '+JSON.stringify(sv.ar.h)+' '+document.querySelector('#card h1').textContent"));T('#card [data-hon="1"]',700);o.append(E("SK_().st"));T('#skh2 [data-go]');o.append(E("scr"))
    print(vw,o,er);b.close()
