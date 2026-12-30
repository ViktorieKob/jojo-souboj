# švih: každý druh provázku letí rovně ven a rovně zpátky, úhel se nemění, na konci je celý dosah; bič a kolotoč trefí i kolem špičky. python3 svih_rovne.py [snimky.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/svr.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':350});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/svr.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.t={l:1};SK_();go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2,#sk .sko'))e.style.display='none'}")
    for ty in('bod','smy','bic','harp','odr','kruh'):
        r=pg.evaluate("ty=>EV(`(()=>{const s=STR.find(s=>skTyp(s)==='${ty}');sv.str[s.id]=1;sv.es=s.id;sv.eq='start';skW=0;DE=0;STAV_=-1;level(0);L.mr=[];L.vo=[];novy();ST='hra';na(4);window.st9=()=>{K.x=.9;K.y=.45;K.p=K.pt=1;T+=1/120;krok(1/120);K.x=K.y=0;K.p=K.pt=0};for(let i=0;i<20;i++)krok(1/120);st9();const D=[],a=P.sa;let ok=1,z=0;while(P.sv>0){D.push(P.sd);if(P.sa!==a)ok=0;T+=1/120;krok(1/120)}const m=D.indexOf(Math.max(...D));for(let i=1;i<D.length;i++)if(i<=m?D[i]<D[i-1]-1e-9:D[i]>D[i-1]+1e-9)ok=0;return[s.n,ok,D[m]/vyb().sv,D.length,D.at(-1)]})()`)",ty)
        d=r[1]==1 and r[2]>.99 and r[4]<.8;ch+=not d;print('ok   ' if d else 'CHYBA',ty,r)
        if len(sys.argv)>1:
            pg.evaluate("()=>EV('for(let i=0;i<40;i++){T+=1/120;krok(1/120)}na(4);for(let i=0;i<10;i++)krok(1/120);st9()')");m=0
            for k in(6,17,31,37):
                pg.evaluate("k=>EV('for(let i=0;i<'+k+';i++){T+=1/120;krok(1/120)}cam.x=P.x+2.5;cam.y=2.6;J.G(\"g.clearRect(0,0,W,H)\");kresli(1/200)')",k-m);m=k
                pg.screenshot(path='/tmp/w9/svr1.png');I.append(Image.open('/tmp/w9/svr1.png').convert('RGB').crop((130,40,610,310)))
    for ty,x in(('bod',0),('bic',1),('kruh',1)):
        r=pg.evaluate("ty=>EV(`(()=>{const s=STR.find(s=>skTyp(s)==='${ty}');sv.str[s.id]=1;sv.es=s.id;level(0);novy();ST='hra';na(4);const R=vyb().sv;L.mr=[];L.vo=[[R,.0],[R+.2,1.3]].map(([x,y])=>({x:4+x,y:RY+y,X:4+x,Y:RY+y,pr:0}));Q.cas9=9;Q.sp.stopky=9;K.x=1;K.p=K.pt=1;krok(1/120);K.x=K.p=K.pt=0;for(let i=0;i<70;i++)krok(1/120);return L.vo.map(v=>+(v.pr>0))})()`)",ty)
        d=r==[1,x];ch+=not d;print('ok   ' if d else 'CHYBA',ty,'na konci a kolem špičky',r)
    print(er[:3]);b.close()
if I:
    o=Image.new('RGB',(480*4,270*6))
    for i,m in enumerate(I):o.paste(m,(i%4*480,i//4*270))
    o.save(sys.argv[1])
print('CHYB',ch+len(er))
