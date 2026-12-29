# co hráč opravdu VIDÍ: odehraje level a cestou fotí. python3 film.py level krok
import sys,json,subprocess
from playwright.sync_api import sync_playwright
l=int(sys.argv[1]);xs=json.loads(sys.argv[2])
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST_)requestAnimationFrame(loop);const dt=window.ST_?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/film.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/film.html');pg.wait_for_timeout(900);F=[]
    pg.evaluate("s=>{window.ST_=0;J.EV(s)}","sv.t={l:1};skL=%d;skPr=1;skZ=null;go('sk')"%l);pg.wait_for_timeout(400);pg.evaluate("window.ST_=1;LP(performance.now())");pg.wait_for_timeout(100)
    for i,(x,y) in enumerate(xs):
        pg.evaluate("([x,y])=>EV(`(()=>{P.x=${x};P.y=${y};P.vx=P.vy=0;P.im=9;K.x=0;for(let i=0;i<70;i++){T+=1/120;krok(1/120)}cam.x=P.x+1.7;cam.y=Math.max(2.35,P.y+.75)})()`)",[x,y]);pg.evaluate("LP(performance.now())");pg.wait_for_timeout(100);f=f'/tmp/w9/f{i:02d}.png';pg.screenshot(path=f);F.append(f)
    subprocess.run(['montage']+F+['-tile','3x','-geometry','690x+3+3','/tmp/w9/film.png']);b.close()
