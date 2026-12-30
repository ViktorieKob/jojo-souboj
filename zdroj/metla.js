/* ===== VELKÁ METLA a KRABIČKA ve 3D (svět 1). Vzhled Metly podle původní malované: dráty, šlehačka, lakovaná rukojeť, zlatá maska, koruna =====
   Souboj: 1. třetina: nalákat ji do karamelu. 2. a 3. třetina ('toci'): roztočí se a skáče za yoyem, místo dopadu svítí na zemi. Když je nahoře, jde pod ní projet.
   Po několika skocích se jí zamotá hlava, svalí se ('lezi', B.mo) a koruna je na dosah. Strop se v souboji nepoužívá */
const mtR=t=>.98*Math.pow(Math.max(0,Math.sin(Math.PI*Math.min(1,t*.93+.02))),.72)*(1-.3*t)+.1*t,mtY=t=>-1.62+3.2*t-.05*Math.sin(t*6),
 trub=(g,A,r,k,e=.04,m)=>{for(let i=1;i<A.length;i++){const a=A[i-1],b=A[i],d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=Math.hypot(...d);if(l<1e-4)continue;const q=M(mT(...a),mY(Math.atan2(d[0],d[2])),mX(Math.acos(cl(d[1]/l,-1,1))));g.val(r,l*1.02,k,1,e,m?M(m,q):q,6)}},
 /* deska s obrysem: horní a spodní hrana, lehce vypouklá dopředu */
 dska=(g,x0,x1,hor,dol,z,k,o={})=>{const n=o.n||20,vy=o.vy??.5,e=o.e||0,p=(x,y)=>[x,y,z-vy*x*x],no=x=>nrm([2*vy*x,0,1]);for(let i=0;i<n;i++){const a=mix(x0,x1,i/n),b=mix(x0,x1,(i+1)/n),A=no(a),B9=no(b);g.t(p(a,dol(a)),p(b,dol(b)),p(b,hor(b)),A,B9,B9,k,1,e,o.m).t(p(a,dol(a)),p(b,hor(b)),p(a,hor(a)),A,B9,A,k,1,e,o.m)}};
const ZLM=hx('#b9792a'),KAM=hx('#b4560f');
mod('mt3d',g=>{for(let w=0;w<9;w++){const a=w/9*TAU;trub(g,Array.from({length:15},(_,i)=>{const t=i/14;return[mtR(t)*Math.cos(a),mtY(t),mtR(t)*Math.sin(a)]}),.043,CHR,.08)}g.kou(.17,ZLM,1,.1,mT(0,-1.62,0),14);g.tor(.2,.05,ZLM,1,.08,M(mT(0,1.56,0),mX(Math.PI/2)),20,7)});
mod('mt3s',g=>{for(const[X,Y,Z,q]of[[-.3,-.83,.05,.8],[.3,-.85,.1,.78],[0,-.75,-.25,.95],[-.1,-1.15,.2,.68],[.16,-1.07,-.15,.6],[.02,-1.4,0,.4],[.05,-.6,.22,.6]])g.kou(.37*q,C.kre,.6,.06,mT(X,Y,Z),12)});
mod('mt3h',g=>{/* rukojeť */g.lat([[0,1.55],[.2,1.6],[.2,1.74],[.215,2.2],[.24,2.8],[.25,3.08],[.1,3.14],[0,3.14]],26,C.lek,1,.03);for(const y of[1.98,2.42,2.86])g.tor(.235,.045,ZLM,1,.1,M(mT(0,y,0),mX(Math.PI/2)),24,8);for(const y of[2.2,2.64])for(const s of[1,-1])g.lat([[.05,0],[0,.13]],4,ZLM,1,.15,M(mT(0,y,.22),mZ(s>0?0:Math.PI)));
 /* koruna dokola */const N=48,R0=.34,R1=.44,h=a=>3.36+.3*Math.pow(Math.abs(Math.cos(a*3)),1.6),k=ZLM;for(let i=0;i<N;i++){const a=i/N*TAU+Math.PI/2,b=(i+1)/N*TAU+Math.PI/2,P=(a,y)=>{const u=(y-3.06)/.6,r=mix(R0,R1,u);return[Math.cos(a)*r,y,Math.sin(a)*r]},A=[Math.cos(a),0,Math.sin(a)],B9=[Math.cos(b),0,Math.sin(b)],Ai=A.map(v=>-v),Bi=B9.map(v=>-v),q=a-Math.PI/2,w=b-Math.PI/2;for(const[na,nb]of[[A,B9],[Ai,Bi]])g.t(P(a,3.06),P(b,3.06),P(b,h(w)),na,nb,nb,k,1,.03).t(P(a,3.06),P(b,h(w)),P(a,h(q)),na,nb,na,k,1,.03)}
 g.tor(.35,.05,ZLM,1,.12,M(mT(0,3.09,0),mX(Math.PI/2)),28,8);for(let i=0;i<6;i++){const a=i/6*TAU+Math.PI/2;g.kou(.075,i%2?C.mat:C.cer,1,.3,mT(Math.cos(a)*.45,3.72,Math.sin(a)*.45),10);g.kou(.05,C.cer,1,.25,mT(Math.cos(a+.52)*.385,3.2,Math.sin(a+.52)*.385),8)}g.kou(.27,C.cer,.5,.02,M(mT(0,3.22,0),mS(1,.75,1)),14)});
const maH=x=>{const a=Math.abs(x)/.66;return 1.98-.075*Math.sin(Math.min(1,a*1.7)*Math.PI)*(a<.6?1:.6)+.1*a*a},maD=x=>{const a=Math.abs(x)/.66;return a<.3?1.04+.2*Math.pow(a/.3,.8):1.24+.84*Math.pow((a-.3)/.7,2.1)};
mod('mt3m',g=>{dska(g,-.66,.66,maH,maD,.36,ZLM,{n:36,vy:.42,e:.02});for(const f of[maH,maD])trub(g,Array.from({length:31},(_,i)=>{const x=mix(-.66,.66,i/30);return[x,f(x),.37-.42*x*x]}),.022,hx('#f1cf86'),.1);
 for(const s of[1,-1]){const m=M(mT(s*.27,1.62,.36),mY(s*.22),mZ(s*.36));g.lat([[0,0],[.2,.004],[.21,.012],[0,.02]],24,hx('#120508'),.4,0,M(m,mS(1,.62,1),mX(Math.PI/2)));g.tor(.2,.018,ZLM,1,.15,M(m,mS(1,.62,1)),26,6)}
 g.lat([[0,-.13],[.07,0],[0,.13]],6,C.cer,1,.3,mT(0,1.81,.4))});
mod('mt3o',g=>{g.kou(.075,BI,1,.6,M(mT(0,0,.02),mS(1,1,.35)),14);g.kou(.045,hx('#120508'),.8,0,M(mT(0,0,.05),mS(.5,1.6,.35)),8);g.kou(.018,C.bi,1,1,mT(-.03,.035,.07),6)});
mod('mt3z',g=>{for(const s of[1,-1])trub(g,Array.from({length:9},(_,i)=>{const x=(i/8-.5)*.34;return[x,-.06+x*x*2.4,.04]}),.024,hx('#5a3812'),0,M(mT(s*.27,1.62,.37),mY(s*.22),mZ(s*.36)))});
mod('mt3k',g=>{const A=[];for(let i=0;i<=12;i++){const t=i/12*.62;A.push([mtR(t)*1.07+.01,mtY(t)])}A.push([mtR(.62)*.9,mtY(.62)+.05],[0,mtY(.62)+.02]);g.lat(A,36,KAM,1,.05);for(let i=0;i<11;i++){const a=i/11*TAU,l=.18+.16*Math.abs(Math.sin(i*2.3)),r=mtR(.6)*1.02;g.kou(.13,KAM,1,.05,M(mT(Math.cos(a)*r*.93,mtY(.62)-.02,Math.sin(a)*r*.93),mS(1.1,.7+l,.7)),12)}});
mod('mt3v',g=>g.lat(Array.from({length:13},(_,i)=>[mtR(i/12)*1.05,mtY(i/12)]),30,hx('#dfe6f2'),1,.12));
const METLA3=()=>SW===0&&!!L.bs&&!L.bs.typ&&L.w1.length>0;
function metla3(){if(!METLA3()||!B||B.st==='kon'||Math.abs(B.x-cam.x)>20)return;const st=B.st,toc=st==='toci',lz=st==='lezi',uv=st==='uviz',mo=lz&&B.mo,f=FAZ(),kl=B.kl||0,z=st==='mir'?Math.sin(T*60)*.12:uv?Math.sin(T*22)*.05*(1+B.ta*2):0,na=uv&&P.la?.t==='bo'?Math.sign(P.x-B.x)*B.ta*.35:0,ko=mo?Math.sin(T*5)*.05:0,sq=toc?B.sq||0:0,
  m=M(mT(B.x+z,B.y-1.62,0),mZ(-kl-na+ko),mS(1+sq*.35,1-sq,1+sq*.35),mT(0,1.62,0)),bl=B.bl>0,k=bl?[2,1.6,1.8]:BI,e=bl?.5:0,om=T*(Q.cas9>0?0:lz||uv?.35:toc?26:13);
 dr('mt3d',M(m,mY(om)),k,e);if(lz&&!mo||uv)dr('mt3k',m,k,e,.96);else dr('mt3s',M(m,mY(om*.6)),k,e);if(toc)dr('mt3v',M(m,mY(-om)),BI,.1,.3);
 const h=M(m,mY(cl((P.x-B.x)*.09,-.5,.5)+(toc&&B.sf==='let'?Math.sin(T*9)*.25:0)));dr('mt3h',h,k,e);dr('mt3m',h,k,e);
 if(bl||lz)dr('mt3z',h);else{const o=f===3?C.cer:f===2?hx('#ff8a2e'):hx('#ffc23d'),v=cl((P.x-B.x)*.05,-.06,.06);for(const s of[1,-1])dr('mt3o',M(h,mT(s*.27,1.62,.39),mY(s*.22),mT(v,.015,0)),o,.7)}
 if(mo&&B.t<3.9){const[x,y]=bosKor();for(let i=0;i<5;i++){const a=T*4+i*TAU/5;zar(x+Math.cos(a)*.95,y+.55+Math.sin(a*2)*.08,Math.sin(a)*.7,.26,i%2?C.zl:C.bi,1)}}
 if(toc){/* kam dopadne */const u=B.sf==='let'?cl(B.sT/B.sD,0,1):0;if(B.sf==='let'){const r=2.3-1*u;for(const q of[r,r*.62])zar(B.tx,.12,.9,q,C.cer,1,1,q*.22);if(Math.random()<.5)jis(B.x+(Math.random()-.5)*1.4,B.y-1.3,1,C1.sme,2.4,.13)}else if(B.sT>0)zar(B.x,.1,.9,1.6,C.malS,.5,1,.34)}}
/* rozhodování: honí ('honi') → roztočí se a skáče → motá se. Vrací 0, zbytek počítá společný krok */
function bos1(dt,V){const f=FAZ(),s=L.bs,D=Q.cas9>0?0:dt;if(!s.tc)return 0;
 if(B.st==='honi'&&B.t>.5&&(f===2||f===3&&B.hod)){B.st='toci';B.t=0;B.kl=0;B.hod=0;B.sn=0;B.sf='pri';B.sT=-.35;B.mo=0;B.sq=0;if(!B.n2){B.n2=1;rad(ntx(['Skáče za tebou! Podjeď ji, když je nahoře. Až se jí zamotá hlava, skoč jí na korunu.','It leaps after you! Drive under it while it is up. When it gets dizzy, jump on its crown.']),5)}}
 if(B.st!=='toci'){if(B.st!=='lezi')B.mo=0;return 0}
 const Y0=1.55,PR=f===3?.42:.55,N=f===3?4:3;B.sT+=D;
 if(B.sf==='pri'){B.y=mix(B.y,Y0,Math.min(1,D*9));B.sq=mix(B.sq,.16*cl(B.sT/PR,0,1),Math.min(1,D*14));
  /* na zemi jen odstrčí, neublíží */const d=P.x-B.x;if(Math.abs(d)<1.25&&P.y<B.y+1.6&&D){P.x=B.x+(Math.sign(d)||1)*1.26;P.vx=(Math.sign(d)||1)*6}
  if(B.sT>=PR){B.sf='let';B.sT=0;B.x0=B.x;B.tx=cl(cl(P.x+P.vx*.28,B.x-9,B.x+9),s.a+2,s.b-2);B.sD=f===3?.95:1.08;zvuk('svih',.5);sum(260,1.6,.22,.16,620);jis(B.x,.2,12,C.kre,5)}}
 else{const u=cl(B.sT/B.sD,0,1);B.sq=mix(B.sq,-.1,Math.min(1,D*12));B.x=mix(B.x0,B.tx,u);B.y=Y0+4*u*(1-u)*4.7;
  if(u>.05&&Math.abs(P.x-B.x)<1.2&&P.y<B.y+1.5&&P.y>B.y-1.95)naraz(B,'m');
  if(u>=1){B.y=Y0;B.sq=.3;B.sn++;zvuk('vybuch',.38);Q.HST1=Math.max(Q.HST1||0,.03);for(const q of[-1,1]){jis(B.x+q,.3,14,C.kre,7);jis(B.x+q*1.6,.2,6,C1.sme,5,.14)}
   if(kap1()||B.sn>=N){B.st='lezi';B.t=0;B.mo=kap1()?0:1;B.sq=0;B.kb=B.uk=0;B.k3=0;B.y=1.5;B.sm=B.x<(s.a+s.b)/2?1:-1;huCink([79,76,72],.06,.09);if(!B.n3){B.n3=1;rad(ntx(['Motá se jí hlava. Teď! Skoč jí na korunu.','It is dizzy. Now! Jump on its crown.']),3.5)}}else{B.sf='pri';B.sT=0}}}
 return 0}
/* ----- krabička ve 3D: proužkovaná, zlatá hrana, kulaté okénko, víko na pantu s mašlí ----- */
const KR9={s:.94,h:1.12};
mod('kra9',g=>{const s=KR9.s,h=KR9.h,a=hx('#fbe3ec'),b=hx('#ee8fb2'),n=8,w=2*s/n;g.box(-s,0,-s,s,.08,s,.02,b,.5);g.box(-s,0,-s,s,h,-s+.07,.02,b,.5);g.box(-s+.07,.07,-s+.07,s-.07,h*.96,-s+.1,.01,hx('#7a2f4c'),.3);
 for(let i=0;i<n;i++){const x=-s+i*w,k=i%2?a:b;g.box(x,.02,s-.07,x+w,h,s,.012,k,.6,.03);for(const e of[1,-1]){const X=e>0?s-.07:-s;g.box(X,.02,x,X+.07,h,x+w,.012,k,.6,.03)}}
 for(const z of[s+.01,-s-.01])g.val(.035,2*s+.06,C.zl,1,.12,M(mT(s+.03,h,z),mZ(Math.PI/2)),8);for(const x of[s+.01,-s-.01])g.val(.035,2*s+.04,C.zl,1,.12,M(mT(x,h,-s-.02),mX(Math.PI/2)),8);
 for(const x of[-.62,.62])g.box(x-.09,.01,s-.02,x+.09,h,s+.025,.01,C.cer,.9,.08);
 /* okénko */g.lat([[0,0],[.45,0],[.45,.03]],30,hx('#2a0f1c'),.8,.02,M(mT(0,.62,s+.012),mX(Math.PI/2)));g.tor(.45,.055,C.zl,1,.15,mT(0,.62,s+.05),32,9);for(let i=0;i<8;i++){const t=i/8*TAU+.39;g.kou(.045,C.bi,1,.15,mT(Math.cos(t)*.45,.62+Math.sin(t)*.45,s+.1),8)}});
/* víko: pant je v počátku, sahá dopředu */
mod('kra9v',g=>{const s=KR9.s+.05,n=8,w=2*s/n;for(let i=0;i<n;i++)g.box(-s+i*w,0,0,-s+(i+1)*w,.16,2*s,.015,i%2?hx('#fbe3ec'):hx('#ee8fb2'),.6,.03);g.box(-s-.02,-.02,2*s-.02,s+.02,.05,2*s+.04,.015,C.zl,1,.12);for(const x of[-.62,.62])g.box(x-.09,.0,0,x+.09,.185,2*s+.03,.01,C.cer,.9,.08);g.box(-s,.0,s-.1,s,.186,s+.1,.01,C.cer,.9,.08);
 for(const e of[1,-1]){const m=M(mT(e*.02,.22,s),mZ(e*.5));g.tor(.24,.085,C.cer,1,.1,M(m,mT(e*.26,.08,0),mS(1.15,.75,1.2)),20,8);g.box(-.09,-.02,0,.09,.03,.62,.01,C.cer,.9,.08,M(mT(0,.2,s),mY(e*.55)))}g.kou(.12,C.cer,1,.15,mT(0,.25,s),12)});
/* víko: 0 otevřené, 1 zavřené */
const krab3=(b,w)=>{const s=KR9.s,v=b.vk||0,e=1-Math.pow(1-v,2),kon=w.X-b.x,vr=b.in&&kon<4.6?Math.sin(T*34)*.05*cl((4.6-kon)/3,0,1):0,m=M(mT(b.x+vr,0,0),mS(1+(b.sq||0)*.12,1-(b.sq||0)*.16,1+(b.sq||0)*.12));dr('kra9',m);dr('kra9v',M(m,mT(0,KR9.h+.02,-s-.05),mX(-(1-e)*1.95)));if(b.in&&kon<4.6)zar(b.x,2.2,.9,.9+.25*Math.sin(T*14),C.cer,.75)};
/* nastupování: yoyo k ní dojede (nebo do ní spadne), samo naskočí a víko se zaklapne. Skok ho zase vymrští */
function krabK(w,dt){for(const k of w.K){k.sq=Math.max(0,(k.sq||0)-dt*3.2);const c=k.in||k.vi||k.x>w.X-.4;k.vk=cl((k.vk||0)+(c?dt*6.5:-dt*7),0,1);if(c&&k.vk>=1&&!k.kl){k.kl=1;k.sq=1;zvuk('telo',.45);cink(1320,.03,.12)}if(!c)k.kl=0}
 const n=w.K.find(k=>k.na);if(n){const q=n.na;q.t+=dt/.24;const u=Math.min(1,q.t);if(P.mr||P.vy>9&&q.t>.2&&0){n.na=null;return 1}P.x=mix(q.x,n.x,u);P.y=mix(q.y,.12+RY,u)+Math.sin(u*Math.PI)*1.25;P.vx=w.v;P.vy=0;P.gr=0;P.la=null;P.rot-=dt*14;P.kb1=w;P.im=Math.max(P.im,.02*0);if(u>=1){n.na=null;n.in=1;n.sq=1;w.o=1;jis(n.x,1,14,C1.pap,5);zvuk('rana',.25)}return 1}return 0}
function krabN(w,k){if(k.vi||k.ven>0||k.x>w.X-2||P.la&&P.la.t!=='hk')return 0;const d=P.x-k.x,b=P.y-RY;return Math.abs(d)<1.5&&P.vy<=4&&b>-.2&&b<1.5&&(b>.5||P.gr&&(Math.abs(d)<1.42))}
/* yoyo v krabičce je vidět jen okénkem; při naskakování a vyskakování ho zakrývá přední stěna */
function krabKl(){if(SW||!P||!L.w1.length)return;for(const w of L.w1)if(w.t==='lin')for(const b of w.K)if(b.in||b.na&&b.na.t>.5||b.ven>.25&&Math.abs(P.x-b.x)<1.5&&P.y<2.4){const s=KR9.s,a=bodP(b.x-s,KR9.h,s),c=bodP(b.x+s,KR9.h,s),o=bodP(b.x,.62,s),r=(c.x-a.x)/2/s*.42;g.beginPath();g.arc(o.x,o.y,r,0,TAU);if(!b.in)g.rect(-50,-50,W+100,Math.max(0,a.y)+50);g.clip();b.ok=[o.x,o.y,r];return}}
/* odlesk skla přes okénko */
function krabSk(){for(const w of L.w1)if(w.t==='lin')for(const b of w.K)if(Math.abs(b.x-cam.x)<14){const s=KR9.s,o=bodP(b.x,.62,s),r=(bodP(b.x+1,.62,s).x-o.x)*.42;g.save();g.beginPath();g.arc(o.x,o.y,r,0,TAU);g.clip();g.fillStyle='rgba(210,235,255,.1)';g.fillRect(o.x-r,o.y-r,r*2,r*2);g.fillStyle='rgba(255,255,255,.34)';g.translate(o.x,o.y);g.rotate(.6);g.fillRect(-r*.62,-r*1.4,r*.26,r*2.8);g.fillRect(-r*.24,-r*1.4,r*.1,r*2.8);g.restore()}}
