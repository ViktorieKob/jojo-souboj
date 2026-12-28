# Hráč s lidskými chybami. Vidí jen obrazovku a se zpožděním, kruh nakreslí naslepo a křivě, občas si ostnů nebo čárek nevšimne, mezi tahy přemýšlí.
# python3 arena_clovek.py [OD DO] [HER]. Tři hráči: slabý (hraje poprvé), běžný, zkušený.
import sys
from playwright.sync_api import sync_playwright
D='/home/claude/jt/';a=[int(x) for x in sys.argv[1:]] or [0,10];N=a[2] if len(a)>2 else 20
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={BY,azStart,azKrok,azSpec,azVar,AZL,T(v){T+=v},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
BOT="""([i,zp,ru,vs,my,zv,vel,n])=>{const vys=[],kdo={};for(let g9=0;g9<n;g9++){J.azStart(i,1);const A=J.AZ,V=A.V,B=[],R=Math.random,nz=s=>(R()+R()+R()-1.5)*s;let t=0,pl=null,cek=.6,vx=0,vy=0,uh=null,plna=0,vid=new Map(),zi=A.zi;
 while(t<200&&!A.k){J.T(.016);t+=.016;const dt=.016;B.push({x:A.x,y:A.y,e:A.e,zk:A.zkr,tw:A.tw||0,E:A.E.filter(e=>!(e.z>0)&&Math.abs(e.x-A.x)<185&&Math.abs(e.y-A.y)<235&&(!A.tma||Math.hypot(e.x-A.x,e.y-A.y)<115||J.azVar(e)>.5||e.w>0||A.LM.some(l=>l.on&&Math.hypot(l.x-e.x,l.y-e.y)<150))).map(e=>({o:e,t:e.t,x:e.x,y:e.y,r:e.r,st:e.st,a:e.a,v:J.azVar(e),sto:e.sto,c:e.c,g:e.g,kn:e.kn,vx:e.vx,vy:e.vy})),S:A.S.map(s=>[s.x,s.y,s.vx,s.vy])});if(B.length>zp/.016)B.shift();const M=B[0],u=A.L.uk[A.uk]?.[0];
  if(A.zi<zi){zi=A.zi;const e=A.E.map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e.t]).sort((a,b)=>a[0]-b[0])[0];kdo[e?e[1]:'?']=(kdo[e?e[1]:'?']||0)+1;pl=null;cek=.25}
  /* úhyb: všimnu si jen někdy */
  if(!uh){for(const e of M.E){const dx=A.x-e.x,dy=A.y-e.y,l=Math.hypot(dx,dy)||1;let hr=0,px=dx/l,py=dy/l;if(e.t==='jh'){const s=dx*Math.cos(e.a)+dy*Math.sin(e.a),d=-dx*Math.sin(e.a)+dy*Math.cos(e.a);if((e.sto&&e.c<1.15||!e.sto)&&s>-10&&s<360&&Math.abs(d)<38){hr=1;const q=d<0?-1:1;px=-Math.sin(e.a)*q;py=Math.cos(e.a)*q}}else if(e.v>.4&&l<e.r+V.R+45)hr=1;if(hr){let z=vid.get(e.o);if(!z||z[1]<t){z=[R()<vs,t+1.1];vid.set(e.o,z)}if(z[0]){uh={x:A.x+px*95+nz(30),y:A.y+py*95+nz(30),t:.45};pl=null;break}}}for(const s of M.S){const x=s[0]-A.x,y=s[1]-A.y,l=Math.hypot(x,y);if(l<60&&x*s[2]+y*s[3]<0&&R()<vs*dt*8){uh={x:A.x-s[3]*.6,y:A.y+s[2]*.6,t:.35};pl=null;break}}}
  let c=null,rych=ru;
  if(uh){uh.t-=dt;c=[uh.x,uh.y];rych=ru*1.4;if(uh.t<=0){uh=null;cek=my*.5}}
  else if(cek>0)cek-=dt;
  else if(!pl){const hr=u==='v'||(u==='b'&&M.E.some(e=>e.t==='boss'&&(!e.o.zr||e.o.w>0)))||!M.E.some(e=>!e.st&&e.t!=='boss')&&M.E.some(e=>e.st),me=M.E.filter(e=>!e.st&&e.t!=='boss'&&e.t!=='od'&&e.t!=='dv'&&(e.t==='jh'||e.t==='kl'?e.sto&&e.c>(e.t==='jh'?1.7:.7):R()<.15||e.v<.5)).map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((p,q)=>p[0]-q[0]),kr=A.K.filter(k=>k.z!=='m'&&Math.abs(k.x-A.x)<185&&Math.abs(k.y-A.y)<235).map(k=>[Math.hypot(k.x-A.x,k.y-A.y),k]).sort((p,q)=>p[0]-q[0]);
   const odr=M.E.find(e=>e.t==='od'),zr=A.E.find(e=>e.zr&&!(e.z>0)),sv=A.LM.filter(l=>l.on),nl=A.LM.filter(l=>!l.on).map(l=>[Math.hypot(l.x-A.x,l.y-A.y),l]).sort((p,q)=>p[0]-q[0])[0];
   if(M.zk&&R()<(zv?.45:.7))pl={k:'k',x:A.x+nz(40),y:A.y+nz(40),r:42,s:-Math.sign(M.tw),u:5,a:null,t:0};
   else if(sv.length&&!(zr&&zr.w>0)&&(()=>{const dvo=M.E.filter(e=>e.t==='dv'&&(!(e.o.par?.hp>0)||e.o.x<=e.o.par.x)).map(e=>e.o)[0],ci=u==='l'&&nl&&R()<.8?nl[1]:odr&&R()<.8?odr.o:dvo&&R()<.8?dvo:zr||0;if(!ci)return 0;pl={k:'m',o:ci,t:0,nx:nz(20),ny:nz(20),q:88+R()*50,p:0};return 1})());
   else if(hr&&(!me.length||R()<.6)){const T=(u==='v'?A.P:M.E.filter(e=>e.st||e.t==='boss').map(e=>e.o)).map(p=>[Math.hypot(p.x-A.x,p.y-A.y),p]).sort((p,q)=>p[0]-q[0])[0];pl=T?{k:'n',o:T[1],t:0,f:R()*6,x:A.x,y:A.y}:null}
   else if(u==='k'&&kr.length&&R()<.6)pl={k:'j',x:kr[0][1].x,y:kr[0][1].y,t:0};
   else if(me.length&&me[0][1].t==='jh'){const e=me[0][1],c=Math.cos(e.a),s=Math.sin(e.a),x=e.x-c*66,y=e.y-s*66,q=(A.x-x)*-s+(A.y-y)*c>0?1:-1;pl={k:'p',o:e.o,t:0,b:[[x-s*42*q+nz(14),y+c*42*q+nz(14)],[x+s*48*q+nz(14),y-c*48*q+nz(14)]]}}
   else if(me.length&&me[0][1].t==='kl'){const e=me[0][1];pl={k:'p',o:e.o,t:0,b:[[e.x+Math.cos(e.kn)*42+nz(12),e.y+Math.sin(e.kn)*42+nz(12)]]}}
   else if(me.length&&me[0][1].g&&me[0][1].g.M.length>1&&R()<(vs>.8?.85:.5)&&(()=>{const G=M.E.filter(e=>e.g===me[0][1].g),x=G.reduce((s,e)=>s+e.x,0)/G.length,y=G.reduce((s,e)=>s+e.y,0)/G.length,m=Math.max(...G.map(e=>Math.hypot(e.x-x,e.y-y)));if(m>64||G.length<2)return 0;pl={k:'k',g:1,x:x+nz(16),y:y+nz(16),r:m+V.R*.8+26+R()*16,s:R()<zv?1:Math.abs(M.tw)>3?-Math.sign(M.tw):R()<.5?1:-1,u:5.8+R(),a:null,t:0};return 1})());
   else if(me.length){const e=me[0][1];pl={k:'k',o:e.o,x:e.x+nz(26),y:e.y+nz(26),r:e.r+V.R*.8+18+R()*26+vel*(.5+R()),s:R()<zv?1:R()<.55&&Math.abs(M.tw)>3?-Math.sign(M.tw):R()<.5?1:-1,u:5.6+R()*1.6,a:null,t:0,p:.3}}
   else if(kr.length)pl={k:'j',x:kr[0][1].x,y:kr[0][1].y,t:0};else pl={k:'j',x:360+nz(250),y:500+nz(350),t:0}}
  else{pl.t+=dt;if(pl.k==='m'){const o=pl.o,L=A.LM.filter(l=>l.on&&l!==o);pl.p-=dt;if(o.t==='lm'?o.on:o.hp<=0||o.w>0&&o.zr){pl=null;cek=my*R()}else if(!L.length||pl.t>4.5){pl=null;cek=my*R()}else{const X=(o.par?.hp>0?(o.x+o.par.x)/2:o.x),Y=(o.par?.hp>0?(o.y+o.par.y)/2:o.y);if(!pl.S||!pl.S.on)pl.S=L.map(l=>[Math.hypot(l.x-A.x,l.y-A.y)+Math.hypot(l.x-X,l.y-Y)*.5+(o.t!=='lm'&&Math.hypot(l.x-X,l.y-Y)<230?400:0),l]).sort((a,b)=>a[0]-b[0])[0][1];if(pl.p<=0){pl.p=.25;pl.nx=pl.nx*.55+nz(9);pl.ny=pl.ny*.55+nz(9);pl.X=X;pl.Y=Y}const l=Math.hypot(pl.X-pl.S.x,pl.Y-pl.S.y)||1;if(o.t!=='lm')pl.q=Math.max(45,Math.min(pl.q,l-125));c=[pl.S.x+(pl.X-pl.S.x)/l*pl.q+pl.nx,pl.S.y+(pl.Y-pl.S.y)/l*pl.q+pl.ny];rych=ru*.8}}
   else if(pl.k==='j'){c=[pl.x,pl.y];if(Math.hypot(pl.x-A.x,pl.y-A.y)<14||pl.t>1.6){pl=null;cek=my*.3*R()}}
   else if(pl.k==='p'){const q=pl.b[0];if(!q||pl.o.hp<=0||pl.t>2.4&&!pl.o.tah||pl.t>7){pl=null;cek=my*R()}else{c=q;if(Math.hypot(q[0]-A.x,q[1]-A.y)<13){pl.b.shift();if(pl.o.tah&&!pl.b.length)pl.b.push([Math.max(70,Math.min(650,A.x+nz(190))),Math.max(70,Math.min(930,A.y+nz(190)))])}}}
   else if(pl.k==='n'){if(pl.o.hp<=0||pl.o.d||pl.t>6||!A.P.includes(pl.o)&&!A.E.includes(pl.o)){pl=null;cek=my*R()}else if(M.e<.93){c=[pl.x+Math.cos(pl.f+=dt*4)*80,pl.y+Math.sin(pl.f*.5)*50];pl.h=0}else if(pl.o.t&&J.azVar(pl.o)>.3&&R()<vs){c=[A.x+(A.x-pl.o.x)*.4+Math.cos(t*9)*50,A.y+(A.y-pl.o.y)*.4+Math.sin(t*9)*50]}else c=[pl.o.x,pl.o.y]}
   else{if(pl.o){pl.p-=dt;if(pl.p<=0){pl.p=.3;const e=M.E.find(e=>e.o===pl.o);if(e){pl.x+=(e.x-pl.x)*.6+nz(8);pl.y+=(e.y-pl.y)*.6+nz(8)}}}const d=Math.hypot(A.x-pl.x,A.y-pl.y);if(pl.a===null){const q=Math.atan2(A.y-pl.y,A.x-pl.x);c=[pl.x+Math.cos(q)*pl.r,pl.y+Math.sin(q)*pl.r];if(Math.abs(d-pl.r)<14||pl.t>1.8){pl.a=q;pl.n=0}}else{const w=rych/pl.r;pl.a+=pl.s*w*dt;pl.n+=w*dt;c=[pl.x+Math.cos(pl.a)*pl.r,pl.y+Math.sin(pl.a)*pl.r]}if(pl&&(pl.o&&pl.o.hp<=0||pl.n>pl.u)){pl=null;cek=my*(.4+R()*.8)}}}
  /* ruka má setrvačnost a omezenou rychlost */
  let wx=0,wy=0;if(c){const dx=c[0]-A.x,dy=c[1]-A.y,l=Math.hypot(dx,dy)||1,s=Math.min(rych,l*12);wx=dx/l*s;wy=dy/l*s}vx+=(wx-vx)*Math.min(1,dt*14);vy+=(wy-vy)*Math.min(1,dt*14);A.cil=[A.x+vx*dt*2.1,A.y+vy*dt*2.1];
  if(A.nab>=V.nb){plna+=dt;if(plna>1.2&&R()<dt*.6){J.azSpec();plna=0}}else plna=0;J.azKrok(dt)}
 vys.push([A.kw?1:0,A.hit,t,A.uk])}const w=vys.filter(v=>v[0]);return[w.length,vys.reduce((s,v)=>s+v[1],0)/n,w.length?w.reduce((s,v)=>s+v[2],0)/w.length:0,Object.entries(kdo).map(e=>e.join(' ')).join(', ')]}"""
H=(('poprvé',(.34,300,.6,.5,0,0)),('krouživý',(.3,470,.55,.1,.85,34)),('zkušený',(.2,480,.92,.18,0,0)))
# krouživý = podle nahrávek autorky: velké rychlé kruhy, skoro bez zastavení, většinou na jednu stranu
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());open(D+'ac.html','w',encoding='utf8').write(t);pg.goto(f'file://{D}ac.html');pg.wait_for_timeout(400);pg.evaluate("window.ST=1;J.sv.t.l=1;J.sv.eq=Object.values(J.BY).filter(y=>!y.r&&y.pas!=='life')[0].id;J.sv.es='bavlna'");pg.wait_for_timeout(80)
    for i in range(*a[:2]):
        o=[]
        for n,q in H:
            r=pg.evaluate(BOT,[i,*q,N]);o.append(f"{n} {r[0]*100//N} % zásahů {r[1]:.1f} {r[2]:.0f}s [{r[3]}]")
        print(i+1,' | '.join(o),flush=True)
    print('chyby',er);b.close()
