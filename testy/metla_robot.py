# robot proti Velké Metle: láká ji do karamelu, pak ze stropu. python3 metla_robot.py [yoyo] [provázek] [zápasů]
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
y=sys.argv[1] if len(sys.argv)>1 else 'start';s=sys.argv[2] if len(sys.argv)>2 else 'bavlna';n=int(sys.argv[3]) if len(sys.argv)>3 else 6
R="""(o)=>{hu=()=>{};rad=t=>{};bosPas=()=>{};window.setTimeout=()=>0;sv.eq=o.y;sv.es=o.s;sv.own[o.y]=1;sv.str[o.s]=1;sv.t={};{const l=skS().l;for(const k in l)delete l[k];for(let i=1;i<=9;i++)l[i]=[1,1,1,1]}DE=0;STAV_=-1;const V=[];
 for(let q=0;q<o.n;q++){level(9);for(const q of L.po)q.o=0;novy();ST='hra';na(57);let hj=0,ch=0,Z9q=[],cas=0,sl=[],z0=Q.zi,r={};for(let i=0;i<120*150&&ST==='hra';i++){T+=1/120;const x=P.x,k0=K.j,p0=K.p;K.x=K.y=0;let j=0,p=0;
   /* vidí Metlu o čtvrt vteřiny pozdě */Z9q.push({st:B.st,x:B.x,y:B.y,t:B.t,vx1:B.vx1,kx:bosKor()[0],ky:bosKor()[1]});if(Z9q.length>28)Z9q.shift();const D=Z9q[0];if(i%240===0)ch=(Math.random()-.5)*1.4;
   const f=B.hp>0?FAZ():0,k=71+2.2+ch,poly=[62.4,84];
   if(D.st==='cek')K.x=1;
   else if(D.st==='toci'){const d=D.x-x;if(P.le?.k==='c'){K.x=Math.abs(d)>.35?Math.sign(d+D.vx1*.35):0;if(Math.abs(d+(D.vx1||0)*.3)<.7&&D.t>.9&&D.y<2.8&&hj<=0)j=1}
      else if(P.gl===3){if(P.od1&&P.vy<0&&P.y>6){K.x=Math.sign(d)*(Math.abs(d)>.2?1:0)}else if(P.vy>0&&P.y>5)K.x=Math.sign(d)*(Math.abs(d)>1?.5:0);else p=P.la?.t==='st'?1:P.cil?.t==='st'?1:0,j=P.gr&&P.y<0&&hj<=0?1:0}
      else{const t=poly.sort((a,b)=>(Math.abs(a-x)-(Math.sign(a-x)===Math.sign(d)?-30:0))-(Math.abs(b-x)-(Math.sign(b-x)===Math.sign(d)?-30:0)))[0];K.x=Math.sign(t-x)*(Math.abs(t-x)>.3?1:0)}}
   else if(D.st==='lezi'){const[kx,ky]=[D.kx,D.ky];if(D.t>.3){const d=kx-x;K.x=Math.abs(d)>.25?Math.sign(d):0;if(P.gr&&Math.abs(d)<2.6&&hj<=0)j=1;}}
   else if(D.st==='mir'||D.st==='pada')K.x=x<D.x+.2&&x>64.8?-1:1;
   else{K.x=Math.abs(k-x)>.4?Math.sign(k-x):0;for(const b of B.kul)if(!b.ba&&b.t>.3&&Math.abs(b.cx-x)<1.7)K.x=Math.sign(x-b.cx||1)}
   for(const w of L.w1)if(w.t==='skm'&&P.gr&&P.gl!==3&&hj<=0&&K.x){const e=K.x>0?w.x-x:x-w.X;if(e>-.1&&e<1.5)j=1}
   if(P.y<-.4&&P.gr&&B.st!=='toci'&&hj<=0)j=1;
   if(j&&hj<=0)hj=.34;hj-=1/120;K.jt=hj>.33?1:0;K.j=hj>0?1:0;K.pt=p&&!p0?1:0;K.p=p;const z=Q.zi;krok(1/120);if(o.tr&&i%30===0)V.push([i/120,B.st,"B",+B.x.toFixed(1),+B.y.toFixed(1),"P",+P.x.toFixed(1),+P.y.toFixed(1),P.gl,P.le?.k,Q.zi,Math.round(B.hp)]);if(Q.zi<z){const t=B.st+'/'+(Q.pr||'')+f;r[t]=(r[t]||0)+1}if(B.hp<=0){cas=Q.cas;break}}
  V.push([B.hp<=0?'vyhra':'prohra',+Q.cas.toFixed(0),Math.round(B.hp),'srdicek '+Q.zi+'/'+z0,JSON.stringify(r)])}return JSON.stringify(V)}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    for q in json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[R,{"y":y,"s":s,"n":n,"tr":len(sys.argv)>4}])):print(*q)
    print(er[:2]);b.close()
