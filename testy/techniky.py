# obrázky technik: python3 tk.py "3,6,21" ŠxV
import sys,subprocess
from playwright.sync_api import sync_playwright
w,h=map(int,sys.argv[2].split('x'))
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","requestAnimationFrame(loop);if(window.ST_)return;const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/tk.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/tk.html');pg.wait_for_timeout(900);F=[]
    pg.evaluate("J.EV(\"sv.eq='donut';sv.own.donut=1;sv.t={l:1}\")")
    for l in sys.argv[1].split(','):
        pg.evaluate("window.ST_=0");pg.evaluate("l=>J.EV(\"skL=\"+l+\";skPr=1;skZ=null;go('sk')\")",l);pg.wait_for_timeout(200)
        pg.evaluate("""()=>EV(`(()=>{const w=L.tk[0],x=w.t==='sach'?w.x+w.w/2:w.t==='spl'?w.x+1.8:w.s+2;na(x);P.im=9;if(w.t==='sach'){P.y=3.4;P.vy=0}else P.y=RY;cam.x=x+1.7;cam.y=3;for(let i=0;i<(w.t==='val'?150:w.t==='spl'?200:4);i++){T+=1/120;K.x=w.t==='val'?.55:0;P.im=9;krok(1/120)}cam.x=P.x+1.7;K.x=0})()`)""");pg.wait_for_timeout(260);pg.evaluate("window.ST_=1");f=f'/tmp/w9/k{len(F)}.png';pg.screenshot(path=f);F.append(f)
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/tk.png']);b.close()
