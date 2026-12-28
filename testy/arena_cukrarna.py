# Svět 7, Cukrárna: hráč, který kreslí čáry. Vidí se zpožděním, kreslí křivě a pomalu, občas přehlédne, že někdo svítí. K tomu slepý hráč, který jen čmárá.
# python3 arena_cukrarna.py [OD DO] [HER]
import sys
from playwright.sync_api import sync_playwright
D='/home/claude/jt/';a=[int(x) for x in sys.argv[1:]] or [60,70];N=a[2] if len(a)>2 else 12
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={BY,azStart,azKrok,azSpec,azCara,azCuTah,azLc,azRoz,azVar,AZL,T(v){T+=v},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
BOT="""([i,ne,vs,my,ry,slepy,n])=>{const vys=[],kdo={};for(let g9=0;g9<n;g9++){J.azStart(i,1);const A=J.AZ,R=Math.random,nz=s=>(R()+R()+R()-1.5)*s;let t=0,cek=.8,kr=null,zi=A.zi;const D=o=>Math.hypot(o.x-A.x,o.y-A.y);
 while(t<200&&!A.k){J.T(.016);t+=.016;const dt=.016;if(A.zi<zi){zi=A.zi;const e=A.E.map(e=>[D(e),e.t]).sort((a,b)=>a[0]-b[0])[0];kdo[e?e[1]:'?']=(kdo[e?e[1]:'?']||0)+1;kr=null;A.cs=null;cek=.2}
  const u=A.L.uk[A.uk]?.[0];
  if(kr){kr.t+=dt;const f=Math.min(1,kr.t/kr.d);while(kr.j<kr.P.length&&kr.j<f*kr.P.length)J.azCuTah(A.cs,...kr.P[kr.j++]);if(f>=1){const P=A.cs.P;A.cs=null;kr=null;J.azCara(P);cek=my*(.4+R()*.8)}}
  else if(!A.bh){cek-=dt;const zl=A.E.filter(e=>!(e.z>0)&&e.hp>0&&J.azVar(e)>.35&&D(e)<e.r+80).sort((a,b)=>D(a)-D(b))[0],st=A.S.find(s=>{const x=A.x-s.x,y=A.y-s.y;return Math.hypot(x,y)<95&&x*s.vx+y*s.vy>0});
   let C=null;if(slepy){if(cek<=0)C=Array.from({length:4},()=>[A.x+nz(230),A.y+nz(230)])}
   else if((zl||st)&&R()<vs*dt*7){const o=zl||st,l=D(o)||1;C=[[A.x+(A.x-o.x)/l*150+nz(50),A.y+(A.y-o.y)/l*150+nz(50)]]}
   else if(cek<=0){const vid=e=>!(e.z>0)&&e.hp>0&&Math.abs(e.x-A.x)<190&&Math.abs(e.y-A.y)<250,E=A.E.filter(vid).filter(e=>e.t!=='boss'&&(u!=='c'||e.t!=='mr'||e.nes||R()<.3)&&(J.azVar(e)<.3||R()>vs)).sort((a,b)=>D(a)-D(b)),B=A.E.find(e=>e.dc&&!(e.z>0));
    if(B){const L=[...B.sv].map(s=>[Math.atan2(s.y-B.y,s.x-B.x),s]),m=Math.atan2(A.y-B.y,A.x-B.x);if(D(B)>190){C=[[B.x+Math.cos(m)*125,B.y+Math.sin(m)*125]]}else{const s=R()<.5?1:-1,q=a=>((a*s-m*s)%6.283+6.283)%6.283,K=L.map(x=>q(x[0])).sort((a,b)=>a-b),k=K[2]+.25;C=[];for(let z=Math.max(0,K[0]-.35);z<=k+.01;z+=.35)C.push([B.x+Math.cos(m+z*s)*(88+nz(ne*.7)),B.y+Math.sin(m+z*s)*(88+nz(ne*.7))])}}
    else if(u==='c'&&A.ob&&(!E.length||R()<.7)){C=[];let x=A.x,y=A.y;const P=new Set();for(let j=A.ob.i;j<A.ob.q.length;j++){const b=A.BO.filter(b=>b.c===A.ob.q[j]&&!P.has(b)).sort((p,q)=>Math.hypot(p.x-x,p.y-y)-Math.hypot(q.x-x,q.y-y))[0];if(!b||C.length&&Math.hypot(b.x-x,b.y-y)>260)break;P.add(b);
      /* obejít bonbon, který teď nechci, když si ho všimnu */const zb=A.BO.find(w=>w!==b&&!P.has(w)&&(()=>{const X=b.x-x,Y=b.y-y,l=X*X+Y*Y,u=((w.x-x)*X+(w.y-y)*Y)/l;return u>.1&&u<.95&&Math.hypot(x+X*u-w.x,y+Y*u-w.y)<34})());if(zb&&R()<vs){const X=b.x-x,Y=b.y-y,l=Math.hypot(X,Y);C.push([zb.x-Y/l*56,zb.y+X/l*56])}C.push([b.x,b.y]);x=b.x;y=b.y}}
    else if(u==='v'&&A.P.length&&R()<.65){const p=[...A.P].sort((a,b)=>D(a)-D(b))[0];C=[[p.x,p.y]]}
    else if(u==='k'&&A.K.length&&R()<.6){const K=[...A.K].sort((a,b)=>D(a)-D(b)).slice(0,3);C=K.map(k=>[k.x,k.y])}
    else if(E.length){const e=E[0],l=D(e)||1,ux=(e.x-A.x)/l,uy=(e.y-A.y)/l;if(e.t==='pl'){const z=Math.max(0,J.azRoz()*1.25-l);C=z>0?[[A.x-uy*z*.55,A.y+ux*z*.55],[e.x-ux*30-uy*z*.4,e.y-uy*30+ux*z*.4],[e.x,e.y],[e.x+ux*40,e.y+uy*40]]:[[e.x+ux*40,e.y+uy*40]]}else if(e.t==='lz')C=[[e.x+ux*75,e.y+uy*75],[e.x+ux*60-uy*30,e.y+uy*60+ux*30],[e.x-ux*50,e.y-uy*50]];else{C=[[e.x+ux*34,e.y+uy*34]];const f=E.find(o=>o!==e&&o.t!=='pl'&&o.t!=='lz'&&Math.hypot(o.x-e.x,o.y-e.y)<150);if(f)C=[[e.x,e.y],[f.x+(f.x-e.x)*.3,f.y+(f.y-e.y)*.3]]}}
    else {const b=A.E.filter(e=>e.hp>0&&!(e.z>0)).sort((a,b)=>D(a)-D(b))[0];if(b)C=[[A.x+(b.x-A.x)/D(b)*160,A.y+(b.y-A.y)/D(b)*160]];else cek=.3}}
   if(C&&C.length){C=C.map(q=>[q[0]+nz(ne),q[1]+nz(ne)]);const Q=[[A.x,A.y],...C],P=[];let L=0;for(let j=1;j<Q.length;j++){const l=Math.hypot(Q[j][0]-Q[j-1][0],Q[j][1]-Q[j-1][1]);L+=l;for(let m=1;m<=8;m++)P.push([Q[j-1][0]+(Q[j][0]-Q[j-1][0])*m/8,Q[j-1][1]+(Q[j][1]-Q[j-1][1])*m/8])}A.cs={o:[0,0],P:[[A.x,A.y]],l:0,t:0};kr={P,j:0,t:0,d:.15+L/ry}}}
  if(!slepy&&A.nab>=A.V.nb&&R()<dt*.5||slepy&&A.nab>=A.V.nb)J.azSpec();J.azKrok(dt)}
 vys.push([A.kw?1:0,A.hit,t,A.uk])}const w=vys.filter(v=>v[0]);return[w.length,vys.reduce((s,v)=>s+v[1],0)/n,w.length?w.reduce((s,v)=>s+v[2],0)/w.length:0,Object.entries(kdo).map(e=>e.join(' ')).join(', ')]}"""
H=(('poprvé',(26,.45,.75,420,0)),('zkušený',(12,.9,.3,800,0)),('čmárá naslepo',(0,0,.1,900,1)))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());open(D+'cu.html','w',encoding='utf8').write(t);pg.goto(f'file://{D}cu.html');pg.wait_for_timeout(400);pg.evaluate("window.ST=1;J.sv.t.l=1;J.sv.eq=Object.values(J.BY).filter(y=>!y.r&&y.pas!=='life')[0].id;J.sv.es='bavlna'")
    for i in range(*a[:2]):
        o=[]
        for n,q in H:r=pg.evaluate(BOT,[i,*q,N]);o.append(f"{n} {r[0]*100//N} % zásahů {r[1]:.1f} {r[2]:.0f}s [{r[3]}]")
        print(i+1,' | '.join(o),flush=True)
    print('chyby',er);b.close()
