/* ===== SVĚT 1: CUKRÁRNA. Každý level má jeden vlastní nápad, na který se musí přijít. Věci jsou v L.w1, druh t.
   Polevy: 1 karamel, 2 máta, 3 čokoláda (lepí na stěnách a stropech). Drží jen chvíli a sodovka je smyje. ===== */
const C1={cok:hx('#5a2b16'),cokS:hx('#8a4a28'),cokT:hx('#33170b'),opl:hx('#d99a56'),oplT:hx('#a8692e'),oplS:hx('#f3c98a'),mle:hx('#fff8f0'),med:hx('#ffb52e'),medT:hx('#c97a12'),tes:hx('#f0cf96'),tesP:hx('#d99448'),tesK:hx('#3a2418'),kov:hx('#cfd4de'),kovT:hx('#6b6f7c'),zel:hx('#ff2f6e'),rud:hx('#e0244f'),sme:hx('#fff3f6'),pap:hx('#f6c1d6'),papT:hx('#d63a78')};
const w1=(t,o)=>{const w={t,...o};L.w1.push(w);return w},W1=()=>L.w1.length>0,fz1=(per,ph=0)=>(((Q.cas+ph)%per)+per)%per;
/* sodový sifon: modrá lahev dnem vzhůru, mosazné hrdlo a páčka */
const SOD=hx('#a9e8ff');/* sifon visí před stropem: hrdlo musí na obrazovce sedět na začátek proudu */const SIFZ=w=>{if(!VP0)return[w.x,w.y];const a=bodP(w.x,w.y,.1),x=w.x,y=w.y,o=bodP(x,y,1.75),i=bodP(x+1,y,1.75),j=bodP(x,y+1,1.75);return[x+(a.x-o.x)/((i.x-o.x)||1),y+(a.y-o.y)/((j.y-o.y)||1)]};mod('sif1',g=>{const z=hx('#3aa7d8'),t=hx('#1c6fa0');g.lat([[.0,-.02],[.2,0],[.24,.06],[.2,.14],[.2,.42],[.34,.5],[.36,.62],[.3,.74],[.3,.86],[0,.86]],22,C.zl,1,.02);g.lat([[.26,.84],[.5,1.02],[.74,1.3],[.8,1.6],[.8,2.75],[.72,2.95],[.5,3.02],[0,2.94]],26,(a)=>a===3?z:a<2?t:z,1,.16);for(const y of[1.55,2.7])g.tor(.82,.045,C.zl,1,.04,M(mT(0,y,0),mX(Math.PI/2)),26,6);g.lat([[.6,0],[.62,.03],[0,.05]],22,C.bi,.5,.12,M(mT(0,2.12,.77),mX(Math.PI/2),mS(1,1,1.2)));for(let q=0;q<7;q++){const x=(q%3-1)*.24+(q>5?.0:0),y=1.86+Math.floor(q/3)*.25;g.lat([[0,0],[.09-.02*(q%2),.03],[0,.06]],10,z,1,.35,M(mT(x,y,.82),mX(Math.PI/2)))}g.val(.06,9,C.zl,1,0,mT(0,3,0),6)});
mod('sif1p',g=>{g.val(.055,.75,C.zl,1,.02,M(mT(0,0,.3),mZ(-Math.PI/2)),8);g.kou(.13,C.cer,1,.12,mT(.78,0,.3),12);g.kou(.11,C.zl,1,0,mT(0,0,.3),10)});
/* modely */
mod('opl1',g=>{g.box(-.5,0,-1.2,.5,1,1.2,.04,C1.opl,1,.04);for(let j=0;j<3;j++)for(let i=0;i<3;i++)g.box(-.44+i*.31,.06+j*.31,1.16,-.18+i*.31,.32+j*.31,1.24,.02,C1.oplT,1,.02);g.box(-.5,-.02,1.1,.5,.05,1.26,.02,C1.oplS,1,.06)});
mod('opr1',g=>{/* spodek stropu: oplatka s čokoládovým lemem */g.box(-.5,0,-1.3,.5,.9,1.3,.04,C1.opl,1,.05);g.box(-.5,-.06,-1.32,.5,.12,1.34,.05,C1.cokS,1,.08);for(let i=0;i<2;i++)g.box(-.4+i*.45,.25,1.26,-.05+i*.45,.75,1.34,.02,C1.oplT,1,.03)});
mod('hrn1',g=>{g.lat([[0,0],[1,0],[1.06,.08],[1.06,1.25],[1.14,1.34],[1.14,1.44],[1.0,1.44],[1.0,1.2]],40,(i)=>i<3?C.lek:C.zl,1,.03);for(const s of[1,-1])g.tor(.2,.055,C.zl,1,.1,M(mT(s*1.12,.95,0),mY(Math.PI/2)),18,7)});
mod('hla1',g=>g.lat([[0,.05],[.5,.02],[1,0]],40,C1.cok,1,.12));
mod('bub1',g=>g.kou(1,C1.cokS,1,.12,mI(),10));
mod('sus1',g=>{g.box(-1.25,-.26,-.95,1.25,0,1.0,.09,C1.opl,1,.06);for(let i=0;i<5;i++)for(let j=0;j<3;j++)g.kou(.07,[C1.cok,C1.cokS][(i+j)%2],1,.05,mT(-.95+i*.47,.0,-.55+j*.55),7);for(let i=0;i<9;i++)g.box(-1.2+i*.27,-.24,.98,-1.03+i*.27,-.04,1.07,.03,C1.oplS,1,.05)});
mod('zas1',g=>{/* zásuvka: vyjíždí ze skříně k hráči */g.box(-1.5,-.55,-1.3,1.5,-.47,1.3,.02,C.cokS,1);for(const s of[1,-1])g.box(s*1.5-.05,-.55,-1.3,s*1.5+.05,0,1.3,.02,C.cokS,1);g.box(-1.5,-.08,-1.3,1.5,0,1.3,.03,hx('#f7eef0'),1,.05);for(let i=0;i<6;i++)g.box(-1.3+i*.47,-.0,-1.15+(i*.7%1.6),-1.24+i*.47,.012,-.4+(i*.7%1.6),.002,hx('#cdb8c4'),1,0,mY(.35));for(let i=0;i<12;i++)g.lat([[0,0],[.13,0],[.13,.012],[0,.02]],12,i%2?C.bi:C.malS,1,.08,mT(-1.38+i*.25,.0,1.18));g.box(-1.5,-.02,-1.3,-1.44,.03,1.3,.01,C.zl,1,.15);g.box(1.44,-.02,-1.3,1.5,.03,1.3,.01,C.zl,1,.15);g.box(-1.58,-.62,1.28,1.58,.04,1.44,.05,C.mal,1,.08);g.val(.1,.7,C.zl,1,.15,M(mT(-.35,-.28,1.55),mZ(-Math.PI/2)),10)});
mod('skr1',g=>{/* skříň za zásuvkou */g.box(-1.75,-1,-3.1,1.75,.25,-1.6,.05,C.cokT,1);g.box(-1.55,-.72,-1.62,1.55,.1,-1.55,.02,hx('#050305'),.5);g.box(-1.75,.2,-3.1,1.75,.28,-1.5,.02,C.zl,1,.12)});
mod('tyc1',g=>{/* cukrová tyč přes cestu */for(let i=0;i<9;i++)g.val(.13,.26,i%2?C.cer:C.bi,1,.1,mT(0,i*.26,0),12);g.kou(.17,C.cer,1,.15,mT(0,0,0),12)});
mod('mal1',g=>{/* malina */for(let j=0;j<4;j++)for(let i=0;i<8-j;i++){const a=(i+j*.5)/(8-j)*TAU,r=.24-.045*j;g.kou(.095,[C1.rud,hx('#c4183c')][(i+j)%2],1,.12,mT(Math.cos(a)*r,.04+j*.115,Math.sin(a)*r),7)}g.kou(.1,C1.rud,1,.12,mT(0,.48,0),7);for(let i=0;i<5;i++)g.box(-.03,0,0,.03,.02,.17,.005,C.zel,.8,.05,M(mT(0,.5,0),mY(i*TAU/5),mX(.35)))});
mod('med1',g=>{g.box(-.5,-.25,-1.8,.5,0,2.7,.05,BI,1,.22)});
mod('pla1',g=>{/* patro na závaží */g.lat([[0,-.12],[.92,-.12],[1,-.05],[1,0],[0,0]],40,C.kre,1,.06,mS(1,1,.72));g.tor(.985,.045,C.zl,1,.2,M(mT(0,-.05,0),mS(1,1,.72),mX(Math.PI/2)),36,7);for(let i=0;i<14;i++){const a=i/14*TAU;g.kou(.06,i%2?C.mal:C.pis,1,.15,mT(Math.cos(a)*.94,-.14,Math.sin(a)*.94*.72),7)}});
mod('kla1',g=>{g.lat([[.26,-.09],[.4,-.09],[.4,.09],[.26,.09],[.26,-.09]],26,C.zl,1,.1,mX(Math.PI/2));g.kou(.1,C.cer,1,.2,mT(0,0,.12),9)});
mod('zel1',g=>{g.lat([[1,0],[1.04,.12],[.98,.55],[.8,.78],[0,.82]],28,C1.zel,1,.25);for(let i=0;i<8;i++){const a=i/8*TAU;g.kou(.07,C.bi,1,.3,mT(Math.cos(a)*.75,.78,Math.sin(a)*.75),7)}});
mod('mis1',g=>{g.lat([[0,.0],[.9,0],[1,.1],[1,.2],[0,.2]],36,C.zl,1,.1)});
mod('zvo1',g=>{g.lat([[0,.46],[.12,.44],[.2,.3],[.26,.05],[.36,-.08],[.36,-.13],[0,-.13]],24,C.zl,1,.12);g.kou(.09,C.cer,1,.25,mT(0,-.18,0),10);g.tor(.09,.03,C.zl,1,.1,mT(0,.54,0),14,6)});
mod('tun1',g=>{g.box(-1,0,-1.4,1,.62,1.4,.06,C.lek,1,.03);g.box(-1,-.02,1.36,1,.08,1.46,.02,C.zl,1,.15);g.box(-1,.54,1.36,1,.64,1.46,.02,C.zl,1,.15);for(let i=0;i<4;i++)g.kou(.075,i%2?C.mal:C.kre,1,.35,mT(-.75+i*.5,.31,1.42),8)});
mod('lis1',g=>{/* lakovaný lis s prošívaným polštářem a korunou */g.box(-.95,.06,-1.2,.95,.5,1.2,.1,C.lek,1,.04);g.box(-.98,.02,-1.24,.98,.12,1.24,.03,C.zl,1,.12);for(let i=0;i<4;i++)for(let j=0;j<3;j++)g.kou(.26,C.mal,1,.08,M(mT(-.66+i*.44,-.02,-.75+j*.75),mS(1,.55,1.5)),9);g.val(.13,7,C.zl,1,.08,mT(0,.4,0),14);g.tor(.2,.06,C.zl,1,.12,M(mT(0,.55,0),mX(Math.PI/2)),18,7);for(const s of[1,-1])g.kou(.07,C.zl,1,.2,mT(s*.75,.22,1.2),8)});
mod('kra1',g=>{/* krabice na dort, nahoře otevřená */const a=C1.pap,b=C1.papT;g.box(-.9,0,-.95,.9,.08,.95,.02,b,1,.04);for(const s of[1,-1]){g.box(s*.9-.04,0,-.95,s*.9+.04,1.05,.95,.015,a,1,.06);g.box(-.9,0,s*.95-.04,.9,s>0?.62:1.05,s*.95+.04,.015,a,1,.06)}g.box(-.12,.02,.97,.12,.6,1.02,.01,C.cer,1,.12)});
mod('vik1',g=>{g.box(-.96,0,-1.0,.96,.16,1.0,.03,C1.papT,1,.08);g.box(-.12,.14,-1.0,.12,.2,1.0,.01,C.cer,1,.12);for(const s of[1,-1])g.tor(.17,.05,C.cer,1,.15,M(mT(s*.17,.3,0),mZ(s*.5)),14,6)});
mod('bal1',g=>{/* balicí stroj */g.box(-1,3.1,-1.6,1,4.6,1.5,.12,C.lek,1,.04);g.box(-1,0,-1.9,1,3.2,-1.4,.08,C.lek,1,.03);g.tor(.5,.16,C.cer,1,.2,mT(0,3.8,1.6),26,9);g.tor(.24,.05,C.zl,1,.1,mT(0,3.8,1.65),18,6)});
mod('vis1',g=>{g.lat([[.98,-.1],[1.04,-.1],[1.05,.1],[.98,.1]],44,(i,j)=>j%2?C.zl:hx('#8a5a1c'),1,.12,mZ(Math.PI/2));for(const s of[-1,1])g.lat([[0,s*.09],[.98,s*.09]].sort((a,b)=>s*(a[0]-b[0])),24,(i,j)=>j%2?C.malS:C.kre,1,.1,mZ(Math.PI/2));for(const s of[-1,1]){g.kou(.2,C.zl,1,.2,M(mT(s*.1,0,0),mS(.4,1,.7)),10)}});
mod('srs1',g=>{g.lat([[0,-.55],[.16,-.46],[.34,-.2],[.37,0],[.31,.22],[.14,.4],[0,.46]],16,(i)=>i%2?C.lek:C1.med,1,.12,mZ(Math.PI/2));g.kou(.24,C.lek,1,0,mT(-.56,.04,0));for(const s of[1,-1]){g.kou(.1,C.cer,1,.8,mT(-.7,.1,s*.13),7);g.box(-.86,-.12,s*.06-.02,-.68,-.05,s*.06+.02,.01,C.zl,1,.2,mT(0,0,0))}g.kou(.11,C.zl,1,.3,mT(-.5,.34,0),8);g.lat([[.05,0],[0,.36]],7,C.bi,1,.4,M(mT(.5,0,0),mZ(-Math.PI/2)))});
mod('tro1',g=>{/* forma na souflé v rozpálené troubě */g.lat([[0,-.5],[.86,-.5],[1,.04],[1.06,.08],[1.02,.12],[.95,.1]],36,(i,j)=>i===1?(j%2?C.bi:C.kre):C.zl,1,.05);});
mod('ohe1',g=>{for(let i=0;i<6;i++)g.lat([[.12,0],[.15,.12],[0,.42+.1*(i%2)]],7,i%2?C.kar:C.cer,1,.8,mT(-.75+i*.3,0,0))});
mod('dou1',g=>{/* těsto: válec výšky 1, šířka 1 */g.lat([[.93,0],[.95,.86],[1.05,.93],[1.0,1.0],[0,1.0]],36,BI,.8,.06)});
mod('mad1',g=>{g.tor(.34,.075,C.cer,1,.2);g.tor(.34,.022,C.zl,1,.2,mT(0,0,.08));g.val(.03,14,C.zl,1,.05,mT(0,.36,0),7)});
mod('met1',g=>{for(let i=0;i<6;i++)g.tor(.85,.045,C1.kov,1,.03,M(mY(i/6*Math.PI),mS(.85,1.3,1)),26,6);g.lat([[.12,1.0],[.2,1.15],[.16,1.6],[.2,2.2],[.14,9],[0,9]],14,(i)=>i<2?C.zl:C.cokS,1,.05);g.kou(.16,C.zl,1,.1,mT(0,-1.1,0),9)});
mod('smi1',g=>{/* tuhá špička šlehačky */g.lat([[.62,0],[.66,.1],[.48,.32],[.42,.36],[.3,.6],[.24,.64],[.06,.95],[0,1]],14,C1.sme,1,.1)});
mod('vyp1',g=>{g.box(-.32,-.42,-.2,.32,.42,.1,.06,C.lek,1,.04);g.kou(.2,BI,1,.5,mT(0,.1,.14),14);g.tor(.22,.04,C.zl,1,.1,mT(0,.1,.14),18,6);g.val(.04,12,C.zl,1,.04,mT(0,.4,-.05),6)});
/* mravenec bez kostky na zádech */
mod('mra0',g=>{g.kou(.34,C.mal,1,0,M(mT(-.36,.36,0),mS(1.15,.9,.9)),20);for(const x of[-.52,-.36,-.2])g.tor(.31-Math.abs(x+.36)*.25,.022,x===-.36?C.zl:C.lek,1,0,M(mT(x,.36,0),mY(Math.PI/2),mS(.9)),22,6);g.kou(.2,C.lek,1,0,mT(.06,.34,0));g.kou(.25,C.lek,1,0,M(mT(.42,.42,0),mS(1,.95,1)));for(const s of[1,-1]){g.kou(.085,C.zelS,1,.55,mT(.55,.5,s*.15),6);g.val(.02,.32,C.lek,.8,0,M(mT(.5,.6,s*.08),mZ(-.6),mX(s*.4)),5)}});
mod('kos1',g=>{g.box(-.34,0,-.34,.34,.62,.34,.06,C.cu,1,.16);for(const[a,b]of[[-.24,.12],[.12,.36],[-.05,.5]])g.box(a,b,.335,a+.14,b+.1,.36,.01,C.malS,1,.25)});
/* ---- stavba ---- */
const stp1=(x,X,y=5.4)=>{/* strop, po kterém jezdí yoyo v čokoládě */const s={x,X,y,Y:60,w:1,dy:1,kom:1,vyp:0,le1:1};L.so.push(s);w1('stp',{s,x,X,y});return s},
 stn1=(x,X,Y,y=-1)=>{const s={x,X,y,Y,w:1,dy:1,kom:1,vyp:0,le1:1};L.so.push(s);w1('stn',{s,x,X,y:Math.max(0,y),Y});return s},
 hrn=(x,w=3.4,y=0)=>{/* hrnec zapuštěný do pultu: země se dělí kolem něj */zem(x,x+w,y-1.3);return w1('hrn',{x,X:x+w,y})},
 mle=(x,per=0,on=1,ph=0,y=9,d=0)=>w1('mle',{x,per,on,ph,y,d}),
 fst=(x,per,ph=0)=>{/* fontána, která sama střídá karamel a mátu */font(x,1);return w1('fst',{x,f:L.fo.at(-1),per,ph})},
 fzv=(x,t,zx,zy=3.1)=>{/* fontána se zvonkem: cinknutí přepne polevu */font(x,t);return w1('fzv',{x,f:L.fo.at(-1),t0:t,zv:1,X:zx,Y:zy,k9:0})},
 pad1=(x,X,t)=>jez(x,X,t),
 zas=(x,y,per,on,ph=0)=>w1('zas',{x,y,per,on,ph,s:dyn({k:'zas',x:x-1.5,X:x+1.5,Y:y}),u:0}),
 med=(x,X)=>w1('med',{x,X}),
 sus=(x,a,b,v=2.7,B=[])=>w1('sus',{x,a,b,v,B,d:1,p:0,s:dyn({k:'sus',x:x-1.25,X:x+1.25,Y:1.2})}),
 pro1=(hx_,hy,x,X,Y,o={})=>{hak(hx_,hy);return w1('pro',{h:L.hk.at(-1),hy,x,X,Y,u:0,vr:o.vr||1.05,kl:(o.kl||3)*1.35,Y0:o.Y0??-3.4,dr:0,s:dyn({k:'pla',x,X,Y:-3.4})})},
 zel1=(x,Y=0,r=1.25)=>w1('zel',{x,y:Y,r,z:0,s:dyn({k:'zel',x:x-r,X:x+r,Y:Y+.86,vyp:1})}),
 lin=(x,X,T1,o={})=>w1('lin',{x,X,T:T1,v:o.v||3.1,per:o.per||3.4,K:[],n:0,o:0}),
 srs=(x,y,dos=9)=>w1('srs',{x,y,X:x,Y:y,dos,f:x*.7,st:0}),
 skl=(x,X,zx,n)=>w1('skl',{x,X,n,st:0,u:0,zv:1,zx,Xz:zx,Y:2.6,o:0,a:0,b:{...{x,X,y:3.3,Y:60,w:1,dy:1,kom:1,vyp:0}}}),
 sou=(x,w,hx_,hy,H,o={})=>w1('sou',{x,X:x+w,hx:hx_,hy,H,y0:o.y||0,h:.35,pe:0,st:0,c:0,o:0,s:dyn({k:'sou',x,X:x+w,Y:(o.y||0)+.35,t9:.3})}),
 mis=(x,X,zx,zy=2.6)=>{prop(x,X,0);return w1('mis',{x,X,zv:1,zx,Xz:zx,Y:zy,on:0,u:0,wx:x,f:0,k9:0,o:0,s:dyn({k:'mis',x:x-.05,X:X+.05,Y:0})})},
 met1=(x,per=3,dn=1.5,ph=0,y=0)=>w1('met',{x,per,dn,ph,y,Y:6}),
 zav1=(x,y,...W)=>zavR(x,y,...W),
 /* sirup s pumpičkou: skočit na hlavičku, stříkne, proletět proudem. t: 1 karamel, 2 máta, 4 malina (chyták) */pum=(x,t,y=0)=>w1('pum',{x,typ:t,y,Y:y+2.3,z:0,q:0,s:dyn({k:'pum',x:x-.8,X:x+.8,Y:y+2.3})}),
 uz1=(x,X)=>w1('uz',{x,X,o:0}),/* použitá čokoláda na stěně nebo stropě */
 rytir=(x,a,b,h=0)=>{mrav(x,a,b,h);const m=L.mr.at(-1);m.ku1=1;return m},
 kup=(x,X)=>w1('kap',{x,X});
/* rytíř s kostkou: chvíli ji drží nad hlavou, to na něj shora nejde */
const kos1=m=>{if(m.nk)return 0;const p=fz1(3.5,m.x*.53);return p<1.15?1:p<1.45?.5:0};
/* ŽELÉ je opravdové těleso: vršek má tvar kopečku a vždycky odrazí, bok je pružná stěna. Stát ani projet se v něm nedá.
   Po velkém odrazu 1,5 s tuhne a pak odráží jen málo */
const zelY=(w,x)=>{const d=Math.abs(x-w.x),v=w.y+.86;return d<.8?v:v-.75*((d-.8)/.95)**2},
 zelK=(w,dt)=>{w.z=Math.max(0,w.z-dt);if(w.pn||P.mr>0||P.la?.t==='zel')return;const dx=P.x-w.x,d=Math.abs(dx),s9=dx<0?-1:1,b=P.y-RY,Y=zelY(w,P.x),kr=w.r*1.06+HX;if(d>=kr||P.y<w.y||b>Y+.02)return;
  if(b>Y-.34-Math.max(0,-P.vy)*dt*1.5&&P.vy<=1&&d<1.72&&(!P.gr||b>w.y+.55)){/* shora */const v=Math.max(P.gr?0:dop9(w.y+.86),P.gr?Q.vd1||0:0),sil=v>8&&!(w.z>0),n=sil?cl(v*1.34,11,25):7.5;w.sil=sil?cl((v-6)/14,.3,1):.32;w.bk=0;w.pn={n,t:0,q:0,s:w.sil};P.y=Y+RY;P.vy=0;P.gr=0;P.co=0;P.sk=0;P.dj=1;P.hv=0;P.pz1=w;if(sil){w.z=1.5;w.po=1;ton('tym',Math.round(34+n),.6);jis(P.x,w.y+.95,24,C1.zel,8,.15)}else ton('tym',44,.3);if(d>.9)P.vx-=s9*(d-.9)*4;return}
  /* z boku: promáčkne se, zavlní a vrátí yoyo zpátky */
  const pr9=kr-d,v=-P.vx*s9;if(v>.6&&!(T-(w.kb||-9)<.12)){w.kb=T;w.kd=T;w.bk=s9*cl(v/9,.25,1);w.sil=.3;P.vx=s9*Math.max(3.2,v*.62);zvuk('splouch',Math.min(.4,.1+v*.03));if(v>4)jis(P.x-s9*.4,P.y,8,C1.zel,4,.1)}
  P.x+=s9*Math.min(pr9,Math.max(dt*9,pr9*Math.min(1,dt*22)))};
/* zásah do kostky nad hlavou: cukr se roztříští, mravenec se na chvíli zamotá a podruhé už ho nic nechrání */
function kosR(m){/* kostka praskne tam, kde ji zrovna má: nad hlavou, nebo před sebou */const n9=kos1(m)>.4,h=(m.h||0)-(n9?0:.75),x=m.X+(n9?0:(m.s>0?.98:-.98));m.nk=1;m.nT=Q.cas;rozH('kos1',null,x,h+1.06,.95,(P.vx||0)*.3,5.5,{n:9,nap:C.bi});drb1('kry1',[C.bi,C.kre],26,x,h+1.1,.05,6);Q.HST1=Math.max(Q.HST1||0,.05);Q.ZBL1={x,y:h+1.1,t:0};jis(x,h+1.3,14,C.cu,7,.09);cink(1568,.05,.3);zvuk('sklo',.5)}
const omr=m=>m.nk&&Q.cas-(m.nT??-9)<.9;
function rst1(){for(const w of L.w1){if(w.t==='sus'){w.X=w.a;w.d=-1;w.p=.55;w.s.vyp=0}if(w.t==='pro')w.u=w.o=0;if(w.t==='zel'){w.z=0;w.pn=null}if(w.t==='pum')w.z=w.q=0;if(w.t==='lin'){w.K=[];w.n=0;w.o=0;for(let x=w.x+1;x<w.X;x+=w.v*w.per)w.K.unshift({x,n:0});w.c=0}if(w.t==='skm')rskm(w);if(w.t==='srs'){w.X=w.x;w.Y=w.y;w.st=w.pl=0;w.y9=undefined}if(w.t==='skl')w.st=w.u=w.o=w.a=w.nn=0;if(w.t==='sou'){w.h=.35;w.pe=w.st=w.c=w.o=0}if(w.t==='mis'){w.on=w.u=w.o=0;w.wx=w.x}if(w.t==='fzv')w.f.t=w.t0;if(w.t==='uz')w.o=0;if(w.t==='tuk')w.o=0}
 for(const w of L.w1)if(w.t==='skl'&&!L.so.includes(w.b))L.so.push(w.b)}
const nep1=()=>L.w1.filter(w=>w.zv).map(w=>w.t==='fzv'?w:w.z9??={t1:w,X:w.zx,Y:w.Y});let
/* zásah provázkem: 1 = vyřízeno */
 zab1=o=>{const w=o.t1||(o.zv?o:null);if(w){if(w.k9>0)return 1;w.k9=.5;cink(w.t==='mis'?660:988,.08,.6);jis(o.X,o.Y,18,C.zl,5);w.cin=T;
   if(w.t==='fzv'){w.f.t=w.f.t===1?2:1;jis(w.x,5,20,KB[w.f.t],5)}
   if(w.t==='mis'){w.on=w.on?0:1;zvuk('spinac',.6)}
   if(w.t==='skl'&&w.st===0){const Z=P.x>w.x-.5&&P.x<w.X+.5?[]:vsk1(w),pr=!Z.length;if(!pr)w.st=1;w.a=0;for(const q of Z){q.st=1;q.w=w;q.t1=T;q.mx=mix(w.x+1.6,w.X-1.6,w.n<2?.5:(w.nn||0)/(w.n-1));w.nn=(w.nn||0)+1}zvuk('sklo',.6);const zb=w.n-(w.nn||0);w.ha=Z.length?zb?ntx([`Přilepila se do medu. Zbývá ${zb}.`,`It is stuck in the honey. ${zb} to go.`]):'':P.x>w.x-.5&&P.x<w.X+.5?ntx(['Nejdřív vyjeď ze sklenice ven.','Get out of the jar first.']):ntx(['Uvnitř žádná není. Namoč se do karamelu a projeď sklenicí, poletí za tebou.','There is none inside. Dip in caramel and drive through the jar, they will follow.']);if(pr){rad(w.ha,3.4);w.ha=''}}
   return 1}
  if(o.ku1&&SW===0){if(DE===4?kos1(o)>.7:!o.nk){kosR(o);return 1}if(o.nk&&Q.cas-o.nT<.3)return 1}return 0},
 vsk1=w=>L.w1.filter(q=>q.t==='srs'&&!q.st&&q.X>w.x+.3&&q.X<w.X-.3&&q.Y<3.3);
/* co chytí provázek: madla a v čokoládě strop */
const cil1=()=>{if(!W1())return null;const R=vyb().R;let b=null,bd=R;for(const w of L.w1)if(w.t==='skm'&&w.st===0){const d=Math.hypot((w.x+w.X)/2-P.x,w.y+w.h-P.y);if(d<bd&&P.y<w.y+w.h){bd=d;b={t:'vk',w,h:0}}}else if(w.t==='sou'){const d=Math.hypot(w.hx-P.x,w.hy-P.y);if(d<bd){bd=d;b={t:'m1',w,h:0}}}if(b)return b;if(P.gl===3&&!P.le)for(const w of L.w1)if(w.t==='stp'&&P.x>w.x&&P.x<w.X&&w.y>P.y+.7&&w.y-P.y<R+4)return{t:'st',x:P.x,y:w.y};return null};
/* odskok z lepivé stěny nebo stropu */
const odl1=()=>{if(!P.le)return;P.wr=null;P.wj=0;const k=P.le.k;P.le=null;P.bu=0;K.jd=0;P.l9=.35;P.gr=0;P.co=0;P.dj=0;P.sk=0;if(k==='c'){P.vy=-2;P.od1=1}else{const d=k==='r'?1:-1;P.vy=12.4;P.vx=-d*7;P.dir=-d;P.zl=.16}zvuk('spinac',.4);jis(P.x,P.y,12,C1.cokS,4,.1)};
const sml1=(t)=>{if(!P.gl)return;jis(P.x,P.y,30,t?SOD:KB[P.gl]||C1.cokS,6,.13);zvuk(t?'splouch':'svih',t?.5:.25);P.gl=0;P.gt=0;P.le=null};
/* ---- před pohybem ---- */
function svet1a(dt){const st=Q.cas9>0?0:1,na=P.na,gr=P.gr;
 if(P.gl!==P.g0){P.g0=P.gl;P.gt=P.gl===3?20:P.gl?20:0;P.gm=P.gt}if(P.gl){P.gt-=dt;if(P.gt<=0)sml1(0)}
 P.l9=Math.max(0,(P.l9||0)-dt);/* vypnutí pohybu po odrazu odpočítává tekK, ale jen tam, kde je technika */if(!L.tk.length)P.zl=Math.max(0,(P.zl||0)-dt);if(P.me9&&Q.cas-P.me9<.12&&!P.gr){P.vy=Math.min(P.vy,4.2);P.vx=cl(P.vx,-1.6,1.6);P.dj=2}
 if(gr||P.la||P.le||P.kb1)P.nv1=0;else if(P.nv1)P.x+=P.nv1*dt;
 /* zvonek zazvoní i dotykem yoya; budík metly se dotykem jen zapíná */for(const o of nep1()){const w=o.t1||o,d=Math.hypot(P.x-o.X,P.y-o.Y)<RY+.62;if(d&&!w.dt9&&!P.mr&&!(w.t==='mis'&&w.on))zab1(o);w.dt9=d}
 for(const m of L.mr)if(m.ot9>Q.cas&&!m.pr)m.X-=m.s*(m.v9??1.9)*dt*st;else if(m.ku1&&!m.pr&&omr(m))m.X-=m.s*1.9*dt*st;else if(m.ku1&&!m.pr&&kos1(m)>0)m.X-=m.s*1.9*dt*(kos1(m)===1?1:.3)*st;
 if(P.la?.t==='st'){P.vy=14;P.vx*=Math.exp(-dt*9)}
 if(P.wr){const q=P.wr,b=q.B[0],dx=b[0]-P.x,dy=b[1]-P.y,l=Math.hypot(dx,dy),v=5.2*dt;if(P.gl!==3||P.mr>0)P.wr=null;else{if(l<=v){P.x=b[0];P.y=b[1];q.B.shift();if(!q.B.length){P.wr=null;P.vx=q.d*4}}else{P.x+=dx/l*v;P.y+=dy/l*v}P.vx=P.vy=0;P.le={s:q.s,k:'c'};P.dj=0;P.at=0;P.gr=0;P.co=0;P.vy=.0001;P.rot-=q.d*dt*9;P.wj=1}}else P.wj=0;
 /* lepení */
 if(!P.wj&&P.gl===3&&!(P.l9>0)&&!P.mr&&P.le?.k==='c'&&Math.abs(K.x)>.15){const d=Math.sign(K.x),s=P.le.s,V9=L.so.filter(q=>q.le1&&q!==s&&q.Y>50);
  const ven=V9.find(q=>Math.abs((d>0?q.x-s.X:s.x-q.X))<.3&&q.y>s.y+.4),dov=V9.find(q=>Math.abs((d>0?q.x-s.X:s.x-q.X))<.3&&q.y<s.y-.4);
  if(ven&&(d>0?P.x>s.X-.1:P.x<s.x+.1)){const X=(d>0?s.X:s.x)+d*(HX+.03);P.wr={d,s:ven,B:[[X,P.y],[X,ven.y-RY-.02]]}}
  else if(dov&&(d>0?P.x+HX>dov.x-.08:P.x-HX<dov.X+.08)){const X=(d>0?dov.x:dov.X)-d*(HX+.03);P.wr={d,s:dov,B:[[X,dov.y-RY-.02],[X+d*(HX+.3),dov.y-RY-.02]]}}}
 if(!P.wj&&P.gl===3&&!(P.l9>0)&&!P.mr){let le=null;for(const s of L.so)if(s.le1&&!s.vyp){
    if(P.x>s.x-.3&&P.x<s.X+.3&&Math.abs(P.y+RY-s.y)<.14&&P.vy>-3)le={s,k:'c'};
    else if(!gr&&P.y+RY>s.y&&P.y-RY<s.Y-.05){if(Math.abs(P.x+HX-s.x)<.09&&(K.x>.15||P.le?.s===s))le??={s,k:'r'};else if(Math.abs(P.x-HX-s.X)<.09&&(K.x<-.15||P.le?.s===s))le??={s,k:'l'}}
    else if(gr&&P.y-RY<s.Y-.3){if(Math.abs(P.x+HX-s.x)<.09&&K.x>.4)le??={s,k:'r'};else if(Math.abs(P.x-HX-s.X)<.09&&K.x<-.4)le??={s,k:'l'}}}
  if(P.le&&!le&&P.le.k!=='c'&&P.y-RY>=P.le.s.Y-.12){/* přes horní hranu */P.vy=5.5;P.vx=(P.le.k==='r'?1:-1)*4.5;P.l9=.2}
  if(le){if(P.le?.k!==le.k){zvuk('splouch',.22);jis(P.x,P.y+(le.k==='c'?.5:0),8,C1.cokS,3,.09)}if(P.la?.t==='st'){P.la=null;K.p=0}
   P.dj=0;P.sk=0;P.at=0;P.sv0=0;if(le.k==='c'){if(K.y<-.75&&Math.abs(K.x)<.4){P.le=le;odl1();le=null}else{P.vy=2;const c=Math.abs(K.x)>.15?cl(K.x*1.25,-1,1)*5.2:0;P.vx+=cl(c-P.vx,-60*dt,60*dt)}}
   else{const d=le.k==='r'?1:-1,t=K.x*d>.15||K.y>.35?4.6:K.y<-.35?-5:0;P.vy=t;P.vx=K.x*d<-.5&&!gr?-d*2:d*1.2;if(P.y-RY+t*dt>=le.s.Y){P.vy=6;P.vx=d*4.6;P.l9=.22;le=null}else if(gr&&t>0)P.gr=0}}
  P.le=le}else if(!P.wj)P.le=null;if(P.le&&!P.wj)P.rot-=(P.le.k==='c'?-P.vx:P.vy*(P.le.k==='r'?1:-1))*dt/RY*1.6;
 medK(dt);for(const w of L.w1){w.k9=Math.max(0,(w.k9||0)-dt);if(w.t==='skm'){skmK(w,dt);continue}
  if(w.t==='zas'){const f=fz1(w.per,w.ph),u=f<w.on?Math.min(1,f*5):Math.max(0,1-(f-w.on)*5);w.u=u;w.tr=f>w.on-.55&&f<w.on;w.s.vyp=u<.55?1:0;if(f<dt*1.2&&Math.abs(P.x-w.x)<8)zvuk('spinac',.18)}
  else if(w.t==='sus'){const s=w.s,on=gr&&na===s;w.X??=w.x;if(w.p>0){const po9=on&&Math.abs(P.x-w.X)<.95;if(w.d<0)w.p=po9?w.p-dt:Math.max(w.p-dt,.55);else w.p-=dt;w.kl=w.d<0?0:Math.max(0,1-Math.abs(w.p-.35)*2.6);s.vyp=w.d>0&&w.p<.62?1:0;if(w.p<=0){w.d*=-1;w.kl=0;s.vyp=0}}else{const v=w.v*w.d*st*(w.d<0&&!on?1.8:1);w.X+=v*dt;if(on){P.x+=v*dt;P.nv1=v;w.pz=0}else if(w.d>0&&(w.pz=(w.pz||0)+dt)>1.1){w.pz=0;w.d=-1}if(w.d>0?w.X>=w.b:w.X<=w.a){w.X=w.d>0?w.b:w.a;w.p=w.d>0?1.9:1}}s.x=w.X-1.25;s.X=w.X+1.25;w.on=on;
    if(on||Math.abs(P.x-w.X)<1.3&&P.y<4)for(const b of w.B)if(Math.abs(P.x-b)<.55&&P.y-RY<2.75)naraz({x:b},'s')}
  else if(w.t==='pro'){const v=P.la?.h===w.h;if(v)w.dr=.7;else w.dr=Math.max(0,w.dr-dt);w.u=cl(w.u+(v?dt/w.vr:w.dr>0?0:-dt/w.kl),0,1);w.h.y=w.hy-1.15*w.u;if(w.u>.7)w.o=1;const s=w.s,Y=mix(w.Y0,w.Y,w.u*w.u*(3-2*w.u)),on=gr&&na===s;s.Y=Y;s.y=Y-.35;s.vyp=w.u<.12&&w.Y0<-1?1:0;if(on){P.y=Y+RY;if(w.u>.25)w.o=1}}
  else if(w.t==='sou'){const s=w.s,on=gr&&na===s,dr1=P.la?.t==='m1'&&P.la.w===w;
    if(w.st===2){w.c+=dt;w.h=Math.max(.3,w.h-dt*2.6);if(w.c>1.6){w.st=0;w.pe=0;w.h=.35}}
    else if(w.st===3){/* splasklé */w.c+=dt;w.h=mix(w.h,.3,Math.min(1,dt*9));if(w.c>.8)w.st=0}
    else{if(dr1){w.pe+=dt;w.h=Math.min(w.H,w.h+dt*w.H/2.3);if(w.h>=w.H)w.pr1=(w.pr1||0)+dt;if(w.pr1>1.8){w.st=2;w.c=0;w.pr1=0;P.la=null;K.p=0;zvuk('syc',.7);jis((w.x+w.X)/2,w.h,30,C1.tesK,6,.16)}}else{w.pr1=Math.max(0,(w.pr1||0)-dt);w.h=Math.max(.35,w.h-dt*w.H/11)}}
    s.Y=w.y0+w.h;s.y=s.Y-.3;if(on)P.y=s.Y+RY}
  else if(w.t==='mis'){if(w.on){w.f+=dt*st;w.u+=dt/2.7*st;w.wx=mix(w.x+1.2,w.X-1.2,.5-.5*Math.cos(w.f*2.2));if(w.u>1.75){w.on=0;w.u=0;w.ma=T;zvuk('splouch',.7);jis((w.x+w.X)/2,.4,40,C1.med,8,.18);rad(ntx(['Přešlehala se na máslo. Zkus to znovu a vypni dřív.','Over-whipped into butter. Try again and stop sooner.']),3.5)}}else w.u=Math.max(0,Math.min(1.15,w.u)-dt/5.6);w.s.vyp=w.u<.32?1:0;w.wy=mix(w.wy??7,w.on?.9:7,Math.min(1,dt*(w.on?5:4)))}
  else if(w.t==='zel'){w.s.vyp=1;if(w.pn){const q=w.pn;q.t+=dt;const u=q.t/.17;if(P.pz1!==w||P.mr>0){w.pn=null;continue}q.q=q.s*Math.sin(Math.min(1,u)*Math.PI*.5)*(u>.72?(1-u)/.28:1);const Y=zelY(w,P.x);P.vy=0;P.vx*=Math.exp(-dt*7);P.y=Y+RY-.6*Math.max(0,q.q);P.gr=0;P.co=0;if(u>=1){P.y=Y+.02+RY;P.vy=K.j?Math.max(q.n,vyb().j):q.n;w.kd=T;w.pn=null;P.pz1=null;zvuk('splouch',.3)}}}
  else if(w.t==='pum'){const on=gr&&na===w.s;w.q=mix(w.q,on?1:0,Math.min(1,dt*(on?18:5)));w.s.Y=w.Y-.34*w.q;w.s.y=w.s.Y-.3;if(on){P.y=w.s.Y+RY;if(!w.on9){w.z=2.6;zvuk('splouch',.45);cink({1:523,2:784,4:659}[w.t0=w.typ],.04,.3)}}w.on9=on;w.z=Math.max(0,w.z-dt)}
  else if(w.t==='fst'){const p=fz1(w.per*2,w.ph)<w.per?1:2;if(w.f.t!==p){w.f.t=p;if(Math.abs(P.x-w.x)<9)cink(p===1?523:784,.03,.3)}}
  else if(w.t==='lin'){w.c=(w.c||0)+w.v*dt*st;const on=gr&&P.x>w.x&&P.x<w.X&&P.y<1.2;if(on&&!P.kb1){P.x+=w.v*.55*dt*st;P.nv1=w.v*.55*st}for(const b of w.K)b.x+=w.v*dt*st;while(w.K.length&&w.K[0].x>w.X+1.4)w.K.shift();if(!w.K.length||w.K.at(-1).x>w.x+.4+w.v*w.per)w.K.push({x:w.x+.4,n:0});
    if(krabK(w,dt)){}const b=w.K.find(b=>b.in);if(b&&P.vy>4){b.in=0;P.kb1=null;b.ven=.6;b.sq=1;P.vx=K.x*vyb().v*.5+w.v*.6;P.y+=.3;jis(b.x,1.3,12,C1.pap,5);zvuk('svih',.4)}else if(b){P.x=b.x;P.y=.12+RY;P.vx=0;P.vy=0;P.gr=1;P.co=.1;P.kb1=w;P.bu=P.bu>0?P.bu:0;if(b.x>w.X-.9){b.in=0;b.vi=1;P.kb1=null;pad(C1.pap,'str');return}}}
  else if(w.t==='skl'){if(w.st===1){w.a+=dt*6;if(w.a>=1){w.a=1;if(w.nn>=w.n){w.st=2;w.o=1;huCink([67,72,76]);rad(ntx(['Vosy jsou ve sklenici!','The wasps are in the jar!']),2.4)}else{w.st=3;w.c=0;if(w.ha)rad(w.ha,3)}}}else if(w.st===3){w.c+=dt;if(w.c>.7)w.a-=dt*3;if(w.a<=0){w.a=0;w.st=0}}else if(w.st===2)w.u=Math.min(1,w.u+dt*.55);w.b.vyp=w.u>.5?1:0;
    /* víka zavřené sklenice */if(w.a>.6&&w.u<.35)for(const x of[w.x,w.X])if(Math.abs(P.x-x)<.5&&P.y<3.3){P.x=x+(P.x<x?-.52:.52);P.vx=0}}}}
/* ---- po pohybu ---- */
function svet1b(dt,V){const st=Q.cas9>0?0:1;if(P.gr&&!P.le)P.od1=0;
 for(const w of L.w1){
  if(w.t==='hrn'){if(P.x>w.x+.1&&P.x<w.X-.1&&P.y-RY<w.y-.35){if(P.gl!==3||P.gt<19.5){if(P.gl!==3){zvuk('splouch',.6);jis(P.x,w.y,30,C1.cokS,7,.15)}P.gl=3;P.g0=3;P.gt=P.gm=20}P.vx*=Math.exp(-dt*3)}}
  else if(w.t==='pum'){if(w.z>.05&&w.z<2.5&&Math.abs(P.x-w.x-1.32)<.6&&P.y-RY<w.y+2.2&&P.y>w.y&&P.gl!==w.typ){P.gl=w.typ;P.g0=undefined;jis(P.x,P.y,26,hx(POL1[w.typ].zl),6,.13);zvuk('splouch',.4)}}
  else if(w.t==='mle'){w.on9=(!w.fa||B&&B.hp>0&&B.st!=='cek'&&FAZ()>=w.fa)&&(!w.per||fz1(w.per,w.ph)<w.on);if(w.on9&&Math.abs(P.x-w.x)<.72&&P.y<w.y+.3&&P.y>w.d-.5)sml1(1)}
  else if(w.t==='med'){if(P.gr&&P.x>w.x&&P.x<w.X&&P.y-RY<.12&&!P.mr){P.me1=(P.me1||0)+dt;P.me9=Q.cas;P.vx=cl(P.vx,-1.3,1.3);if(P.me1>1.7){P.me1=0;pad(C1.rud,'mar');return}}else if(!(P.x>w.x-1&&P.x<w.X+1))P.me1=0}
  else if(w.t==='zel')zelK(w,dt);
  else if(w.t==='lin'){P.kb1=P.kb1===w?null:P.kb1;const b=w.K.find(b=>b.in||b.na);if(b)P.kb1=w;
     else{for(const k of w.K){k.ven=Math.max(0,(k.ven||0)-dt);if(krabN(w,k)){k.na={t:0,x:P.x,y:P.y};P.kb1=w;P.la=null;P.sk=0;P.dj=0;sum(420,1.6,.14,.12,900);break}}}
     if(!w.K.some(k=>k.in||k.na)&&P.gr&&P.y<1.3)for(const[a,B9]of w.T)if(P.x>a&&P.x<B9&&!(P.im>0)){w.ran={x:P.x,t:T};zvuk('rana',.7);pad(C1.papT,'str');return}
     if(!w.K.some(k=>k.in||k.na))for(const[a,B9]of w.T)if(P.x>a&&P.x<B9&&P.y>=1.3&&P.y<6&&!(P.im>0)){w.ran={x:P.x,t:T};pad(C1.papT,'str');return}}
  else if(w.t==='srs'){w.f+=dt*st;if(w.st){const q=w.w;const k=T-(w.t1||0);w.X=mix(w.X,w.mx,Math.min(1,dt*4));w.y9=mix(w.y9??w.Y,.5,Math.min(1,dt*3.4));w.Y=w.y9+q.u*q.u*11+Math.sin(T*30)*.03*Math.max(.25,1-k*.4);if(!w.pl&&w.y9<.75){w.pl=1;zvuk('splouch',.4);jis(w.X,.35,16,hx(MD.zl),4,.12)}w.zl=0;continue}w.y9=undefined;w.pl=0;
     const d=Math.hypot(P.x-w.X,P.y-w.Y),zene=P.gl===1&&d<(w.zl?26:w.dos);if(st){const tx=zene?P.x:w.x+Math.sin(w.f*1.1)*.7,ty=zene?P.y+Math.sin(w.f*5)*.3:w.y+Math.sin(w.f*2.3)*.35;let dx=tx-w.X,dy=ty-w.Y;const sk=L.w1.find(q=>q.t==='skl'&&q.u<.4&&(w.X<q.x-.2?tx>q.x:w.X>q.X+.2?tx<q.X:tx<q.x||tx>q.X||1)&&w.X>q.x-5&&w.X<q.X+5);if(sk&&Math.abs(dx)>1.2){const v=w.X>sk.x-.6&&w.X<sk.X+.6;if(w.Y>3.0||v)dy=(w.y<2.6?w.y:1.7)-w.Y+Math.sin(w.f*4)*.2;if(!v&&w.Y>2.9)dx*=.15}
       if(sk&&sk.a>.6)for(const x of[sk.x,sk.X])if(Math.abs(w.X-x)<.5)dx=(w.X-x)*9;const l=Math.hypot(dx,dy)||1,v=(zene?4.7:3.4)*pomal(w.X),q=Math.min(l*4,v);w.X+=dx/l*q*dt;w.Y=Math.max(.8,w.Y+dy/l*q*dt)}w.zl=zene;if(zene&&!w.z0)sum(1500,3,.1,.08,900);w.z0=zene;if(Math.hypot(P.x-w.X,P.y-w.Y)<.86)naraz({Y:w.Y},'n')}
  else if(w.t==='sou'){if(P.gr&&P.na===w.s&&!w.na9&&(Q.vd1||0)>15&&w.st===0&&w.h>.8){w.st=3;w.c=0;zvuk('syc',.5);jis(P.x,w.y0+w.h,26,C1.tes,6,.14);rad(ntx(['Souflé splasklo. Dopadni zlehka.','The soufflé sank. Land gently.']),2.6)}w.na9=P.gr&&P.na===w.s;if(w.na9&&w.h>w.H*.5)w.o=1}
  else if(w.t==='mis'){if(P.x>w.x&&P.x<w.X){if(w.on&&Math.abs(P.x-w.wx)<1.25)naraz(w,'m');if(P.gr&&P.na===w.s)w.po=1;if(P.y<-1.1){pad(C1.sme,'pad');return}}if(w.po&&P.x>w.X&&P.gr)w.o=1}
  else if(w.t==='met'){const f=fz1(w.per,w.ph),d=f<w.dn;w.tr=!d&&f>w.per-.45;w.Y=mix(w.Y,w.y+(d?1.25:6),Math.min(1,dt*(d?13:7)));if(d&&f<dt*1.3&&Math.abs(P.x-w.x)<9)zvuk('telo',.35);if(Math.abs(P.x-w.x)<.98&&P.y>w.Y-1.75&&P.y<w.Y+9)naraz(w,'m')}
  else if(w.t==='uz'){if(P.x>w.x&&P.x<w.X&&(P.le||w.za&&P.gr&&P.x>w.za))w.o=1}}
 Q.vd1=P.gr?0:Math.max(0,-P.vy)}
/* ---- kreslení ---- */
function kres1(vi){const cy=cam.y;rek3();rek4();
 for(const m of L.mr)if(m.ku1&&!m.pr&&omr(m)&&vi(m.X))for(let i=0;i<4;i++){const a=T*5+i*TAU/4;zar(m.X+Math.cos(a)*.5,(m.h||0)+1.15,Math.sin(a)*.4,.22,C.zl,1)}
 for(const m of L.mr)if(m.ku1&&!m.nk&&!m.pr&&!(m.ot9>Q.cas)&&vi(m.X)){/* jediná kostka: nese ji před sebou a hřbet má volný, nebo ji drží oběma nožkama nad hřbetem */const p=fz1(3.5,m.x*.53),e=q=>q*q*(3-2*q),u=p<1.15?1:p<1.5?1-e((p-1.15)/.35):p>3.05?e((p-3.05)/.45):0,d=m.s>0?1:-1,h=m.h||0,x=m.X+d*mix(.98,.02,u),y=h+mix(.1,1.06,u)+Math.sin(u*Math.PI)*.22+Math.abs(Math.sin(T*14))*.03;
  dr('kos1',M(mT(x,y,0),mZ(-d*(1-u)*.12),mS(.8)),BI,.1);for(const z of[.24,-.24])lanko([[m.X+d*.12,h+.45,z*.6],[mix(m.X+d*.45,m.X+d*.42,u),h+mix(.62,.85,u),z],[x-d*(u>.5?-.26:.24),y+.16,z]],C.lek,.03);if(u>.95)zar(x,y+.3,.4,.8,C.bi,.25)}
 for(const w of L.w1){const c=(w.x+(w.X??w.x))/2,s=((w.X??w.x)-w.x)/2;if(Math.abs(c-cam.x)>15+Math.abs(s)&&!w.zv)continue;
  if(w.t==='stp')for(let x=w.x;x<w.X-.05;x+=1.2)for(let j=0;j<4;j++){const q=Math.min(1.2,w.X-x);if(vi(x))dr(j?'opl1':'opr1',M(mT(x+q/2,w.y+j*.9,-.7),mS(q,j?.9:1,.9)),j?[.72-j*.16,.72-j*.16,.74-j*.16]:BI)}
  else if(w.t==='stn'){const n=Math.round((w.Y-w.y)/1.1),h=(w.Y-w.y)/n;for(let j=0;j<n;j++)dr('opl1',M(mT(c,w.y+j*h,0),mS(s*2,h,1)))}
  else if(w.t==='hrn'){dr('hrn1',M(mT(c,w.y-1.36,.1),mS(s*.96,1.08,1.5)));dr('hla1',M(mT(c,w.y-.32+Math.sin(T*2)*.02,.1),mS(s*.92,1,1.42)));for(let i=0;i<4;i++){const u=(T*.7+i*.27)%1;dr('bub1',M(mT(c+Math.sin(i*2.4)*s*.6,w.y-.3,.1+Math.cos(i*3.1)*.7),mS(.13*Math.sin(u*Math.PI)+.01)))}for(let i=0;i<3;i++)zar(c+(i-1)*.8+Math.sin(T+i)*.2,w.y+.3+((T*.5+i*.33)%1)*1.6,.2,.6,C1.oplS,.12*(1-((T*.5+i*.33)%1)))}
  else if(w.t==='mle'){if(!w.fa||B&&B.hp>0&&B.st!=='cek'&&FAZ()>=w.fa){const sz=SIFZ(w);dr('sif1',M(mT(sz[0],sz[1],1.75),mS(.8)),BI);dr('sif1p',M(mT(sz[0],sz[1]+.5,2.15),mS(.8),mZ((w.nb||0)*-.7)),BI);if(w.nb>.1)zar(w.x,w.y+1.6,.4,1.2,SOD,.25*w.nb)}}
  else if(w.t==='med'){dr('med1',M(mT(c,.05,0),mS(s*2,.5,1)),[.34,.012,.05],.03);for(let i=0;i<(w.X-w.x)/1.5;i++){const x=w.x+.8+i*1.5+Math.sin(i*7)*.5;if(vi(x)&&x<w.X-.5)dr('mal1',M(mT(x,.02+Math.sin(T*.9+i)*.02,1.5*Math.sin(i*2.7)+.6),mY(i*1.3),mZ(.5*Math.sin(i*5)),mS(.75+.25*Math.sin(i*3))))}for(let i=0;i<w.X-w.x;i+=1.7)if(vi(w.x+i))zar(w.x+i+.6,.14,Math.sin(i*3)*1.2+.6,.3,C.malS,.4+.25*Math.sin(T*2+i))}
  else if(w.t==='tyc')0;
  else if(w.t==='zas'){dr('skr1',mT(w.x,w.y,0));if(w.u>.03)dr('zas1',M(mT(w.x+(w.tr?Math.sin(T*50)*.05:0),w.y,-3+w.u*3)),BI,0);if(w.tr)zar(w.x,w.y,1.4,1.4,C.cer,.35)}
  else if(w.t==='zel'||w.t==='kap')0;
  else if(w.t==='pro'){const h=w.h,Y=w.s.Y,x=(w.x+w.X)/2,r=(w.X-w.x)/2;if(w.u>.05)zar(h.x,h.y,.4,1,C.zl,.5*w.u)}
  else if(w.t==='sou'){const g=P.la?.w===w;dr('mad1',mT(w.hx,w.hy-(g?.2:0),0),BI,0);zar(w.hx,w.hy,.3,1.1,C.cer,.35)}
  else if(w.t==='fzv'){const q=Math.sin((T-(w.cin||-9))*18)*Math.max(0,1-(T-(w.cin||-9)))*.6;dr('zvo1',M(mT(w.X,w.Y+.5,0),mZ(q),mT(0,-.5,0),mS(1.15)),BI,0);dr('seg',M(mT(w.X,w.Y+.6,0),mS(.03,9,.03)),C.zl);lanko([[w.X,8.2,0],[w.x,8.2,-.2],[w.x,6,-.2]],C.zl,.03);zar(w.X,w.Y,.4,1.1,KB[w.f.t],.55)}
  else if(w.t==='fst')0;
  else if(w.t==='skl'){const y=w.u*w.u*11,r=1.72;const m=M(mT(c,1.62+y,0),mS(s,r,r));for(const[x,d]of[[w.x,-1],[w.X,1]]){dr('vis1',M(mT(x,1.62+y,0),mT(0,r,0),mZ(d*(1-w.a)*-1.9),mT(0,-r,0),mS(r*.98)))}if(w.st===0||w.st===3){const q=Math.sin((T-(w.cin||-9))*18)*Math.max(0,1-(T-(w.cin||-9)))*.6;dr('zvo1',M(mT(w.zx,w.Y+.5,0),mZ(q),mT(0,-.5,0),mS(1.3)),BI,.05);dr('seg',M(mT(w.zx,w.Y+.6,0),mS(.03,9,.03)),C.zl);zar(w.zx,w.Y+.1,.5,1,C.zl,.5+.2*Math.sin(T*4))}if(y>0)dr('seg',M(mT(c,3.3+y,0),mS(.05,12,.05)),C.zl)}
  else if(w.t==='srs'){const m=M(mT(w.X,w.Y,0),mY(P.x>w.X?Math.PI:0),mS(1.1));dr('srs1',m,w.zl?[1.25,1,1]:BI,w.zl?.15:0);for(const q of[1,-1])dr('kri',M(m,mT(0,.25,q*.18),mX(q*(.6+Math.sin(T*55+w.x)*.5)),mS(1.2)),BI,.2,.7);if(w.zl)zar(w.X,w.Y,.3,1.2,C.cer,.4)}
  else if(w.t==='mis')dr('met1',M(mT(w.on?w.wx:mix(w.wx,c,.02),w.wy??7,0),mY(w.on?T*20:T*.4),mS(1.15)));
  else if(w.t==='met'){dr('met1',M(mT(w.x+(w.tr?Math.sin(T*50)*.07:0),w.Y,0),mY(w.Y<w.y+3?T*17:T*2),mS(1.05)));if(w.Y>w.y+3)zar(w.x,w.y+.08,.6,1.3,C.cer,w.tr?.65:.25)}
  else if(w.t==='lin'){for(let x=w.x+((w.c||0)%1);x<w.X;x+=1)if(vi(x))dr('seg',M(mT(x,.02,2.5),mX(-Math.PI/2),mS(.05,4.6,.02)),C.lin,.5);
     for(const[a,b]of w.T){for(let x=a;x<b-.01;x+=2)dr('tun1',M(mT(x+Math.min(2,b-x)/2,4.7,0),mS(Math.min(2,b-x)/2,1,1)));for(let x=a+1.1;x<b-.2;x+=2.1){const k=w.K.find(k=>Math.abs(k.x-x)<1.5),r=w.ran&&T-w.ran.t<.35&&Math.abs(w.ran.x-x)<1.2;const y=r?.5:k?1.22+Math.abs(k.x-x)*.9:3.1+Math.sin(T*3+x)*.12;if(vi(x))dr('lis1',mT(x,y,0))}for(const x of[a,b])zar(x,3.4,1,1,C.cer,.5)}
     for(const b of w.K){b.za=b.x>w.X-.4;if(vi(b.x))krab3(b,w)}if(vi(w.X-1))dr('bal1',mT(w.X-.4,0,0))}

  if(w.t==='sus'){const X=w.X??w.x,b=w.kl||0,m=M(mT(X,0,0),mY(w.d>0?0:Math.PI));dr('mra0',M(m,mS(1.45)));for(let i=0;i<6;i++)dr('noha',M(m,mS(1.45),mT(-.25+(i%3)*.27,.32,i<3?.16:-.16),mX(i<3?-.55:.55),mZ(Math.sin(T*13+i*2.1)*(w.p>0?0:.4))));dr('sus1',M(mT(X,w.s.Y,0),mZ(-b*1.3+(w.p>.62&&w.d>0?Math.sin(T*45)*.06:0))));for(const x of w.B)if(vi(x)){dr('tyc1',M(mT(x,1.75,-1.1),mX(Math.PI/2)),BI);dr('seg',M(mT(x,1.8,-.2),mS(.05,9,.05)),C.zl);zar(x,1.8,.8,.8,C.cer,.4)}}}}
/* ---- boss: Metla. Zasáhnout jde, jen když se jí dráty slepí v karamelu, nebo shora ze stropu, když se roztočí ---- */
const kap1=()=>L.w1.some(w=>w.t==='kap'&&B.x>w.x-.5&&B.x<w.X+.5);
/* ===== MED: zavařovací sklenice, ponoření, obal, vlákna a stopy. Maluje se ve dvou vrstvách, za yoyem a před ním, aby bylo opravdu uvnitř ===== */
const elp1=(x,y,rx,rz,z0=0)=>{const a=bodP(x,y,z0-rz),b=bodP(x,y,z0+rz),l=bodP(x-rx,y,z0),r=bodP(x+rx,y,z0);return{x:(l.x+r.x)/2,y:(a.y+b.y)/2,rx:(r.x-l.x)/2,ry:Math.max(1,(b.y-a.y)/2)}},
 lg1=(x,y,X,Y,...S)=>{const q=g.createLinearGradient(x,y,X,Y);S.forEach(([t,c])=>q.addColorStop(t,c));return q},rg1=(x,y,r,X,Y,R,...S)=>{const q=g.createRadialGradient(x,y,r,X,Y,R);S.forEach(([t,c])=>q.addColorStop(t,c));return q},
 /* sklenice medu: [x, šířka, výška, zavřená] */
 skm=(x,o={})=>{const W9=o.w||3.6,h=o.h||2.5,y=o.y||0,lv=o.lv||h*.7,q={x,X:x+W9,h,y,lv:y+lv,st:o.z===0?2:0,z:o.z===0?0:1,ot:0,lx:x+W9/2,ly:y+h,la:0,vl:0};const S=(a,b,c,d,z={})=>{const s={x:a,X:b,y:c,Y:d,w:1,dy:1,kom:1,vyp:0,le1:1,...z};L.so.push(s);return s};q.a=S(x,x+.24,y-.5,y+h);q.b=S(x+W9-.24,x+W9,y-.5,y+h);q.v=S(x-.12,x+W9+.12,y+h,y+h+.5,{le1:0});q.kr=dyn({k:'vic',x:x-2.9,X:x-.5,Y:y+.42,t9:.4});return w1('skm',q)},
 rskm=w=>{w.st=w.z?0:2;w.ot=0;w.v.vyp=w.z?0:1;w.kr.vyp=1;w.lx=(w.x+w.X)/2;w.ly=w.y+w.h;w.la=0;w.ku=0;w.t=w.t;w.c=0;w.vln=0};
const MD={sv:'#ffe9a6',zl:'#ffc23d',st:'#f39a12',tm:'#b95f06',hn:'#7a3603'},
 POL1={3:MD,1:{sv:'#ffd9a0',zl:'#f49a35',st:'#d9701a',tm:'#8f3d08',hn:'#5a2304'},2:{sv:'#e6fff7',zl:'#7df0d4',st:'#35cfae',tm:'#118a74',hn:'#07564a'},4:{sv:'#ffd0dc',zl:'#ff6f94',st:'#e0244f',tm:'#8a0a30',hn:'#4a0419'}};
/* logika sklenice, před pohybem */
function skmK(w,dt){const c=(w.x+w.X)/2;w.vln=Math.max(0,(w.vln||0)-dt*.8);
 if(w.st===0){if(P.la?.t==='vk'&&P.la.w===w){const d=Math.abs(P.x-c);w.d9??=d;if(d>w.d9){const p=(d-w.d9)/3.4;w.ot=Math.min(1,w.ot+p);w.sp=1;w.d9=d;w.zk=(w.zk||0)-dt;if(w.zk<=0){w.zk=.16;sum(300+w.ot*260,2,.07,.12,500)}}else w.d9=Math.max(d,w.d9-dt*.5);
   if(w.ot>=1){w.st=1;w.c=0;P.la=null;K.p=0;w.v.vyp=1;w.sm=P.x<c?-1:1;w.kr.x=w.sm<0?w.x-2.9:w.X+.5;w.kr.X=w.kr.x+2.4;Q.vl=.35;zvuk('sklo',.9);zvuk('rana',.5);huCink([72,76,79,84]);for(let i=0;i<4;i++)jis(w.x+(i+.5)*(w.X-w.x)/4,w.y+w.h+.3,12,i%2?C.zl:hx(MD.sv),8,.12);P.vx=w.sm*5;w.vln=1}}else{w.d9=undefined;w.sp=0}}
 else if(w.st===1){w.c+=dt;const u=Math.min(1,w.c/.85),X=(w.kr.x+w.kr.X)/2;w.lx=mix(c,X,u);w.ly=mix(w.y+w.h,w.y,u)+Math.sin(u*Math.PI)*2.6;w.la=w.sm*u*TAU;if(u>=1){w.st=2;w.la=0;w.kr.vyp=0;w.ku=1;zvuk('telo',.6);jis(X,w.y+.2,14,C.zl,5,.1)}}
 if(w.ku>0)w.ku=Math.max(0,w.ku-dt*1.4);
 /* v medu: hustý, táhne se, ven se leze po skle */
 const v=w.st===2&&P.x>w.x+.3&&P.x<w.X-.3&&P.y-RY<w.lv-.12;if(v&&!P.mr){if(!w.in){w.in=1;w.vln=1;zvuk('splouch',.55);jis(P.x,w.lv,22,hx(MD.zl),5,.13)}P.gl=3;P.g0=3;P.gt=P.gm=20;P.vx*=Math.exp(-dt*6);if(!P.le)P.vy=cl(P.vy,-2.1,6.4);P.sk=0;P.dj=2;P.md1=.25}else w.in=0}
/* vlákna medu mezi yoyem a místem, kterého se právě pustilo, a stopa */
function medK(dt){P.md1=Math.max(0,(P.md1||0)-dt);const s=P.le?P.le.k:P.gr?'z':null,V=Q.vl1??=[],S=Q.st1??=[];for(const v of V){v.t+=dt;const l=Math.hypot(P.x-v.x,P.y-v.y);if(!v.p&&(l>v.m||P.gl!==v.g||P.mr)){v.p=.0001;v.l=l;v.X=P.x;v.Y=P.y;jis((v.x+P.x)/2,(v.y+P.y)/2,3,hx(POL1[v.g].zl),1.5,.09)}if(v.p)v.p+=dt*3.4}Q.vl1=V.filter(v=>!(v.p>1));
 for(const q of S)q.t+=dt;Q.st1=S.filter(q=>q.t<5.5).slice(-70);
 if(P.gl){if(s){const[x,y]=s==='c'?[P.x,P.y+RY]:s==='z'?[P.x,P.y-RY]:[P.x+(s==='r'?HX+.1:-HX-.1),P.y],l=S.at(-1);P.kt1=[x,y,s];if(s!=='z'&&(!l||Math.hypot(l.x-x,l.y-y)>.34||l.k!==s))/* jen na stěnách a stropě, na podlaze stopy nejsou */S.push({x,y,k:s,t:0,g:P.gl,r:.7+Math.random()*.6})}else if(P.sp1&&P.kt1){const[x,y,k]=P.kt1;for(let i=-1;i<2;i++)V.push({x:x+(k==='c'||k==='z'?i*.22:0),y:y+(k==='c'||k==='z'?0:i*.22),i,t:0,m:1.5+.5*Math.random(),g:P.gl})}}P.sp1=s}
/* ---- malování ---- */
const obrys1=(R,o={})=>{/* obal: kruh, ze kterého se dolů táhnou kapky; o.f = kolik polevy zbývá */const f=o.f??1,vx=o.vx||0,A=[],D=[[-.66,.26,.13],[-.3,.66,.12],[.06,.3,.11],[.4,.82,.13],[.74,.3,.12]];for(let i=0;i<90;i++){const a=i/90*TAU;let r=R*(1.07+.05*f+.018*Math.sin(a*3+T*1.3)+.014*Math.sin(a*5-T*1.9)),x=Math.cos(a)*r,y=Math.sin(a)*r;if(y>0){const u=x/R;let d=0;for(const[k,l,s]of D){const L9=l*(.35+.65*f)*(.75+.25*Math.sin(T*1.1+k*9));d+=L9*Math.exp(-Math.pow((u-k)/s,2))}const z=d*R*Math.min(1,y/(R*.45));y+=z;x-=vx*z*.05}A.push([x,y])}return A},
 cesta1=A=>{g.beginPath();for(let i=0;i<A.length;i++){const a=A[i],b=A[(i+1)%A.length],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];i?g.quadraticCurveTo(a[0],a[1],m[0],m[1]):g.moveTo(m[0],m[1])}g.closePath()};
function obal1(q,R){const p=POL1[P.gl]||MD,f=P.gm?cl(P.gt/P.gm,0,1):1,bl=P.gt<2.2&&Math.sin(T*16)>.2?.55:1,vx=cl(P.vx,-9,9);g.save();g.translate(q.x,q.y);
 /* krček k povrchu, na kterém drží */if(P.le){g.rotate(P.le.k==='c'?0:P.le.k==='r'?Math.PI/2:-Math.PI/2);const w=R*1.15,h=R*1.16;g.beginPath();g.moveTo(-w*1.25,-h);g.bezierCurveTo(-w*.7,-h*.96,-w*.95,-h*.45,-R*.9,-R*.1);g.lineTo(R*.9,-R*.1);g.bezierCurveTo(w*.95,-h*.45,w*.7,-h*.96,w*1.25,-h);g.closePath();g.fillStyle=lg1(0,-h,0,0,[0,rgbaC(p.st,.95)],[.6,rgbaC(p.zl,.8)],[1,rgbaC(p.zl,0)]);g.fill();g.rotate(P.le.k==='c'?0:P.le.k==='r'?-Math.PI/2:Math.PI/2)}
 const A=obrys1(R,{f,vx});g.globalAlpha=bl;
 g.shadowColor=rgbaC(p.st,.55);g.shadowBlur=R*.5;cesta1(A);g.fillStyle=rg1(-R*.15,-R*.2,R*.1,0,R*.15,R*1.5,[0,rgbaC(p.sv,.16)],[.42,rgbaC(p.zl,.34)],[.66,rgbaC(p.st,.72)],[.86,rgbaC(p.tm,.9)],[1,rgbaC(p.hn,.95)]);g.fill();g.shadowBlur=0;
 g.save();cesta1(A);g.clip();/* světlo prochází medem: teplý srpek dole vpravo */g.globalCompositeOperation='lighter';g.fillStyle=rg1(R*.34,R*.62,0,R*.34,R*.62,R*.95,[0,rgbaC(p.zl,.75)],[.5,rgbaC(p.st,.28)],[1,rgbaC(p.st,0)]);g.fillRect(-R*2,-R*2,R*4,R*4);
 g.globalCompositeOperation='source-over';g.strokeStyle=rgbaC(p.sv,.65);g.lineWidth=R*.06;g.beginPath();g.arc(0,0,R*1.0,.35,1.9);g.stroke();
 /* lesk shora */g.fillStyle=lg1(0,-R*1.05,0,-R*.1,[0,'rgba(255,255,255,.95)'],[1,'rgba(255,255,255,0)']);g.beginPath();g.ellipse(-R*.3,-R*.66,R*.5,R*.24,-.42,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.95)';g.beginPath();g.ellipse(R*.5,-R*.6,R*.1,R*.06,.6,0,TAU);g.fill();g.restore();
 /* lesk na kapkách */g.fillStyle='rgba(255,255,255,.6)';for(const[k,l]of[[-.3,.66],[.4,.82]]){const y=Math.sqrt(Math.max(0,1-k*k))*R*1.1+l*R*(.35+.65*f)*.42;g.beginPath();g.ellipse(k*R-R*.045-vx*l*R*.028,y,R*.026,R*.12,0,0,TAU);g.fill()}
 g.restore()}
function vlakno1(a,b,w,p,t=0){/* táhnoucí se vlákno: u konců široké, uprostřed tenké */const dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy)||1,n=[-dy/l,dx/l],m={x:(a.x+b.x)/2,y:(a.y+b.y)/2+Math.min(18,l*.12)},c=Math.max(.8,w*(1-t)*.16);g.beginPath();g.moveTo(a.x+n[0]*w,a.y+n[1]*w);g.quadraticCurveTo(m.x+n[0]*c,m.y+n[1]*c,b.x+n[0]*w*.8,b.y+n[1]*w*.8);g.lineTo(b.x-n[0]*w*.8,b.y-n[1]*w*.8);g.quadraticCurveTo(m.x-n[0]*c,m.y-n[1]*c,a.x-n[0]*w,a.y-n[1]*w);g.closePath();g.fillStyle=lg1(a.x,a.y,b.x,b.y,[0,rgbaC(p.st,.95)],[.5,rgbaC(p.sv,.95)],[1,rgbaC(p.st,.95)]);g.fill()}
function stopy1(){const u=bodP(P.x+1,P.y).x-bodP(P.x,P.y).x;for(const s of Q.st1||[]){const p=POL1[s.g],a=Math.min(1,(5.5-s.t)*.6)*.9,q=bodP(s.x,s.y+(s.k==='z'?.03:0),s.k==='z'?.1:.2),r=u*.26*s.r;if(q.x<-60||q.x>W+60)continue;g.save();g.translate(q.x,q.y);g.globalAlpha=a;if(s.k==='l'||s.k==='r')g.rotate(Math.PI/2);
   if(s.k!=='z'&&s.k!=='c')0;const kap=s.k==='c'?Math.min(1,s.t*.5)*r*(.5+s.r*.5):0;g.beginPath();g.ellipse(0,0,r*1.25,r*(s.k==='z'?.34:.26),0,0,TAU);g.fillStyle=lg1(0,-r*.4,0,r*.4,[0,p.sv],[.45,p.zl],[1,p.tm]);g.fill();if(kap>1){g.beginPath();g.moveTo(-r*.22,0);g.quadraticCurveTo(-r*.05,kap*.7,-r*.13,kap);g.arc(0,kap,r*.13,Math.PI,0,true);g.quadraticCurveTo(r*.05,kap*.7,r*.22,0);g.fillStyle=lg1(0,0,0,kap,[0,p.zl],[1,p.st]);g.fill()}
   g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.ellipse(-r*.35,-r*.09,r*.4,r*.05,0,0,TAU);g.fill();g.restore()}}
/* přední stěna a víčko patří před yoyo, jen když je yoyo UVNITŘ otevřené sklenice. Nad ní nebo na víčku je yoyo před sklenicí. */
const skVen=w=>P.x>w.x-.7&&P.x<w.X+.7&&(w.st!==2||P.y-RY>=w.y+w.h-.12);
/* sodovka: hladký proud z mosazného kohoutku a koruna dole */
/* ===== ŽELÉ, SOUFLÉ, SMETANA, KRABICE, VOSÍ SKLENICE, FONTÁNY: malované ve dvou vrstvách ===== */
const px1=(x,y)=>bodP(x+1,y,.1).x-bodP(x,y,.1).x,les1=(x,y,rx,ry,a=.8,ot=0)=>{g.save();g.translate(x,y);g.rotate(ot);g.fillStyle=lg1(0,-ry,0,ry,[0,`rgba(255,255,255,${a})`],[1,'rgba(255,255,255,0)']);g.beginPath();g.ellipse(0,0,rx,ry,0,0,TAU);g.fill();g.restore()},
 zlt1=(x,X)=>lg1(x,0,X,0,[0,'#5c3a12'],[.14,'#c98f35'],[.3,'#fff0bd'],[.46,'#dba243'],[.66,'#a86f22'],[.85,'#f1c874'],[1,'#5a3812']);
/* želé: žebrovaná bábovka s ovocem uvnitř. Yoyo se do ní zaboří tím hlouběji, čím tvrději dopadne, a teprve pak ho vystřelí */
const ZLP={sv:'#ffc0d2',zl:'#ff5f8e',st:'#e8194f',tm:'#8e0a34',hn:'#4a0319'},ZLU={sv:'#ffe3ea',zl:'#e79bb0',st:'#b8637c',tm:'#6d3246',hn:'#3a1824'};
/* barva: po odrazu plynule zbledne a zase se nalije */
const ZLB={},zelB=u=>{const i=Math.round(u*12);return ZLB[i]??=Object.fromEntries(Object.keys(ZLP).map(k=>{const a=hx(ZLP[k]),b=hx(ZLU[k]);return[k,'#'+a.map((v,j)=>Math.round(255*mix(v,b[j],i/12)).toString(16).padStart(2,'0')).join('')]}))};
/* Velká Metla: chromové dráty, rukojeť z černého laku se zlatem, maska s jantarovýma očima a koruna. Slepená táhne karamel, roztočená je vír */
/* kam teď: šipka nad místem, kde se dá Metla porazit */
function sipB1(){if(!B||B.hp<=0||B.st==='cek'||B.st==='kon'||!L.bs||L.bs.typ||!L.bs.tc)return;const M1=[];if(FAZ()<2&&B.kol>0&&(B.st==='honi'||B.st==='mir'||B.st==='zved'))for(const w of L.w1)if(w.t==='kap')M1.push([(w.x+w.X)/2,2.5]);
 for(const[x,y]of M1){const p=bodP(x,y+.18*Math.sin(T*5),.3),u=px1(x,y)*.42,v9=p.x<W*.06?1:p.x>W*.94?-1:0;g.save();if(v9){/* cíl je mimo obraz: šipka u kraje ukazuje, kterým směrem */g.translate(W*(v9>0?.13:.87)-v9*Math.sin(T*5)*5,H*.36);g.rotate(v9*Math.PI/2)}else g.translate(p.x,p.y);g.shadowColor='#ffcf6a';g.shadowBlur=u*.6;g.fillStyle=lg1(0,-u,0,u,[0,'#fff6d6'],[.5,'#ffcf6a'],[1,'#d98a1e']);g.strokeStyle='#4a2408';g.lineWidth=1.6;for(const k of[0,1]){g.globalAlpha=k?.5:1;g.beginPath();g.moveTo(0,u*.9-k*u*.75);g.lineTo(u*.85,-k*u*.75);g.lineTo(u*.85,-u*.42-k*u*.75);g.lineTo(0,u*.48-k*u*.75);g.lineTo(-u*.85,-u*.42-k*u*.75);g.lineTo(-u*.85,-k*u*.75);g.closePath();g.fill();g.stroke()}g.restore()}
 /* kam dopadne kulička šlehačky */for(const k of B.kul)if(!k.ba&&k.cx!==undefined){const e=elp1(k.cx,k.cy,.75,.6,.1);g.save();g.strokeStyle='#ffd0e4';g.lineWidth=3;g.shadowColor='#ff5a9c';g.shadowBlur=10;g.beginPath();g.ellipse(e.x,e.y,e.rx*(1.5-.5*Math.min(1,k.t/k.T9)),e.ry*(1.5-.5*Math.min(1,k.t/k.T9)),0,0,TAU);g.stroke();g.restore()}}
function spod1(){if(METLA3()&&B&&B.st!=='kon'&&!B.kl&&B.y>1.7){const e=elp1(B.x,.02,1.15,.75,0),a=cl(1-(B.y-1.4)/7,.12,.6);g.fillStyle=`rgba(0,0,0,${a*.7})`;g.beginPath();g.ellipse(e.x,e.y,e.rx,e.ry,0,0,TAU);g.fill()}for(const w of L.w1){const c=(w.x+(w.X??w.x))/2;if(Math.abs(c-cam.x)>17)continue;if(w.t==='skm')omot9(w);else if(w.t==='sou')para9(w);}stopy1();if(!P.mr)for(const v of Q.vl1||[]){const u=bodP(P.x+1,P.y).x-bodP(P.x,P.y).x,a=bodP(v.x,v.y,.1),p=POL1[v.g];if(v.p){const t=Math.min(1,v.p),m=bodP(mix(v.x,v.X,.5),mix(v.y,v.Y,.5),.1),e={x:mix(m.x,a.x,t),y:mix(m.y,a.y,t)};vlakno1(a,e,u*.07*(1-t*.6),p,1)}else{const b=bodP(P.x+v.i*.16,P.y,.1),l=Math.hypot(P.x-v.x,P.y-v.y);vlakno1(a,b,u*.12*(1-.6*l/v.m),p,l/v.m)}}}
function vrch1(){sipB1();krabSk();for(const w of L.w1){const c=(w.x+(w.X??w.x))/2,s=((w.X??w.x)-w.x)/2;if(Math.abs(c-cam.x)>16+s&&!(w.zx!==undefined&&Math.abs(w.zx-cam.x)<15))continue;if(w.t==='skm'||w.t==='zel')zast9(w);else if(w.t==='mis')zastM(w);else if(w.t==='skl')zastS(w)}}
/* ---- levely ---- */
const lv1=(i,n,p,r,f)=>LVS[i]={n,p,r,f};
lv1(0,['Noční cukrárna','Sweets at Night'],['Svez se na sušence přes marmeládu','Ride a biscuit across the jam'],[[2,['Vlevo jezdíš, vpravo skáčeš. Podrž Skok a vyskočíš výš.','Move on the left, jump on the right. Hold Jump to go higher.']]],()=>{
 zem(-14,14);rada(3.5,8,4);zem(14,19,1.4);bon(16.5,2.3);obl(19,22,3,1.8,1.3);zem(19,40);ck(23.4);pol(24.6,27,2.1);bon(25.8,3);pol(28.4,31.4,4.2);zlat(29.9,5.2);rytir(34,31.4,36.4);rada(25,37,4);
 prop(40,59,1);zas(43.4,.2,4.4,3.4);zas(49.4,.5,4.4,3.4,2.2);zas(55.4,.8,4.4,3.4);zas(52.6,2.9,4.4,3,.4);bon(43.4,1.4,49.4,1.7,55.4,2);zlat(52.6,4);zem(58.8,74,1.2);ck(60.4);srd(64);rec(52.6,7.4);
 zem(74,96);med(74.4,95.6);sus(75.5,75.4,92.8,2.6);rada(80,90,5,2.4);zem(96,118,1.2);ck(98);zlat(93,4.4);
 rytir(109,104,114,1.2);rada(102,113,4,2);prop(118,131,1);zas(121.2,1,4.4,3.4);zas(127.2,1,4.4,3.4,2.2);bon(121.2,2.2,127.2,2.2);zem(130.6,170);ck(132.6);rytir(139,135,143);rada(134,143,3);L.cil=149});
lv1(1,['Cukrářské váhy','The Sweet Scales'],['Zavěs se na váhy a zvedni si misku','Hang on the scales and lift the pan'],[[8,['Vyskoč a drž Provázek, zachytíš se kruhu. Ovladačem nahoru a dolů se zkrátí nebo prodlouží.','Jump and hold String to catch the ring. Push the knob up or down to shorten or lengthen it.']]],()=>{
 zem(-14,12);rada(3,8,4);prop(12,36,1);hak(16.4,5.8);hak(24,5.8);hak(31.6,5.8);bon(16.4,2.6,20.2,4.8,24,2.6,27.8,4.8,31.6,2.6);zem(36,51.6);ck(38);rytir(45.6,43,49);rada(39.6,48.6,4);
 prop(51.6,69.6,1);const A=pro1(55.6,5.8,60.2,65.8,0,{kl:4.8});bon(55.6,3.2,58.1,3,62.4,1.8);zem(68.4,87.6);zav1(70.6,0,A);ck(72.6);rada(73.2,76.6,3);
 const W=pro1(79.2,6,82.4,86.2,2.5,{kl:4,vr:1.2,Y0:.14});zem(87.6,93.6,4.9);zav1(89.4,4.9,W);bon(79.2,2.6,81.6,3.8,84.6,3.6);zlat(84.6,6);rada(89.1,92.6,3,5.8);srd(95.6);zem(93.6,107.6);ck(96);rec(66.2,5.6);sne(101.6,98.2,105.6);
 prop(107.6,139.6,1);const X=pro1(111.6,5.8,117.2,122.6,.2,{kl:4.6}),Y=pro1(126.2,6.4,130.6,136.2,.8,{kl:4.8});bon(111.6,3.2,119.6,2.4,125.6,3.8,132.6,3.8);zlat(125.6,2);zlat(132.6,4.8);zem(137.4,175.6,1.2);zav1(139.6,1.2,X,Y);ck(141.6);sne(147.6,145.6,150.2,1.2);rytir(152.6,151,154.6,1.2);rada(143.6,155.6,4,2);L.cil=164.6});
lv1(2,['Sklenice medu','The Honey Jar'],['Otevři sklenici a vyzkoušej, co umí med','Open the jar and find out what honey does'],[],()=>{
 zem(-14,12);rada(3,8,3);skm(12);zem(12,24.6);ck(16.9);bon(13.8,3.6);stn1(24,25.8,7.6);const A=uz1(23,27.6);A.za=25.8;/* kdo zeď zvládne i bez čokolády, nezůstane před bránou uvězněný */bon(23.4,3,23.4,5,24.9,8.6);zem(24.6,46);zav1(28,0,A);ck(30);sne(39,36.4,43);rada(31,39,3);
 skm(46);bon(47.8,3.6);zem(46,56);ck(50.8);prop(56,80,0);stp1(53.4,80.5,5.6);const Z=uz1(62,74);mle(62.5,3.4,1.2,0,5.4,-6);mle(72,3.4,1.2,1.7,5.4,-6);rada(57,79,8,4.3);zlat(67.3,4.5);zem(80,98);zav1(82,0,Z);ck(84);srd(86);rec(58.6,3.4);rytir(92,88.5,96);
 skm(98);zem(98,109);ck(102.8);prop(109,140,0);stp1(106.6,118,5.6);stp1(118,124,8.4);stp1(124,140.4,5.6);const Q1=uz1(125,137);mle(113.4,3.4,1.2,0,5.4,-6);mle(130.6,3.4,1.2,1.7,5.4,-6);rada(109,117,3,4.3);bon(119.4,7.15,122.6,7.15);zlat(121,7.2);rada(126,138,5,4.3);zlat(134.6,4.4);zem(140,190);zav1(142,0,Q1);ck(144);rada(145,151,3);sne(151.5,149.6,153.4);rytir(155.6,154,157.4);L.cil=161});
lv1(3,['Želé postel','Jelly Bed'],['Najdi, odkud se dopadá nejtvrději','Find where you land the hardest'],[],()=>{
 zem(-14,34);rada(3,8,3);const a=zel1(13);zas(18.6,2.1,4.2,3);zas(23.4,4.2,4.2,3,2.1);bon(18.6,3.6,23.4,6);const b=zel1(28.6);for(let i=0;i<4;i++)bon(29+i*.5,3+i*1.7);zem(32.8,52,7);ck(35);rada(37,46,4,7.8);zem9(43,39,49,7);zlat(28.6,9.6);
 zem(52,58,0);prop(58,82,2);const c=zel1(63,-1);bon(63,3,65,4.2,67,4.8);pol(65.6,71.6,3);zlat(69.4,5.8);const d=zel1(76.4,-1);bon(74.6,6,76.4,3,79,5.6);zem(80.4,104,4);ck(83);srd(86);rec(78.6,7);zem9(94,89,100,4);rada(88,100,4,4.8);ck(53.6);
 zem(104,116,0);pol(106,108.8,2.4);zas(112,4.4,4.2,3);const e=zel1(119,-.6);prop(116,126,2);bon(112,5.8,119,3,121,6);zlat(119,7.8);zem(124.4,170,5);ck(127);rada(128,136,4,5.8);rytir(133,129.6,138,5);L.cil=146});
lv1(4,['Na přeskáčku','Criss-Cross'],['Poleva musí ladit s tím, na co dopadneš','Match your glaze to what you land on'],[],()=>{
 zem(-14,18);pum(4,4);pum(7.6,1);pum(11.2,2);bon(4,3.2,7.6,3.2,11.2,3.2);jez(18,25,2);obl(18.6,24.4,4,.9,1);zem(25,40);ck(26.2);pum(28.6,2);pum(32.2,1);pum(35.8,4);bon(30.4,.9,34,.9);jez(40,47,1);obl(40.6,46.4,4,.9,1);zem(47,60);ck(48.6);srd(50.4);rec(87,5);
 font(57,1);prop(60,92,0);jez(60.4,63.6,1);fst(66,99);L.w1.at(-1).ph=99;jez(67.4,71,2);font(73.4,1);jez(74.8,78.4,1);fst(81,99);L.w1.at(-1).ph=99;jez(82.4,86,2);jez(88,92,2);for(const x of[62,69.2,76.6,84.2])bon(x,1);for(const x of[65,73,81])bon(x,3);zlat(73.4,4);zem(92,108);ck(93.6);zem9(100,96,105);rada(95,104,4);
 fst(107,3);prop(108,146,0);jez(108.2,112,1);fst(114.4,3,1.5);jez(116,119.8,2);mle(122.3,3.2,1.4,0,8,-6);jez(123.6,127.4,2);fst(129.6,3);jez(131.2,135,1);mle(137.4,3.2,1.4,1.5,8,-6);jez(138.6,142.6,1);for(const x of[110,118,125.5,133,140.6])bon(x,1);zlat(129.6,4);zlat(114.4,4);zem(145,190);ck(147);sne(151.6,149.8,153);zem9(156,154,158);rada(148,158,4);L.cil=164});
lv1(5,['Balicí linka','The Packing Line'],['Projeď pod lisem v krabici','Ride through the press in a box'],[],()=>{
 zem(-14,60);rada(3,8,3);ck(9);const A=lin(12,44,[[19,38]]);bon(16,1.8,42,3,44,3);zlat(28.5,1.3);rada(21,36,4,1.3);zav1(47,0,A);ck(49);rytir(54,51,58);rada(51,57,3);
 zem(60,118);ck(62);srd(64);rec(135.2,5.6);const B9=lin(70,113,[[77,87],[97,107]],{v:3.4,per:3});rada(79,86,3,1.3);zlat(91.7,3.8);pol(90.2,93.2,2.1);rada(98.5,105,3,1.3);zav1(116,0,B9);
 zem(118,130);ck(120);prop(130,144,0);zas(133,.3,4.2,3);zas(137.4,.9,4.2,3,2.1);zas(141.4,.6,4.2,3);zlat(137.4,3.9);bon(133,1.4,141.6,1.6);zem(143.6,190);ck(145.6);zem9(152,149,155);sne(157.6,155.6,161);rada(149,160,4);L.cil=168});
lv1(6,['Vosí hlídka','Wasp Patrol'],['Nalákej vosy do sklenice','Lure the wasps into the jar'],[],()=>{
 zem(-14,60);rada(3,8,3);font(13,1);bon(13,1);const A=skl(24,32.6,19.6,2);srs(38,1.5,12);srs(40.4,2.4,12);rada(25.4,31.2,3,.9);zav1(36.6-1,0,A);mle(7.4,0,1);ck(9.6);zlat(28.3,2.6);rada(39,45,3);
 ck(48);zem9(54,51,57);font(59,1);jez(60,72,1);obl(61.4,70.6,4,.9,1.2);srs(85,3.2,9);zem(72,100);mle(74,2.8,1.5,0);ck(78);srd(80);rec(69.4,5);vos(90,1.4);pol(92,95,2.6);pol(96.4,99,4.8);zlat(97.7,5.8);vos(94,5);
 zem(100,146);ck(101.6);mle(103.4,0,1);font(107,1);bon(107,1);const B9=skl(115,124,111.4,2);srs(130,1.5,13);srs(131.4,2.5,13);zlat(120,2.7);rada(117,123,3,.9);zav1(127.6,0,B9);ck(136);rada(130,140,4);zem(146,190);sne(145,143,146.6);rytir(149.6,147.4,151.6);L.cil=158});
lv1(7,['Souflé','The Soufflé'],['Upeč si schod, který unese yoyo','Bake a step that holds a yo-yo'],[],()=>{
 zem(-14,17,0);rada(3,8,3);ck(10);zem(17,20.6,-.6);const A=sou(17.2,3.2,19.6,4.9,3.9,{y:-.4});bon(18.8,2,18.8,3.4,18.8,5);zem(20.6,38,6);zav1(23,6,A);ck(25);rada(26,34,4,6.8);sne(31,28,36,6);
 zem(38,46,0);ck(39.4);prop(46,58,1);const B9=sou(51,4,46.6,3.4,4.2,{y:-3});bon(53,2.8,56,3.8);zem(58,84,2.4);zav1(63,2.4,B9);ck(68);srd(70);rec(94,5.6);zem9(77,72.6,80.6,2.4);zlat(56.4,4.6);rada(70,80,3,3.6);
 zem(84,92,0);ck(85.4);prop(92,122,1);const D9=sou(95,3.4,98.2,4,4.6,{y:-1});const E9=sou(103.4,3.4,105.6,6.2,5.6,{y:1.6});zlat(105,9.6);zas(112.4,5.6,5,4.1);zas(117,4.6,5,4.1,2.4);bon(96.7,4.4,105,8,112.6,7.6,117,6.6);zem(120.4,170,4);zav1(122,4,D9,E9);zlat(97,6.2);ck(124);rytir(132,128,137,4);rada(127,137,4,4.8);L.cil=146});
lv1(8,['Šlehárna','The Whisk Room'],['Vyšlehej si cestu a včas přestaň','Whip yourself a path and stop in time'],[],()=>{
 zem(-14,12);rada(2,5,2);const A=mis(12,25,7.4);rada(14,23,4,.9);zem(25,56);zav1(27,0,A);ck(29);met1(36,3.2,1.6);met1(41,3.2,1.6,1.4);rada(33.5,43.6,4);pol(46,49,2.6);pol(50.4,53.4,4.8);zlat(51.9,5.8);zem9(47,45,49.2);
 ck(55);zem(56,60);const B9=mis(60,75,56.8);zlat(67.5,4);rada(62,73,4,.9);zem(75,101);zav1(77,0,B9);ck(79);srd(81);rec(89.7,5);met1(87.4,3,1.5);met1(92,3,1.5,1.2);rada(86,97,4);
 ck(98.4);const C9=mis(101,113,97.4,3.2);zem(113,119);ck(114);const D9=mis(119,132,115.8);rada(103,111,3,.9);rada(121,130,3,.9);zlat(125.5,4);zem(132,190);zav1(134,0,C9,D9);ck(136);sne(141,139,143);rytir(146,144,148.4);rada(139,149,4);L.cil=156});
lv1(9,['Velká Metla','The Grand Whisk'],['Poraz vládkyni cukrárny a získej její dort','Beat the ruler of the shop and win her cake'],[],()=>{
 zem(-14,30);rada(3,8,4);zem9(14,12.4,17.6);met1(22,3,1.6);bon(22,1);zlat(26.4,1);const A=0;mis(30,41,26.4,2.8);zlat(35.5,4);zem(41,61);ck(43);rada(45,53,4);srd(52);rec(22,5.6);ck(55);
 zem(61,130);kup(71,75.4);L.bs={a:59,b:87.4,mx:110,tc:1};schod(94);rada(92,102,5);L.cil=110});
/* ---- ukázky: jen co věc dělá, ne kde je v levelu potřeba ---- */
const uk1=(i,o)=>UK[i]={...UK[i],...o};
uk1(0,{n:['Mravenec Kostka','Cube the Ant'],kr:[
 {d:'ok',t:['Kostka nad hlavou? Rozbij ji','Cube over his head? Smash it'],r:()=>['První zásah roztříští cukr, druhý mravence.','The first hit shatters the sugar, the second one the ant.'],f(){zem(-14,40);rytir(10,9.8,10.2)},b({x,skoc}){const m=L.mr[0],p=fz1(3.5,m.x*.53);if(m.pr){K.x=1;return}K.x=x<6.6?1:0;if(P.gr&&x>=6.2&&(p>3.25||p<.2))ub.g1=1;if(ub.g1){K.x=cl((m.X-x)*1.6,-1,1);if(P.gr)skoc(.2)}},k:()=>L.mr[0].nk&&L.mr[0].pr>.6},
 {d:'ok',t:['Nese ji před sebou? Skoč mu na hřbet','Carrying it in front? Jump on his back'],r:()=>['Stačí jeden zásah a odrazí tě nahoru. Když držíš Skok, vyletíš výš.','One hit is enough and it bounces you up. Hold Jump to go higher.'],f(){zem(-14,40);rytir(10,9.8,10.2)},b({x,skoc}){const m=L.mr[0],p=fz1(3.5,m.x*.53);if(m.pr){K.x=1;return}K.x=x<6.6?1:0;if(P.gr&&x>=6.2&&p>1.6&&p<2.2)ub.g1=1;if(ub.g1){K.x=cl((m.X-x)*1.6,-1,1);if(P.gr)skoc(.2)}},k:()=>L.mr[0].pr>.6},
 {d:'ok',t:['Nebo ho švihni provázkem','Or whip him with the string'],r:V=>[`Platí to stejně jako skok. Tvůj provázek měří ${yoM(V.R)}. 1 yo = šířka yoya.`,`It works the same as a jump. Your string is ${yoM(V.R)} long. 1 yo = one yo-yo wide.`],b({x,chyt}){const m=L.mr[0];if(P.sv>0)K.p=0;K.x=m.pr?1:x<6?1:0;if(!m.pr&&x>5.9&&!(kos1(m)>0)&&P.gr&&!(P.sv>0)&&!K.p){P.dir=1;chyt()}},f(){zem(-14,40);rytir(10,9,11)},k:()=>L.mr[0].pr>.6},
 {d:'po',t:['Marmeláda tě vtáhne','Jam pulls you in'],r:()=>['Zpomalí tě a po chvilce se v ní utopíš. Po svých ji nepřejedeš.','It slows you down and soon you sink. You cannot cross it on your own.'],b:'nic',f(){zem(-14,8,1.2);zem(8,24);zem(24,44,1.2);med(8.2,23.8)}},
 {d:'ok',t:['Najeď na sušenku na jeho zádech','Roll onto the biscuit on his back'],r:()=>['Mravenec čeká, až budeš uprostřed, a pak tě převeze. Na konci včas odskoč.','The ant waits until you are in the middle, then carries you across. Jump off in time at the end.'],f(){zem(-14,8,1.2);zem(8,24);zem(24,44,1.2);med(8.2,23.8);sus(9.4,9.3,21.4,2.6)},b({x,skoc}){const w=L.w1.find(w=>w.t==='sus');if(P.na===w.s&&P.gr){K.x=cl((w.X-x)*2,-1,1);if(w.d>0&&w.X>=w.b-.05){K.x=1;skoc(.3)}}else if(!P.gr)K.x=1;else K.x=x<6.6||x>23||w.p>0&&w.X<w.a+.1?1:0},k:()=>P.x>24.6&&P.gr}]});
uk1(1,{n:['Cukrářské váhy','The Sweet Scales'],kr:[
 {d:'ok',t:['Vyskoč a drž Provázek','Jump and hold String'],r:V=>[`Zachytíš se kruhu. S tvým provázkem může být až ${yoM(V.R)} daleko.`,`You catch the ring. Your string reaches ${yoM(V.R)}.`],f(){zem(-14,6);pro1(10,5.8,15,18.4,.5);zem(24,50)},b({x,skoc,chyt}){if(P.la)K.x=0;else if(P.gr&&x>4.4)skoc(.4);else if(!P.gr&&P.cil?.t==='hk')chyt()},k:()=>P.la?.t==='hk'&&L.w1[0].u>.25},
 {d:'ok',n:1,t:['Vis a sleduj, co se děje vedle','Hang on and watch what happens next to you'],r:()=>['Kruh klesá a miska vah stoupá. Když se pustíš, pomalu sjede zpátky. Ručička ukazuje, kolik času ti zbývá.','The ring sinks and the pan rises. Let go and it slowly comes back down. The hand shows how much time you have left.'],b({x}){K.x=0},k:()=>L.w1[0].u>.97},
 {d:'ok',t:['Šneka tref dvakrát','Hit the snail twice'],r:()=>['První zásah mu srazí donut. Ten převalí mravence na záda, ale dorazit ho musíš ty.','The first hit knocks off his donut. It flips the ant on its back, but finishing it is up to you.'],f(){zem(-14,40);sne(9,8.8,9.2);rytir(17.5,17.1,17.9);L.mr.at(-1).nk=1},b({x,chyt}){const m=L.mr[0];if(P.sv>0)K.p=0;K.x=m.pr?0:x<5?1:0;if(!m.pr&&x>4.9&&P.gr&&!(P.sv>0)&&!K.p){P.dir=1;chyt()}},k:()=>L.mr[0].pr>.7&&L.mr[1].ot9>0}]});
uk1(2,{n:['Víčko a med','The Lid and the Honey'],kr:[
 {d:'ok',t:['U sklenice podrž Provázek','Hold String by the jar'],r:()=>['Namotá se kolem víčka.','It winds around the lid.'],f(){zem(-14,40);skm(9)},b({x,chyt}){K.x=x<6.4?1:0;if(x>6.3){K.p||chyt()}},k:()=>P.la?.t==='vk'},
 {d:'ok',n:1,t:['Drž a odjížděj','Keep holding and drive away'],r:()=>['Provázek se odmotává a víčko se šroubuje. Pak luskne.','The string unwinds and the lid unscrews. Then it pops.'],b(){K.x=L.w1[0].st?0:-1;K.p=L.w1[0].st?0:1},k:()=>L.w1[0].st===2},
 {d:'po',t:['Sodovka med smyje','Soda washes the honey off'],r:()=>['Smyje každou polevu. Kohoutek před spuštěním rychleji kape.','It washes off any glaze. The tap drips faster before it opens.'],f(){zem(-14,40);font(4,1);mle(11)},b:'nic',k:()=>P.x>13&&!P.gl}]});
uk1(3,{n:['Želé','Jelly'],kr:[
 {d:'ok',t:['Dopadni na želé','Land on the jelly'],r:()=>['Čím tvrději dopadneš, tím výš tě vynese. Pak zbledne a chvilku odráží jen málo.','The harder you land, the higher it sends you. Then it turns pale and for a moment bounces only a little.'],f(){zem(-14,40);zel1(9)},b({x,skoc}){const w=L.w1[0];K.x=w.po?0:cl((9-x)*2,-1,1);if(!w.po&&P.gr&&x>5.4)skoc(.4)},k:()=>L.w1[0].po&&!L.w1[0].pn&&P.vy<0},
 {d:'ok',t:['Želíčko se zásahem rozdělí','Hit the gumdrop and it splits'],r:()=>['Malá stačí trefit jednou. Provázkem můžeš vzít obě naráz.','The small ones take one hit each. The string can get both at once.'],f(){zem(-14,40);zem9(9,8.4,9.6)},b({x,chyt}){const A=L.mr.filter(m=>!m.pr&&!(m.gr9>0)).sort((a,b)=>Math.abs(a.X-x)-Math.abs(b.X-x)),m=A[0];if(P.sv>0)K.p=0;if(!m){K.x=0;return}const d=m.X-x,l=Math.abs(d);if(l>2.6)K.x=Math.sign(d);else if(l<1.7)K.x=-Math.sign(d);else{K.x=Math.sign(d)*.25;P.dir=Math.sign(d);if(P.gr&&!(P.sv>0)&&!K.p)chyt()}},k:()=>L.mr.length>2&&L.mr.every(m=>m.pr>.5)}]});
uk1(4,{n:['Polevy','Glazes'],kr:[
 {d:'po',t:['Bez polevy tě spálí','Without a glaze it burns you'],r:()=>['Karamel i máta. Stojí to jedno srdíčko.','Caramel and mint alike. It costs one heart.'],b:'nic',f(){zem(-14,7);jez(7,15,1);zem(15,40)}},
 {d:'ok',t:['Stejná barva tě unese','The same colour carries you'],r:()=>['Po karamelu jezdí karamelová, po mátě mátová. Vždycky máš jen tu poslední.','Caramel glaze on caramel, mint glaze on mint. You always wear only the last one.'],f(){zem(-14,10);font(5.6,1);jez(10,18,1);zem(18,40)},b:'nic',k:()=>P.x>19},
 {d:'ok',t:['Skoč na pumpičku a projeď sirupem','Jump on the pump and pass through the syrup'],r:()=>['Vyber láhev podle barvy a nápisu. Sirup teče jen chvilku.','Choose the bottle by its colour and label. The syrup flows only for a moment.'],f(){zem(-14,40);pum(8,2)},b({x,skoc}){K.x=1;if(P.gr&&x>5.4&&x<6.2&&P.na?.k!=='pum'&&P.y<1)skoc(.42);if(!P.gr&&P.gl!==2&&!L.w1[0].z)K.x=cl((8-x)*1.3-P.vx*.32,-1,1);if(P.na?.k==='pum'&&P.gr)K.x=L.w1[0].z<2.4?1:0},k:()=>P.gl===2}]});
uk1(5,{n:['Krabice na pásu','Boxes on the Belt'],kr:[
 {d:'po',t:['Lis tě bez krabice srazí','Without a box the press gets you'],r:()=>['Spadne na všechno, co není zabalené.','It drops on everything that is not packed.'],b:'nic',f(){zem(-14,60);lin(3,40,[[10,30]],{per:6})}},
 {d:'ok',t:['Dojeď ke krabici','Roll up to a box'],r:()=>['Yoyo do ní samo naskočí a víko se zavře. Skokem zase vyletíš.','The yo-yo hops in by itself and the lid closes. Jump to pop out again.'],f(){zem(-14,60);lin(4,34,[],{per:3.4})},b({x,skoc}){const w=L.w1[0];if(P.kb1){K.x=1;ub.k1=(ub.k1||0)+1;if(ub.k1>70)skoc(.2);return}if(ub.k1>70){K.x=0;return}const b=w.K.filter(k=>k.x>x+.6).sort((a,c)=>a.x-c.x)[0];if(!b)return;const d=b.x-x;K.x=P.gr?1:0},k:()=>ub.k1>71&&P.gr&&!P.kb1}]});
uk1(6,{n:['Sršeň a sklenice','The Hornet and the Jar'],e:'vos',kr:[
 {d:'po',t:['Karamel je láká','Caramel attracts them'],r:()=>['Sladké yoyo ucítí na dálku a letí za ním. Umyté nebo bez polevy je nezajímá.','They smell a sweet yo-yo from afar and chase it. A washed or plain one does not interest them.'],f(){zem(-14,40);font(4,1);srs(17,2,12)},b({x}){K.x=x<5.4?1:0},k:()=>L.w1[0].zl&&L.w1[0].X<11},
 {d:'ok',t:['Zvonek sklapne víka','The bell shuts the lids'],r:()=>['Švihni po něm provázkem. Sršeň uvnitř se přilepí do medu a už nevyletí. Můžeš je chytat po jedné.','Whip it with your string. A hornet inside gets stuck in the honey for good. You can catch them one by one.'],f(){zem(-14,40);skl(11,18,7.6,1);srs(14.5,1.6)},b({x,chyt}){const w=L.w1[0];if(P.sv>0)K.p=0;K.x=x<4.6||w.o?1:0;if(x>4.5&&!w.st&&P.gr&&!(P.sv>0)&&!K.p){K.x=.5;K.y=.42;chyt()}},k:()=>L.w1[0].o&&P.x>8},
 {d:'ok',t:['Obyčejnou vosu srazí švih','A whip knocks out a common wasp'],r:V=>[`Letí tam, kam tlačíš ovladač. Tvůj provázek měří ${yoM(V.R)}.`,`It flies where you push the knob. Your string is ${yoM(V.R)} long.`],f(){zem(-14,40);vos(10.5,1.9)},k:()=>L.vo[0].pr>.5}]});
uk1(7,{n:['Souflé','The Soufflé'],kr:[
 {d:'ok',t:['Chyť madlo trouby a drž Provázek','Catch the oven handle and hold String'],r:()=>['Dokud držíš, těsto roste. Když pustíš, pomalu klesá.','The dough rises as long as you hold. Let go and it slowly sinks.'],f(){zem(-14,40);sou(8,3.4,6.4,3.6,3)},b({x,chyt}){const w=L.w1[0];K.x=x<4.4?1:0;if(x>4.3&&w.h<w.H)chyt();if(w.h>=w.H){K.p=0;ub.z1=1}if(ub.z1)K.p=0},k:()=>ub.z1&&L.w1[0].h<2.8},
 {d:'po',t:['Nedrž ho v troubě moc dlouho','Do not bake it too long'],r:()=>['Když zčerná, propadne se a pečeš znovu.','When it turns black it caves in and you bake again.'],f(){zem(-14,40);sou(8,3.4,6.4,3.6,3)},b({x,chyt}){const w=L.w1[0];K.x=x<4.4?1:0;if(x>4.3&&!w.st&&!ub.z2)chyt();if(w.st===2)ub.z2=1},k:()=>ub.z2&&L.w1[0].h<.5}]});
uk1(8,{n:['Šlehací mísa','The Whipping Bowl'],e:'met',kr:[
 {d:'ok',t:['Budík pustí metlu','The alarm clock starts the whisk'],r:()=>['Švihni po něm. Světýlka nad ním ukazují, jak je smetana tuhá. Druhý švih metlu vypne.','Whip it. The lights above show how stiff the cream is. A second whip stops the whisk.'],f(){zem(-14,9);mis(9,20,5.4);zem(20,44)},b({x,chyt}){const w=L.w1[0];if(P.sv>0)K.p=0;K.x=x<2.6?1:0;if(x>2.5&&P.gr&&!(P.sv>0)&&!K.p&&(!w.on&&w.u<.2&&!ub.m1||w.on&&w.u>1.02)){ub.m1=1;K.x=.5;K.y=.45;chyt()}},k:()=>ub.m1&&!L.w1[0].on&&L.w1[0].u>.5},
 {d:'po',t:['Metla dole je zeď','A whisk that is down is a wall'],r:()=>['Projedeš, jen když je nahoře. Než spadne, zatřese se.','You can only pass while it is up. It shakes before it drops.'],f(){zem(-14,44);met1(11,3,1.6)},b({x}){const f=fz1(3,0);K.x=x<8?1:x>8.6?1:f>1.75&&f<2.1?1:0},k:()=>P.x>14}]});
uk1(9,{n:['Velká Metla','The Grand Whisk'],e:'bos',kr:[
 {d:'po',t:['Když se zatřese, uhni','When it shakes, dodge'],r:()=>['Padá přesně tam, kde jsi. Na holé podlaze se hned zase zvedne.','It drops exactly where you are. On a bare floor it gets up again at once.'],x:9,f(){zem(-14,60);stp1(-3,-2,9.2);L.bs={a:3,b:25,mx:110}},b({x}){K.x=B.st==='mir'?(x<14?1:-1):B.st==='pada'?(x<14?1:-1):0},k:()=>B.kol>0&&B.st==='zved'&&B.t>.5},
 {d:'ok',t:['Leží? Skoč jí na korunu','Is it down? Jump on its crown'],r:()=>[`Tvoje yoyo jí skokem ubere ${uder()} ze 110, druhý skok hned za ním o čtvrtinu víc.`,`A jump with your yo-yo takes ${uder()} of 110, a second one right after it a quarter more.`],x:9,f(){zem(-14,60);L.bs={a:3,b:25,mx:110}},k:()=>B.hp<130&&B.kb>0},
 {d:'ok',tl:17,t:['Skáče? Podjeď ji','Is it leaping? Drive under it'],r:()=>['Kruh na zemi ukazuje, kam dopadne. Po třech skocích se jí zamotá hlava a svalí se.','The ring on the floor shows where it lands. After three leaps it gets dizzy and falls over.'],x:9,f(){zem(-14,60);kup(44,48);L.bs={a:3,b:25,mx:110,tc:1,hp:70}},k:()=>B.hp<70&&B.mo&&B.kb>0}]});
/* rada k levelu: ukáže se, až když si hráč otevře otazník a vrátí se do hry */
const RA1=[['Mravenec na tebe čeká. Přejeď k němu na sušenku a na konci včas skoč.','The ant waits for you. Roll onto his biscuit and jump off in time at the end.'],
['Dokud visíš na kruhu, miska vah stoupá. Počkej, až bude nahoře, zhoupni se na ni a hned skoč dál.','While you hang on the ring, the pan of the scales rises. Wait until it is up, swing onto it and jump on at once.'],
['Namotej provázek na víčko, drž ho a odjížděj, až sklenice luskne. V medu se udržíš na skle, na oplatce i na stropě. Pod stropem podrž Provázek.','Wind your string round the lid, hold it and drive away until the jar pops. In honey you stick to glass, wafers and ceilings. Under a ceiling hold String.'],
['Čím výš začneš padat, tím výš tě želé vrátí.','The higher you fall from, the higher the jelly sends you.'],
['Skoč na pumpičku správného sirupu a projeď proudem. Barvu si můžeš vyměnit i ve vzduchu, když proskočíš proudem z konvičky.','Jump on the pump of the right syrup and pass through the stream. You can change colour in mid-air too, by jumping through the stream from a jug.'],
['Lis na krabice jen přiklepne víko. Vyskoč, než dojedou k balicímu stroji.','The press only taps the box lids. Jump out before the wrapping machine.'],
['Obal se karamelem, ukaž se vosám a proveď je sklenicí. Pak švihni po zvonku.','Get a caramel glaze, show yourself to the wasps and lead them through the jar. Then whip the bell.'],
['Souflé tě vyveze, když si na něj stoupneš a zatáhneš za madlo.','The soufflé lifts you if you stand on it and pull the handle.'],
['Pusť metlu, počkej na všechna světýlka, vypni ji a rozjeď se.','Start the whisk, wait for all the lights, stop it and go.'],
['Nalákej ji nad karamel a uhni. Když skáče, podjížděj ji a počkej, až se jí zamotá hlava.','Lure it over the caramel and dodge. When it leaps, drive under it and wait until it gets dizzy.']];
