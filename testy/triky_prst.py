# Opravdové tahy v běžící hře na malém telefonu: roztočení, level 1, přepnutí na dřívější levely
import time;t0=time.time()
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={settings,go,trU,get TR(){return TR},get G(){return G},get sv(){return sv},get scr(){return scr}};let lt=0;",1)
open(D+'tp.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':320,'height':568});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}tp.html');pg.wait_for_timeout(600);print('start',flush=True)
    pg.click('#play');pg.wait_for_timeout(1500);pg.mouse.click(160,250);pg.wait_for_timeout(300)
    for n in range(80):
        q=pg.evaluate("J.TR&&[J.TR.uz,J.TR.nat,J.TR.kon,J.TR.mam,J.TR.hod,!!J.TR.demo]")
        if n%6==0:print(n,q,round(time.time()-t0),flush=True)
        if q[2]:break
        if q[0] in('R','N'):
            pg.mouse.move(200,150);pg.mouse.down()
            for i in range(1,6):pg.mouse.move(200,150+i*36)
            pg.mouse.up();pg.wait_for_timeout(60)
        elif q[0]=='D':
            a=pg.evaluate("(()=>{const u=J.trU(),S=J.TR.S[J.TR.si].x,r=document.querySelector('canvas').getBoundingClientRect();return[30,70].map(x=>[u.X+(S+x)*u.u+r.left,u.Y+u.u+r.top])})()")
            pg.mouse.move(*a[0]);pg.mouse.down();pg.mouse.move(*a[1],steps=10);pg.wait_for_timeout(250);pg.mouse.up()
        else:pg.wait_for_timeout(200)
    print('snímek ms',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>++n<12?requestAnimationFrame(f):r((performance.now()-t)/12|0);f()})"));print(n,q,pg.evaluate("J.sv.tl"));pg.wait_for_timeout(1600);pg.click('#card [data-tr=s]');pg.wait_for_timeout(200);print(pg.evaluate("J.scr"))
    pg.evaluate("J.go('menu');J.settings()");pg.click('[data-hr="1"]');pg.wait_for_timeout(200);pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu')");pg.click('#play');pg.wait_for_timeout(700)
    print('dřívější',pg.evaluate("[J.sv.hr,J.scr,!!J.G]"),'chyby',er);b.close()
