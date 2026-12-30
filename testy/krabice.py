# krabička na pásu: nájezd po zemi z obou stran i dopad shora, zavření víka, vyskočení, lis bez krabice srazí, na konci pásu balicí stroj. python3 krabice.py
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/krab.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/krab.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\")}")
    E=lambda s:pg.evaluate("s=>EV('(()=>{'+s+'})()')",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n)
    Z="hraj(5);window.w9=L.w1.find(w=>w.t===\"lin\");window.KR=(n,x=0)=>{for(let i=0;i<n;i++){K.x=x;K.j=K.jt=0;krok(1/120)}};na(17);window.k9=w9.K.filter(k=>k.x<17).at(-1)||w9.K[0];Q.zi=3;"
    for j,z in (('zleva po zemi','P.x=k9.x-1.8;P.vx=6;KR(60,1)'),('zprava po zemi','P.x=k9.x+1.8;P.vx=-3;KR(80,-1)'),('stojím a přijede sama','P.x=k9.x+2.2;KR(170)'),('shora','P.x=k9.x+.6;P.y=4;P.gr=0;KR(90)')):
        r=E(Z+z+";const k=w9.K.find(k=>k.in);return[!!k,k&&k.vk,k&&+(P.x-k.x).toFixed(2),Q.zi]");ok(f'nástup {j} {r}',r[0] and r[1]==1 and r[3]==3)
    r=E(Z+"P.x=k9.x-1.5;P.vx=6;KR(60,1);const z=[!!w9.K.find(k=>k.in)];K.j=1;K.jt=1;krok(1/120);for(let i=0;i<14;i++){K.jt=0;krok(1/120)}z.push(!w9.K.find(k=>k.in),P.vy>4||P.y>1.5);KR(100,1);z.push(Q.zi);return z");ok(f'skok yoyo vymrští a hned se nevrátí {r}',r[:3]==[True]*3)
    r=E(Z+"P.x=k9.x-1.5;P.vx=6;KR(60,1);const z=Q.zi;let n=0,v=0;while(n<2400&&!P.mr&&Q.zi===z){KR(1);n++;if(P.x>19&&P.x<38&&P.kb1)v=1}return[v,P.x>42,Q.zi]");ok(f'pod lisy v krabičce bezpečně, konec pásu zabalí {r}',r[0]==1 and r[1])
    r=E(Z+"w9.K.length=0;w9.K.push({x:43,n:0});P.x=20;const z=Q.zi;KR(30);return[z,Q.zi,P.mr]");ok(f'lis bez krabičky srazí {r}',r[1]<r[0] or r[2])
    print(er[:2]);b.close()
print('CHYB',ch+len(er))
