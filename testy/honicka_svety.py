# obrázky Honičky: python3 ho.py ŠxV
import sys,subprocess
from playwright.sync_api import sync_playwright
w,h=map(int,sys.argv[1].split('x'));n=int(sys.argv[2]) if len(sys.argv)>2 else 6
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","requestAnimationFrame(loop);if(window.ST_)return;const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/ho.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ho.html');pg.wait_for_timeout(900);F=[]
    pg.evaluate("J.EV(\"sv.eq='donut';sv.own.donut=1;sv.t={l:1};skL=0;skPr=1;skZ=null;go('sk');\")");pg.wait_for_timeout(200)
    for i in range(n):
        print(pg.evaluate("""i=>EV(`(i=>{window.ST_=0;if(!i)hraj(0,4);H9.ws=[i];H9.m0=900+i*300;H9.u=i;honUsek();const o={};for(let q=0;q<700+i*170;q++){T+=1/120;if(H9.D>16||H9.D<9)H9.D=12;honBot(o);krok(1/120);ST='hra'}for(const k of i%2?['magnet','med']:['turbo','dvoj','tma'])honDej(k,k==='med'?HOV[SW][0][1]:k==='dvoj'?HOV[SW][2][1]:k==='tma'?HOV[SW][1][1]:0);for(let q=0;q<60;q++){T+=1/120;honBot(o);krok(1/120)}return [SW,P.x.toFixed(0),H9.d,H9.mi,JSON.stringify(Object.keys(H9.e))].join()})(${i})`)""",i));pg.wait_for_timeout(300);pg.evaluate("window.ST_=1");f=f'/tmp/w9/h{i}.png';pg.screenshot(path=f);F.append(f)
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/ho.png']);b.close()
