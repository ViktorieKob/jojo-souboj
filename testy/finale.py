# cíl v levelu (smyčky na provázku ve všech světech) a scéna po výhře: doběhne sama, jde přeskočit klepnutím, klepání z hry ji hned nezruší ani nezmáčkne tlačítko pod prstem, funguje v každém světě a s vypnutými animacemi
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1);open('/home/claude/jt/fi.html','w').write(t);CH=[]
def ma(k,x):
    if not x:CH.append(k);print('CHYBA',k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);er=[]
    def nova(**k):
        pg=b.new_context(viewport={'width':420,'height':300},**k).new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/fi.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1");return pg,lambda s:pg.evaluate("s=>J.EV(s)",s)
    pg,E=nova();KR="(()=>{for(let q=0;q<%d;q++){T+=.1;konKres(.1)}return[!!skK.fi,$('#card').classList.contains('fin'),!!$('#card .kn').offsetHeight].join()})()"
    def vyhra(i,zl=3,E=E):E("sv.sk={v:2,po:{},pn:{},tr:{},l:{},um:{},re:{}};for(let q=0;q<%d;q++)sv.sk.l[skG(0,q)]=[1,3,1,50];skL=%d;skPr=1;scr='sk';skKonec({i:%d,bo:9,vse:30,zl:%d,pad:1,cas:70,co:1})"%(i,i,i,zl))
    vyhra(3);ma('začne schovaná tabule',E(KR%2)=='true,true,false')
    KL="document.elementFromPoint(300,250).click()";E(KL);ma('brzké klepnutí neplatí',E("skK.fi.t<.6"))
    E(KR%8);E(KL);ma('klepnutí přeskočí',E("skK.fi.t>=FIN.ko"));ma('po přeskočení přijede tabule',E(KR%7)=='false,false,true')
    ma('klepnutí hned potom nic nezmáčkne',E("(()=>{const k=skK;$('#card [data-skh=\"1\"]').click();return skK===k})()"))
    pg.wait_for_timeout(450);E("$('#card [data-skh=\"2\"]').click()");ma('Další level potom funguje',E("scr==='sk'&&skL===4"))
    for w in range(17):
        for i,zl in((w*10+4,1),(w*10+9,3)):vyhra(i,zl);r=E(KR.replace(".1",".25")%16);ma(f'svět {w+1} level {i%10+1} doběhne sám',r=='false,false,true')
    E("setLang('en')");vyhra(3);ma('anglicky',E("skK.fi.kr")=='Golden|three!')
    E("sv.sk.l={};skProhra({pr:'pad',pc:50,i:3,bo:1,vse:9,zl:0,pad:3,cas:9,co:1})");ma('prohra scénu nemá',E("!skK.fi&&!$('#card').classList.contains('fin')"))
    # cíl: v každém světě první, čtvrtý a poslední level
    E("window.setTimeout=()=>0;sv.t={l:1};SK_();go('sk')")
    for w in range(17):
        for i in(w*10,w*10+3,w*10+9):
            r=pg.evaluate("i=>EV(`(()=>{skW=${i/10|0};$('#skn').hidden=true;DE=0;STAV_=${i};level(${i});novy();ST='hra';B=null;const s=L.so.filter(s=>s.g&&s.x<L.cil-3.4&&s.X>L.cil-3.4).sort((a,b)=>a.Y-b.Y)[0],Y=s?s.Y:0;na(L.cil-3.6);P.y=Y+RY;P.vx=8;P.gr=1;K.x=1;let n=0,m=99,M=0;while(ST==='hra'&&n++<200){T+=1/120;krok(1/120)}const z=!!P.fk,x0=P.x;for(let q=0;q<210;q++){T+=1/120;krok(1/120);if(P.fk.t<1.4)m=Math.min(m,P.y-Y);M=Math.max(M,Math.abs(P.x-L.cil));if(q%45===20)kresli(1/30)}return[ST==='konec'&&z,m>.53,P.y>Y+9,M<4,[P.x,P.y,cam.x,cam.y].every(Number.isFinite)]})()`)",i)
            ma(f'cíl level {i+1} {r}',all(r))
    pg,E2=nova(reduced_motion='reduce');vyhra(3,3,E2);ma('vypnuté animace',E2("!skK.fi&&!!$('#card .kn').offsetHeight"))
    b.close()
print('chyby programu',er[:3]);print('CHYB',len(CH)+len(er))
