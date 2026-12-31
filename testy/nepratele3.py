# nepřátelé Hudby na dva zásahy (level 1 světa 3): falešná nota, palička, Bubínek Virbl, Činel Chramst. python3 nepratele3.py
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/ne3.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':620,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ne3.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\")}")
    E=lambda s:pg.evaluate("s=>EV(s)",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n,flush=True)
    E("skW=2;hraj(20);0");ok('level 1 světa 3 má nový sál',E("cis1()")==20)
    for jm,q in(('bubínek',"L.mr.find(m=>m.n9==='vrb3')"),('činel',"L.mr.find(m=>m.n9==='cin3')")):
        E(f"novy();window.O9={q};O9.s=-1;na(O9.X-2.4);0")
        r=E("window.z0=Q.zi;P.x=O9.X-.3;P.y=O9.h+RY+2.4;P.vx=0;P.gr=0;P.vy=-4;for(let i=0;i<200&&!O9.bez;i++){Q.HST1=0;krok(1/120)}[!!O9.bez,O9.pr>0,P.vy>4]");ok(f'{jm}: první skok jen srazí část a odrazí nahoru {r}',r==[True,False,True])
        r=E("for(let i=0;i<150;i++){P.x=O9.X;P.y=O9.h+RY;P.vy=0;P.im=0;krok(1/120)}[Q.zi===window.z0,O9.pr>0]");ok(f'{jm}: hned po zásahu neublíží {r}',r==[True,False])
        r=E("for(let i=0;i<70;i++){P.im=1;P.x=O9.X-5;P.y=O9.h+RY;P.vy=0;krok(1/120)}P.im=0;P.x=O9.X-.2;P.y=O9.h+RY+2.4;P.vx=0;P.gr=0;P.vy=-4;for(let i=0;i<200&&!O9.pr;i++)krok(1/120);[O9.pr>0,Q.zi===window.z0]");ok(f'{jm}: druhý skok ho zničí {r}',r==[True,True])
        r=E("novy();[!O9.pr,!O9.bez]");ok(f'{jm}: nový pokus ho vrátí celého {r}',r==[True,True])
        r=E("zab(O9);var a=[!!O9.bez,!!O9.pr];zab(O9);a.push(!!O9.pr);O9.gr9=0;zab(O9);a.push(O9.pr>0);a");ok(f'{jm}: jeden švih nesejme oba zásahy {r}',r==[True,False,False,True])
    # nota
    E("novy();window.O9=L.w3.find(w=>w.nt);na(O9.x-5);0")
    r=E("O9.sv=0;zab(O9);[!!O9.bez,O9.uh>0]");ok(f'nota: zhasnutá uhne {r}',r==[False,True])
    r=E("O9.uh=0;O9.sv=1;zab(O9);var a=[!!O9.bez,!!O9.pr];zab(O9);a.push(!!O9.pr);a");ok(f'nota: rozsvícená přijde o praporek, jeden švih nestačí {r}',r==[True,False,False])
    r=E("window.z0=Q.zi;for(let i=0;i<120;i++){P.x=O9.X;P.y=O9.Y;P.vy=0;P.im=0;krok(1/120)}[Q.zi===window.z0,O9.pr>0]");ok(f'nota: omráčená neublíží {r}',r==[True,False])
    r=E("O9.gr9=0;O9.sv=0;zab(O9);O9.pr>0");ok('nota: bez praporku jde trefit kdykoliv',r)
    r=E("novy();[!O9.pr,!O9.bez]");ok(f'nota: nový pokus ji vrátí {r}',r==[True,True])
    # palička
    E("novy();window.O9=L.w3.find(w=>w.pl);na(O9.x-4);0")
    r=E("P.sv=1;O9.h=.5;zab(O9);var a=[!!O9.bez];O9.h=2;O9.Y=2.4;zab(O9);a.push(!!O9.bez,!!O9.pr);P.sv=0;a");ok(f'palička: dole ji provázek nesrazí, nahoře ano {r}',r==[False,True,False])
    r=E("window.z0=Q.zi;var mi=9;for(let i=0;i<170;i++){P.x=O9.x;P.y=RY;P.vy=0;P.im=0;krok(1/120);mi=Math.min(mi,O9.h)}[Q.zi===window.z0,mi>=2]");ok(f'palička: omráčená visí nahoře a dá se podjet {r}',r==[True,True])
    r=E("var h=O9.h,sk=0,mi=9;for(let i=0;i<500;i++){P.x=O9.x-4;P.y=RY;P.vy=0;krok(1/120);sk=Math.max(sk,Math.abs(O9.h-h));h=O9.h;mi=Math.min(mi,h)}[sk<.7,mi<.2]");ok(f'palička: pak zase bije a neskočí najednou dolů {r}',r==[True,True])
    r=E("O9.gr9=0;O9.h=2;zab(O9);var a=[O9.pr>0];for(let i=0;i<60;i++){rozKr(.06);praK2(.06)}a.push((Q.DU3||[]).length);novy();a.push(!O9.pr&&!O9.bez);a");ok(f'palička: druhý zásah ji zničí, nic nezůstane viset {r}',r==[True,0,True])
    r=E("var V=[];const F=x=>Math.max(-9,...L.so.filter(s=>s.g&&x>s.x&&x<s.X).map(s=>s.Y));for(const m of L.mr)for(const x of[m.a-.4,m.X,m.b+.4])if(Math.abs(F(x)-m.h)>.05)V.push([m.dr,x]);V");ok(f'všichni stojí na zemi {r}',not r)
    r=E("[...new Set(PO.map(q=>q.k))].filter(k=>k==='vrb3'||k==='cin3').length");ok('noví jsou ve sbírce',r==2)
    r=E("hraj(21);[cis1(),(()=>{const n=L.w3.find(w=>w.nt);n.sv=1;zab(n);return[!!n.bez,n.pr>0]})()]");ok(f'ostatní levely světa 3 jsou zatím po staru {r}',r==[-1,[False,True]])
    if er:print(er[:3])
    b.close()
print('CHYB',ch+len(er))
