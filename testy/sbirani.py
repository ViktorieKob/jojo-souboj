# sbírání: v každém světě se kousek započte jednou, tón v řadě stoupá, po pauze začne znovu, nic po sobě nenechá. python3 sbirani.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("function huCink(L,v=.16,kr=.09){","function huCink(L,v=.16,kr=.09){(window.TONY??=[]).push([L[0],v]);");open('/home/claude/jt/sb9.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':375});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/sb9.html');pg.wait_for_timeout(800)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.t={l:1};sv.eq='donut';sv.own.donut=1;SK_();go('sk')\");document.querySelector('#skn').hidden=true}")
    for w in range(17):
        r=pg.evaluate("w=>EV(`(()=>{skW=${w};DE=0;STAV_=${w*10+1};level(${w*10+1});novy();ST='hra';cam.x=P.x+2;cam.y=2.35;TONY=[];const n=7,o=[];const vz=()=>{const b=L.bo.find(b=>!b.pr)||(L.bo[0]??={i:0});b.x=P.x+.4;b.y=P.y+.3;const b0=Q.bo;b.pr=1;Q.bo++;sbVzal(b);return Q.bo-b0};for(let i=0;i<n;i++){vz();for(let q=0;q<9;q++){T+=1/60;}sbKr(9/60);kresli(1/60)}const A=TONY.filter(q=>q[1]>.05).map(q=>q[0]);const roste=A.length===n&&A.every((v,i)=>!i||v>A[i-1]);const kr=Q.rx9?.n;T+=2;TONY=[];vz();const znovu=TONY[0]?.[0]===72;for(let q=0;q<60;q++)sbKr(1/60);return[roste,znovu,!Q.sb9.length,kr===5]})()`)",w)
        if not all(r):ch+=1;print('CHYBA svět',w+1,r)
    if len(sys.argv)>1:
        pg.evaluate("()=>{J.G('g.clearRect(0,0,W,H)');EV(`(()=>{skW=0;STAV_=2;level(2);novy();ST='hra';P.y=1.6;cam.x=P.x+2;for(let i=0;i<5;i++){const b=L.bo[i]??={i};b.x=P.x+.9;b.y=P.y+.3;b.pr=1;sbVzal(b);sbKr(.07);for(const f of FXp){f.t+=.07;f.x+=f.vx*.07;f.y+=f.vy*.07}}kresli(1/60)})()`)}");pg.screenshot(path=sys.argv[1])
    print(er[:3]);b.close()
print('CHYB',ch+len(er))
