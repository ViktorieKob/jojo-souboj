# nepřátelé Muzea na dva zásahy: kustod, skarab, živá váza. Skokem i provázkem, chvilka po zásahu neubližuje, restart je vrátí. python3 nepratele2.py [snimek.png]
import sys
K=sys.argv[2] if len(sys.argv)>2 else 'kustod skarab váza zbytek'
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/ne2'+K[:2]+'.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':620,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.on('console',lambda m:m.text.startswith('KDO') and print(m.text));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ne2'+K[:2]+'.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2'))e.style.display='none'}")
    E=lambda s:pg.evaluate("s=>EV(s)",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n,flush=True)
    def foto(n=0):
        if len(sys.argv)<2:return
        E(f"Q.HST1=0;cam.x=O9.X;cam.y=O9.h+2.3;for(let i=0;i<{n}+2;i++){{T+=1/60;if(O9.gr9>0)O9.gr9-=1/60;J.G('g.clearRect(0,0,W,H)');kresli(1/60)}}");pg.screenshot(path='/tmp/w9/ne2'+K[:2]+'.png');I.append(Image.open('/tmp/w9/ne2'+K[:2]+'.png').convert('RGB'))
    E("skW=1;hraj(10)")
    for jm,q in(('kustod',"L.ku.find(m=>!m.pr)"),('skarab',"L.mr.find(m=>m.n9==='skb2')"),('váza',"L.mr.find(m=>m.n9==='vaz2')")):
        if jm not in K:continue
        E(f"novy();window.O9={q};for(const m of L.ku)if(m!==O9)m.pr=9;O9.s=-1;na(O9.X-2.4);P.y=O9.h+RY;P.im=0;P.dir=1");foto()
        r=E("window.z0=Q.zi;P.x=O9.X-.3;P.y=O9.h+RY+2.4;P.vx=0;P.gr=0;P.vy=-4;for(let i=0;i<200&&!O9.bez;i++){Q.HST1=0;krok(1/120)}[!!O9.bez,O9.pr>0,P.vy>4]");ok(f'{jm}: první skok jen srazí výbavu a odrazí nahoru {r}',r==[True,False,True]);foto(5);foto(10)
        r=E("for(let i=0;i<150;i++){P.x=O9.X;P.y=O9.h+RY;P.vy=0;P.im=0;krok(1/120)}Q.zi===window.z0?0:console.warn('KDO',Q.pr,O9.X,JSON.stringify(L.ku.map(m=>[m.X,m.v])));[Q.zi===window.z0,O9.pr>0]");ok(f'{jm}: hned po zásahu neublíží {r}',r==[True,False])
        E("for(let i=0;i<70;i++){P.im=1;P.x=O9.X-5;P.y=O9.h+RY;P.vy=0;krok(1/120)}");foto()
        r=E("P.im=0;P.x=O9.X-.2;P.y=O9.h+RY+2.4;P.vx=0;P.gr=0;P.vy=-4;for(let i=0;i<200&&!O9.pr;i++)krok(1/120);[O9.pr>0,Q.zi===window.z0]");ok(f'{jm}: druhý skok ho zničí {r}',r==[True,True]);foto(4);foto(9);foto(14)
        r=E("novy();[!O9.pr,!O9.bez]");ok(f'{jm}: nový pokus ho vrátí celého {r}',r==[True,True])
        r=E("zab(O9);var a=[!!O9.bez,!!O9.pr];zab(O9);a.push(!!O9.pr);O9.gr9=0;zab(O9);a.push(O9.pr>0);a");ok(f'{jm}: jeden švih nesejme oba zásahy {r}',r==[True,False,False,True])
        E("for(let i=0;i<18;i++){rozKr(.06);praK2(.06)}");r=E("[(Q.DU2||[]).length,(Q.PRA2||[]).length]");ok(f'{jm}: po zničení nic nezůstane viset {r}',r==[0,0])
    if 'zbytek' in K:
     E("skW=1;hraj(16)")
     r=E("novy();var m=L.ry[0];P.x=m.X-3;P.y=m.h+RY;P.dir=1;P.sv=1;zab(m);var a=[!!m.bez,!!m.pr];P.sv=0;zab(m);a.push(!!m.bez,!!m.pr);m.gr9=0;P.sv=1;zab(m);P.sv=0;a.push(m.pr>0);a");ok(f'rytíř: provázek až po přilbě {r}',r==[False,False,True,False,True])
     r=E("novy();[!L.ry[0].bez,!L.ry[0].pr]");ok('rytíř: nový pokus ho vrátí celého',r==[True,True])
     r=E("var m=L.ka[0];zab(m);var a=[!!m.bez,!!m.pr];P.x=m.X;P.y=1;m.v=0;for(let i=0;i<120;i++){P.x=m.X;P.y=RY;P.vy=0;P.im=1;krok(1/120)}a.push(m.v);m.gr9=0;zab(m);a.push(m.pr>0);a");ok(f'kamera: po první ráně nehlídá, druhá ji zničí {r}',r==[True,False,0,True])
     r=E("novy();[!L.ka[0].bez,!L.ka[0].pr]");ok('kamera: nový pokus ji vrátí celou',r==[True,True])
     E("skW=1;hraj(10)")
     r=E("novy();var m=L.ku[0];m.bez=1;m.gr9=0;P.x=m.X+3*m.s;P.y=m.h+RY;m.v=0;for(let i=0;i<60;i++){P.x=m.X+3.5*m.s;P.y=m.h+RY;P.vy=0;P.im=0;krok(1/120)}m.v");ok(f'kustod bez baterky nevidí ({r})',r==0)
     r=E("novy();var V=[];const F=x=>Math.max(-9,...L.so.filter(s=>s.g&&x>s.x&&x<s.X).map(s=>s.Y));for(const m of[...L.mr,...L.ku])for(const x of[m.a-.4,m.X,m.b+.4])if(Math.abs(F(x)-m.h)>.05)V.push([m.dr,x]);V");ok(f'všichni stojí na zemi {r}',not r)
     r=E("[...new Set(PO.map(q=>q.k))].filter(k=>k==='skb2'||k==='vaz2').length");ok('noví jsou ve sbírce',r==2)
    if er:print(er[:3])
    b.close()
if I:
    W,H=I[0].size;o=Image.new('RGB',(W*7,H*(1+(len(I)-1)//7)))
    for k,m in enumerate(I):o.paste(m,(k%7*W,k//7*H))
    o.resize((o.width//2,o.height//2)).save(sys.argv[1])
print('CHYB',ch+len(er))
