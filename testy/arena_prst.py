# Aréna opravdovými tahy v běžící hře: pohyb přesně tahem, stání = yoyo stojí, smyčka kolem uzlu, speciál klepnutím, přepínání her
import math
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={settings,go,get AZ(){return AZ},get G(){return G},get sv(){return sv},get scr(){return scr}};let lt=0;",1)
open(D+'ap.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':320,'height':568});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ap.html');pg.wait_for_timeout(600)
    pg.click('#play');pg.wait_for_timeout(500);S="[J.AZ.x|0,J.AZ.y|0,+J.AZ.e.toFixed(2),+J.AZ.w.toFixed(0)]";pg.evaluate("J.AZ.zi=99");print('start',pg.evaluate(S))
    pg.mouse.move(100,300);pg.mouse.down()
    for i in range(24):pg.mouse.move(100+i*4,300);pg.wait_for_timeout(16)
    print('po tahu 92 px doprava',pg.evaluate(S));pg.wait_for_timeout(3000);print('po 3 s klidu',pg.evaluate(S))
    pg.evaluate("J.AZ.E=[];J.AZ.sn=9;J.AZ.H=[[J.AZ.x,J.AZ.y]];window.c0=J.AZ.ch;J.AZ.E.push({t:'uz',x:J.AZ.x,y:J.AZ.y-46,vx:0,vy:0,hp:1,hm:1,r:14,z:0,a:0,c:9,w:9,f:0,h:0,s:0});")
    k=320/393;r=46*k/1.3
    for i in range(46):
        a=math.pi/2+i/42*2*math.pi;pg.mouse.move(192+math.cos(a)*r,300+(math.sin(a)-1)*r);pg.wait_for_timeout(16)
    pg.wait_for_timeout(200);print('smyčka chytila',pg.evaluate("J.AZ.ch-window.c0"));pg.mouse.up()
    pg.evaluate("J.AZ.nab=J.AZ.V.nb;J.AZ.ko9=[0,1,2]");pg.wait_for_timeout(100);pg.mouse.click(160,300);pg.wait_for_timeout(150);print('speciál klepnutím',pg.evaluate("[J.AZ.nab,Object.keys(J.AZ.bf)]"))
    print('snímek ms',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>++n<12?requestAnimationFrame(f):r((performance.now()-t)/12|0);f()})"))
    for h in('0','1','2'):
        pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu');J.settings()");pg.click(f'[data-hr="{h}"]');pg.wait_for_timeout(150);pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu')");pg.click('#play');pg.wait_for_timeout(500);print('hra',h,pg.evaluate("[J.sv.hr,J.scr,!!J.G]"))
    print('chyby',er);b.close()
