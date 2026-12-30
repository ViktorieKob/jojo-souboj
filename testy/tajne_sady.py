# tajné sady: donesení k vlajce, ztráta srdíčka, bedýnky za 5 věcí a za 5 světů, čtení ve sbírce. python3 tajne_sady.py [složka na snímky]
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/taj.html','w').write(t);ch=0;D=sys.argv[1] if len(sys.argv)>1 else ''
def ok(n,v,d=''):
    global ch
    print('ok   ' if v else 'CHYBA',n,'' if v else d);ch+=not v
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':375},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/taj.html');pg.wait_for_timeout(900)
    s=lambda n:pg.screenshot(path=f'{D}/{n}.png') if D else None
    G=lambda c:pg.evaluate("c=>J.G(c)",c);E=lambda c:pg.evaluate("c=>EV(c)",c)
    pg.evaluate("ST_=1");G("sv.sk=null;sv.eq='donut';sv.own.donut=1;SK_();for(let i=1;i<=170;i++)skS().l[i]=[9,1,0,60];skS().um.dvoj=1;go('sk')");pg.evaluate("document.querySelector('#skn').hidden=true")
    V="(()=>{const h=L.re[0];%s})()"
    E("(()=>{skW=0;hraj(1);P.mr=0})()")
    N="for(let i=0;i<3;i++){P.x=h.x;P.y=h.y;P.vy=0;P.vx=0;P.im=0;krok(1/120)}"
    r=E(V%(N+"return[h.pr,!!Q.tn,!!skS().re[2],document.querySelector('#skt').className]"));ok('sebráno, ale ještě neuložené',r==[1,True,False,'n'],r)
    E("(()=>{cam.x=P.x;kresli(1/60)})()");
    if D:pg.evaluate("for(const q of['#skz','#skn'])document.querySelector(q).style.display='none'");s('nese')
    r=E(V%"P.im=0;P.st=0;P.mr=0;pad(0,'mra');return[h.pr,!!Q.tn,!!skS().re[2],Q.zi]");ok('ztracené srdíčko ji vrátí',r[:3]==[0,False,False],r)
    r=E(V%("P.mr=0;Q.zi=3;"+N+"const c=L.ck_[0];c.on=0;P.x=c.x+.5;P.y=RY+(L.so.find(s=>s.g&&s.x<P.x&&s.X>P.x)?.Y||0);P.gr=1;P.vy=0;P.im=2;for(let i=0;i<6;i++)krok(1/120);return[!!skS().re[2],!Q.tn,document.querySelector('#skt').className,document.querySelector('#skr').textContent]"));ok('vlajka ji uloží',r[:3]==[True,True,'y'],r);print('     ',r[3])
    r=E("(()=>{hraj(2);Q.tn=L.re[0];tjMam(1);return !!skS().re[3]})()");ok('cíl ji uloží',r,r)
    r=G("(()=>{const o=skS(),z=[],bal=k=>z.push(k);o.re={};for(const i of[1,2,3,4])o.re[i]=1;tjOdm(o,bal);const a=z.length;o.re[5]=1;tjOdm(o,bal);const b=z.join();tjOdm(o,bal);const c=z.length;for(const i of[11,21,31,41])o.re[i]=1;tjOdm(o,bal);tjOdm(o,bal);return[a,b,c,z.join(),cistSk(o).be]})()");ok('bedýnky za 5 věcí a 5 světů, každá jednou',r[:4]==[0,'tajna',1,'tajna,velka'] and r[4]=={'s1':1,'v5':1},r)
    r=G("(()=>{const z=[];for(let i=0;i<3;i++){const q=roll('velka')[0].id;z.push(q);sv.str[q]=1}const n=['platno','stribro','zlato','tajna'].some(k=>{for(let i=0;i<3000;i++)if(roll(k).some(o=>z.includes(o.id)))return 1});for(const q of z)delete sv.str[q];return[z.join(),!!n,TJT.length,TJT.every(r=>r.length===4&&r.every(Boolean))]})()");ok('Velká bedýnka dá tři různé provázky, jinde nejsou',r[0].count(',')==2 and len(set(r[0].split(',')))==3 and not r[1],r);ok('170 textů ve dvou jazycích',r[2]==170 and r[3],r)
    r=G("(()=>{const a=cist({ver:4,sk:{v:2,re:{1:1},be:{s1:1}},pk:{tajna:2}}),b=cist({ver:4,sk:{v:2,re:{2:1},be:{v5:1}},pk:{velka:1}}),c=slouc(a,b);return[c.sk.be,c.pk.tajna,c.pk.velka]})()");ok('účet: postup ze dvou míst se spojí',r==[{'s1':1,'v5':1},2,1],r)
    # karta po výhře: jen tenhle level, bedýnka řekne, z kterého světa je
    G("(()=>{const o=skS();o.re={1:1,2:1,3:1};for(let i=11;i<16;i++)o.re[i]=1;o.be={};sv.pk.tajna=0})()");pg.evaluate("ST_=0;requestAnimationFrame(J.G('loop'))");G("skW=0;skL=1;go('sk')");G("SK_().konec();skKonec({i:1,bo:33,vse:33,zl:2,pad:2,cas:48,co:1})");pg.wait_for_timeout(2500);pg.mouse.click(300,180);pg.wait_for_timeout(9000)
    r=pg.evaluate("[document.querySelectorAll('#card .kv b')[1].textContent,[...document.querySelectorAll('#card .skn span')].map(e=>e.textContent).join()]");ok('karta: recept jen za tenhle level, bedýnka má svět',r[0]=='Máš' and 'Muzeum: 5 tajných' in r[1],r);s('karta')
    # sbírka
    G("sv.pk.tajna=1;sv.pk.velka=1;(()=>{const o=skS();for(let i=1;i<=170;i++)if(i%4)o.re[i]=1})();skW=0;sbZ=2;sbI=0;go('sb')");pg.wait_for_timeout(900);s('sbirka')
    pr=[]
    for w in range(17):
        q=G("(()=>{skW=%d;let m=0,k='';for(let i=0;i<10;i++){sbI=i;sbUI();const e=$('#sbp'),v=e.scrollHeight-e.clientHeight;if(v>m){m=v;k=i}}return[m,k]})()"%w)
        if q[0]>1:pr.append((w+1,q))
    ok('text se vejde na malý iPhone',not pr,pr)
    G("skW=0;sbI=7;sbUI()");pg.wait_for_timeout(400);s('sbirka_chybi')
    G("go('svs')");pg.wait_for_timeout(700);s('mapa');ok('bedýnka na mapě svítí, trofej ještě ne',pg.locator('.tjc9 .tjo.y').count()==1 and pg.locator('.tjc9 .tjo').count()==2)
    G("tab='p';go('shop')");pg.wait_for_timeout(900);pg.evaluate("document.querySelector('[data-pk=tajna]')?.scrollIntoView({block:'center'})");pg.wait_for_timeout(500);s('obchod');ok('bedýnky v obchodě',pg.locator('[data-pk=tajna]').count()==1 and pg.locator('[data-pk=velka]').count()==1)
    co=G("sv.coins");G("openPack('velka')");pg.wait_for_timeout(500);s('otevreni');ok('coiny z bedýnky',G("sv.coins")==co+200,G("sv.coins"));G("O.i=O.L.length;O.ph='end';oEnd()");pg.wait_for_timeout(600);s('otevreno')
    ok('po otevření jsou vidět i tlačítka',pg.evaluate("[...document.querySelectorAll('#card .kb button')].every(e=>e.getBoundingClientRect().bottom<=innerHeight+1)"))
    # lišta v levelu
    pg.evaluate('ST_=1');G("skW=0;go('sk')");E('(()=>{skW=0;hraj(7);P.mr=0;Q.tn=L.re[0];hu();cam.x=P.x+3;kresli(1/60)})()');pg.evaluate("for(const q of['#skz','#skn'])document.querySelector(q).style.display='none';document.querySelector('#skh2').hidden=false;document.querySelector('#sk').className='p'");pg.wait_for_timeout(500);s('nese')
    print(er[:4]);b.close()
print('CHYB',ch+len(er))
