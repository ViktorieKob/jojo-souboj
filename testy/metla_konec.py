# rozpad Velké Metly: rána urazí kousky, poslední rána ji rozebere a kousky dopadnou na zem. python3 metla_konec.py snimek.png
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/metk.html','w').write(t);I=[];ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':874,'height':402});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/metk.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.eq='donut';sv.own.donut=1;SK_();for(let i=1;i<=10;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2'))e.style.display='none'}")
    sn=lambda n:pg.evaluate("n=>{J.G('g.clearRect(0,0,W,H)');EV(`for(let i=0;i<${n};i++){P.im=1;T+=1/60;if(!(Q.HST1>0))krok(1/60);else Q.HST1-=1/60;J.G('g.clearRect(0,0,W,H)');kresli(1/60)}`)}",n)
    pg.evaluate("EV(`hraj(9);na(66);P.im=9;kulT(99)`)");sn(70)
    print(pg.evaluate("EV(`[B.st,B.hp,Math.round(B.x),Math.round(B.y)]`)"))
    for co,n in(("bosRana(12,'shora',B.x,B.y+1)",7),("P.x=B.x-3;bosRana(999,'shora',B.x,B.y+1)",4),("0",14),("0",30),("0",40),("0",110)):
        pg.evaluate("c=>EV(c)",co);sn(n);pg.wait_for_timeout(60);r=pg.evaluate("EV(`[B.st,Math.round(B.hp),RO1.length,L.bs&&1]`)");print(co[:24],r)
        pg.screenshot(path='/tmp/w9/mk.png');I.append(Image.open('/tmp/w9/mk.png').convert('RGB'))
        ch+=(co!='0' and r[2]<5)
    print(er[:3]);b.close()
o=Image.new('RGB',(1752,3*405))
for k,m in enumerate(I):o.paste(m,(k%2*878,k//2*405))
o.save(sys.argv[1]);print('CHYB',ch+len(er))
