# obrázky levelů druhého světa: python3 m2.py ŠxV "level:x,level:x"  | u11.0 ukázka
import sys,subprocess
from playwright.sync_api import sync_playwright
w,h=map(int,sys.argv[1].split('x'))
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/m2.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/m2.html');pg.wait_for_timeout(900);F=[]
    J=lambda s:pg.evaluate("s=>J.EV(s)",s);J("sv.eq='donut';sv.es='vata';for(const k of['donut','faraon'])sv.own[k]=1;sv.str.vata=1;sv.t={l:1};skS().um.dvoj=skS().um.socha=skS().um.dup=1")
    for q in sys.argv[2].split('~' if '~' in sys.argv[2] else ','):
        if q[0]=='u':
            a,k=q[1:].split('.');J("skP=null;skL=%d;go('sk')"%(int(a)-1));pg.wait_for_timeout(200);J("SK_().uvPin(%s)"%k);J("for(let i=0;i<%s*60;i++){T+=1/60;SK_().krok(1/60)}"%(sys.argv[3] if len(sys.argv)>3 else '1.6'));pg.wait_for_timeout(200)
        elif q[0]=='!':J(q[1:]);pg.wait_for_timeout(int(sys.argv[3]) if len(sys.argv)>3 else 900)
        else:
            l,x=q.split(':');J("skL=%s;skPr=1;skZ=null;go('sk')"%l);pg.evaluate("([x])=>EV(`(()=>{na(${x});const s=L.so.filter(q=>q.x<${x}&&q.X>${x}&&!q.w).sort((a,b)=>b.Y-a.Y)[0];if(s)P.y=s.Y+RY;P.im=9;cam.x=${x}+1.7;for(let i=0;i<40;i++){T+=1/120;krok(1/120)}})()`)",[float(x)]);pg.wait_for_timeout(150);
        f=f'/tmp/w9/z{len(F)}.png';pg.screenshot(path=f);F.append(f)
        if h>w:subprocess.run(['mogrify','-rotate','270',f])
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/m2.png']);b.close()
