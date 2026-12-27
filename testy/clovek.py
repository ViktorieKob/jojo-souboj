# Zkušební hráč, který hraje jako člověk: vidí scénu se zpožděním, prst má omezenou rychlost a míří nepřesně,
# rozhoduje se jen několikrát za vteřinu, ve tmě nevidí daleko a nezná žádné finty. Použití: clovek.py OD DO POČET [profil]
import sys,json
from playwright.sync_api import sync_playwright
a,b0,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);PR=sys.argv[4].split(',') if len(sys.argv)>4 else ['slaby','bezny']
YS=sys.argv[5].split(',') if len(sys.argv)>5 else [None]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("gc.getContext('webgl',","((a,b)=>null)('webgl',").replace("zc.getContext('webgl',","((a,b)=>null)('webgl',")
i=t.rindex("requestAnimationFrame(loop)");t=t[:i]+"0"+t[i+len("requestAnimationFrame(loop)"):]
t=t.replace("let lt=0;","""window.J={get G(){return G},get sv(){return sv},LVD,go,newG,BY,step,back,TOP,W:()=>W,FL:()=>FL,ddCile,ddHot,NEP,ddSvit,ddMus,ddVid,
 zac(x,y){doStredu();G.tq=[{x,y}];G.st='out'},hyb(x,y){G.tq.push({x,y})},pust(){G.lock=0;if(G.st==='out'){closeSoon();if(G.st==='out')back()}},T(v){T=v}};let lt=0;""",1)
f=f'/home/claude/jt/cl{a}_{b0}.html';open(f,'w',encoding='utf8').write(t)
JS=r"""([n,N,pf,YO])=>{const R=Math.random,nor=()=>(R()+R()+R()-1.5)*1.15,P={novacek:{lag:.55,sum:30,v:330,roz:.55,vsim:.12,klid:.8},slaby:{lag:.42,sum:21,v:430,roz:.42,vsim:.4,klid:.55},bezny:{lag:.3,sum:14,v:620,roz:.28,vsim:.7,klid:.35},dobry:{lag:.22,sum:9,v:850,roz:.2,vsim:.9,klid:.2}}[pf],D=(a,b,c,d)=>Math.hypot(a-c,b-d),W=J.W();const o={pok:0,roz:0,w:0,z:[],zb:[],ztr:{},hv:0,sv:[]};
for(let k=0;k<N;k++){J.sv.lv=60;J.sv.own={start:1,[YO||'start']:1};J.sv.eq=YO||'start';J.go('game');J.newG('run',J.BY[J.sv.eq],n);const G=J.G,L=G.L,TT=G.dd;let T=0,cas=0,hist=[],f=null,cil=null,rozh=0,pauza=.6,lz=G.lives,poc=0;const dt=1/60;
 while(!G.over&&T<150){T+=dt;J.T(T);
  hist.push({t:T,en:G.en.filter(e=>!e.dead&&!e.cap).map(e=>({x:e.x,y:e.y,t:e.t,ut:e.ut,hunt:e.hunt,g:e.g,tv:e.tv,r:e})),q:{...G.q}});while(hist.length>2&&hist[1].t<T-P.lag)hist.shift();const V=hist[0];
  const q=G.q,vid=e=>!L.tma||D(e.x,e.y,q.x,q.y)<150||e.g||J.ddSvit(e.x,e.y)||R()<.004;
  const cile=()=>{const A=[];if(L.cil||G.dd.B){for(const e of V.en)if(!J.NEP[e.t]&&e.t!=='ozubec'&&e.t!=='rampouch'&&vid(e)&&!e.r.dead)A.push({x:e.x,y:e.y,k:'e',r:e.r,c:e.tv?1.7:e.g?.7:1})}
   if(L.sv||L.skr)for(const l of G.lm)if(!l.on&&(!L.por||l.por===G.lm.filter(l=>l.on).length+1))A.push({x:l.x,y:l.y,k:'l',r:l,c:l.p>0?.3:.8});
   if(L.ne)for(const e of V.en)if(e.t===L.ne[0]&&!e.r.dead)A.push({x:e.x,y:e.y,k:e.t==='jezek'?'o':e.t==='meduza'?'m':'n',r:e.r,c:.8});
   for(const w of G.dd.kol||[])if(!w.w)A.push({x:w.x,y:w.y,k:'o',r:w,c:.7});if(L.ocel)for(const b of G.dd.pum)if(!b.t&&!(b.off>0)&&G.dd.vec.some(e=>e.z>0&&D(e.x,e.y,b.x,b.y)<90))A.push({x:b.x,y:b.y,k:'p',r:b,c:.8});if(L.rak)for(const b of G.dd.rak)if(!b.st)A.push({x:b.x,y:b.y,k:'w',r:b,c:1.5});
   for(const v of G.dd.vec)if(!v.dead&&(v.k==='k'||!(v.zam&&!G.dd.klic))&&!(v.kolo&&v.zam)&&!(L.ocel&&v.z>0)&&!(v.sk!==undefined&&J.ddMus(v)<.7)&&J.ddVid(v))A.push({x:v.x,y:v.y,k:'v',r:v,c:v.k==='k'?.3:.8});if(G.dd.ryb&&!A.length)for(const y of G.dd.ryb)A.push({x:y.x,y:y.y,k:'w',r:y,c:1});if(!A.length&&!L.sv&&!L.skr)for(const e of V.en)if(e.t==='strep')A.push({x:e.x,y:e.y,k:'e',r:e.r,c:1.5});return A};
  const B=G.dd.B,nes=G.dd.nes.length;
  if(!f){pauza-=dt;if(pauza<=0&&G.st==='rest'){let A=cile();if(B&&B.st!=='odkryt'&&R()<.5)A=A.filter(c=>D(c.x,c.y,B.x,B.yy)>B.r+50);if(B&&!A.length&&(B.st==='odkryt'||R()<.35))A=[{x:B.x,y:B.yy+(B.st==='odkryt'?0:B.r+90),k:'b0',r:{},c:1}];if(A.length){const s=A.sort((x,y)=>D(x.x,x.y,q.x,q.y)*x.c-D(y.x,y.y,q.x,q.y)*y.c)[Math.min(A.length-1,R()*3|0)],u=R()*6.28,d=60+R()*90;const x=Math.max(24,Math.min(W-24,s.x+Math.cos(u)*d)),y=Math.max(J.TOP()+6,Math.min(J.FL()-20,s.y+Math.sin(u)*d));f={x,y,vx:0,vy:0};J.zac(x,y);cil=s;rozh=P.roz;f.od=T;f.nx=nor()*P.sum;f.ny=nor()*P.sum}else pauza=.2}}
  else{if(G.st!=='out'){f=null;pauza=P.klid+R()*.35;continue}rozh-=dt;
   const hori=(G.dd.pum||[]).find(b=>b.t>0);if(hori){f.ut=(f.ut||0)+dt;if(f.ut>P.lag+.1&&R()<P.vsim*.12+.05){J.pust();f=null;pauza=P.klid+R()*.35+(D(hori.x,hori.y,W/2,J.FL()*.6)<90?1:0);continue}}
   if(f.wp){if(!f.wp.length||G.spin<.12){f.wp=null;cil=null;rozh=0}else{const w=f.wp[0];cil={x:w[0],y:w[1],k:'c'};if(D(f.x,f.y,w[0],w[1])<20)f.wp.shift();rozh=9}}
   else if(cil&&(cil.k==='o'||cil.k==='m')&&D(f.x,f.y,cil.x,cil.y)<150){const c=cil,n=()=>nor()*P.sum*.7,rr=62;f.wp=[];if(c.k==='o'){const u=Math.atan2(f.y-c.y,f.x-c.x),s=R()<.5?1:-1;for(let i=0;i<=8;i++){const a=u+s*i*.8;f.wp.push([c.x+Math.cos(a)*rr+n(),c.y+Math.sin(a)*rr+n()])}}else{const s=Math.sign(f.x-c.x)||1;if(f.y>c.y-40)f.wp.push([c.x+s*75+n(),c.y+n()]);f.wp.push([c.x+s*20+n(),c.y-75+n()],[c.x+n()*.6,c.y+8+n()*.4])}for(const w of f.wp){w[0]=Math.max(14,Math.min(W-14,w[0]));w[1]=Math.max(J.TOP(),Math.min(J.FL()-8,w[1]))}rozh=9}

   if(rozh<=0){rozh=P.roz*(.7+R()*.6);f.nx=nor()*P.sum;f.ny=nor()*P.sum;let A=cile();const ut=V.en.filter(e=>(e.ut||e.hunt||e.t==='nuzky'&&!L.ne)&&!e.r.dead&&G.path.some((p,i)=>i%4===0&&D(p.x,p.y,e.x,e.y)<80));
    // vrátit se? otáčky dochází, je co donést, nebo už je provázek naříznutý
    const mez=pf==='slaby'?.2:.28,hot=J.ddCile().length&&nes&&(L.cil?nes>=6+R()*5:nes>=2+R()*3);if(G.spin<mez&&R()<.85||hot||G.dur<=1&&nes&&R()<.35||G.dur<=1&&!nes&&R()<.12){J.pust();f=null;pauza=P.klid+R()*.35;continue}
    if(B){if(B.st==='odkryt'&&R()<.8)A=[{x:B.x,y:B.yy,k:'b',c:1}];else if(D(B.x,B.yy,q.x,q.y)<B.r+60&&R()<P.vsim){const u=Math.atan2(q.y-B.yy,q.x-B.x);A=[{x:q.x+Math.cos(u)*110,y:q.y+Math.sin(u)*110,k:'u',c:1}]}else A=A.filter(c=>D(c.x,c.y,B.x,B.yy)>B.r+40||R()<.1)}
    if(cil?.k==='l'&&!cil.r.on){if(ut.length&&R()<P.vsim*.7){const e=ut.sort((a,b)=>D(a.x,a.y,q.x,q.y)-D(b.x,b.y,q.x,q.y))[0];f.zpet=cil;cil={x:e.x,y:e.y,k:'e',r:e.r,c:1}}}
    else if(f.zpet&&(cil.r?.dead||R()<.5)&&!f.zpet.r.on){cil=f.zpet;f.zpet=null}
    else if(ut.length&&R()<P.vsim*.5){const e=ut[0];cil={x:e.x,y:e.y,k:'e',r:e.r,c:1}}
    else if(A.length)cil=A.map(c=>({...c,s:(D(c.x,c.y,q.x,q.y)+20)*c.c*(.8+R()*.5)})).sort((a,b)=>a.s-b.s)[0];else cil={x:40+R()*(W-80),y:J.TOP()+30+R()*(J.FL()-J.TOP()-70),k:'w'}}
   if(cil){const drz=cil.k==='l'||cil.k==='b'||cil.k==='c',e=cil.k==='e'||cil.k==='n'?V.en.find(e=>e.r===cil.r):null;let x=(e||cil).x+f.nx*(cil.k==='c'?0:drz?.7:1),y=(e||cil).y+f.ny*(cil.k==='c'?0:drz?.7:1);if(cil.k==='l'){x=cil.r.x+f.nx*.8;y=cil.r.y+f.ny*.8}if(!drz){const u=D(x,y,f.x,f.y)||1;x+=(x-f.x)/u*26;y+=(y-f.y)/u*26}
    // červeným hlídkám se vyhýbá, ale pozdě
    if(cil.k!=='c')for(const h of[...(G.dd.kor||[]),...(G.dd.lis||[]).filter(l=>l.t>2.05+P.lag&&l.t<3.2),...(G.dd.ds||[]).filter(s=>s.t>P.lag&&s.t<2).map(s=>({x:s.x,y:f.y}))]){const d=D(h.x,h.y,f.x,f.y)||1;if(d<62&&R()<P.vsim){x+=(f.x-h.x)/d*130;y+=(f.y-h.y)/d*130}}
    for(const h of V.en)if(h.t==='ozubec'){const d=D(h.x,h.y,f.x,f.y);if(d<85&&R()<P.vsim){x+=(f.x-h.x)/d*130;y+=(f.y-h.y)/d*130}}
    let sv9=0;if(L.ryc&&cil.k==='v'&&cil.r.z>0){if(!f.sw||T>f.sw.t){const u=Math.atan2(cil.r.y-f.y,cil.r.x-f.x)+nor()*.25;f.sw={t:T+.55,x:cil.r.x+Math.cos(u)*110,y:cil.r.y+Math.sin(u)*110}}x=f.sw.x;y=f.sw.y;sv9=1}const d=D(x,y,f.x,f.y)||1,v=sv9?Math.min(P.v*2,d*12):Math.min(P.v,d*7),u=Math.min(1,dt*11);f.vx+=((x-f.x)/d*v-f.vx)*u;f.vy+=((y-f.y)/d*v-f.vy)*u;f.x=Math.max(12,Math.min(W-12,f.x+f.vx*dt));f.y=Math.max(J.TOP()-10,Math.min(J.FL(),f.y+f.vy*dt));J.hyb(f.x,f.y)}}
  {const h=!!G.hold;if(h&&!G._h)o.pok++;G._h=h;if(G.hold)o.dr=(o.dr||0)+dt}J.step(dt/2);if(!G.over)J.step(dt/2);{const n=G.en.find(e=>!(e.x===e.x&&e.y===e.y))||G.dd.vec.find(e=>!(e.x===e.x));if(n&&!o.nan)o.nan=JSON.stringify([T,n.t,n.x,n.y,n.kx,n.ky,n.vx,n.hx,n.hy,n.pas]);if(!(G.q.x===G.q.x)&&!o.nan)o.nan='yoyo '+T}if(G.lives<lz){lz=G.lives;const w=document.querySelector('#msg,#say')?.textContent?.split(',')[0]||'?';o.ztr[w]=(o.ztr[w]||0)+1}}
 o.roz+=G.lm.filter(l=>l.on).length;const v=G.over&&J.ddHot();if(v){o.w++;o.zb.push(Math.round(G.dd.cas));if(G.lost===0)o.hv++}o.z.push(G.lost);o.TT=(o.TT||0)+T/N;o.sv.push(J.ddCile().map(c=>Math.min(1,c[1]/c[2])).reduce((a,b)=>a+b,0)/Math.max(1,J.ddCile().length))}
const pr=A=>A.length?(A.reduce((a,b)=>a+b,0)/A.length):0;return `${YO||''} ${pf} ${Math.round(o.w/N*100)}% vyher, ztraceno ${pr(o.z).toFixed(1)}, zbylo ${pr(o.zb).toFixed(0)} s, trvalo ${o.TT.toFixed(0)} s, svetel ${(o.roz/N).toFixed(1)} na ${(o.pok/N).toFixed(1)} pokusu, splneno ${Math.round(pr(o.sv)*100)}%, ${JSON.stringify(o.ztr)} ${o.nan?'NAN '+o.nan:''}`}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(400);print(er)
    for n in range(a,b0+1):print(n,pg.evaluate("n=>J.LVD[n-1].cs",n),' | '.join(pg.evaluate(JS,[n,N,q,YO]) for YO in YS for q in PR),flush=True)
    b.close()
