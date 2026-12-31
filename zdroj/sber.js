/* sbírání: kousek poskočí a vletí do yoya, s každým dalším v řadě stoupá tón a přibývá jisker. Řada se přeruší po vteřině bez sběru */
const SBT=[0,2,4,7,9];
function sbVzal(b){const n=Q.rn9=T-(Q.rt9??-9)<1.05?(Q.rn9||0)+1:1;Q.rt9=T;const c=BB[b.i%5];jis(b.x,b.y,3+Math.min(5,n),c,3.6+Math.min(3,n*.25),.1);jis(b.x,b.y,3,C.bi,2.2,.07);(Q.sb9??=[]).push({x:b.x,y:b.y,i:b.i,t:0,n});sbRoz(b.x,b.y,b.i);
 if(!(T-(Q.rz9??-9)<.05)){Q.rz9=T;const s=Math.min(n-1,11);zvuk('koralek',.3,1.1);huCink([72+12*(s/5|0)+SBT[s%5]],DE?.03:.055)}
 if(n%5===0){Q.rx9={n,t:0};if(!DE){jis(P.x,P.y,12,C.zl,5,.1);huCink([84,88,91],.035,.05)}}
 if(!DE)$('#skb').animate?.([{transform:'scale(1)'},{transform:'scale(1.16)',color:'#ffe9b8'},{transform:'scale(1)'}],{duration:190,easing:'ease-out'})}
/* ----- každý svět sbírá jinak. [letí celá věc, na kolik kousků se rozpadne, částice, barvy, počet, velikost, rychlost, chování] -----
   chování: g tíha (minus = stoupá), d brzdění, k třepotání, h za jak dlouho ho yoyo nasaje (0 = nenasaje), o krouží kolem yoya, e svítí, l jak dlouho žije */
mod('pap9',g=>g.box(-1,-1,-.06,1,1,.06,.02,BI,.6,.05));mod('min9',g=>{g.lat([[0,-.12],[.8,-.12],[1,-.08],[1,.08],[.8,.12],[0,.12]],16,BI,1,.05)});mod('lis9',g=>{for(const z of[1,-1])g.t([0,-1.2,0],[.55,0,.16*z],[0,1.2,0],[.5,0,z],[0,0,z],[.3,.3,z],BI,.7,.05).t([0,-1.2,0],[0,1.2,0],[-.55,0,.16*z],[-.5,0,z],[-.3,.3,z],[0,0,z],BI,.7,.05)});
mod('zub9',g=>{g.tor(.62,.2,BI,1,.03,mI(),14,5);for(let i=0;i<8;i++)g.box(-.13,.7,-.15,.13,1.05,.15,.03,BI,1,.03,mZ(i/8*TAU))});mod('not9',g=>{g.kou(.42,BI,1,.08,M(mT(-.3,-.7,0),mS(1.15,.85,.7)),10);g.box(.08,-.7,-.06,.2,1,.06,.02,BI,1,.08);g.box(.1,.62,-.06,.75,1,.06,.03,BI,1,.08,mZ(-.35))});mod('hve9',g=>{for(const z of[1,-1])for(let i=0;i<10;i++){const P=j=>{const r=j%2?.42:1,a=j/10*TAU+Math.PI/2;return[Math.cos(a)*r,Math.sin(a)*r,0]};g.t([0,0,.28*z],P(i),P(i+1),[0,0,z],[...P(i).slice(0,2),z],[...P(i+1).slice(0,2),z],BI,1,.1)}});
const SBA=[[0,0,'kap1',['#ffffff'],3,.035,3,{g:14,d:.6}],
[1,0,'min9',['#f2b04a','#ffd98a'],5,.11,4.2,{g:4,d:1,h:.28}],
[1,0,'not9',['#ff9ec4','#ffe08a','#9fd8ff'],5,.13,2.4,{g:-3,d:1.4,k:3,e:.25,l:1}],
[0,0,'kap1',['#e8367c','#2fb5a8','#ffb52e','#5a7bff'],15,.085,5.5,{g:17,d:.3,l:.9}],
[2,0,'pap9',['#fff6ea','#ff9a8a','#8fc7e8'],6,.12,2.6,{g:2.4,d:2.4,k:3.4,l:1.2}],
[0,5,'zub9',['#d8a765','#b5653a','#e9c987'],6,.13,4.2,{g:15,d:.4}],
[0,8,'drb1',['#e8faff','#9fdcff'],7,.05,2.6,{g:2.6,d:1.8,k:1,l:1.1}],
[0,4,'kry1',['#25e6ff','#ff3fa4','#fff36a'],9,.035,6.5,{g:0,d:3.4,e:.8,l:.6}],
[1,0,'lis9',['#3fae5a','#8fd65a','#e0c04a'],7,.13,3,{g:2.4,d:2,k:3.6,l:1.2}],
[0,8,'drb1',['#ffffff','#cdbcff'],4,.05,3.4,{g:9,d:.8,e:.2,l:.9}],
[3,0,'min9',['#c9ced8','#d8a765'],4,.09,3.6,{g:15,d:.3,pa:1}],
[1,0,'',['#aef0ff','#ffffff'],8,.13,1.7,{g:-3.4,d:1.6,k:1.6,b:1,l:1}],
[0,2,'drb1',['#6b3a1e','#a5673a'],6,.045,2.8,{g:12,d:.5,pa:1}],
[1,0,'',['#d8ff7a','#8fffb0','#fff3a0'],9,.15,2,{g:-1.6,d:1.6,k:3,z:1,l:1.2}],
[0,6,'drb1',['#ff7a2a','#ffc24a','#ff3b1f'],9,.045,3.4,{g:-5,d:1.2,k:1.4,e:.8,l:.9}],
[0,7,'hve9',['#ffe08a','#b9a6ff'],4,.09,2.6,{g:0,d:.5,o:1,l:.9}],
[0,0,'kou17',['#fff4d6','#ffe3a0'],7,.12,4.8,{g:16,d:.3}]];
mod('kou17',g=>{for(const[x,y,z,r]of[[0,0,0,.6],[.5,.2,.1,.45],[-.45,.25,.1,.45],[.05,.55,.1,.42],[.1,-.4,.2,.42]])g.kou(r,BI,.4,.08,mT(x,y,z),8)});
/* střípky připravené předem, ať se hra při prvním sebrání nezasekne */
const SBN=w=>w?SVK[w].mo:['bon','zlb','rec'],sbPri=()=>{if(DE===4&&!SW)return;const w=SW,a=SBA[w];if(!a)return;if(a[1])kus1(SBN(w)[0],a[1],C.kre);kus1(SBN(w)[1],w?9:7,w?C.zl:hx('#e2811a'));if(N1()&&SW){kusS();kus1('kusS',17,KM.smT);kus1('skb9',9,C.zl);kus1('vaz9',16,hx('#c98a5a'))}else if(N1()){kus1('mra0',15,C.kre);kus1('sne9',13,SN9.telS);kus1('don9',13,SN9.tes);kus1('zem9',11,SN9.zelS);kus1('kos1',9,C.bi)}};
let SB1=[];const sbC=(q,x,y,z,vx,vy,vz,s,k,o)=>SB1.push({q,x,y,z,vx,vy,vz,s,c:k,t:0,l:.75,g:0,d:0,a:[Math.random()*6,Math.random()*6,Math.random()*6],w:[(Math.random()-.5)*14,(Math.random()-.5)*14,(Math.random()-.5)*14],f:Math.random()*6,...o,kt:o.k,z9:o.z});
const sbHx={},sbB=c=>sbHx[c]??=hx(c);
function sbRoz(x,y,i,zl){const w=SW,[cel,ku,id,ba,n,r,v,o]=SBA[w]||SBA[0],R=Math.random;SB1=SB1.slice(-90);
 if(!w&&!zl){/* bonbon se rozbalí */const c=BB[i%5];for(const s of[1,-1])sbC('obal9',x+s*.08,y,.3,s*(2.6+R()),2.6+R()*1.4,1,1,c,{g:5,d:1.8,k:2.4,l:.95,a:[R()*6,s>0?0:Math.PI,.5*s],w:[s*7,0,s*3]})}
 if(!w&&zl){/* pralinka praskne a vyteče karamel */for(let j=0;j<14;j++){const a=R()*TAU;sbC('kap1',x,y,.3,Math.cos(a)*3*R(),1.5+R()*4,R()*2,.05+.06*R(),j%3?C.kar:sbB('#ffcf7a'),{g:16,d:.3,e:.12,l:.9})}}
 const N9=ku&&!zl?ku:zl?(w?9:7):0;if(N9)for(const k of kus1(SBN(w)[zl?1:0],N9,C.zl)){const c=k.c,l=Math.hypot(...c)||1,q=zl?4.6:3.2,m=zl?1.25:1;sbC(k.id,x+c[0]*m,y+c[1]*m,.3+c[2]*m,c[0]/l*q*(.7+R()*.6),c[1]/l*q+1.6,c[2]/l*2+.6,m,BI,{...(zl?{g:1,d:3.2,h:.42+R()*.12,l:.95}:{...o,e:0,l:o.l||.8}),a:[0,0,0],e:zl?.25:w===7?.6:.06,w:[(R()-.5)*(zl?9:13),(R()-.5)*(zl?9:13),(R()-.5)*(zl?9:13)]})}
 const M9=zl?Math.round(n*1.5):n;for(let j=0;j<M9;j++){const a=(j+R()*.7)/M9*TAU,q=v*(.55+.6*R())*(zl?1.25:1);sbC(id,x,y,.3,Math.cos(a)*q,Math.sin(a)*q+(o.g>8?2.2:.6),(R()-.3)*1.6,r*(.7+.6*R())*(zl?1.2:1),sbB(ba[j%ba.length]),{l:.75,...o})}
 if(o.pa)for(let j=0;j<4;j++)sbC('',x+(R()-.5)*.3,y+.1,.3,(R()-.5)*.8,1.2+R(),0,.3,C.kre,{g:-1,d:.6,p:1,l:.8});
 if(zl){Q.ZL9=[...(Q.ZL9||[]).slice(-3),{x,y,t:0}]}return cel}
/* tajný předmět a srdíčko: obletí yoyo po spirále a vletí do něj */
const sbCel=(n,x,y,k)=>(Q.CE9??=[]).push({n,x,y,k,t:0,a:Math.atan2(y-P.y,x-P.x),r:Math.hypot(x-P.x,y-P.y)});
/* Sběrač (provázky s fx sbirka): švih chytí bonbony, pralinky a srdíčka, při návratu je přitáhne navlečené na provázku jako korálky. Tajné věci ne, ty mají zůstat riskantní. Přes zeď to nejde.
   ch9 = kolikátý na provázku (od 1), o9 = kde věc ležela, le9 = doletí k yoyu sama */
const sbBar=()=>curS().cs||[curS().c,curS().c2||'#ffffff'],
 sbVid=o=>{const n=Math.ceil(Math.hypot(o.x-P.x,o.y-P.y)/.25);for(let i=1;i<=n;i++){const x=mix(P.x,o.x,i/n),y=mix(P.y,o.y,i/n);if(L.so.some(s=>!s.vyp&&x>s.x&&x<s.X&&y>s.y&&y<s.Y))return 0}return 1};
function sbSvih(c,s,d){if(P.sv>(Q.cv9??0))Q.cn9=0;Q.cv9=P.sv;
 for(const[A,z]of[[L.bo,0],[L.hr,1],[L.zl,1]])for(const o of A)if(!o.pr&&!o.ch9&&!o.le9){const dx=o.x-P.x,dy=o.y-P.y,p=dx*c+dy*s;if(p>-.3&&p<d+.5&&Math.abs(dx*s-dy*c)<(z?1.05:.9)&&(!z||sbVid(o))){o.o9=[o.x,o.y];o.ch9=++Q.cn9;o.cp9=p;const b=sbB(sbBar()[o.ch9%sbBar().length]);(Q.CH9??=[]).push({x:o.x,y:o.y,t:0,c:b,z});jis(o.x,o.y,z?7:2,b,z?4.5:2.6,.06);if(z)cink(1046,.05,.5);else huCink([84+SBT[(o.ch9-1)%5]],.02)}}
 if(P.su>SVK9[1]){const k=1-Math.exp(-.45*34*(P.su-SVK9[1]));for(const A of[L.bo,L.hr,L.zl])for(const o of A)if(o.ch9&&!o.pr){const a=Math.max(0,Math.min(o.cp9,d-(o.ch9-1)*.5)),w=d>.1?vln9(Math.min(1,a/d)):0;o.x=mix(o.x,P.x+c*a-s*w,k);o.y=mix(o.y,P.y+s*a+c*w,k)}}}
/* co provázek pustil, doletí; když jsem mezitím moc daleko (návrat k vlajce), vrátí se na místo */
function sbDolet(dt){for(const A of[L.bo,L.hr,L.zl])for(const b of A){if(b.pr)continue;if(b.ch9&&!(P.sv>0)){b.ch9=0;b.le9=1}if(!b.le9)continue;const x=P.x-b.x,y=P.y-b.y,l=Math.hypot(x,y)||1;if(l>14&&b.o9){[b.x,b.y]=b.o9;b.le9=0;continue}const v=Math.min(l,dt*22);b.x+=x/l*v;b.y+=y/l*v}}
const sbVrat=()=>{for(const A of[L.bo,L.hr,L.zl])for(const b of A){if(b.o9&&A!==L.bo)[b.x,b.y]=b.o9;b.o9=null;b.le9=b.ch9=0}};
/* kreslí se se scénou */
function sbKr(dt){if(Q.CH9?.length){for(const o of Q.CH9){o.t+=dt;const u=o.t/.4;if(u<1){zar(o.x,o.y,.2,.4+u*(o.z?2.1:1.2),o.c,(o.z?.7:.4)*(1-u),1);if(o.z)zar(o.x,o.y,.2,1.3*(1-u),o.c,.5*(1-u))}}Q.CH9=Q.CH9.filter(o=>o.t<.4)}
 if(curS().fx==='sbirka'){const B9=sbBar();for(const[A,z]of[[L.bo,0],[L.hr,1],[L.zl,1]])for(const o of A)if((o.ch9||o.le9)&&!o.pr){const b=sbB(B9[(o.ch9||1)%B9.length]);zar(o.x,o.y,.2,z?1.4:.85,b,z?.45:.22);for(let j=0;j<3;j++){const a=T*11+j*TAU/3;zar(o.x+Math.cos(a)*(z?.8:.5),o.y+Math.sin(a)*(z?.8:.5),.45,.2,sbB(B9[j%B9.length]),.9)}}}
if(Q.sb9?.length){const c0=(SBA[SW]||SBA[0])[0];for(const o of Q.sb9){o.t+=dt;const u=Math.min(1,o.t/.42),v=u*u,x=mix(o.x,P.x,v),y=mix(o.y,P.y,v)+Math.sin(u*Math.PI)*.95,s=(1+.45*Math.sin(Math.min(1,u*2.2)*Math.PI))*(1-.75*v);
  if(!SW)dr('jad9',M(mT(x,y,.35),mZ(.4),mY(u*11+o.i),mS(1.1*s)),BB[o.i%5],.2,.999);else if(c0===1)dr(SVK[SW].mo[0],M(mT(x,y,.35),mY(u*11+o.i),mS(s)),BI,.35);else if(c0===2)/* jeřáb zamává a odletí nahoru */dr(SVK[SW].mo[0],M(mT(o.x+u*1.5,o.y+u*2.6,.35),mZ(.35+.25*Math.sin(u*26)),mY(.5),mS(1.1*(1-v*v),1.1*(1-v*v)*(1+.35*Math.sin(u*26)),1.1*(1-v*v))),BI,.3);else if(c0===3)/* šroub se vyšroubuje */dr(SVK[SW].mo[0],M(mT(x,y+u*.4,.35),mY(u*34),mS(s)),BI,.35);
  zar(x,y,.2,1.1*(1-v)+.2,BB[o.i%5],.7*(1-v));if(u<.6)zar(o.x,o.y,0,.4+u*2.6,BB[o.i%5],.55*(1-u/.6),1)}Q.sb9=Q.sb9.filter(o=>o.t<.42)}
 if(SB1.length){for(const p of SB1){p.t+=dt;const u=p.t/p.l;if(u>=1)continue;const b=Math.exp(-p.d*dt);p.vx*=b;p.vy=p.vy*b-p.g*dt;p.vz*=b;let kx=0;if(p.o){const a=p.f+p.t*9,r=1.05*(1-u*.8);p.x=mix(p.x,P.x+Math.cos(a)*r,Math.min(1,dt*9*u*2));p.y=mix(p.y,P.y+Math.sin(a)*r,Math.min(1,dt*9*u*2))}
   if(p.h&&p.t>p.h){const v=Math.min(1,(p.t-p.h)*5*dt*12);p.x=mix(p.x,P.x,v);p.y=mix(p.y,P.y,v);if(Math.hypot(p.x-P.x,p.y-P.y)<.3){p.t=9;continue}}else{p.x+=p.vx*dt;p.y+=p.vy*dt}p.z=Math.min(1.2,p.z+p.vz*dt);if(typeof p.kt==='number')kx=Math.sin(p.t*9+p.f)*.09*p.kt;const X=p.x+kx,s=p.s*Math.min(1,(1-u)*3);
   if(p.b)zar(X,p.y,p.z,s,p.c,.9*(1-u*.6),1);else if(p.z9)zar(X,p.y,p.z,s*(1+.5*Math.sin(p.t*14+p.f)),p.c,.95);else if(p.p)zar(X,p.y,p.z,s+u*.7,p.c,.2*(1-u));else if(p.q){for(let j=0;j<3;j++)p.a[j]+=p.w[j]*dt;dr(p.q,M(mT(X,p.y,p.z),mZ(p.a[2]),mY(p.a[1]),mX(p.a[0]),mS(s)),p.c,p.e||0,.999)}}SB1=SB1.filter(p=>p.t<p.l)}
 if(Q.ZL9?.length){for(const o of Q.ZL9){o.t+=dt;const u=o.t/.55;if(u<1){zar(o.x,o.y,.1,.5+u*2.9,C.zl,.9*(1-u),1);zar(o.x,o.y,.1,2.1*(1-u),C.zl,.9*(1-u))}else if(u<2)zar(P.x,P.y,.4,.7+(u-1)*1.5,C.zl,.9*(2-u),1)}Q.ZL9=Q.ZL9.filter(o=>o.t<1.1)}
 if(Q.CE9?.length){for(const o of Q.CE9){o.t+=dt;const u=Math.min(1,o.t/.8),r=mix(Math.max(o.r,.9),.1,u*u)+Math.sin(u*Math.PI)*.7,a=o.a+u*u*9,x=P.x+Math.cos(a)*r,y=P.y+Math.sin(a)*r;dr(o.n,M(mT(x,y,.5),mY(u*14),mS((1+.3*Math.sin(u*Math.PI))*(1-.7*u*u))),BI,.2,.999);for(let j=0;j<3;j++){const b=a-j*.3;zar(P.x+Math.cos(b)*r,P.y+Math.sin(b)*r,.4,.4-.1*j,o.k,.6-.15*j)}if(u>=1&&!o.z){o.z=1;jis(P.x,P.y,14,o.k,5,.1)}}Q.CE9=Q.CE9.filter(o=>o.t<.8)}}
/* každý pátý kousek v řadě se ukáže u yoya */
function sbNad(R){const o=Q.rx9;if(!o||DE)return;o.t+=1/60;const e=o.t/.8;if(e>=1){Q.rx9=null;return}const q=bodP(P.x,P.y),k=R*(.95+.5*Math.exp(-o.t*14)),z=vyh(Math.min(1,e*2));g.save();g.globalAlpha=Math.min(1,(1-e)*2.4);g.font=`400 ${k}px Outfit,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.shadowColor='#000c';g.shadowBlur=8;g.fillStyle='#ffe2a0';g.fillText(o.n+'×',q.x+R*1.35,q.y-R*(1.3+z*.9));g.restore()}
