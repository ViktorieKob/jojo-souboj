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
f=f'/home/claude/jt/na{a}_{b0}.html';open(f,'w',encoding='utf8').write(t)
JS=r"""([n,N,pf,YO])=>{const R=Math.random,nor=()=>(R()+R()+R()-1.5)*1.15,P={novacek:{lag:.55,sum:30,v:330,roz:.55,vsim:.12,klid:.8},slaby:{lag:.42,sum:21,v:430,roz:.42,vsim:.4,klid:.55},bezny:{lag:.3,sum:14,v:620,roz:.28,vsim:.7,klid:.35},dobry:{lag:.22,sum:9,v:850,roz:.2,vsim:.9,klid:.2}}[pf],D=(a,b,c,d)=>Math.hypot(a-c,b-d),W=J.W();const o={pok:0,roz:0,w:0,z:[],zb:[],ztr:{},hv:0,sv:[]};
for(let k=0;k<N;k++){J.sv.lv=60;J.sv.own={start:1,[YO||'start']:1};J.sv.eq=YO||'start';J.go('game');J.newG('run',J.BY[J.sv.eq],n);const G=J.G,L=G.L,TT=G.dd;let T=0,cas=0,hist=[],f=null,cil=null,rozh=0,pauza=.6,lz=G.lives,poc=0;const dt=1/60;
 while(!G.over&&T<150){T+=dt;J.T(T);
  hist.push({t:T,en:G.en.filter(e=>!e.dead&&!e.cap).map(e=>({x:e.x,y:e.y,t:e.t,ut:e.ut,hunt:e.hunt,g:e.g,tv:e.tv,r:e})),q:{...G.q}});while(hist.length>2&&hist[1].t<T-P.lag)hist.shift();const V=hist[0];
  if(!f){pauza-=dt;if(pauza<=0&&G.st==='rest'){f={x:30+R()*(W-60),y:J.TOP()+20+R()*(J.FL()-J.TOP()-40),t:0};J.zac(f.x,f.y);f.gx=f.x;f.gy=f.y}}
  else{if(G.st!=='out'){f=null;pauza=.35+R()*.3;continue}if(D(f.x,f.y,f.gx,f.gy)<15){f.gx=30+R()*(W-60);f.gy=J.TOP()+20+R()*(J.FL()-J.TOP()-40)}const d=D(f.x,f.y,f.gx,f.gy)||1,v=Math.min(d,650*dt);f.x+=(f.gx-f.x)/d*v;f.y+=(f.gy-f.y)/d*v;J.hyb(f.x,f.y);if(G.spin<.28){J.pust();f=null;pauza=.35+R()*.3;continue}}
  {const h=!!G.hold;if(h&&!G._h)o.pok++;G._h=h;if(G.hold)o.dr=(o.dr||0)+dt}J.step(dt/2);if(!G.over)J.step(dt/2);{const n=G.en.find(e=>!(e.x===e.x&&e.y===e.y))||G.dd.vec.find(e=>!(e.x===e.x));if(n&&!o.nan)o.nan=JSON.stringify([T,n.t,n.x,n.y,n.kx,n.ky,n.vx,n.hx,n.hy,n.pas]);if(!(G.q.x===G.q.x)&&!o.nan)o.nan='yoyo '+T}if(G.lives<lz){lz=G.lives;const w=document.querySelector('#msg,#say')?.textContent?.split(',')[0]||'?';o.ztr[w]=(o.ztr[w]||0)+1}}
 o.roz+=G.lm.filter(l=>l.on).length;const v=G.over&&J.ddHot();if(v){o.w++;o.zb.push(Math.round(G.dd.cas));if(G.lost===0)o.hv++}o.z.push(G.lost);o.TT=(o.TT||0)+T/N;o.sv.push(J.ddCile().map(c=>Math.min(1,c[1]/c[2])).reduce((a,b)=>a+b,0)/Math.max(1,J.ddCile().length))}
const pr=A=>A.length?(A.reduce((a,b)=>a+b,0)/A.length):0;return `${YO||''} ${pf} ${Math.round(o.w/N*100)}% vyher, ztraceno ${pr(o.z).toFixed(1)}, zbylo ${pr(o.zb).toFixed(0)} s, trvalo ${o.TT.toFixed(0)} s, svetel ${(o.roz/N).toFixed(1)} na ${(o.pok/N).toFixed(1)} pokusu, splneno ${Math.round(pr(o.sv)*100)}%, ${JSON.stringify(o.ztr)} ${o.nan?'NAN '+o.nan:''}`}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(400);print(er)
    for n in range(a,b0+1):print(n,pg.evaluate("n=>J.LVD[n-1].cs",n),' | '.join(pg.evaluate(JS,[n,N,q,YO]) for YO in YS for q in PR),flush=True)
    b.close()
