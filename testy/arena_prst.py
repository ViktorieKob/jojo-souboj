# Aréna opravdovými tahy v běžící hře: pohyb přesně tahem, stání = yoyo stojí, smyčka kolem uzlu, speciál klepnutím, přepínání her
import math
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={settings,go,get AZ(){return AZ},get G(){return G},get sv(){return sv},get scr(){return scr}};let lt=0;",1)
open(D+'ap.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':320,'height':568});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ap.html');pg.wait_for_timeout(600)
    pg.click('#play');pg.wait_for_timeout(900);print('ukázka',pg.evaluate("[J.AZ.demo,!document.querySelector('#azd').hidden]"));pg.click('#azd [data-az=j]');pg.wait_for_timeout(300);pg.evaluate("J.AZ.zi=99")
    SC="(()=>{const A=J.AZ,[k,a,b]=A.sc,r=document.querySelector('canvas').getBoundingClientRect();return[Math.round((A.x-A.cam[0])*k+a+r.left),Math.round((A.y-A.cam[1])*k+b+r.top),+A.e.toFixed(2),+A.w.toFixed(0)]})()"
    print('start',pg.evaluate(SC));pg.mouse.move(100,330);pg.mouse.down()
    for x,y in((160,330),(220,300),(220,240),(140,250)):
        pg.mouse.move(x,y,steps=12);pg.wait_for_timeout(260);q=pg.evaluate(SC);print('prst',(x,y),'yoyo od prstu',(q[0]-x,q[1]-y),'otáčky',q[2])
    m=0;pg.evaluate("J.AZ.E=[];J.AZ.sn=99")
    for i in range(110):
        pg.mouse.move(160+math.sin(i/7)*85,250+math.sin(i/14)*40);pg.wait_for_timeout(16);m=max(m,pg.evaluate("J.AZ.P=[],J.AZ.e"));
    print('rozjezd do plna',round(m,2),'vteřin',round(110*.03,1));pg.evaluate('J.AZ.sn=1')
    pg.wait_for_timeout(2500);print('po klidu',pg.evaluate(SC))
    pg.mouse.move(312,250,steps=10);pg.evaluate("window.c1=J.AZ.x");pg.wait_for_timeout(900);print('u kraje mapa jede',pg.evaluate("[J.AZ.x-window.c1|0,J.AZ.x|0]"));pg.mouse.move(160,280,steps=10);pg.wait_for_timeout(1300)
    pg.wait_for_timeout(1500);pg.evaluate("J.AZ.P=[];J.AZ.K=[];J.AZ.E=[];J.AZ.sn=9;J.AZ.H=[[J.AZ.x,J.AZ.y]];window.c0=J.AZ.ch;J.AZ.E.push({t:'uz',x:J.AZ.x,y:J.AZ.y-46,vx:0,vy:0,hp:1,hm:1,r:14,z:0,a:0,c:9,w:9,f:0,h:0,s:0})")
    q=pg.evaluate(SC);x,y=160,280
    for i in range(60):
        a=math.pi/2+i/50*2*math.pi;c=pg.evaluate("a=>{const A=J.AZ,e=A.E[0];return e?[(e.x+Math.cos(a)*46-A.x)*A.sc[0],(e.y+Math.sin(a)*46-A.y)*A.sc[0]]:null}",a)
        if not c:break
        x+=c[0];y+=c[1];pg.mouse.move(x,y);pg.wait_for_timeout(20)
    pg.wait_for_timeout(200);print('smyčka chytila',pg.evaluate("J.AZ.ch-window.c0"));pg.mouse.up()
    pg.evaluate("J.AZ.nab=J.AZ.V.nb;J.AZ.ko9=[0,1,2]");pg.wait_for_timeout(100);pg.mouse.click(160,300);pg.wait_for_timeout(150);print('speciál klepnutím',pg.evaluate("[J.AZ.nab,Object.keys(J.AZ.bf)]"))
    pg.click('[data-az="?"]');pg.wait_for_timeout(200);t0=pg.evaluate("J.AZ.t");pg.wait_for_timeout(500);print('nápověda stojí',pg.evaluate("J.AZ.t")==t0);pg.click('[data-az=p]');pg.wait_for_timeout(300);print('běží dál',pg.evaluate("J.AZ.t")>t0)
    print('snímek ms',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>++n<12?requestAnimationFrame(f):r((performance.now()-t)/12|0);f()})"))
    for h in('0','1','2'):
        pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu');J.settings()");pg.click(f'[data-hr="{h}"]');pg.wait_for_timeout(150);pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu')");pg.click('#play');pg.wait_for_timeout(500);print('hra',h,pg.evaluate("[J.sv.hr,J.scr,!!J.G]"))
    print('chyby',er);b.close()
