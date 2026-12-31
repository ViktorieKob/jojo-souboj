/* ===== NOVÍ NEPŘÁTELÉ SVĚTA 1 =====
   Šnek (m.n9 'sne'): místo ulity nese donut. První zásah donut srazí (m.bez), druhý šneka. Donut nikoho nezabíjí: mravence převalí na záda (m.ot9) a rozdrobí se o něj.
   Želíčko (m.n9 'zem'): hopsá. Zásahem se rozdělí na dvě malá, ta se chvilku sbírají (m.gr9) a pak hopsají dál. Malé stačí trefit jednou. */
const SN9={tel:hx('#ffc062'),telS:hx('#fff0cf'),tes:hx('#e8b266'),tesT:hx('#c98a3e'),pol:hx('#ff5a9c'),zel:hx('#6fdc2e'),zelT:hx('#3fae1c'),zelS:hx('#d2ff9a')};
mod('sne9',g=>{const n=18,R=t=>.19*Math.pow(Math.sin(Math.PI*Math.min(1,t*.92+.06)),.55);/* tělo */for(let i=0;i<n;i++){const t=i/(n-1);g.kou(R(t),SN9.tel,1,.06,M(mT(-.82+t*1.35,.13,0),mS(1,.85,1.25)),12)}
 g.lat([[0,-.02],[.2,0],[.23,.05],[0,.07]],20,SN9.telS,.8,.08,M(mT(-.15,.0,0),mS(3.6,1,1.1)));
 for(let i=0;i<7;i++){const t=i/6;g.kou(.185-.025*t,SN9.tel,1,.06,mT(.5+.14*Math.sin(t*1.6),.16+t*.38,0),12)}g.kou(.225,SN9.tel,1,.06,M(mT(.68,.62,0),mS(1.08,.95,1)),18);g.kou(.12,SN9.telS,.8,.08,M(mT(.8,.55,0),mS(.9,.8,1.1)),12);
 for(const s of[1,-1]){for(let i=0;i<6;i++){const t=i/5;g.kou(.035,SN9.tel,1,.06,mT(.68+.12*t,.78+.26*t,s*(.09+.07*t)),7)}g.kou(.15,BI,1,.35,mT(.82,1.12,s*.2),16);g.kou(.085,hx('#120a10'),1,0,mT(.895,1.12,s*.2+.045),12);g.kou(.028,BI,1,1,mT(.945,1.165,s*.2+.1),6);g.kou(.05,SN9.pol,.6,.1,M(mT(.76,.55,s*.17),mS(1,.7,.6)),8)}
 for(let i=0;i<7;i++){const a=-.9+i*.3;g.kou(.017,hx('#3a1424'),.6,0,mT(.885-.05*a*a,.5+.05*a*a,a*.12),5)}});
/* donut stojí na výšku a dívá se na nás polevou */
mod('don9',g=>{g.tor(.36,.205,(SN9.tes),.55,.04,mI(),40,16);const vl=u=>.52+.13*Math.sin(u*7)+.08*Math.sin(u*11+1),P=(u,q)=>{const v=Math.PI/2+q*(Math.PI/2+.05)*(.72+.38*vl(u)),c=.36+.232*Math.cos(v);return[[Math.cos(u)*c,Math.sin(u)*c,.232*Math.sin(v)],[Math.cos(u)*Math.cos(v),Math.sin(u)*Math.cos(v),Math.sin(v)]]};
 for(let i=0;i<48;i++)for(let j=0;j<12;j++){const a=P(i/48*TAU,j/6-1),b=P((i+1)/48*TAU,j/6-1),c=P((i+1)/48*TAU,(j+1)/6-1),d=P(i/48*TAU,(j+1)/6-1);g.t(a[0],b[0],c[0],a[1],b[1],c[1],SN9.pol,1,.1).t(a[0],c[0],d[0],a[1],c[1],d[1],SN9.pol,1,.1)}
 const K=[BI,C.cer,C.zl,hx('#7fe6ff'),C.zelS];for(let i=0;i<34;i++){const u=i*2.399,v=Math.PI/2+(h1(i*7+3)-.5)*1.7,c=.36+.236*Math.cos(v);g.box(-.05,-.014,-.012,.05,.014,.014,.008,K[i%5],1,.15,M(mT(Math.cos(u)*c,Math.sin(u)*c,.236*Math.sin(v)),mZ(h1(i)*6)))}});
mod('zem9',g=>{const A=[[0,0],[.42,0],[.5,.05],[.52,.14],[.49,.34],[.42,.55],[.3,.72],[.16,.81],[0,.83]];g.lat(A,30,(i)=>i<2?SN9.zelT:SN9.zel,1,.16);
 for(let i=0;i<70;i++){const u=i*2.399,t=.08+.86*h1(i*3+1),k=Math.min(7,1+t*7|0),f=1+t*7-k,p=A[k],q=A[Math.min(8,k+1)],r=(p[0]+(q[0]-p[0])*f)*1.0,y=p[1]+(q[1]-p[1])*f;if(y>.2&&y<.62&&Math.cos(u-Math.PI/2)>.55)continue;g.box(-.02,-.02,-.02,.02,.02,.02,.005,SN9.zelS,1,.35,M(mT(Math.cos(u)*r,y,Math.sin(u)*r),mY(u),mZ(u*2)))}
 for(const s of[1,-1]){g.kou(.125,BI,1,.4,M(mT(s*.17,.5,.36),mS(1,1.12,.6)),16);g.kou(.068,hx('#0f1a08'),1,0,M(mT(s*.155,.49,.43),mS(1,1.1,.5)),12);g.kou(.022,BI,1,1,mT(s*.155+.025,.53,.47),6);g.kou(.06,hx('#ffb0c8'),.5,.15,M(mT(s*.3,.32,.38),mS(1,.6,.35)),8);g.kou(.09,SN9.zelT,1,.1,M(mT(s*.2,.03,.3),mS(1.2,.6,1.2)),10)}
 for(let i=0;i<9;i++){const a=-1+i*.25;g.kou(.02,hx('#17330a'),.6,0,mT(a*.11,.29+.05*a*a,.475-.02*a*a),5)}});
const sne=(x,a,b,h=0)=>{mrav(x,a,b,h);return Object.assign(L.mr.at(-1),{n9:'sne',dr:'sne',v9:.8,s:1})},
 zem9=(x,a,b,h=0,ma=0)=>{mrav(x,a,b,h);return Object.assign(L.mr.at(-1),{n9:'zem',dr:'zem',h0:h,ma,c9:Math.abs(x*.37)%1,v9:0,w9:ma?.7:.88,s:1})};
/* pohyb: šnek leze, želíčko chvíli sedí a pak hopne */
function kro99(dt){const st=(Q.cas9>0?0:1)*dt;for(const m of L.mr){if(!m.n9)continue;if(m.gr9>0)m.gr9-=dt;if(m.pr)continue;if(SW){m.v9=om2(m)?0:m.bez?m.n9==='skb2'?1.7:1.3:.8;continue}if(m.n9==='zem'){const P9=m.ma?.95:1.3,L9=m.ma?.5:.6,c0=m.c9;m.c9+=st*pomal(m.X);let u=(m.c9%P9-(P9-L9))/L9;if(m.le9){/* odletí po rozdělení */m.le9.t+=st;u=m.le9.t/.55;if(u>=1){m.le9=null;m.c9=0;u=-1}}const H=m.ma?m.le9?1.5:.75:1.05,le=u>0&&u<1;m.h=m.h0+(le?4*H*u*(1-u):0);m.v9=le?m.le9?3.6:m.ma?2.6:3:0;if(m.byl&&!le){m.do9=T;if(Math.abs(P.x-m.X)<9&&ST==='hra')zvuk('splouch',m.ma?.08:.13,m.ma?1.5:1.1)}m.byl=le;m.u9=u}}
 const D9=Q.dn9;if(D9)for(const d of D9){if(d.kon)continue;d.t+=dt;const z=zem99(d.x,d.y);d.vy-=26*dt;d.y+=d.vy*dt;if(z>-8&&d.y<z){if(z-d.y>.7){donKon(d);continue}if(d.vy<-5)zvuk('koralek',.2,.8);d.y=z;d.vy=d.vy<-5?-d.vy*.35:0}if(zem99(d.x+Math.sign(d.v)*.5,d.y+9)>d.y+.5||d.t>2.1||d.y<-7){donKon(d);continue}d.x+=d.v*dt;d.r-=d.v*dt/.58;
   for(const o of[...L.mr,...L.vo])if(!o.pr&&!(o.gr9>0)&&Math.abs(o.X-d.x)<.95&&Math.abs((o.Y??(o.h||0)+.5)-(d.y+.55))<1.1){if(d.n||o===d.od)continue;d.n++;if(o.h!==undefined&&!o.n9){o.ot9=Q.cas+2.6;o.oT=Q.cas;zvuk('dup',.4)}donKon(d);break}if(d.kon)continue;
   if(Math.random()<dt*40)jis(d.x-Math.sign(d.v)*.4,d.y+.1,1,[C.cer,C.zl,BI][Math.random()*3|0],2,.06)}
 if(D9)Q.dn9=D9.filter(d=>!d.kon)}
/* podlaha pod donutem včetně plošin, nejvýš kousek nad ním */
const zem99=(x,y)=>{let v=-9;for(const s of L.so)if(!s.vyp&&!s.kom&&x>s.x&&x<s.X&&s.Y>v&&s.Y<y+1.2&&s.Y<50)v=s.Y;return v};
function donKon(d){d.kon=1;if(d.y<-6)return;rozH('don9',null,d.x,d.y+.58,1,d.v*.35,6,{n:13,nap:SN9.tes});drb1('drb1',[SN9.tes,SN9.pol,C.zl],14,d.x,d.y+.6,.06,5,d.v*.4);Q.ZBL1={x:d.x,y:d.y+.6,t:0,v:.6};zvuk('rana',.3);zvuk('koralek',.35,.8)}
/* donut se odkutálí */
const don99=(o,d)=>{(Q.dn9??=[]).push({x:o.X-(o.s>0?.12:-.12),y:(o.h||0)+.1,vy:3.5,v:d*9.5,r:0,t:0,n:0,od:o});zvuk('svih',.4,.8)};
/* první zásah šneka: přijde o donut, vyskočí leknutím a pak zmateně pobíhá */
function snek1(o){let d=Math.sign(o.X-P.x)||1;if(Math.abs(o.X-P.x)<1.05)d=Math.abs(P.vx)>1?Math.sign(P.vx):P.dir||1;o.bez=1;o.v9=2.1;o.gr9=.45;o.le8=T;don99(o,d);drb1('kap1',[SN9.pol,C.bi],12,o.X,(o.h||0)+.9,.05,5);Q.HST1=Math.max(Q.HST1||0,.05);jis(o.X,(o.h||0)+1,12,SN9.pol,6,.09);zvuk('koralek',.4);zvuk('dup',.3)}
/* mravenec na zádech: houpe se a kope nožkama, kostka leží vedle */
function prev9(m){const h=m.h||0,t=Q.cas-m.oT,k=Math.min(1,t*5),kon=Math.max(0,1-(m.ot9-Q.cas)*4),a=Math.PI*(k-kon),y=h+.72*(k-kon)+Math.sin(Math.min(1,t*3.3)*Math.PI)*.8,b=M(mT(m.X,y,0),mZ(a+.16*Math.sin(T*9)*k),m.s>0?mI():mY(Math.PI));dr(m.ku1?'mra0':'mra',b);for(let i=0;i<6;i++)dr('noha',M(b,mT(-.25+(i%3)*.27,.32,i<3?.16:-.16),mX(i<3?-.55:.55),mZ(Math.sin(T*26+i*2.1)*.8)));if(m.ku1&&!m.nk)dr('kos1',M(mT(m.X+(m.s>0?1:-1)*1.05,h+.1,0),mS(.8)),BI,.1);for(let i=0;i<4;i++){const q=T*5+i*TAU/4;zar(m.X+Math.cos(q)*.55,h+1.35,Math.sin(q)*.4,.22,C.zl,1)}}
/* zásah */
function roz9(o,d,vx){const h=o.h||0;/* skokem se donut odkutálí směrem jízdy, provázkem od yoya */if(Math.abs(o.X-P.x)<1.05)d=Math.abs(P.vx)>1?Math.sign(P.vx):P.dir||1;if(o.n9==='sne'){rozH('sne9',null,o.X,h,1,d*2.2,5,{ry:o.s>0?0:Math.PI,n:13,nap:SN9.telS});drb1('kap1',[SN9.tel,SN9.telS],14,o.X,h+.4,.075,6,vx);if(!o.bez)don99(o,d);return}
 const s=o.ma?.58:1;zvuk('splouch',.45,o.ma?1.5:1);drb1('kap1',[SN9.zel,SN9.zelS],o.ma?16:26,o.X,h+.4,.09*s,6.5,vx);if(o.ma||DE===4){rozH('zem9',null,o.X,h,s,vx,5.5,{n:11,nap:SN9.zelS});return}
 for(const q of[-1,1]){const m=zem9(o.X+q*.25,Math.min(o.a,o.X)-.2,Math.max(o.b,o.X)+.2,o.h0,1);Object.assign(m,{X:m.x,s:q,bo:1,gr9:.62,le9:{t:0},pr:0,ro:o})}}
/* kreslení */
function nar9(m){if(SW===2){nar3(m);return}if(SW){nar2(m);return}const ry=m.s>0?0:Math.PI,h=m.h||0;if(m.n9==='sne'&&m.bez){const u=(T-m.le8)/.45,s9=u<1?4*.7*u*(1-u):0,k=Math.sin(T*17+m.x);dr('sne9',M(mT(m.X,h+s9,0),mY(ry-m.s*.5),mZ(.05*k),mS(1+.06*k,1.06-.07*k,1)));return}if(m.n9==='sne'){const k=Math.sin(T*5+m.x),X=m.X,b=M(mT(X,h,0),mY(ry-m.s*.5),mS(1+.05*k,1-.03*k,1));dr('sne9',b);dr('don9',M(mT(X-(m.s>0?.14:-.14),h+.72+.02*k,0),mZ((m.s>0?.12:-.12)+.04*k)));const f=m.s;zar(X-f*.95,h+.03,.1,.5,SN9.pol,.25,0,.12);return}
 const z=m.ma?.58:1,u=m.u9??-1,le=u>0&&u<1,d=T-(m.do9??-9),pr=!le&&u>-.35&&!m.le9?(1+u/.35)*.16:0,q=le?1.12:1-pr+(d<.4?-.2*Math.exp(-d*7)*Math.cos(d*26):0)+.02*Math.sin(T*4+m.x),r=1/Math.sqrt(q);dr('zem9',M(mT(m.X,h,0),mY(m.s*.55),mZ(le?-m.s*(.5-u)*.3*(m.s>0?1:-1):0),mS(z*r,z*q,z*r)),BI,m.gr9>0?.25+.2*Math.sin(T*30):.02,.93);zar(m.X,h+.4*z,-.3,.8*z,SN9.zel,.22)}
function don9Kr(vi){for(const d of Q.dn9||[])if(vi(d.x)){dr('don9',M(mT(d.x,d.y+.58,0),mZ(d.r)));zar(d.x,d.y+.6,-.3,1.1,SN9.pol,.35)}}
