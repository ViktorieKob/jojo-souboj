# Obrázky každého kroku ukázek a nápovědy. python3 arena_kroky.py SIZE cs|en
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);od=int(sys.argv[3]) if len(sys.argv)>3 else 0;en=sys.argv[2]=='en';vw,vh=[(393,760),(320,568)][sz];I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,azStart,azKresli,azNapo,azKrok,setLang,azNep,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'ak{sz}.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ak{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en')")
    def sn():
        x=D+f'ak_{sz}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    pg.evaluate("window.ST=1;J.sv.t.l=1");pg.wait_for_timeout(80)
    KR="n=>{for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();J.azKresli(.016)}}"
    KR9=((0,'s v o c'),(1,'z r'),(2,'m y'),(3,'k x'),(4,'n c'),(5,'t c'),(6,'y c'),(7,'s c'),(8,'c'),(9,'c'),(10,'p c'),(11,'p j c'),(13,'p c'),(15,'y i'),(19,'p y c'),(20,'f g'),(21,'f c'),(23,'h q'),(25,'f c'),(29,'f a c'))
    for i,ks in [q for q in KR9 if not od or q[0]>=od]:
        for k in ks.split():
            pg.evaluate("""([i,k])=>{J.azStart(i,2);const A=J.AZ;if(k==='k'||k==='x')k==='x'?0:0;let n=0;while(A.jen&&A.jen!==k&&n++<9000){J.T(.016);J.azKrok(.016)}n=0;
              while(n++<3000){J.T(.016);J.azKrok(.016);const e=A.E[0];if(k==='s'&&e&&Math.abs(e.ob)>3.4||k==='c'&&A.dz||k==='o'&&e&&e.vv||k==='m'&&A.P[0]&&A.P[0].mt||k==='p'&&(A.demo==='lm'?A.LM[1].nb>.6:A.demo==='zr'?A.E[0]?.pz>.3:A.bm&&A.E.some(e=>e.pz>.12))||k==='f'&&(A.demo==='sn'?A.F.length:A.sl&&A.sl.t>.05)||k==='g'&&A.jm||k==='h'&&A.RA[0]?.t>1||k==='q'&&A.RA[0]?.t>1.3||k==='a'&&A.sl||k==='j'&&A.jm||k==='i'&&A.LM[0].zz>1.5||k==='v'&&A.mb&&A.mb.n>2&&A.mb.t>.3||k==='n'&&A.kp===1||k==='t'&&e&&e.td>90||k==='z'&&A.zkr||k==='r'&&A.kp>1.3||k==='k'&&A.nab>=A.V.nb-2||k==='x'&&A.kp>1.2||k==='y'&&A.e>.94&&A.rm)break}}""",[i,k]);pg.evaluate(KR,5);sn()
    pg.evaluate("J.azStart(6,1);J.cls();J.azKresli(.016);J.azNapo()");pg.evaluate("document.querySelector('#card').scrollTop=520;[...document.querySelectorAll('.azuk')][0].scrollIntoView({block:'center'})");pg.wait_for_timeout(200);sn()
    pg.evaluate("window.ST=0");pg.click('.azuk >> nth=0');pg.wait_for_timeout(600);print('ukázka z nápovědy',pg.evaluate("[J.AZ.demo,!!J.AZ.zpH]"));pg.click('#azd [data-az=j]');pg.wait_for_timeout(300);print('zpět',pg.evaluate("[J.AZ.demo||'',J.AZ.i,J.AZ.pz]"));pg.click('[data-az=p]');pg.wait_for_timeout(200);print('hraje dál',pg.evaluate("J.AZ.pz"))
    print('chyby',er);w,h=I[0].size;n=6;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width//2,o.height//2)).save(D+f'ak{sz}.png');b.close()
