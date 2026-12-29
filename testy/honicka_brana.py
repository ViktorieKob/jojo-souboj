# přechod mezi světy v Honičce: snímky těsně před branou a po ní; vypíše i zásek při stavbě. python3 honicka_brana.py od_světa do_světa
import sys,subprocess
from playwright.sync_api import sync_playwright
a,z=int(sys.argv[1]),int(sys.argv[2])
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST9)requestAnimationFrame(loop);const dt=window.ST9?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/hb.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/hb.html');pg.wait_for_timeout(900);F=[]
    pg.evaluate("J.EV(\"sv.eq='donut';sv.own.donut=1;sv.t={l:1};skL=0;skPr=1;skZ=null;go('sk');\")");pg.wait_for_timeout(300);pg.evaluate("window.ST9=1");pg.wait_for_timeout(200)
    print(pg.evaluate("([a,z])=>EV(`(()=>{hraj(0,4);H9.ws=[${a}];H9.m0=900;honUsek();H9.ws=[${z}];P.x=L.cil-16;cam.x=P.x+3;for(let i=0;i<9;i++)honStav();const o={};for(let q=0;q<40;q++){T+=1/120;H9.D=9;honBot(o);krok(1/120)}return [SW,P.x,L.cil,DILY.length]})()`)",[a,z]));pg.evaluate("LP(performance.now())")
    for i in range(12):
        r=pg.evaluate("()=>EV(`(()=>{let m=0;const o={};for(let q=0;q<22;q++){T+=1/120;H9.D=Math.max(9,Math.min(12,H9.D));honBot(o);const t=performance.now();krok(1/120);m=Math.max(m,performance.now()-t);cam.x+=(P.x+Math.max(2.6,W/H*3.2-1.9)-cam.x)*(1-Math.exp(-9/120))}return [SW,+P.x.toFixed(1),!!BR9,Math.round(m)]})()`)");pg.evaluate("LP(performance.now())");pg.wait_for_timeout(60);f=f'/tmp/w9/hb{i:02d}.png';pg.screenshot(path=f);F.append(f);print(r,end=' ')
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','690x+3+3','/tmp/w9/brana.png']);b.close()
