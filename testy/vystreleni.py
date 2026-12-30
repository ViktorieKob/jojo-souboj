# vystřelení provázku: všechny provázky se kreslí bez chyby a hra se s nimi chová přesně stejně (dosah a poloha jako bez ozdoby). python3 vystreleni.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/vy9.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':375});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/vy9.html');pg.wait_for_timeout(800)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.t={l:1};sv.eq='donut';sv.own.donut=1;SK_();go('sk')\");document.querySelector('#skn').hidden=true;for(const e of document.querySelectorAll('#sk .sko,#skh2,#skr'))e.style.display='none'}")
    F="([s,kr,u])=>{const cx=J.G('g');J.G('g.clearRect(0,0,W,H)');return EV(`(()=>{sv.es='${s}';sv.str['${s}']=1;skW=0;DE=0;STAV_=1;level(1);L.mr=[];L.vo=[];novy();ST='hra';na(6);P.gr=1;cam.x=P.x+2.5;cam.y=2.35;K.x=K.y=0;const o=[];for(let q=0;q<10;q++){T+=1/120;krok(1/120)}K.x=.8;K.y=-.45;K.p=1;K.pt=1;let m=0;for(let q=0;q<${kr};q++){T+=1/120;krok(1/120);K.x=0;K.p=K.pt=0;if(P.sv>0)m=Math.max(m,P.sd);if(${u}&&q%4===0)kresli(1/60);o.push([P.x.toFixed(4),P.y.toFixed(4),(P.sd||0).toFixed(4)])}return JSON.stringify([m,!!P.pt9,o])})()`)}"
    I=[];S=pg.evaluate("()=>J.G('Object.keys(SBY)')");V=dict()
    import json
    for s in S:
        a=json.loads(pg.evaluate(F,[s,40,1]))
        if len(S)<100 and S.index(s)%8==0:
            c=json.loads(pg.evaluate(F,[s,40,0]))
            if a[2]!=c[2]:ch+=1;print('JINÝ POHYB',s)
        if not a[0]>2 or not a[1]:ch+=1;print('CHYBA',s,a[:2])
        k=pg.evaluate("s=>J.G(`skTyp(SBY['${s}'])+' '+SBY['${s}'].k`)",s)
        if len(sys.argv)>1 and k not in V:
            V[k]=s;pg.evaluate(F,[s,14,0]);pg.evaluate("()=>EV('kresli(1/60)')");pg.evaluate("()=>{J.G('g.clearRect(0,0,W,H)');EV('T+=.05;kresli(1/60)')}");pg.screenshot(path='/tmp/w9/vy1.png');I.append(Image.open('/tmp/w9/vy1.png').convert('RGB').crop((120,60,480,330)))
    print(len(S),'provázků, druhů',len(V),list(V.items()));print(er[:3]);b.close()
    if I:
        o=Image.new('RGB',(360*6,270*-(-len(I)//6)))
        for i,m in enumerate(I):o.paste(m,(i%6*360,i//6*270))
        o.thumbnail((2000,2000));o.save(sys.argv[1])
print('CHYB',ch+len(er))
