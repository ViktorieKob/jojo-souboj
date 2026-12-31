# CO JE V LEVELU, MUSÍ BÝT VŠUDE: vystřelení provázku a nový vzhled světa 1 ve zkušebně otevřené z obchodu, výstavky i editoru, v ukázce, v levelu a v Honičce. python3 vsude_stejne.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("function provO(A,B,R,e,S,tk=e-.06,zp=0,zb=9,vl=0){","function provO(A,B,R,e,S,tk=e-.06,zp=0,zb=9,vl=0){window.PRV9=(window.PRV9||0)+1;window.PRS9=S.id||S.n;").replace("function rozpad(o,x,y){","function rozpad(o,x,y){window.ROZ9=(window.ROZ9||0)+1;").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)")
open('/home/claude/jt/vs9.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    def kus(jm,pr,svet1=True):
        global ch
        pg=b.new_page(viewport={'width':874,'height':402});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/vs9.html');pg.wait_for_timeout(700)
        pg.evaluate("()=>J.G(\"sv.t={l:1,k:1,e:1};sv.eq='donut';sv.own.donut=1;sv.str??={};sv.str.zkrat=1;sv.es='zkrat';skS().be.y_donut=skS().be.s_zkrat=1;SK_()\")")
        try:
            for k in pr:
                if k.startswith('#') or k.startswith('['):pg.click(k,timeout=15000)
                else:pg.evaluate("k=>J.G(k)",k)
                pg.wait_for_timeout(500)
            r=pg.evaluate("()=>{window.ST_=1;PRV9=0;const o=EV(`(()=>{if(DE!==3&&typeof STAV_==='number'&&STAV_>=0&&DE!==4)na(6);cam.x=P.x+2;K.x=K.y=0;for(let i=0;i<30&&!P.gr;i++){T+=1/60;krok(1/60)}K.x=.85;K.y=-.3;K.p=1;K.pt=1;for(let i=0;i<9;i++){T+=1/60;krok(1/60);K.p=K.pt=0;K.x=0}J.G('g.clearRect(0,0,W,H)');kresli(1/60);T+=.05;J.G('g.clearRect(0,0,W,H)');kresli(1/60);return{DE,STAV_,n1:N1(),kul:KU1.length,prov:cur().n+' / '+curS().n}})()`);return{...o,vystreleni:window.PRV9||0}}")
            ok=r['vystreleni']>0 and (not svet1 or r['n1'] and r['kul']>0)
        except Exception as e:r=str(e)[:260];ok=False
        ch+=(not ok)+len(er);print('ok   ' if ok else 'CHYBA',jm,r,er[:2],flush=True);pg.screenshot(path='/tmp/w9/vs1.png');I.append(Image.open('/tmp/w9/vs1.png').convert('RGB'));pg.close()
    Z=["[data-zkh='1']"]
    kus('level 1',["skL=0;skPr=1;skW=0;go('sk')","SK_().start(0,0)"])
    kus('ukázka před levelem 1',["go('menu')","#menu .go"],True)
    kus('zkušebna z menu',["go('menu')","go('lab')"]+Z)
    kus('zkušebna z obchodu',["go('shop');selS='zkrat'","go('lab')"]+Z)
    kus('zkušebna z výstavky',["go('vys');vS='zkrat'","go('lab')"]+Z)
    kus('zkušebna z editoru yoya',["go('ed');edKd='y';noveO(1)","zkEd()"]+Z)
    kus('zkušebna z editoru provázku',["go('ed');edKd='s';noveO(1)","EP.k='blesk';epMeni()","zkEd()"]+Z)
    kus('Honička',["SK_().start(0,4)"],False);b.close()
if len(sys.argv)>1:
    W,H=I[0].size;o=Image.new('RGB',(W*2,H*-(-len(I)//2)))
    for k,m in enumerate(I):o.paste(m,(k%2*W,k//2*H))
    o.save(sys.argv[1])
print('CHYB',ch)
