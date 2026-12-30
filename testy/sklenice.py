# sklenice medu ve všech stavech: na víčku, skok nad ním, otevřená (nad hrdlem, uvnitř, na hraně), víčko na zemi. python3 sklenice.py snimek.png
import sys,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/skl.html','w').write(t);I=[];ch=0
S=[('zavrena, na vicku',0,'c','w.v.Y+RY',1),('zavrena, skok nad',0,'c','w.v.Y+RY+1.2',1),('zavrena, okraj vicka',0,'w.x+.1','w.v.Y+RY',1),('vicko leti',1,'c','w.v.Y+RY+.6',1),('otevrena, nad hrdlem',2,'c','w.y+w.h+RY+.3',1),('otevrena, uvnitr',2,'c','w.lv+.1',0),('na hrane skla',2,'w.x+.1','w.y+w.h+RY',1),('na odlozenem vicku',2,'(w.kr.x+w.kr.X)/2','w.kr.Y+RY',0),('vedle',0,'w.x-1.6','w.y+RY',0)]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':760,'height':400});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/skl.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.eq='donut';sv.own.donut=1;SK_();for(let i=1;i<=10;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#sk .sko,#skh2'))e.style.display='none'}")
    for n,st,x,y,ven in S:
        r=pg.evaluate("([st,x,y])=>EV(`(()=>{hraj(2);const w=L.w1.find(w=>w.t==='skm'),c=(w.x+w.X)/2;if(${st}){w.sm=-1;w.v.vyp=1;w.kr.x=w.x-2.9;w.kr.X=w.x-.5;w.st=${st};if(${st}===1){w.lx=c-1.5;w.ly=w.y+w.h+2.2;w.la=-.6}else{w.kr.vyp=0;w.lx=w.x-1.7;w.ly=w.y;w.la=0}}na(w.x);P.x=${x};P.y=${y};P.vx=0;P.oc=P.oc.map((o,i)=>[P.x-i*.1,P.y,0,0]);for(let i=0;i<2;i++){cam.x=P.x;cam.y=P.y+.4;J.G('g.clearRect(0,0,W,H)');kresli(1/60)}const q=bodP(P.x,P.y);return[q.x,q.y,skVen(w)]})()`)",[st,x,y])
        ch+=bool(r[2])!=bool(ven);cx,cy=int(r[0]),int(r[1]);m=Image.open(io.BytesIO(pg.screenshot())).convert('RGB').crop((cx-150,cy-90,cx+150,cy+170));ImageDraw.Draw(m).text((3,0),n,fill=(255,255,0));I.append(m)
    print(er[:2]);b.close()
o=Image.new('RGB',(3*302,3*262))
for k,m in enumerate(I):o.paste(m,(k%3*302,k//3*262))
o.save(sys.argv[1]);print('CHYB',ch+len(er))
