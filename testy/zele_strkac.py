# želé: narážet z obou stran, tlačit do něj, padat na různá místa, nechat být. Yoyo nesmí být uvnitř, stát, ani se zaseknout. Fotí průběh do /tmp/w9/zele.png
import subprocess
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST_)requestAnimationFrame(loop);const dt=window.ST_?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/zele.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395},device_scale_factor=1.5);er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/zele.html');pg.wait_for_timeout(900)
    pg.evaluate("s=>{window.ST_=0;J.EV(s)}","sv.t={l:1};skL=3;skPr=1;skZ=null;go('sk')");pg.wait_for_timeout(400);pg.evaluate("window.ST_=1;LP(performance.now())")
    KR="T+=1/120;P.im=9;krok(1/120);if(w.pn)n.pn=1;const d=Math.abs(P.x-w.x);if(!w.pn&&P.y-RY<w.y+.45&&P.y>w.y){n.min=Math.min(n.min,d)}if(P.gr&&P.y-RY>w.y+.3&&d<1.8)n.stoji++;n.vy=Math.max(n.vy,P.vy)"
    for i in range(5):
        for jm,js,kx,tm in (('zleva plnou',"P.x=w.x-6;P.vx=9","1",3),('zprava plnou',"P.x=w.x+3.4;P.vx=-9","-1",3),('stojí na něm',"P.x=w.x;P.y=w.y+2.5","0",6),('na kraj',"P.x=w.x+1.5;P.y=w.y+4","0",3),('z výšky',"P.x=w.x+.3;P.y=w.y+7;P.vy=-6","0",1.2),('namáčklé u boku',"P.x=w.x-1.75;P.y=w.y+RY+.02",'1',4)):
            r=pg.evaluate("([i,js,kx,n,KR])=>EV(`(()=>{DE=0;STAV_=-1;level(3);novy();ST='hra';const w=L.w1.filter(w=>w.t==='zel')[${i}];w.pn=null;w.z=0;P.pz1=null;P.la=null;P.gl=0;P.y=w.y+RY+.02;P.vx=P.vy=0;P.gr=0;${js};K.x=${kx};K.j=K.p=0;const n={min:9,stoji:0,vy:0,pn:0};for(let q=0;q<${n};q++){${KR}}K.x=0;return JSON.stringify([+n.min.toFixed(2),n.stoji,+n.vy.toFixed(1),+(P.x-w.x).toFixed(1)])})()`)",[i,js,kx,int(tm*120),KR])
            print(i+1,jm,'[nejblíž středu dole, kroků stojí, nejvyšší odraz, konec]',r)
    F=[];pg.evaluate("EV(`STAV_=-1;level(3);novy();ST='hra'`)")
    for js,kx,seq in (("P.x=w.x-4;P.vx=9;P.y=w.y+RY+.02","1",[24,6,6,8,16]),("P.x=w.x;P.y=w.y+3.4;P.vy=-9","0",[14,6,8,20,100]),("P.x=w.x+1.4;P.y=w.y+3;P.vy=-6","0",[20,6,8,20,60])):
        pg.evaluate("([js,kx])=>EV(`(()=>{globalThis.w=L.w1.filter(w=>w.t==='zel')[0];w.pn=null;w.z=0;w.po=0;P.pz1=null;P.vx=P.vy=0;P.gr=0;${js};K.x=${kx}})()`)",[js,kx])
        for n in seq:
            pg.evaluate("n=>EV(`(()=>{for(let q=0;q<${n};q++){T+=1/120;P.im=.1;Q.zi=9;krok(1/120)}P.im=0;cam.x=w.x+1;cam.y=2.35})()`)",n);pg.evaluate("LP(performance.now())");pg.wait_for_timeout(60);f=f'/tmp/w9/z{len(F):02d}.png';pg.screenshot(path=f,clip={'x':200,'y':110,'width':400,'height':230});F.append(f)
    print(er[:2]);subprocess.run(['montage']+F+['-tile','5x','-geometry','400x+3+3','/tmp/w9/zele.png']);b.close()
