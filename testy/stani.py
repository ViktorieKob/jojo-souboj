# yoyo postavené na každý druh plošiny, víčka a bedny ve hře: vyfotí, jestli opravdu stojí NAHOŘE a ne za věcí. python3 stani.py od_světa do_světa snimek.png
import sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import io
a,z=int(sys.argv[1]),int(sys.argv[2]);n=f'/home/claude/jt/sta{a}.html'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open(n,'w').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+n);pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.eq='donut';sv.own.donut=1;SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#sk .sko,#skh2'))e.style.display='none'}")
    videl=set()
    for w in range(a-1,z):
        for l in range(10):
            K=pg.evaluate("n=>EV(`(()=>{skW=${n}/10|0;hraj(${n});return L.so.map((s,i)=>[s.k||(s.g?'':s.w?'stena':'pol'),i,s.x,s.X,s.Y]).filter(q=>q[0]&&q[4]<14&&q[3]-q[2]>.7)})()`)",w*10+l)
            for k,i,x,X,Y in K:
                u=k if k not in('stena','pol') else k+str(round((X-x)*2)/2)
                if (w,u) in videl:continue
                r=pg.evaluate("([n,i])=>EV(`(()=>{hraj(${n});const s=L.so[${i}];if(s.vyp)s.vyp=0;const st=()=>{P.x=(s.x+s.X)/2;P.vx=0;P.im=0;P.mr=0};na((s.x+s.X)/2);P.y=s.Y+RY+.1;P.vy=0;K.x=K.y=0;let g=0;for(let i=0;i<24;i++){st();Q.zi=5;krok(1/120);if(P.gr)g=1}st();if(Math.abs(P.y-RY-s.Y)>.5)P.y=s.Y+RY;P.sq=0;P.oc=P.oc.map((o,i)=>[P.x-i*.1,P.y,0,0]);cam.x=P.x;cam.y=P.y+.4;J.G('g.clearRect(0,0,W,H)');kresli(1/60);cam.x=P.x;cam.y=P.y+.4;J.G('g.clearRect(0,0,W,H)');kresli(1/60);const c=bodP(P.x,P.y),q=document.querySelector('#c')||J.G('cv');return[c.x,c.y,g,!!s.vyp]})()`)",[w*10+l,i])
                videl.add((w,u))
                im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');cx,cy=int(r[0]),int(r[1]);m=im.crop((cx-105,cy-70,cx+105,cy+110));d=ImageDraw.Draw(m);d.rectangle((0,0,120,12),fill=(0,0,0));d.text((3,0),f'{w+1}-{l+1} {k}'+('' if r[2] else ' ?'),fill=(255,255,0));I.append(m)
    print(len(I),er[:2]);b.close()
C=8;o=Image.new('RGB',(C*212,-(-len(I)//C)*182))
for k,m in enumerate(I):o.paste(m,(k%C*212,k//C*182))
o.save(sys.argv[3])
