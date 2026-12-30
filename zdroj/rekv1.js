/* ===== REKVIZITY SVĚTA 1 VE 3D: sklenice medu, želé, souflé =====
   Tělesa kreslí GL (rek3 při každém snímku). Yoyo je na plátně nad scénou, proto když je UVNITŘ medu nebo želé, zastře se jen v obrysu yoya (zast9). Nárazové plochy se nemění. */
const mK9=(s)=>[1,0,0,0,s,1,0,0,0,0,1,0,0,0,0,1],
 /* těleso s vroubky: poloměr podle výšky i úhlu, normály z okolí */
 vrb9=(g,R,Y,n,s,k,l,e,m)=>{const P=(i,j)=>{const a=j/s*TAU,r=R(i/n,a);return[Math.cos(a)*r,Y(i/n),Math.sin(a)*r]},N=(i,j)=>{const a=P(Math.max(0,i-.5),j),b=P(Math.min(n,i+.5),j),c=P(i,j-.5),d=P(i,j+.5),q=nrm(krs([b[0]-a[0],b[1]-a[1],b[2]-a[2]],[d[0]-c[0],d[1]-c[1],d[2]-c[2]]));return q.some(isNaN)?[0,1,0]:q};
  for(let i=0;i<n;i++)for(let j=0;j<s;j++){const A=P(i,j),B=P(i,j+1),D=P(i+1,j),E9=P(i+1,j+1),K9=typeof k==='function'?k(i,j):k,a=N(i,j),b=N(i,j+1),d=N(i+1,j),e9=N(i+1,j+1);g.t(A,E9,B,a,e9,b,K9,l,e,m).t(A,D,E9,a,d,e9,K9,l,e,m)}},
 vce9=(g,m,r)=>{g.kou(r,hx('#ffc23d'),1,.25,M(m,mS(.8,.5,1.2)),12);for(const z of[-.45,.1,.6])g.tor(r*.66,r*.1,hx('#2a1406'),.8,0,M(m,mT(0,0,z*r),mS(1,.72,1)),16,5);for(const s of[-1,1])g.kou(r*.8,BI,1,.35,M(m,mT(s*r*.85,r*.35,-r*.1),mY(s*.6),mS(1,.12,.55)),10);g.kou(r*.42,hx('#2a1406'),1,0,M(m,mT(0,.05*r,r*1.2)),8)},
 ZLR=hx('#d49a3c');
/* sklo: jednotkové, šířka a výška měřítkem. sk93 s ramenem a závitem, sk92 nízká miska */
const SKP=[[.86,0],[.97,.03],[1,.09],[1,.74],[.985,.8],[.93,.86],[.905,.9],[.905,1]],SKN9=[[.86,0],[.97,.05],[1,.16],[1.01,.86],[1.03,1]];
for(const[n,A]of[['sk93',SKP],['sk92',SKN9]])mod(n,g=>{g.lat(A,48,BI,1,0);g.tor(A.at(-1)[0],.028,BI,1,0,M(mT(0,1,0),mX(Math.PI/2),mS(1,1,.8)),48,8);if(A===SKP)for(const y of[.925,.96])g.tor(.915,.014,BI,1,0,M(mT(0,y,0),mX(Math.PI/2)),48,5);g.tor(.93,.02,BI,.5,0,M(mT(0,.03,0),mX(Math.PI/2)),40,6)});
/* med: nahoře světlý, dole tmavší jantar, zepředu prosvítá plástev */
mod('md93',g=>{const S=[hx('#7a2f02'),hx('#9c4303'),hx('#bd5a05'),hx('#d27008'),hx('#dc7f0c')];g.lat([[.8,.015],[.92,.05],...Array.from({length:21},(_,i)=>[.955,.12+.88*i/20])],44,i=>{const u=cl(i/21*4,0,3.99),a=u|0;return S[a].map((v,q)=>mix(v,S[a+1][q],u-a))},.8,.3)});
mod('mh93',g=>g.lat([[.955,0],[.93,.03],[.7,.01],[.45,.018],[.2,.008],[0,.012]],44,i=>hx(i<1?'#ffdf90':'#e8940f'),1,.28));
mod('mv93',g=>g.tor(1,.035,hx('#fff4c8'),1,.5,M(mX(Math.PI/2),mS(1,1,.7)),40,6));
mod('pl93',g=>{for(let j=0;j<4;j++)for(let i=-3;i<4;i++){if((i*7+j*5+30)%6===1)continue;const a=Math.PI/2+(i+(j&1)*.5)*.235,y=.2+j*.185;g.tor(.088,.014,hx('#f2a02a'),1,.32,M(mT(Math.cos(a)*.962,y,Math.sin(a)*.962),mY(Math.PI/2-a),mS(1,1,.8)),6,5)}});
mod('bu93',g=>g.kou(1,hx('#ffcf6a'),1,.4,undefined,10));
/* kapky medu stékající přes hrdlo a zlatý štítek se včelou na provázku */
mod('kp93',g=>{for(const[a,l]of[[.35,.2],[.75,.34],[1.0,.15],[2.35,.26],[2.7,.14]])for(const q of[0])g.lat([[0,-l-.05],[.05,-l-.02],[.062,-l+.03],[.04,-l*.5],[.045,0],[0,.03]],10,hx('#d87a08'),1,.25,M(mT(Math.cos(a)*(1.0),.9,Math.sin(a)*(1.0))))});
mod('st93',g=>{g.lat([[0,-.03],[.34,-.03],[.37,0],[.34,.03],[0,.03]],32,ZLR,1,.1,mX(Math.PI/2));g.lat([[0,.034],[.29,.034],[.3,.03]],32,hx('#fff3da'),.7,.1,mX(Math.PI/2));vce9(g,M(mT(0,-.02,.07),mX(-Math.PI/2)),.12);g.tor(.045,.014,ZLR,1,.1,mT(0,.4,0),14,6)});
mod('pr93',g=>{g.tor(1,.022,hx('#f3dcb4'),.5,.05,mX(Math.PI/2),48,6);g.tor(1.004,.016,hx('#d63a78'),.6,.05,M(mT(0,-.035,0),mX(Math.PI/2)),48,6)});
/* víčko: vroubkovaný zlatý kov, naducané plátno s kostkou, včela */
mod('vk93',g=>{vrb9(g,(t,a)=>1+.013*Math.cos(a*44),t=>t*.36,1,176,ZLR,1,.03);g.lat([[0,.0],[1,.0]],40,hx('#7a4f18'),.6);g.tor(1,.03,hx('#f1cf86'),1,.08,M(mT(0,.02,0),mX(Math.PI/2)),48,6);g.tor(.995,.035,hx('#f1cf86'),1,.08,M(mT(0,.36,0),mX(Math.PI/2)),48,6);
 const N=44,Y=(x,z)=>.36+.085*Math.pow(Math.max(0,1-(x*x+z*z)),.5),R=.97;for(let i=0;i<N;i++)for(let j=0;j<N;j++){const f=(u,v)=>{const a=u/N*2-1,b=v/N*2-1,x=a*Math.sqrt(1-b*b/2)*R,z=b*Math.sqrt(1-a*a/2)*R;return[x,Y(x/R,z/R),z]},n=p=>nrm([p[0]*.28,1,p[2]*.28]),p=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)],c=(Math.floor((p[0][0]+p[2][0])*2.5+20)&1)+(Math.floor((p[0][2]+p[2][2])*2.5+20)&1),k=hx(['#fff3ee','#f08fb4','#d63a78'][c]);g.t(p[0],p[2],p[1],n(p[0]),n(p[2]),n(p[1]),k,.35,.03).t(p[0],p[3],p[2],n(p[0]),n(p[3]),n(p[2]),k,.35,.03)}
 vce9(g,mT(0,.5,0),.15)});
/* želé: bábovka s dvanácti žebry a důlkem nahoře, bílá, barvu dává dr */
const ZR9=(t,a)=>{const r=t<.72?mix(1.04,.9,Math.pow(t/.72,1.6)):t<.93?mix(.9,.6,Math.sin((t-.72)/.21*Math.PI/2)**2*.95):mix(.61,.0,(t-.93)/.07);return r*(1+.055*Math.abs(Math.cos(a*6))*(t<.93?1-t*.45:0))},ZY9=t=>t<.72?t/.72*.74:t<.93?.74+.26*Math.sin((t-.72)/.21*Math.PI/2):1-.09*((t-.93)/.07);
mod('ze93',g=>vrb9(g,ZR9,ZY9,18,96,BI,1,.1));
mod('zo93',g=>{for(let i=0;i<9;i++){const a=.35+i*.31+(i%2)*.1,y=.16+.5*((i*.37)%1),r=.8-.2*y,F=['#6a4fd0','#ffd25a','#e02050','#7fe08a'][i%4];const m=M(mT(Math.cos(a)*r,y,Math.sin(a)*r));if(i%4===1){g.tor(.085,.045,hx(F),1,.35,M(m,mY(Math.PI/2-a)),14,7)}else g.kou(.085+.03*(i%3),hx(F),1,.35,m,12)}});
mod('zt93',g=>{g.lat([[0,-.12],[.5,-.12],[.62,-.07],[1.3,.0],[1.42,.05]],56,BI,1,.02);g.lat([[1.42,.05],[1.3,.03],[.9,-.02],[0,-.02]],56,hx('#fff4f0'),1,.05);g.tor(1.42,.035,ZLR,1,.1,M(mT(0,.05,0),mX(Math.PI/2)),64,8);g.tor(1.14,.012,ZLR,1,.1,M(mT(0,.02,0),mX(Math.PI/2)),56,5)});
/* souflé: forma s vroubky, kyprý sloupec, popraskaná čepice s cukrem */
mod('sf93',g=>{vrb9(g,(t,a)=>mix(.86,1.0,t)*(1+.022*Math.cos(a*22)),t=>-.55+.62*t,2,132,hx('#fff6f4'),1,.04);g.lat([[0,-.55],[.86,-.55]],40,hx('#e8d6da'),.8);g.tor(1.01,.05,ZLR,1,.1,M(mT(0,.08,0),mX(Math.PI/2),mS(1,1,.9)),56,8);g.tor(.88,.03,ZLR,1,.1,M(mT(0,-.53,0),mX(Math.PI/2)),48,6)});
mod('ss93',g=>vrb9(g,(t,a)=>.945+.012*Math.sin(t*23+Math.sin(a*3)*.8)+.007*Math.sin(a*13+t*9),t=>t,16,72,i=>i<2?[.8,.72,.6]:[1.02,1,.95],.04,.06));
/* bublinky ve střídě: tmavší důlky a světlé okraje, stejně velké, ať je sloupec jakkoliv vysoký */
mod('sp93',g=>{for(let i=0;i<5;i++){const a=i*1.26+.3,q=.05+.022*(i%3);g.kou(q,hx('#7a4312'),.05,0,M(mY(Math.PI/2-a),mT(0,(i*.37)%1*.32,.95),mS(1.25,.75,.22)),9);g.tor(q*1.2,q*.2,hx('#e8b566'),.1,.05,M(mY(Math.PI/2-a),mT(0,(i*.37)%1*.32,.955),mS(1.25,.75,.5)),12,5)}});
mod('sc93',g=>{const R=(t,a)=>{const u=t<.45?mix(.95,1.09,Math.sin(t/.45*Math.PI/2)):t<.75?mix(1.09,.93,((t-.45)/.3)**2):mix(.93,0,(t-.75)/.25);return u*(1+.018*Math.sin(a*5+1)+.012*Math.sin(a*11))},Y=t=>t<.45?-.4+.2*t/.45:t<.75?-.2+.19*Math.sin((t-.45)/.3*Math.PI/2):-.01+.03*(t-.75)/.25;vrb9(g,R,Y,20,80,(i,j)=>{const w=Math.abs(Math.sin(j/80*TAU*2.5+Math.sin(i*.7)*.5));return i<15&&i>5&&w<.09?[1.12,1.08,.98]:i<5?[.74,.66,.54]:[.98,.96,.91]},.14,.06)});
mod('su93',g=>{for(let i=0;i<46;i++){const a=i*2.4,q=Math.sqrt((i+.5)/46)*.88;g.kou(.014+.012*(i%3),BI,.8,.5,M(mT(Math.cos(a)*q,.018,Math.sin(a)*q),mS(1,.6,1)),6)}});
mod('sb93',g=>{for(let i=0;i<16;i++){const a=i*2.4,q=Math.sqrt((i+.5)/16)*.85;g.kou(.05+.03*(i%3),hx(i%3?'#1a0d07':'#ff6a20'),.4,i%3?0:.8,M(mT(Math.cos(a)*q,.0,Math.sin(a)*q),mS(1,.4,1)),7)}});
mod('sh93',g=>{for(const r of[.45,.72])g.tor(r,.05,hx('#3a3038'),1,0,mX(Math.PI/2),36,8);for(let i=0;i<4;i++)g.box(-.95,-.04,-.05,-.4,.04,.05,.02,ZLR,1,.05,mY(i*Math.PI/2+Math.PI/4))});
const mch3=(a,b,t)=>{const A=hx(a),B=hx(b);return A.map((v,i)=>mix(v,B[i],t))};
function rek3(){if(!L.w1.length||ST==='nic')return;for(const w of L.w1){const c=(w.x+(w.X??w.x))/2;if(Math.abs(c-cam.x)>19)continue;
  if(w.t==='skm'){const r=(w.X-w.x)/2,n=w.h>1.4,o=mT(c,w.y,.1),lv=Math.max(.1,w.lv-w.y),v=w.vln||0;
   dr('md93',M(o,mS(r,lv,1.22)));dr('mh93',M(mT(c,w.lv+Math.sin(T*9)*.02*v,.1),mS(r,1,1.22)));
   if(v>0)for(let i=0;i<3;i++){const u=((1-v)*1.6+i*.3)%1;dr('mv93',M(mT(c,w.lv+.03,.1),mS(r*(.15+.75*u),1,1.2*(.15+.75*u))),BI,0,.8*v*(1-u))}
   if(n){dr('pl93',M(o,mS(r,lv,1.22)));dr('pr93',M(mT(c,w.y+w.h*.87,.1),mS(r*.935,1,1.17)));dr('kp93',M(mT(c,w.y+w.h*.02,.1),mS(r*.96,w.h,1.2)),BI,0,.999);const a=1.0;dr('st93',M(mT(c+Math.cos(a)*r*.99,w.y+w.h*.87-.42,.1+Math.sin(a)*1.3),mY(.3),mZ(Math.sin(T*1.4+w.x)*.06),mS(.92,.92,.92)))}
   for(let i=0;i<7;i++){const u=(T*.05*(1+i%3*.4)+i*.37)%1,a=Math.PI/2+Math.sin(i*2.4+T*.2)*1.1,q=.03+.018*(i%3);dr('bu93',M(mT(c+Math.cos(a)*r*.955,w.y+.1+u*(lv-.15),.1+Math.sin(a)*1.17),mS(q,q,q)))}
   dr(n?'sk93':'sk92',M(o,mS(r,w.h,1.25)),BI,0,.5,-1);zar(c,w.y+.05,1.2,r*1.5,hx('#ff8a10'),.2,0,.5);
   if(w.z){const h=.22,sk=w.ku?Math.sin(w.ku*14)*w.ku*.12:0,y0=w.ly+sk+(w.st===0?(w.ot||0)*.12+(w.sp?Math.sin(T*50)*.012:0):0);dr('vk93',M(mT(w.lx,y0+h,.1),mZ(-(w.la||0)),mT(0,-h,0),mS(r*.97,1.22,1.21),mY((w.ot||0)*TAU*2.2*(P.x<w.lx?1:-1))))}}
  else if(w.t==='zel'){const k=T-(w.kd||-9),o=Math.exp(-k*3.6)*Math.cos(k*24)*(w.sil||.5),st=w.pn?w.pn.q:0,q=st*.42+(st?0:o*.3)+.012*Math.sin(T*2.3+w.x),un=w.pn||!w.po?0:cl(w.z/1.2,0,1)*cl((1.5-w.z)*5,0,1),B9=zelB(un),nak=(w.bk||0)*Math.exp(-k*4.2)*Math.cos(k*19)*.34,rr=w.r*(1+q*.3)*.985,h=.99*(1-q),m=M(mT(w.x,w.y-.1,.1),mK9(nak),mS(rr,h,rr*.82));
   dr('zt93',M(mT(w.x,w.y-.04,.1),mS(w.r*1.0,1,w.r*.98)));dr('ze93',M(m,mS(.8,.86,.8)),hx(B9.tm),.12);dr('zo93',m,BI,0,1);dr('ze93',m,hx(B9.st),.22,.62);dr('ze93',M(m,mS(1.004,1.004,1.004)),BI,0,.5,-1);zar(w.x,w.y+.12,1.3,w.r*1.25,hx(B9.zl),.3,0,.4)}
  else if(w.t==='sou'){const s=(w.X-w.x)/2,ba=w.st===2,u=cl(w.h/w.H,0,1),hor=cl((w.pr1||0)/1.8,0,1),g9=P.la?.w===w,z=hor>.35?Math.sin(T*46)*.03:0,p=cl(u*.7+hor*.6,0,1),kr=ba?hx('#3a2416'):mch3('#eec27a','#d08a38',p),kt=ba?hx('#2c1a10'):mch3('#f0c070','#c87a28',p),d=g9?.008*Math.sin(T*24):0,y0=w.y0;
   dr('sh93',M(mT(c,y0-.66,.1),mS(s,1,1.05)));dr('sf93',M(mT(c,y0,.1),mS(s,1,1.13)));dr('ss93',M(mT(c,y0-.05,.1),mK9(z/Math.max(.4,w.h)),mS(s*(1+d),Math.max(.12,w.h-.2),1.1)),kr);for(let y=.2,i=0;y<w.h-.6;y+=.36,i++)dr('sp93',M(mT(c+z*y/w.h,y0+y,.1),mS(s*(1+d),1,1.1),mY(i*2.1)),ba?[.25,.2,.2]:BI);
   const K9=M(mT(c+z,y0+w.h,.1),mS(s*(.985+.05*u-d),cl(w.h/1,.45,1),1.1+.06*u));dr('sc93',K9,kt,hor*.12);dr(ba?'sb93':'su93',K9);
   if(g9||hor>0)for(let i=0;i<9;i++){const a=i/9*TAU+T*.3,h=.42+.16*Math.sin(T*13+i*2.1);zar(c+Math.cos(a)*s*.62,y0-.62+h*.5,.1+Math.sin(a)*.8,.13,i%2?hx('#ff8a1e'):hx('#ffc84a'),.95,2,h)}
   if(g9||hor>0)zar(c,y0-.4,1.2,s*1.5,hx('#ff7a1a'),.5+.2*hor,0,.8)}}}
/* yoyo uvnitř: zastřít jen jeho obrys, hladina a hrana skla jsou před ním */
function zast9(w){if(P.mr||w.t==='skm'&&skVen(w)||w.t==='zel'&&!w.pn)return;const q=bodP(P.x,P.y-P.sq*.3),c=(w.x+(w.X??w.x))/2;g.save();g.beginPath();g.arc(q.x,q.y,R9*1.12,0,TAU);g.clip();
 if(w.t==='zel'){if(P.pz1!==w){g.restore();return}const c9=zelB(0),e0=elp1(w.x,w.y+.95*(1-(w.pn.q||0)*.42),w.r*.62,.6,.1),a=e0.y+e0.ry*.35,b=bodP(w.x,w.y,1).y;g.fillStyle=lg1(0,a,0,b,[0,rgbaC(c9.zl,.3)],[.3,rgbaC(c9.st,.7)],[1,rgbaC(c9.st,.85)]);g.fillRect(q.x-R9*1.3,a,R9*2.6,Math.max(1,b-a+R9));g.strokeStyle='rgba(255,235,240,.7)';g.lineWidth=2;const e=elp1(w.x,w.y+.95*(1-(w.pn.q||0)*.42),w.r*.62,.6,.1);g.beginPath();g.ellipse(e.x,e.y,e.rx,e.ry,0,.1,Math.PI-.1);g.stroke();g.restore();return}
 if(c-(w.X-w.x)/2>P.x+RY||c+(w.X-w.x)/2<P.x-RY){g.restore();return}
 const r=(w.X-w.x)/2,h=elp1(c,w.lv,r*.955,1.17,.1),u=elp1(c,w.y+w.h,r*(w.h>1.4?.905:1.03),1.13,.1);
 g.beginPath();g.moveTo(h.x-h.rx,h.y);g.ellipse(h.x,h.y,h.rx,h.ry,0,Math.PI,0,true);g.lineTo(h.x+h.rx,H+99);g.lineTo(h.x-h.rx,H+99);g.closePath();g.fillStyle=lg1(0,h.y,0,h.y+h.ry+R9*1.6,[0,rgbaC(MD.zl,.55)],[.5,rgbaC(MD.st,.72)],[1,rgbaC(MD.tm,.86)]);g.fill();g.strokeStyle='rgba(255,246,205,.95)';g.lineWidth=Math.max(1.5,h.rx*.02);g.beginPath();g.ellipse(h.x,h.y,h.rx,h.ry,0,0,Math.PI);g.stroke();
 g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=Math.max(2,u.rx*.03);g.beginPath();g.ellipse(u.x,u.y,u.rx,u.ry,0,0,Math.PI);g.stroke();g.restore()}
/* provázek hráče omotaný kolem víčka při odšroubování */
function omot9(w){const z9=P.la?.w===w&&w.st===0?Math.max(0,3-(w.ot||0)*3):0;if(!z9)return;const S=curS(),r=(w.X-w.x)/2*.97;for(let i=0;i<Math.ceil(z9);i++){const e=elp1(w.lx,w.ly+(w.ot||0)*.12+.09+i*.11,r*1.03,1.27,.1),f=Math.min(1,z9-i),N=14;let l=null;for(let j=0;j<=N*f;j++){const t=(P.x<w.lx?j:N-j)/N*Math.PI,p={x:e.x-Math.cos(t)*e.rx,y:e.y+Math.sin(t)*e.ry};if(l)pasKus(p,l,0,Math.hypot(p.x-l.x,p.y-l.y),R9*2.2,S);l=p}}}
/* pára nad souflé, spálené kouří */
function para9(w){const c=(w.x+w.X)/2,s=(w.X-w.x)/2,ba=w.st===2,hor=cl((w.pr1||0)/1.8,0,1);if(!(P.la?.w===w||ba||w.h/w.H>.5))return;const t0=elp1(c,w.y0+w.h,s,1.1,.1);g.save();for(let i=0;i<4;i++){const t=(T*(.35+.1*i)+i*.27)%1,x=t0.x+Math.sin(i*2.1)*t0.rx*.5+Math.sin(T*1.4+i*2)*6,y=t0.y-t*t0.rx*1.1,a=.3*(1-t)*Math.min(1,t*5),R=t0.rx*(.12+.18*t),k=ba||hor>.3?'70,50,46':'255,240,226';g.fillStyle=rg1(x,y,0,x,y,R,[0,`rgba(${k},${a*(ba||hor>.3?2.2:1)})`],[1,`rgba(${k},0)`]);g.beginPath();g.arc(x,y,R,0,TAU);g.fill()}g.restore()}
