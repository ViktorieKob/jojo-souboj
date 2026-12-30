# mravenec s kostkou nad hlavou (skok i provázek: nejdřív cukr, pak mravenec), zvonek (dotyk, prázdná sklenice), dort v cíli na podlaze ve všech levelech. python3 opravy96.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/opr96.html','w').write(t);I=[];ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/opr96.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2'))e.style.display='none'}")
    E=lambda s:pg.evaluate("s=>EV(s)",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n)
    def foto(x):
        E(f"cam.x={x};cam.y=P.y+1.2;for(let i=0;i<2;i++){{J.G('g.clearRect(0,0,W,H)');kresli(1/60)}}");pg.screenshot(path='/tmp/w9/o9.png');I.append(Image.open('/tmp/w9/o9.png').convert('RGB'))
    # skok
    pri="skW=0;hraj(0);window.M9=L.mr.find(m=>m.ku1);na(M9.X);while(kos1(M9)<1)Q.cas+=.05;P.x=M9.X;P.y=(M9.h||0)+RY+2.6;P.vy=-3;P.im=0;Q.zi=3;Q.pad=0;"
    r=E(pri+"var n=0;for(;n<200&&!M9.nk;n++){P.x=M9.X;krok(1/120)}[M9.nk,M9.pr,P.vy>5,Q.zi]");ok(f'skok na kostku ji rozbije {r}',r[0]==1 and r[1]==0 and r[2] and r[3]==3);foto(E('P.x'))
    r=E("var n=0;for(;n<500&&!M9.pr;n++){P.x=M9.X;krok(1/120)}[M9.pr>0,Q.zi,P.mr]");ok(f'druhý skok srazí mravence, srdíčko zůstane {r}',r[0] and r[1]==3 and not r[2])
    r=E(pri+"var A=[];zab(M9);A.push(M9.nk,M9.pr);Q.HST1=0;Q.cas+=.1;zab(M9);A.push(M9.pr);Q.cas+=.4;zab(M9);A.push(M9.pr>0);A");ok(f'provázek: cukr, tentýž švih nic, další srazí {r}',r==[1,0,0,True])
    r=E(pri+"M9.nk=0;while(kos1(M9)>0)Q.cas+=.05;zab(M9);var a=[M9.nk,M9.pr>0];Q.cas+=.4;zab(M9);a.push(M9.pr>0);a");ok(f'kostka před sebou: taky dva zásahy {r}',r==[1,False,True])
    # zvonek
    r=E("hraj(6);window.S9=L.w1.find(w=>w.t==='skl');na(S9.zx);P.x=S9.zx-3;P.y=S9.Y;krok(1/120);P.x=S9.zx;P.y=S9.Y;krok(1/120);[S9.st,T-S9.cin<.1]");ok(f'zvonek dotykem zazvoní, prázdná sklenice se nezavře {r}',r==[0,True])
    r=E("var q=L.w1.find(w=>w.t==='srs');q.X=(S9.x+S9.X)/2;q.Y=1.6;S9.k9=0;S9.dt9=0;P.x=S9.zx;P.y=S9.Y;P.vy=0;krok(1/120);S9.st");ok('se sršněm uvnitř se zavře',r==1)
    E("hraj(7);na(L.cil-3.5);T+=1");foto(E('L.cil-1.5'))
    E("hraj(2);T+=1;na(62.5-2.2);for(let i=0;i<60;i++){for(const w of L.w1)if(w.t==='mle')w.nb=Math.min(1,(w.nb||0)+.1)}Q.cas=.1;for(const w of L.w1)if(w.t==='mle')w.on9=1");foto(62.5)
    E("hraj(8);T+=1;na(5)");foto(8)
    pg.set_default_timeout(90000)
    r=E("(()=>{const V=[];for(let l=0;l<170;l++){skW=l/10|0;hraj(l);const s=L.so.filter(s=>s.g&&!s.dy&&s.x<=L.cil&&s.X>=L.cil);if(s.length&&Math.abs(Math.max(0,...s.map(s=>s.Y))-cilM()[13])>.02)V.push(l+1)}return V})()");ok(f'cíl stojí na podlaze ve všech 170 levelech {r}',not r)
    print(er[:2]);b.close()
if len(sys.argv)>1:
    o=Image.new('RGB',(1524,804))
    for k,m in enumerate(I[:4]):o.paste(m,(k%2*764,k//2*404))
    o.save(sys.argv[1])
print('CHYB',ch+len(er))
