# stopy z obchodu v plošinovce: python3 stopy.py ŠxV [soubor] -> /tmp/w9/st.png
import sys,subprocess
from playwright.sync_api import sync_playwright
w,h=map(int,sys.argv[1].split('x'));f=sys.argv[2] if len(sys.argv)>2 else '/home/claude/jojo-souboj/index.html'
t=open(f,encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={go,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/st.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/st.html');pg.wait_for_timeout(900);F=[]
    for q in ['','bubliny','platky','duha','stuha','ohon','zare','duhstuha','galaxie']:
        pg.evaluate("q=>J.EV(`sv.eq='donut';sv.own.donut=1;sv.ar.k['st${q}']=1;sv.ar.e.st='${q}';skL=0;skPr=1;skZ=null;go('sk')`)",q)
        pg.evaluate("()=>EV(`(()=>{na(6);P.im=0;P.vx=9;K.x=1;cam.x=7})()`)");pg.wait_for_timeout(260);pg.evaluate("()=>EV('P.y+=1.2;P.vy=9;P.vx=9;P.gr=0')");pg.wait_for_timeout(330)
        g=f'/tmp/w9/t{len(F)}.png';pg.screenshot(path=g);F.append(g);pg.evaluate("()=>EV('K.x=0')")
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/st.png']);b.close()
