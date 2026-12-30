# noví nepřátelé světa 1: šnek s donutem, želíčko, co se dělí. Zásah skokem i provázkem, donut srazí ostatní, vlajka/restart je vrátí. python3 nepratele1.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/ne1.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ne1.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2'))e.style.display='none'}")
    E=lambda s:pg.evaluate("s=>EV(s)",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n)
    def foto(dx=0):
        if len(sys.argv)<2:return
        E(f"cam.x=P.x+{dx};cam.y=P.y+1.2;for(let i=0;i<2;i++){{J.G('g.clearRect(0,0,W,H)');kresli(1/200)}}");pg.screenshot(path='/tmp/w9/ne.png');I.append(Image.open('/tmp/w9/ne.png').convert('RGB'))
    st="K.x=K.y=K.p=K.j=0;const jd9=n=>{for(let i=0;i<n;i++)krok(1/120)};"
    E("skW=0;hraj(1);window.qSNE=L.mr.filter(m=>m.dr==='sne').at(-1);window.qMRA=L.mr.at(-1);na(qSNE.X-3);P.im=0");foto(3)
    r=E("P.x=qSNE.X-.5;P.y=qSNE.h+RY+1.6;P.vy=-4;P.dir=1;for(let i=0;i<200&&!qSNE.bez;i++)krok(1/120);[qSNE.pr>0,Q.dn9?.length,P.vy>4,Q.zi]");ok(f'první skok srazí jen donut {r}',not r[0] and r[1]==1 and r[2] and r[3]==E('Q.zi'));E("for(let i=0;i<20;i++)krok(1/120)");foto(2)
    r=E("P.x=qSNE.X-4;P.vx=0;qMRA.X=qSNE.X+4;for(let i=0;i<160&&!(qMRA.ot9>0);i++)krok(1/120);[qMRA.ot9>Q.cas,qMRA.pr>0,Q.dn9.length]");ok(f'donut mravence jen převalí a rozdrobí se {r}',r==[True,False,0]);E("for(let i=0;i<8;i++)krok(1/120)");foto(5)
    r=E("for(let i=0;i<30;i++){P.im=1;krok(1/120)}zab(qSNE);var a=qSNE.pr>0;[a,qSNE.bez]");ok(f'druhý zásah sejme šneka {r}',r[0])
    r=E("for(let i=0;i<330;i++){P.im=1;krok(1/120)}[qMRA.ot9<Q.cas,qMRA.pr>0]");ok(f'mravenec zase vstane {r}',r==[True,False])
    r=E("[(Q.dn9||[]).length,RO1.length]");ok(f'donut skončí {r}',r[0]==0)
    E("hraj(3);window.qZEL=L.mr.find(m=>m.dr==='zem');na(qZEL.X-3);qZEL.m0=qZEL.X");r=E("var H=0,A=[];for(let i=0;i<600;i++){P.im=1;P.x=qZEL.a-6;P.vx=0;krok(1/120);H=Math.max(H,qZEL.h-qZEL.h0);A.push(qZEL.X)}[H,Math.max(...A)-Math.min(...A),qZEL.X>=qZEL.a-.4&&qZEL.X<=qZEL.b+.4]");ok(f'želíčko hopsá a drží se svého místa {r}',r[0]>.8 and r[1]>1.5 and r[2])
    E("P.im=0;P.x=qZEL.X-3;P.y=qZEL.h0+RY");foto(3)
    r=E("var n0=L.mr.length;P.x=qZEL.X-3;P.y=qZEL.h0+RY;zab(qZEL);const D=L.mr.slice(n0);window.qDET=D;[qZEL.pr>0,D.length,D.map(m=>m.ma),D.map(m=>m.s)]");ok(f'zásah ho rozdělí na dvě malá {r}',r[0] and r[1]==2 and r[3]==[-1,1])
    r=E("zab(qDET[0]);qDET[0].pr");ok('hned po rozdělení je trefit nejde',not r);E("for(let i=0;i<34;i++){P.x=qZEL.X-3.4;P.vx=0;krok(1/120)}");foto(3)
    r=E("for(let i=0;i<70;i++){P.im=1;P.x=qZEL.X-6;krok(1/120)}zab(qDET[0]);zab(qDET[1]);[qDET[0].pr>0,qDET[1].pr>0,L.mr.filter(m=>m.ro===qDET[0]).length]");ok(f'malé stačí trefit jednou a už se nedělí {r}',r==[True,True,0])
    r=E("novy();[L.mr.length,L.mr.every(m=>!m.pr&&!m.ma),!Q.dn9]");ok(f'nový pokus je vrátí {r}',r[1] and r[2])
    r=E("var V=[];for(let l=0;l<10;l++){hraj(l);for(const m of L.mr)if(m.n9){const F=x=>Math.max(-9,...L.so.filter(s=>s.g&&x>s.x&&x<s.X).map(s=>s.Y));for(const x of[m.a-.3,m.X,m.b+.3])if(Math.abs(F(x)-(m.h0??m.h))>.05)V.push([l+1,m.dr,x])}}V");ok(f'všichni stojí na zemi {r}',not r)
    r=E("[...new Set(PO.slice(0,6).map(q=>q.k))].join()");ok('jsou ve sbírce '+r,'sne' in r and 'zem' in r)
    print(er[:3]);b.close()
if I:
    o=Image.new('RGB',(1524,404*((len(I)+1)//2)))
    for k,m in enumerate(I):o.paste(m,(k%2*764,k//2*404))
    o.save(sys.argv[1])
print('CHYB',ch+len(er))
