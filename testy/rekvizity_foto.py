# snímky 3D rekvizit světa 1 zblízka (váhy, polevy, sirup, sodovka, mísa, budík, sklenice, karamel). python3 rekvizity_foto.py ../index.html snimek.png n [čísla 0 až 11]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
f,o,j=sys.argv[1:4]
t=open(f,encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");n=f'/home/claude/jt/rek{j}.html';open(n,'w').write(t)
F="hraj(%d);window.w=L.w1.find(w=>w.t==='%s');"
def N(t):
    return "{let k=0;for(let i=0;i<10;i++){hraj(i);if(L.w1.some(w=>w.t==='"+t+"')){k=1;break}}if(!k)throw Error('nikde "+t+"')};window.w=L.w1.find(w=>w.t==='"+t+"');"
S=[(N('pro')+"na(w.h.x-2);P.x=w.h.x-3;w.u=.6;w.s.Y=w.Y-.4",'(w.x+w.X)/2-.6','w.Y+.9'),
("{for(let i=0;i<10;i++){hraj(i);if(L.fo.some(f=>L.so.some(s=>s.g&&f.x>s.x&&f.x<s.X)&&!L.w1.some(w=>w.t==='fst'&&w.f===f)))break}};window.w=L.fo.find(f=>L.so.some(s=>s.g&&f.x>s.x&&f.x<s.X));na(w.x-3);P.x=w.x-2.4",'w.x','1.6'),
(N('fst')+"na(w.x-3);P.x=w.x-3",'w.x','4.2'),
(N('pum')+"na(w.x-2);P.x=w.x-2;w.z=1.5",'w.x+.5','w.y+1.3'),
("for(let i=0;i<10;i++){hraj(i);if(L.w1.some(w=>w.t==='pum')&&L.po.length>2)break};window.w=L.po[0];na(w.x-2);P.x=w.x-1.2",'w.x+2.5','.9'),
(N('mle')+"na(w.x-3);P.x=w.x-2;w.on9=1;w.nb=1",'w.x','2'),
(N('mis')+"na(w.x-2);P.x=w.x-1;w.u=.9;w.on=1;w.wx=w.x+3",'w.x+3','.9'),
(N('mis')+"na(w.x-2);P.x=w.x-1;w.u=1.1;w.on=1",'w.zx','w.Y'),
(N('skl')+"na(w.x-2);P.x=w.x+1.4;w.nn=1;w.a=0",'(w.x+w.X)/2','2'),
(N('kap')+"na(w.x-2);P.x=w.x-1",'(w.x+w.X)/2','.9'),
("for(let i=0;i<10;i++){hraj(i);if(L.w1.filter(w=>w.t==='pum').length>1&&L.po.length>2)break};window.w=L.w1.filter(w=>w.t==='pum')[1];na(w.x-2);P.x=w.x;P.y=w.y+2.3+RY",'w.x+.5','w.y+1.3'),
(N('mis')+"na(w.x-2);P.x=w.x+2;P.y=-.3;w.u=.4",'w.x+2','.6')]
S=[x for i,x in enumerate(S) if len(sys.argv)<5 or str(i) in sys.argv[4].split(',')]
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':620,'height':340},device_scale_factor=2);pg.on('pageerror',lambda e:print('CH',str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+n);pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2,#sk .sko'))e.style.display='none'}")
    for s,x,y in S:
        try:r=pg.evaluate("s=>EV(s)",f"T=5;{s};P.im=0;cam.x={x};cam.y=({y})+.6;for(let i=0;i<3;i++){{J.G('g.clearRect(0,0,W,H)');kresli(1/200)}}const q=bodP({x},{y});[q.x/W,q.y/H]")
        except Exception as e:print(str(e)[:500]);continue
        pg.screenshot(path=f'/home/claude/jt/rk{j}.png');m=Image.open(f'/home/claude/jt/rk{j}.png').convert('RGB');X,Y=int(r[0]*m.width),int(r[1]*m.height);I.append(m.crop((X-300,Y-260,X+300,Y+240)))
    b.close()
G=Image.new('RGB',(4*604,3*504))
for k,m in enumerate(I):G.paste(m,(k%4*604,k//4*504))
G.save(o)
