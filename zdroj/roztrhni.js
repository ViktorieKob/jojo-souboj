/* ===== ROZTRŽENÍ BALÍČKU: napne se a praská mu světlo švem, pak se roztrhne na kusy a věc vyletí. Čím vzácnější, tím delší napětí a větší show. Platí pro všechny balíčky i bedýnky, na výšku i na šířku ===== */
const rzBk=u=>{u=cl(u,0,1)-1;return 1+2.5*u*u*u+1.5*u*u},rzDel=()=>finKlid()?.35:.95+(O.best>2?.45:0)+(O.best>4?.35:0),rzBa=(r,i=0)=>r===5?`hsl(${(T*90+i*47)%360} 95% 74%)`:RAR[r][1],
 rzR=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
function rzZar(X,Y,R,c,a){const q=g.createRadialGradient(X,Y,0,X,Y,R);q.addColorStop(0,rgbaC(c,a));q.addColorStop(.45,rgbaC(c,a*.35));q.addColorStop(1,rgbaC(c,0));g.fillStyle=q;g.fillRect(X-R,Y-R,R*2,R*2)}
/* otáčející se paprsky za věcí */
function rzPap(X,Y,r,u,L){const n=6+r*2,A=(.07+.045*r)*u;if(A<=0)return;g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const a=i/n*TAU+T*(i%2?.22:-.15),w=.05+.05*rzR(i),l=L*(.75+.35*rzR(i+20)+.08*Math.sin(T*2+i)),c=r===5?mixc('#ff8ad0','#7ff0ff',.5+.5*Math.sin(T*2+i)):RAR[r][1],q=g.createRadialGradient(X,Y,L*.08,X,Y,l);q.addColorStop(0,rgbaC(c,A*1.6));q.addColorStop(1,rgbaC(c,0));g.fillStyle=q;g.beginPath();g.moveTo(X,Y);g.lineTo(X+Math.cos(a-w)*l,Y+Math.sin(a-w)*l);g.lineTo(X+Math.cos(a+w)*l,Y+Math.sin(a+w)*l);g.fill()}g.restore()}
/* napínání. Vrací 1, když má prasknout */
function rzNapni(X,Y,s,ya,pi){const D=rzDel(),u=cl(O.t/D,0,1),r=O.best,c=RAR[r][1],bx=PST[O.k].box,kl=finKlid();
 if(r>2){g.fillStyle=`rgba(4,2,8,${.55*u})`;g.fillRect(0,0,W,H)}
 rzPap(X,Y,r,u*u*.8,s*3.4);g.save();g.globalCompositeOperation='lighter';rzZar(X,Y,s*(1.4+1.5*u),c,.15+.5*u*u);g.restore();
 const pu=Math.pow(Math.max(0,Math.sin(O.t*(9+14*u))),2)*u,tr=kl?0:u*u,sx=1+.13*pu+.05*u,sy=1-.07*pu+.04*u,ox=Math.sin(O.t*71)*7*tr,oy=Math.cos(O.t*83)*5*tr-10*u;
 g.save();g.translate(X+ox,Y+oy);g.scale(sx,sy);drawPack(g,O.k,0,0,s*(1+.1*u),0,Math.sin(O.t*46)*.05*tr,ya,pi);
 /* šev praská zleva doprava a jde z něj světlo */
 const p=cl((u-.2)/.75,0,1),w=s*(bx?.93:.64),y0=-s*(bx?.3:.42),N=18,B=[];for(let i=0;i<=N*p;i++)B.push([-w+2*w*i/N,y0+(rzR(i+O.sm)-.5)*s*.16+(bx?Math.abs(i/N-.5)*s*.0:0)]);
 if(B.length>1){g.globalCompositeOperation='lighter';for(let i=0;i<B.length;i+=1){const[x,y]=B[i],l=s*(.5+1.1*rzR(i+7))*p,a=-Math.PI/2+x/w*.85+.1*Math.sin(T*5+i),q=g.createLinearGradient(x,y,x+Math.cos(a)*l,y+Math.sin(a)*l);q.addColorStop(0,rgbaC(c,.5*p));q.addColorStop(1,rgbaC(c,0));g.fillStyle=q;g.beginPath();g.moveTo(x-s*.03,y);g.lineTo(x+Math.cos(a-.12)*l,y+Math.sin(a-.12)*l);g.lineTo(x+Math.cos(a+.12)*l,y+Math.sin(a+.12)*l);g.lineTo(x+s*.03,y);g.fill()}
  g.lineJoin='round';g.lineCap='round';for(const[lw,k]of[[.14,rgbaC(c,.35)],[.06,rgbaC(c,.9)],[.025,'#ffffff']]){g.lineWidth=s*lw*(.5+p*.7);g.strokeStyle=k;g.beginPath();B.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.stroke()}
  const[x,y]=B.at(-1);if(p<1&&!kl)for(let i=0;i<2;i++)O.fx.push({x:X+x*sx,y:Y+y*sy,vx:rnd(-90,90),vy:rnd(-190,-40),l:rnd(.25,.6),z:rnd(1.5,4),c:'#fff6dc'})}
 g.restore();
 const n=Math.floor(p*7);if(n>(O.pr||0)){O.pr=n;zvuk('nit',.35+.06*n,.8+n*.09);snd(170+n*46,.08,'triangle',230+n*60,.05)}return u>=1}
/* prasknutí: obrázek balíčku se rozdělí na cípy, které odletí */
function rzPrask(X,Y,s,ya,pi){const D=Math.min(2,devicePixelRatio||1),V=Math.ceil(s*2.9*D),kl=finKlid();const r=O.best;O.rz={t:0,X,Y,s,r,K:[]};
 if(!kl){const c=document.createElement('canvas');c.width=c.height=V;drawPack(c.getContext('2d'),O.k,V/2,V/2,s*1.1*D,0,0,ya,pi);const n=9,a0=rzR(O.sm)*6,A=i=>a0+(i+.6*(rzR(i%n+30+O.sm)-.5))/n*TAU,Q=i=>s*(.42+.22*rzR(i%n+50+O.sm)),z=(a,l)=>[Math.cos(a)*l,Math.sin(a)*l];
  for(let i=0;i<n;i++){const a=A(i),b=A(i+1===n?0:i+1)+(i+1===n?TAU:0),m=(a+b)/2,p=z(a,Q(i)),q=z(b,Q(i+1)),h=z(m,s*(.5+.2*rzR(i+70)));for(const[P,k]of[[[z(m,0),p,h,q],.75],[[p,z(a,s*1.5),z(m,s*1.6),z(b,s*1.5),q,h],1]]){const cx=P.reduce((v,w)=>v+w[0],0)/P.length,cy=P.reduce((v,w)=>v+w[1],0)/P.length,v=s*(3.2+3.4*rzR(i*3+k*9))*k;O.rz.K.push({P,cx,cy,x:0,y:0,vx:Math.cos(m)*v,vy:Math.sin(m)*v-s*2.3,r:0,w:(rzR(i+k*40)-.5)*13,f:rzR(i+k*60)*6,z:4+7*rzR(i+k*80)})}}O.rz.c=c;O.rz.V=V/D}
 zvuk('rana',.8);zvuk('vybuch',.35+.1*r);zvuk('svih',.8,.7);snd(90,.35,'triangle',45,.16);
 if(r>1)setTimeout(()=>[523,659,784,1046,1318,1568].slice(0,r+1).forEach((f,i)=>setTimeout(()=>snd(f,.3,'triangle',f,.08),i*62)),160);if(r>3)setTimeout(()=>zvuk('sklo',.6),380);
 for(let i=0;i<26+r*22&&!kl;i++){const a=rnd(0,TAU),v=rnd(90,420+r*70);O.fx.push({x:X,y:Y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-150,l:rnd(.7,1.9),z:rnd(3,8+r),c:r===5?`hsl(${rnd(0,360)} 95% 76%)`:i%3?RAR[r][1]:PACK[O.k].c})}}
/* záblesk, rázové kruhy a letící kusy obalu přes věc */
function rzKres(dt){const z=O.rz;if(!z)return;z.t+=dt;const{X,Y,s,r}=z,t=z.t;if(t>1.6){O.rz=null;return}
 g.save();if(z.c)for(const k of z.K){k.vy+=s*9.5*dt;k.vx*=1-dt*.7;k.x+=k.vx*dt;k.y+=k.vy*dt;k.r+=k.w*dt;g.save();g.globalAlpha=cl((1.35-t)*2.4,0,1);g.translate(X+k.cx+k.x,Y+k.cy+k.y);g.rotate(k.r);const o=Math.cos(t*k.z+(k.f>3?.5:-.5)),e=1+t*.5;g.scale(e*Math.max(.12,Math.abs(o)),e);g.beginPath();k.P.forEach((p,i)=>i?g.lineTo(p[0]-k.cx,p[1]-k.cy):g.moveTo(p[0]-k.cx,p[1]-k.cy));g.closePath();g.save();g.clip();g.drawImage(z.c,-z.V/2-k.cx,-z.V/2-k.cy,z.V,z.V);g.restore();g.globalCompositeOperation='source-atop';g.restore()}
 g.globalCompositeOperation='lighter';if(!finKlid()){if(t<.5)rzZar(X,Y,s*(1.5+9*t),'#ffffff',Math.pow(1-t/.5,2));if(r>2&&t<.12){g.fillStyle=`rgba(255,250,235,${.5*(1-t/.12)})`;g.fillRect(0,0,W,H)}}
 for(let i=0;i<1+(r>1)+(r>3);i++){const e=cl((t-i*.13)/.7,0,1);if(e>0&&e<1){g.globalAlpha=Math.pow(1-e,1.6)*.9;g.strokeStyle=i%2?'#ffffff':rzBa(r,i);g.lineWidth=s*.16*(1-e)+1;g.beginPath();g.arc(X,Y,s*(.3+3.4*(1-Math.pow(1-e,3))),0,TAU);g.stroke()}}g.restore()}
