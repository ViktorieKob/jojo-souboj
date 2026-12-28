# zkušebna: skok, provázek i pohyb hned po otevření, závěs jde roztočit tahem a zastavit klepnutím
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/zk.html','w').write(t)
for vw in[(395,859),(859,395),(320,568)]:
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);x=b.new_context(viewport={'width':vw[0],'height':vw[1]},has_touch=True);pg=x.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/zk.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s);v=vw[1]>vw[0]
    E("go('lab')");pg.wait_for_timeout(700)
    def st(s):
        q=pg.locator(s).bounding_box();return q['x']+q['width']/2,q['y']+q['height']/2
    def drz(s,dx=0,dy=0,ms=350):
        a,c=st(s);pg.mouse.move(a,c);pg.mouse.down();pg.mouse.move(a-(dy if v else -dx),c+(dx if v else dy)) if dx or dy else None;pg.wait_for_timeout(ms);r=E("SK_().t.P.x.toFixed(2)+' '+SK_().t.P.y.toFixed(2)+' '+SK_().t.K.p+' '+SK_().t.K.j");pg.mouse.up();return r
    o=[]
    a,c=st('#zkc');pg.mouse.move(a,c);pg.mouse.down()
    for i in range(1,4):pg.mouse.move(a-(i*34 if v else 0),c+(0 if v else i*34));pg.wait_for_timeout(12)
    o.append(E("ZK.w.toFixed(1)+JSON.stringify(ZK.d)"));pg.mouse.up();o.append(E("ZK.w.toFixed(0)+(ZK.br||'')+JSON.stringify(ZK.d)"));pg.wait_for_timeout(200)
    # podržení s chvějícím se prstem: zastaví se, stojí i po puštění, a znovu se roztočí tahem
    pg.mouse.move(a,c);pg.mouse.down()
    for i in range(24):pg.mouse.move(a+(i%3)*2-2,c+(i%2)*3);pg.wait_for_timeout(50)
    h=[E("ZK.w.toFixed(2)")];pg.mouse.up();pg.wait_for_timeout(500);r0=E("ZK.ro+'/'+ZK.tt");pg.wait_for_timeout(400);h+=[E("ZK.w.toFixed(2)"),E("ZK.ro+'/'+ZK.tt")==r0];pg.mouse.move(a,c);pg.mouse.down()
    for i in range(1,4):pg.mouse.move(a-(i*34 if v else 0),c+(0 if v else i*34));pg.wait_for_timeout(12)
    pg.mouse.up();h.append(E("ZK.w.toFixed(1)"));o.append(('podržení',h));pg.mouse.click(a,c);pg.wait_for_timeout(2600);o.append(E("ZK.w.toFixed(1)"));n=E("cur().n+'/'+curS().n");pg.locator('[data-zkk=y]').last.tap();pg.wait_for_timeout(300);o+=[n,E("cur().n+'/'+curS().n")];pg.locator('.zkd2 .go').tap();pg.wait_for_timeout(700);o+=[drz('#skj'),drz('#skp'),drz('#skk',40,0,600),E("skZ.f")]
    pg.locator('[data-zkh="0"]').tap();pg.wait_for_timeout(400);o.append(E("skZ.f"));pg.locator('.zkh [data-go]').tap();pg.wait_for_timeout(300);o.append(E("scr+' '+W"));print(vw,o,er);b.close()
