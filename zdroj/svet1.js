/* ===== SVĚT 1: CUKRÁRNA. Každý level má jeden vlastní nápad, na který se musí přijít. Věci jsou v L.w1, druh t.
   Polevy: 1 karamel, 2 máta, 3 čokoláda (lepí na stěnách a stropech). Drží jen chvíli a mléko je smyje. ===== */
const C1={cok:hx('#5a2b16'),cokS:hx('#8a4a28'),cokT:hx('#33170b'),opl:hx('#d99a56'),oplT:hx('#a8692e'),oplS:hx('#f3c98a'),mle:hx('#fff8f0'),med:hx('#ffb52e'),medT:hx('#c97a12'),tes:hx('#f0cf96'),tesP:hx('#d99448'),tesK:hx('#3a2418'),kov:hx('#cfd4de'),kovT:hx('#6b6f7c'),zel:hx('#ff2f6e'),rud:hx('#e0244f'),sme:hx('#fff3f6'),pap:hx('#f6c1d6'),papT:hx('#d63a78')};
const w1=(t,o)=>{const w={t,...o};L.w1.push(w);return w},W1=()=>L.w1.length>0,fz1=(per,ph=0)=>(((Q.cas+ph)%per)+per)%per;
/* modely */
mod('opl1',g=>{g.box(-.5,0,-1.2,.5,1,1.2,.04,C1.opl,1,.04);for(let j=0;j<3;j++)for(let i=0;i<3;i++)g.box(-.44+i*.31,.06+j*.31,1.16,-.18+i*.31,.32+j*.31,1.24,.02,C1.oplT,1,.02);g.box(-.5,-.02,1.1,.5,.05,1.26,.02,C1.oplS,1,.06)});
mod('opr1',g=>{/* spodek stropu: oplatka s čokoládovým lemem */g.box(-.5,0,-1.3,.5,.9,1.3,.04,C1.opl,1,.05);g.box(-.5,-.06,-1.32,.5,.12,1.34,.05,C1.cokS,1,.08);for(let i=0;i<2;i++)g.box(-.4+i*.45,.25,1.26,-.05+i*.45,.75,1.34,.02,C1.oplT,1,.03)});
mod('hrn1',g=>{g.lat([[0,0],[1,0],[1.06,.08],[1.06,1.25],[1.14,1.34],[1.14,1.44],[1.0,1.44],[1.0,1.2]],40,(i)=>i<3?C.lek:C.zl,1,.03);for(const s of[1,-1])g.tor(.2,.055,C.zl,1,.1,M(mT(s*1.12,.95,0),mY(Math.PI/2)),18,7)});
mod('hla1',g=>g.lat([[0,.05],[.5,.02],[1,0]],40,C1.cok,1,.12));
mod('bub1',g=>g.kou(1,C1.cokS,1,.12,mI(),10));
mod('sus1',g=>{g.box(-1.25,-.26,-.95,1.25,0,1.0,.09,C1.opl,1,.06);for(let i=0;i<5;i++)for(let j=0;j<3;j++)g.kou(.07,[C1.cok,C1.cokS][(i+j)%2],1,.05,mT(-.95+i*.47,.0,-.55+j*.55),7);for(let i=0;i<9;i++)g.box(-1.2+i*.27,-.24,.98,-1.03+i*.27,-.04,1.07,.03,C1.oplS,1,.05)});
mod('zas1',g=>{/* zásuvka: vyjíždí ze skříně k hráči */g.box(-1.5,-.55,-1.3,1.5,-.47,1.3,.02,C.cokS,1);for(const s of[1,-1])g.box(s*1.5-.05,-.55,-1.3,s*1.5+.05,0,1.3,.02,C.cokS,1);g.box(-1.5,-.08,-1.3,1.5,0,1.3,.03,C.kre,1,.05);g.box(-1.58,-.62,1.28,1.58,.04,1.44,.05,C.mal,1,.08);g.val(.1,.7,C.zl,1,.15,M(mT(-.35,-.28,1.55),mZ(-Math.PI/2)),10)});
mod('skr1',g=>{/* skříň za zásuvkou */g.box(-1.75,-1,-3.1,1.75,.25,-1.6,.05,C.cokT,1);g.box(-1.55,-.72,-1.62,1.55,.1,-1.55,.02,hx('#050305'),.5);g.box(-1.75,.2,-3.1,1.75,.28,-1.5,.02,C.zl,1,.12)});
mod('tyc1',g=>{/* cukrová tyč přes cestu */for(let i=0;i<9;i++)g.val(.13,.26,i%2?C.cer:C.bi,1,.1,mT(0,i*.26,0),12);g.kou(.17,C.cer,1,.15,mT(0,0,0),12)});
mod('med1',g=>{g.box(-.5,-.25,-1.8,.5,0,2.7,.05,BI,1,.22)});
mod('pla1',g=>{/* patro na závaží */g.lat([[0,-.12],[.92,-.12],[1,-.05],[1,0],[0,0]],40,C.kre,1,.06,mS(1,1,.72));g.tor(.985,.045,C.zl,1,.2,M(mT(0,-.05,0),mS(1,1,.72),mX(Math.PI/2)),36,7);for(let i=0;i<14;i++){const a=i/14*TAU;g.kou(.06,i%2?C.mal:C.pis,1,.15,mT(Math.cos(a)*.94,-.14,Math.sin(a)*.94*.72),7)}});
mod('kla1',g=>{g.lat([[.26,-.09],[.4,-.09],[.4,.09],[.26,.09],[.26,-.09]],26,C.zl,1,.1,mX(Math.PI/2));g.kou(.1,C.cer,1,.2,mT(0,0,.12),9)});
mod('zel1',g=>{g.lat([[1,0],[1.04,.12],[.98,.55],[.8,.78],[0,.82]],28,C1.zel,1,.25);for(let i=0;i<8;i++){const a=i/8*TAU;g.kou(.07,C.bi,1,.3,mT(Math.cos(a)*.75,.78,Math.sin(a)*.75),7)}});
mod('mis1',g=>{g.lat([[0,.0],[.9,0],[1,.1],[1,.2],[0,.2]],36,C.zl,1,.1)});
mod('zvo1',g=>{g.lat([[0,.46],[.12,.44],[.2,.3],[.26,.05],[.36,-.08],[.36,-.13],[0,-.13]],24,C.zl,1,.12);g.kou(.09,C.cer,1,.25,mT(0,-.18,0),10);g.tor(.09,.03,C.zl,1,.1,mT(0,.54,0),14,6)});
mod('lis1',g=>{g.box(-.95,0,-1.2,.95,.45,1.2,.06,C1.kovT,1,.04);g.box(-.85,-.1,-1.1,.85,.02,1.1,.03,C.mal,1,.12);g.val(.16,7,C1.kov,1,.05,mT(0,.4,0),12);for(const s of[1,-1])g.kou(.07,C.zl,1,.2,mT(s*.75,.22,1.2),8)});
mod('kra1',g=>{/* krabice na dort, nahoře otevřená */const a=C1.pap,b=C1.papT;g.box(-.9,0,-.95,.9,.08,.95,.02,b,1,.04);for(const s of[1,-1]){g.box(s*.9-.04,0,-.95,s*.9+.04,1.05,.95,.015,a,1,.06);g.box(-.9,0,s*.95-.04,.9,s>0?.62:1.05,s*.95+.04,.015,a,1,.06)}g.box(-.12,.02,.97,.12,.6,1.02,.01,C.cer,1,.12)});
mod('vik1',g=>{g.box(-.96,0,-1.0,.96,.16,1.0,.03,C1.papT,1,.08);g.box(-.12,.14,-1.0,.12,.2,1.0,.01,C.cer,1,.12);for(const s of[1,-1])g.tor(.17,.05,C.cer,1,.15,M(mT(s*.17,.3,0),mZ(s*.5)),14,6)});
mod('bal1',g=>{/* balicí stroj */g.box(-1,3.1,-1.6,1,4.6,1.5,.12,C.lek,1,.04);g.box(-1,0,-1.9,1,3.2,-1.4,.08,C.lek,1,.03);g.tor(.5,.16,C.cer,1,.2,mT(0,3.8,1.6),26,9);g.tor(.24,.05,C.zl,1,.1,mT(0,3.8,1.65),18,6)});
mod('sko1',g=>{/* sklenice na boku: rám */for(const x of[-1,1])g.tor(1,.045,C.zl,1,.15,M(mT(x,0,0),mY(Math.PI/2)),36,7)});
mod('sks1',g=>{const n=22;for(let i=0;i<n;i++){const a=i/n*TAU,b=(i+1)/n*TAU;if(Math.sin((a+b)/2)>-.95)g.q([-1,Math.sin(a),Math.cos(a)],[1,Math.sin(a),Math.cos(a)],[1,Math.sin(b),Math.cos(b)],[-1,Math.sin(b),Math.cos(b)],BI,1,.1)}});
mod('vis1',g=>{g.lat([[0,-.07],[1,-.07],[1.03,0],[1,.07],[0,.07]],32,C.mal,1,.08,mZ(Math.PI/2));g.tor(.98,.05,C.zl,1,.15,mY(Math.PI/2),32,6)});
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
 sus=(x,a,b,v=2.7,B=[])=>w1('sus',{x,a,b,v,B,d:1,p:0,s:dyn({k:'sus',x:x-1.25,X:x+1.25,Y:1.55})}),
 pro1=(hx_,hy,x,X,Y,o={})=>{hak(hx_,hy);return w1('pro',{h:L.hk.at(-1),hy,x,X,Y,u:0,vr:o.vr||1.05,kl:(o.kl||3)*1.35,Y0:o.Y0??-3.4,dr:0,s:dyn({k:'pla',x,X,Y:-3.4})})},
 zel1=(x,Y=0,r=1.25)=>w1('zel',{x,y:Y,r,z:0,s:dyn({k:'zel',x:x-r,X:x+r,Y:Y+.55})}),
 lin=(x,X,T1,o={})=>w1('lin',{x,X,T:T1,v:o.v||3.1,per:o.per||3.4,K:[],n:0,o:0}),
 srs=(x,y,dos=9)=>w1('srs',{x,y,X:x,Y:y,dos,f:x*.7,st:0}),
 skl=(x,X,zx,n)=>w1('skl',{x,X,n,st:0,u:0,zv:1,zx,Xz:zx,Y:2.6,o:0,a:0,b:{...{x,X,y:3.3,Y:60,w:1,dy:1,kom:1,vyp:0}}}),
 sou=(x,w,hx_,hy,H,o={})=>w1('sou',{x,X:x+w,hx:hx_,hy,H,y0:o.y||0,h:.35,pe:0,st:0,c:0,o:0,s:dyn({k:'sou',x,X:x+w,Y:(o.y||0)+.35,t9:.3})}),
 mis=(x,X,zx,zy=2.6)=>{prop(x,X,0);return w1('mis',{x,X,zv:1,zx,Xz:zx,Y:zy,on:0,u:0,wx:x,f:0,k9:0,o:0,s:dyn({k:'mis',x:x-.05,X:X+.05,Y:0})})},
 met1=(x,per=3,dn=1.5,ph=0,y=0)=>w1('met',{x,per,dn,ph,y,Y:6}),
 zav1=(x,y,...W)=>zavR(x,y,...W),
 uz1=(x,X)=>w1('uz',{x,X,o:0}),/* použitá čokoláda na stěně nebo stropě */
 rytir=(x,a,b,h=0)=>{mrav(x,a,b,h);const m=L.mr.at(-1);m.ku1=1;return m},
 kup=(x,X)=>w1('kap',{x,X});
/* rytíř s kostkou: chvíli ji drží nad hlavou, to na něj shora nejde */
const kos1=m=>{const p=fz1(2.9,m.x*.53);return p<1.15?1:p<1.45?.5:0};
function rst1(){for(const w of L.w1){if(w.t==='sus'){w.X=w.a;w.d=-1;w.p=.45;w.s.vyp=0}if(w.t==='pro')w.u=w.o=0;if(w.t==='zel')w.z=0;if(w.t==='lin'){w.K=[];w.n=0;w.o=0;for(let x=w.x+1;x<w.X;x+=w.v*w.per)w.K.unshift({x,n:0});w.c=0}if(w.t==='srs'){w.X=w.x;w.Y=w.y;w.st=0}if(w.t==='skl'){w.st=w.u=w.o=w.a=0}if(w.t==='sou'){w.h=.35;w.pe=w.st=w.c=w.o=0}if(w.t==='mis'){w.on=w.u=w.o=0;w.wx=w.x}if(w.t==='fzv')w.f.t=w.t0;if(w.t==='uz')w.o=0;if(w.t==='tuk')w.o=0}
 for(const w of L.w1)if(w.t==='skl'&&!L.so.includes(w.b))L.so.push(w.b)}
const nep1=()=>L.w1.filter(w=>w.zv).map(w=>w.t==='fzv'?w:w.z9??={t1:w,X:w.zx,Y:w.Y});let
/* zásah provázkem: 1 = vyřízeno */
 zab1=o=>{const w=o.t1||(o.zv?o:null);if(w){if(w.k9>0)return 1;w.k9=.5;cink(w.t==='mis'?660:988,.08,.6);jis(o.X,o.Y,18,C.zl,5);w.cin=T;
   if(w.t==='fzv'){w.f.t=w.f.t===1?2:1;jis(w.x,5,20,KB[w.f.t],5)}
   if(w.t==='mis'){w.on=w.on?0:1;zvuk('spinac',.6)}
   if(w.t==='skl'&&w.st===0){const n=vsk1(w).length;w.st=1;w.a=0;w.ch=n>=w.n&&!(P.x>w.x-.5&&P.x<w.X+.5)?n:0;zvuk('sklo',.6)}
   return 1}
  if(o.ku1&&SW===0&&kos1(o)>.7){cink(1568,.05,.3);jis(o.X,1.1,8,C.cu,5,.08);return 1}return 0},
 vsk1=w=>L.w1.filter(q=>q.t==='srs'&&!q.st&&q.X>w.x+.3&&q.X<w.X-.3&&q.Y<3.3);
/* co chytí provázek: madla a v čokoládě strop */
const cil1=()=>{if(!W1())return null;const R=vyb().R;let b=null,bd=R;for(const w of L.w1)if(w.t==='sou'){const d=Math.hypot(w.hx-P.x,w.hy-P.y);if(d<bd){bd=d;b={t:'m1',w,h:0}}}if(b)return b;if(P.gl===3&&!P.le)for(const w of L.w1)if(w.t==='stp'&&P.x>w.x&&P.x<w.X&&w.y>P.y+.7&&w.y-P.y<R+4)return{t:'st',x:P.x,y:w.y};return null};
/* odskok z lepivé stěny nebo stropu */
const odl1=()=>{if(!P.le)return;const k=P.le.k;P.le=null;P.bu=0;K.jd=0;P.l9=.35;P.gr=0;P.co=0;P.dj=0;P.sk=0;if(k==='c'){P.vy=-2;P.od1=1}else{const d=k==='r'?1:-1;P.vy=12.4;P.vx=-d*7;P.dir=-d;P.zl=.16}zvuk('spinac',.4);jis(P.x,P.y,12,C1.cokS,4,.1)};
const sml1=(t)=>{if(!P.gl)return;jis(P.x,P.y,30,t?C1.mle:KB[P.gl]||C1.cokS,6,.13);zvuk(t?'splouch':'svih',t?.5:.25);P.gl=0;P.gt=0;P.le=null};
/* ---- před pohybem ---- */
function svet1a(dt){const st=Q.cas9>0?0:1,na=P.na,gr=P.gr;
 if(P.gl!==P.g0){P.g0=P.gl;P.gt=P.gl===3?14:P.gl?20:0;P.gm=P.gt}if(P.gl){P.gt-=dt;if(P.gt<=0)sml1(0)}
 P.l9=Math.max(0,(P.l9||0)-dt);if(P.me9&&Q.cas-P.me9<.12&&!P.gr){P.vy=Math.min(P.vy,4.2);P.vx=cl(P.vx,-1.6,1.6);P.dj=2}
 if(gr||P.la||P.le||P.kr)P.nv1=0;else if(P.nv1)P.x+=P.nv1*dt;
 for(const m of L.mr)if(m.ku1&&!m.pr&&kos1(m)>0)m.X-=m.s*1.9*dt*.55*st;
 if(P.la?.t==='st'){P.vy=14;P.vx*=Math.exp(-dt*9)}
 /* lepení */
 if(P.gl===3&&!(P.l9>0)&&!P.mr){let le=null;for(const s of L.so)if(s.le1&&!s.vyp){
    if(P.x>s.x-.3&&P.x<s.X+.3&&Math.abs(P.y+RY-s.y)<.14&&P.vy>-3)le={s,k:'c'};
    else if(!gr&&P.y+RY>s.y&&P.y-RY<s.Y-.05){if(Math.abs(P.x+HX-s.x)<.09&&(K.x>.15||P.le?.s===s))le??={s,k:'r'};else if(Math.abs(P.x-HX-s.X)<.09&&(K.x<-.15||P.le?.s===s))le??={s,k:'l'}}
    else if(gr&&P.y-RY<s.Y-.3){if(Math.abs(P.x+HX-s.x)<.09&&K.x>.4)le??={s,k:'r'};else if(Math.abs(P.x-HX-s.X)<.09&&K.x<-.4)le??={s,k:'l'}}}
  if(P.le&&!le&&P.le.k!=='c'&&P.y-RY>=P.le.s.Y-.12){/* přes horní hranu */P.vy=5.5;P.vx=(P.le.k==='r'?1:-1)*4.5;P.l9=.2}
  if(le){if(P.le?.k!==le.k){zvuk('splouch',.22);jis(P.x,P.y+(le.k==='c'?.5:0),8,C1.cokS,3,.09)}if(P.la?.t==='st'){P.la=null;K.p=0}
   P.dj=0;P.sk=0;P.at=0;P.sv0=0;if(le.k==='c'){if(K.y<-.75&&Math.abs(K.x)<.4){P.le=le;odl1();le=null}else{P.vy=2;const c=Math.abs(K.x)>.15?cl(K.x*1.25,-1,1)*5.2:0;P.vx+=cl(c-P.vx,-60*dt,60*dt)}}
   else{const d=le.k==='r'?1:-1,t=K.x*d>.15||K.y>.35?4.6:K.y<-.35?-5:0;P.vy=t;P.vx=K.x*d<-.5&&!gr?-d*2:d*1.2;if(P.y-RY+t*dt>=le.s.Y){P.vy=6;P.vx=d*4.6;P.l9=.22;le=null}else if(gr&&t>0)P.gr=0}}
  P.le=le}else P.le=null;if(P.le)P.rot-=(P.le.k==='c'?-P.vx:P.vy*(P.le.k==='r'?1:-1))*dt/RY*1.6;
 for(const w of L.w1){w.k9=Math.max(0,(w.k9||0)-dt);
  if(w.t==='zas'){const f=fz1(w.per,w.ph),u=f<w.on?Math.min(1,f*5):Math.max(0,1-(f-w.on)*5);w.u=u;w.tr=f>w.on-.55&&f<w.on;w.s.vyp=u<.55?1:0;if(f<dt*1.2&&Math.abs(P.x-w.x)<8)zvuk('spinac',.18)}
  else if(w.t==='sus'){const s=w.s,on=gr&&na===s;w.X??=w.x;if(w.p>0){if(w.d>0||on||w.p>.45)w.p=Math.max(w.d<0&&!on?.45:-1,w.p-dt);w.kl=w.d<0?0:Math.max(0,1-Math.abs(w.p-.35)*2.6);s.vyp=w.d>0&&w.p<.62?1:0;if(w.p<=0){w.d*=-1;w.kl=0;s.vyp=0}}else{const v=w.v*w.d*st*(w.d<0&&!on?1.8:1);w.X+=v*dt;if(on){P.x+=v*dt;P.nv1=v}if(w.d>0?w.X>=w.b:w.X<=w.a){w.X=w.d>0?w.b:w.a;w.p=w.d>0?1.9:1}}s.x=w.X-1.25;s.X=w.X+1.25;w.on=on;
    if(on||Math.abs(P.x-w.X)<1.3&&P.y<4)for(const b of w.B)if(Math.abs(P.x-b)<.55&&P.y-RY<2.75)naraz({x:b},'s')}
  else if(w.t==='pro'){const v=P.la?.h===w.h;if(v)w.dr=.7;else w.dr=Math.max(0,w.dr-dt);w.u=cl(w.u+(v?dt/w.vr:w.dr>0?0:-dt/w.kl),0,1);w.h.y=w.hy-1.15*w.u;if(w.u>.7)w.o=1;const s=w.s,Y=mix(w.Y0,w.Y,w.u*w.u*(3-2*w.u)),on=gr&&na===s;s.Y=Y;s.y=Y-.35;s.vyp=w.u<.12&&w.Y0<-1?1:0;if(on){P.y=Y+RY;if(w.u>.25)w.o=1}}
  else if(w.t==='sou'){const s=w.s,on=gr&&na===s,dr1=P.la?.t==='m1'&&P.la.w===w;
    if(w.st===2){w.c+=dt;w.h=Math.max(.3,w.h-dt*2.6);if(w.c>1.6){w.st=0;w.pe=0;w.h=.35}}
    else if(w.st===3){/* splasklé */w.c+=dt;w.h=mix(w.h,.3,Math.min(1,dt*9));if(w.c>.8)w.st=0}
    else{if(dr1){w.pe+=dt;w.h=Math.min(w.H,w.h+dt*w.H/2.3);if(w.h>=w.H)w.pr1=(w.pr1||0)+dt;if(w.pr1>1.8){w.st=2;w.c=0;w.pr1=0;P.la=null;K.p=0;zvuk('syc',.7);jis((w.x+w.X)/2,w.h,30,C1.tesK,6,.16)}}else{w.pr1=Math.max(0,(w.pr1||0)-dt);w.h=Math.max(.35,w.h-dt*w.H/7.5)}}
    s.Y=w.y0+w.h;s.y=s.Y-.3;if(on)P.y=s.Y+RY}
  else if(w.t==='mis'){if(w.on){w.f+=dt*st;w.u+=dt/2.7*st;w.wx=mix(w.x+1.2,w.X-1.2,.5-.5*Math.cos(w.f*2.2));if(w.u>1.75){w.on=0;w.u=0;w.ma=T;zvuk('splouch',.7);jis((w.x+w.X)/2,.4,40,C1.med,8,.18);rad(ntx(['Přešlehala se na máslo. Zkus to znovu a vypni dřív.','Over-whipped into butter. Try again and stop sooner.']),3.5)}}else w.u=Math.max(0,Math.min(1.15,w.u)-dt/5.6);w.s.vyp=w.u<.32?1:0;w.wy=mix(w.wy??7,w.on?.9:7,Math.min(1,dt*(w.on?5:4)))}
  else if(w.t==='fst'){const p=fz1(w.per*2,w.ph)<w.per?1:2;if(w.f.t!==p){w.f.t=p;if(Math.abs(P.x-w.x)<9)cink(p===1?523:784,.03,.3)}}
  else if(w.t==='lin'){w.c=(w.c||0)+w.v*dt*st;const on=gr&&P.x>w.x&&P.x<w.X&&P.y<1.2;if(on&&!P.kr){P.x+=w.v*.55*dt*st;P.nv1=w.v*.55*st}for(const b of w.K)b.x+=w.v*dt*st;while(w.K.length&&w.K[0].x>w.X+1.4)w.K.shift();if(!w.K.length||w.K.at(-1).x>w.x+.4+w.v*w.per)w.K.push({x:w.x+.4,n:0});
    const b=w.K.find(b=>b.in);if(b&&P.vy>4){b.in=0;P.kr=null;b.ven=.6;P.vx=K.x*vyb().v*.8+w.v;P.y+=.3}else if(b){P.x=b.x;P.y=.12+RY;P.vx=0;P.vy=0;P.gr=1;P.co=.1;P.kr=w;P.bu=P.bu>0?P.bu:0;if(b.x>w.X-.9){b.in=0;b.vi=1;P.kr=null;pad(C1.pap,'str');return}}}
  else if(w.t==='skl'){if(w.st===1){w.a+=dt*3.2;if(w.a>=1){w.a=1;if(w.ch>0){for(const q of vsk1(w)){q.st=1;q.w=w}w.st=2;w.o=1;huCink([67,72,76]);rad(ntx(['Vosy jsou ve sklenici!','The wasps are in the jar!']),2.4)}else{w.st=3;w.c=0}}}else if(w.st===3){w.c+=dt;if(w.c>.35)w.a-=dt*3;if(w.a<=0){w.a=0;w.st=0}}else if(w.st===2)w.u=Math.min(1,w.u+dt*.55);w.b.vyp=w.u>.5?1:0;
    /* víka zavřené sklenice */if(w.a>.6&&w.u<.35)for(const x of[w.x,w.X])if(Math.abs(P.x-x)<.5&&P.y<3.3){P.x=x+(P.x<x?-.52:.52);P.vx=0}}}}
/* ---- po pohybu ---- */
function svet1b(dt,V){const st=Q.cas9>0?0:1;if(P.gr&&!P.le)P.od1=0;
 for(const w of L.w1){
  if(w.t==='hrn'){if(P.x>w.x+.1&&P.x<w.X-.1&&P.y-RY<w.y-.35){if(P.gl!==3||P.gt<13.5){if(P.gl!==3){zvuk('splouch',.6);jis(P.x,w.y,30,C1.cokS,7,.15)}P.gl=3;P.g0=3;P.gt=P.gm=14}P.vx*=Math.exp(-dt*3)}}
  else if(w.t==='mle'){w.on9=(!w.fa||B&&B.hp>0&&B.st!=='cek'&&FAZ()>=w.fa)&&(!w.per||fz1(w.per,w.ph)<w.on);if(w.on9&&Math.abs(P.x-w.x)<.72&&P.y<w.y+.3&&P.y>w.d-.5)sml1(1)}
  else if(w.t==='med'){if(P.gr&&P.x>w.x&&P.x<w.X&&P.y-RY<.12&&!P.mr){P.me1=(P.me1||0)+dt;P.me9=Q.cas;P.vx=cl(P.vx,-1.3,1.3);if(P.me1>1.7){P.me1=0;pad(C1.med,'kar');return}}else if(!(P.x>w.x-1&&P.x<w.X+1))P.me1=0}
  else if(w.t==='zel'){w.z=Math.max(0,w.z-dt);if(P.gr&&P.na===w.s&&!(w.z>0)){const v=Q.vd1||0;w.kd=T;if(v>8){const n=cl(v*1.34,11,25);P.vy=n;P.gr=0;P.co=0;P.sk=0;P.dj=1;P.hv=0;w.z=1.5;w.po=1;ton('tym',Math.round(34+n),.6);jis(P.x,w.y+.7,24,C1.zel,8,.15);P.y+=.02}else w.z=.3}}
  else if(w.t==='lin'){P.kr=P.kr===w?null:P.kr;const b=w.K.find(b=>b.in);if(b)P.kr=w;
     else{for(const k of w.K){k.ven=Math.max(0,(k.ven||0)-dt);if(!k.vi&&!(k.ven>0)&&P.vy<=.5&&Math.abs(P.x-k.x)<.95&&P.y-RY<1.15&&P.y-RY>-.1&&(P.vy<-.5||P.y-RY>.5)&&k.x<w.X-2){k.in=1;P.kr=w;P.la=null;w.o=1;zvuk('telo',.4);jis(k.x,.8,10,C1.pap,4);break}else if(Math.abs(P.x-k.x)<1.3&&P.y-RY<.75&&P.gr&&!(k.ven>0)){P.x=k.x+(P.x<k.x?-1.31:1.31)}}}
     if(!w.K.some(k=>k.in)&&P.gr&&P.y<1.3)for(const[a,B9]of w.T)if(P.x>a&&P.x<B9&&!(P.im>0)){w.ran={x:P.x,t:T};zvuk('rana',.7);pad(C1.papT,'str');return}
     if(!w.K.some(k=>k.in))for(const[a,B9]of w.T)if(P.x>a&&P.x<B9&&P.y>=1.3&&P.y<6&&!(P.im>0)){w.ran={x:P.x,t:T};pad(C1.papT,'str');return}}
  else if(w.t==='srs'){w.f+=dt*st;if(w.st){const q=w.w;w.X=mix(w.X,(q.x+q.X)/2+Math.sin(w.f*2.3)*(q.X-q.x)*.3,Math.min(1,dt*3));w.Y=1.6+Math.sin(w.f*3.1)*.8+q.u*9;continue}
     const d=Math.hypot(P.x-w.X,P.y-w.Y),zene=P.gl===1&&d<(w.zl?26:w.dos);if(st){const tx=zene?P.x:w.x+Math.sin(w.f*1.1)*.7,ty=zene?P.y+Math.sin(w.f*5)*.3:w.y+Math.sin(w.f*2.3)*.35;let dx=tx-w.X,dy=ty-w.Y;const sk=L.w1.find(q=>q.t==='skl'&&q.u<.4&&(w.X<q.x-.2?tx>q.x:w.X>q.X+.2?tx<q.X:tx<q.x||tx>q.X||1)&&w.X>q.x-5&&w.X<q.X+5);if(sk&&Math.abs(dx)>1.2){const v=w.X>sk.x-.6&&w.X<sk.X+.6;if(w.Y>3.0||v)dy=(w.y<2.6?w.y:1.7)-w.Y+Math.sin(w.f*4)*.2;if(!v&&w.Y>2.9)dx*=.15}
       if(sk&&sk.a>.6)for(const x of[sk.x,sk.X])if(Math.abs(w.X-x)<.5)dx=(w.X-x)*9;const l=Math.hypot(dx,dy)||1,v=(zene?5.3:3.4)*pomal(w.X),q=Math.min(l*4,v);w.X+=dx/l*q*dt;w.Y=Math.max(.8,w.Y+dy/l*q*dt)}w.zl=zene;if(zene&&!w.z0)sum(1500,3,.1,.08,900);w.z0=zene;if(Math.hypot(P.x-w.X,P.y-w.Y)<.86)naraz({Y:w.Y},'n')}
  else if(w.t==='sou'){if(P.gr&&P.na===w.s&&!w.na9&&(Q.vd1||0)>13.3&&w.st===0&&w.h>.8){w.st=3;w.c=0;zvuk('syc',.5);jis(P.x,w.y0+w.h,26,C1.tes,6,.14);rad(ntx(['Souflé splasklo. Dopadni zlehka.','The soufflé sank. Land gently.']),2.6)}w.na9=P.gr&&P.na===w.s;if(w.na9&&w.h>w.H*.5)w.o=1}
  else if(w.t==='mis'){if(P.x>w.x&&P.x<w.X){if(w.on&&Math.abs(P.x-w.wx)<1.25)naraz(w,'m');if(P.gr&&P.na===w.s)w.po=1;if(P.y<-1.1){pad(C1.sme,'pad');return}}if(w.po&&P.x>w.X&&P.gr)w.o=1}
  else if(w.t==='met'){const f=fz1(w.per,w.ph),d=f<w.dn;w.tr=!d&&f>w.per-.45;w.Y=mix(w.Y,w.y+(d?1.25:6),Math.min(1,dt*(d?13:7)));if(d&&f<dt*1.3&&Math.abs(P.x-w.x)<9)zvuk('telo',.35);if(Math.abs(P.x-w.x)<.98&&P.y>w.Y-1.75&&P.y<w.Y+9)naraz(w,'m')}
  else if(w.t==='uz'){if(P.le&&P.x>w.x&&P.x<w.X)w.o=1}}
 Q.vd1=P.gr?0:Math.max(0,-P.vy)}
/* ---- kreslení ---- */
function kres1(vi){const cy=cam.y;
 for(const m of L.mr)if(m.ku1&&!m.pr&&vi(m.X)){/* jediná kostka: nese ji před sebou a hřbet má volný, nebo ji drží oběma nožkama nad hřbetem */const p=fz1(2.9,m.x*.53),e=q=>q*q*(3-2*q),u=p<1.15?1:p<1.5?1-e((p-1.15)/.35):p>2.5?e((p-2.5)/.4):0,d=m.s>0?1:-1,h=m.h||0,x=m.X+d*mix(.98,.02,u),y=h+mix(.1,1.06,u)+Math.sin(u*Math.PI)*.22+Math.abs(Math.sin(T*14))*.03;
  dr('kos1',M(mT(x,y,0),mZ(-d*(1-u)*.12),mS(.8)),BI,.1);for(const z of[.24,-.24])lanko([[m.X+d*.12,h+.45,z*.6],[mix(m.X+d*.45,m.X+d*.42,u),h+mix(.62,.85,u),z],[x-d*(u>.5?-.26:.24),y+.16,z]],C.lek,.03);if(u>.95)zar(x,y+.3,.4,.8,C.bi,.25)}
 for(const w of L.w1){const c=(w.x+(w.X??w.x))/2,s=((w.X??w.x)-w.x)/2;if(Math.abs(c-cam.x)>15+Math.abs(s)&&!w.zv)continue;
  if(w.t==='stp')for(let x=w.x;x<w.X-.05;x+=1.2)for(let j=0;j<4;j++){const q=Math.min(1.2,w.X-x);if(vi(x))dr(j?'opl1':'opr1',M(mT(x+q/2,w.y+j*.9,0),mS(q,j?.9:1,1)),j?[.72-j*.16,.72-j*.16,.74-j*.16]:BI)}
  else if(w.t==='stn'){const n=Math.round((w.Y-w.y)/1.1),h=(w.Y-w.y)/n;for(let j=0;j<n;j++)dr('opl1',M(mT(c,w.y+j*h,0),mS(s*2,h,1)))}
  else if(w.t==='hrn'){dr('hrn1',M(mT(c,w.y-1.36,.1),mS(s*.96,1.08,1.5)));dr('hla1',M(mT(c,w.y-.32+Math.sin(T*2)*.02,.1),mS(s*.92,1,1.42)));for(let i=0;i<4;i++){const u=(T*.7+i*.27)%1;dr('bub1',M(mT(c+Math.sin(i*2.4)*s*.6,w.y-.3,.1+Math.cos(i*3.1)*.7),mS(.13*Math.sin(u*Math.PI)+.01)))}for(let i=0;i<3;i++)zar(c+(i-1)*.8+Math.sin(T+i)*.2,w.y+.3+((T*.5+i*.33)%1)*1.6,.2,.6,C1.oplS,.12*(1-((T*.5+i*.33)%1)))}
  else if(w.t==='mle'){const pr=w.per?fz1(w.per,w.ph):0,o=w.on9??1,bl=w.per&&!o&&pr>w.per-.5;dr('zvo1',M(mT(w.x,w.y+.4,0),mS(1.5,-1.1,1.5)),BI);if(o)for(let i=0;i<6;i++)dr('zavoj',M(mT(w.x+Math.sin(T*4+i)*.03,w.d,-.8+i*.32),mS(1.05,w.y-w.d+.2,.6)),[.86,.82,.84],.12,.3);if(o){zar(w.x,w.d+.15,.4,1.1,C1.mle,.25);for(let i=0;i<3;i++)zar(w.x+Math.sin(i*5+T)*.4,w.d+((T*2+i*.3)%1)*.9,.7,.22,C1.mle,.7)}else for(let i=0;i<(bl?3:1);i++)zar(w.x+Math.sin(i*4)*.2,mix(w.y,w.d,((T*(bl?1.6:.8)+i*.37)%1)),.3,.16,C1.mle,.95)}
  else if(w.t==='med'){dr('med1',M(mT(c,.05,0),mS(s*2,.5,1)),[1,.52,.08],.06);for(let i=0;i<w.X-w.x;i+=1.7)if(vi(w.x+i))zar(w.x+i+.6,.12,Math.sin(i*3)*1.2+.6,.35,C1.oplS,.35+.2*Math.sin(T*2+i))}
  else if(w.t==='tyc')0;
  else if(w.t==='zas'){dr('skr1',mT(w.x,w.y,0));if(w.u>.03)dr('zas1',M(mT(w.x+(w.tr?Math.sin(T*50)*.05:0),w.y,-3+w.u*3)),BI,0);if(w.tr)zar(w.x,w.y,1.4,1.4,C.cer,.35)}
  else if(w.t==='zel'){const k=T-(w.kd||-9),q=Math.max(0,.45-k)*Math.sin(k*26)*.9,uns=w.z>.3;dr('mis1',M(mT(w.x,w.y-.22,0),mS(w.r*1.05,1.2,1.15)));dr('zel1',M(mT(w.x,w.y-.02,0),mS(w.r*(1-q*.25),(uns?.5:.72)+q*.4,1.05*(1-q*.25))),uns?[.62,.5,.55]:BI,uns?0:.05)}
  else if(w.t==='pro'){const h=w.h,Y=w.s.Y,x=(w.x+w.X)/2,r=(w.X-w.x)/2;dr('kla1',M(mT(h.x,9.2,-1.2),mZ(-h.y*1.4)));dr('kla1',M(mT(x,9.2,-1.2),mZ(h.y*1.4)));lanko([[h.x,h.y+.4,-.4],[h.x,9.2,-1.2],[x,9.2,-1.2],[x,Math.max(-4,Y)+.02,-.9]],C.zl,.035);if(Y>-3.3)dr('pla1',M(mT(x,Y,0),mS(r,1.3,1.5)));if(w.u>.05)zar(h.x,h.y,.4,1,C.zl,.5*w.u)}
  else if(w.t==='sou'){const b=w.st===2,h=w.h,u=cl(h/w.H,0,1),k=b?C1.tesK:C1.tes.map((v,i)=>mix(v,C1.tesP[i],u*.75+(w.pr1||0)*.3)),z=w.pr1>.6?Math.sin(T*46)*.04:0;dr('tro1',M(mT(c,w.y0+.02,0),mS(s,1.1,1.25)));dr('dou1',M(mT(c+z,w.y0+.04,0),mS(s*.98,Math.max(.12,h-.04),1.2)),k,.03);const g=P.la?.w===w;for(let i=0;i<3;i++)dr('ohe1',M(mT(c+(i-1)*s*.7,w.y0-.5,1.3),mS(.8,g?1.1+.25*Math.sin(T*17+i):.3,.8)),BI,g?.4:0);if(g)zar(c,w.y0,1.2,s*1.7,C.kar,.55);if(w.pr1>.5)zar(c,w.y0+h+.4,.3,1.6,C.cer,.5+.4*Math.sin(T*24));dr('mad1',mT(w.hx,w.hy-(g?.2:0),0),BI,0);zar(w.hx,w.hy,.3,1.1,C.cer,.35)}
  else if(w.t==='fzv'){const q=Math.sin((T-(w.cin||-9))*18)*Math.max(0,1-(T-(w.cin||-9)))*.6;dr('zvo1',M(mT(w.X,w.Y+.5,0),mZ(q),mT(0,-.5,0),mS(1.15)),BI,0);dr('seg',M(mT(w.X,w.Y+.6,0),mS(.03,9,.03)),C.zl);lanko([[w.X,8.2,0],[w.x,8.2,-.2],[w.x,6,-.2]],C.zl,.03);zar(w.X,w.Y,.4,1.1,KB[w.f.t],.55)}
  else if(w.t==='fst'){const p=fz1(w.per,w.ph)/w.per;for(let i=0;i<6;i++)zar(w.x-.62+i*.25,5.95,.95,.13,i/6<1-p?KB[w.f.t]:C.lek,1)}
  else if(w.t==='skl'){const y=w.u*w.u*11,r=1.72;const m=M(mT(c,1.62+y,0),mS(s,r,r));dr('sko1',m);dr('sks1',m,hx('#bfe9ff'),.05,.2);for(const[x,d]of[[w.x,-1],[w.X,1]]){dr('vis1',M(mT(x,1.62+y,0),mT(0,r,0),mZ(d*(1-w.a)*-1.9),mT(0,-r,0),mS(r*.98)))}if(w.st===0||w.st===3){dr('vyp1',mT(w.zx,w.Y,0),C.cer);zar(w.zx,w.Y+.1,.5,.9,C.cer,.5+.2*Math.sin(T*4))}if(y>0)dr('seg',M(mT(c,3.3+y,0),mS(.05,12,.05)),C.zl)}
  else if(w.t==='srs'){const m=M(mT(w.X,w.Y,0),mY(P.x>w.X?Math.PI:0),mS(1.1));dr('srs1',m,w.zl?[1.25,1,1]:BI,w.zl?.15:0);for(const q of[1,-1])dr('kri',M(m,mT(0,.25,q*.18),mX(q*(.6+Math.sin(T*55+w.x)*.5)),mS(1.2)),BI,.2,.7);if(w.zl)zar(w.X,w.Y,.3,1.2,C.cer,.4)}
  else if(w.t==='mis'){const u=Math.min(1,w.u);dr('med1',M(mT(c,-.55+u*.5,0),mS(s*2,1.6,.98)),C1.sme,.1);const n=Math.round(s*1.6);for(let i=0;i<n;i++)if(u>.05)for(let z=0;z<3;z++)dr('smi1',M(mT(mix(w.x+.4,w.X-.4,(i+.5*(z%2))/n),-.12-.5*(1-u),-1.4+z*1.35),mS(.5,(z===2?.34:.6)*u,.6)));if(w.u>1.25)zar(c,.5,.6,s*1.2,C1.med,(w.u-1.2)*.9);dr('met1',M(mT(w.on?w.wx:mix(w.wx,c,.02),w.wy??7,0),mY(w.on?T*20:T*.4),mS(1.15)));dr('vyp1',mT(w.zx,w.Y,0),w.on?C.zelS:C.cer);for(let i=0;i<8;i++)zar(w.zx-.55+i*.157,w.Y+.75,.2,.13,i/8<w.u/1.15?(w.u>1.25?C1.med:C.zelS):C.lek,1);zar(w.zx,w.Y+.1,.5,.9,w.on?C.zelS:C.cer,.5)}
  else if(w.t==='met'){dr('met1',M(mT(w.x+(w.tr?Math.sin(T*50)*.07:0),w.Y,0),mY(w.Y<w.y+3?T*17:T*2),mS(1.05)));if(w.Y>w.y+3)zar(w.x,w.y+.08,.6,1.3,C.cer,w.tr?.65:.25)}
  else if(w.t==='lin'){for(let x=w.x+((w.c||0)%1);x<w.X;x+=1)if(vi(x))dr('seg',M(mT(x,.02,2.5),mX(-Math.PI/2),mS(.05,4.6,.02)),C.lin,.5);
     for(const[a,b]of w.T){dr('opl1',M(mT((a+b)/2,4.7,0),mS(b-a,.5,1.1)),[.35,.3,.4]);for(let x=a+1.1;x<b-.2;x+=2.1){const k=w.K.find(k=>Math.abs(k.x-x)<1.5),r=w.ran&&T-w.ran.t<.35&&Math.abs(w.ran.x-x)<1.2;const y=r?.5:k?1.22+Math.abs(k.x-x)*.9:3.1+Math.sin(T*3+x)*.12;if(vi(x))dr('lis1',mT(x,y,0))}for(const x of[a,b])zar(x,3.4,1,1,C.cer,.5)}
     for(const b of w.K)if(vi(b.x)){dr('kra1',mT(b.x,.02,0));if(b.vi||b.x>w.X-.4)dr('vik1',mT(b.x,1.05,0))}if(vi(w.X-1))dr('bal1',mT(w.X-.4,0,0))}
  else if(w.t==='kap'){dr('hrn1',M(mT(c,-.62,.1),mS(s*.96,.5,1.4)));dr('hla1',M(mT(c,.02,.1),mS(s*.92,1,1.32)),[3.2,2.6,1.2],.3);zar(c,.2,.8,s*1.3,C.kar,.4)}
  if(w.t==='sus'){const X=w.X??w.x,b=w.kl||0,m=M(mT(X,0,0),mY(w.d>0?0:Math.PI));dr('mra0',M(m,mS(1.9)));for(let i=0;i<6;i++)dr('noha',M(m,mS(1.9),mT(-.25+(i%3)*.27,.32,i<3?.16:-.16),mX(i<3?-.55:.55),mZ(Math.sin(T*13+i*2.1)*(w.p>0?0:.4))));dr('sus1',M(mT(X,1.55,0),mZ(-b*1.3+(w.p>.62&&w.d>0?Math.sin(T*45)*.06:0))));for(const x of w.B)if(vi(x)){dr('tyc1',M(mT(x,1.75,-1.1),mX(Math.PI/2)),BI);dr('seg',M(mT(x,1.8,-.2),mS(.05,9,.05)),C.zl);zar(x,1.8,.8,.8,C.cer,.4)}}}}
/* ---- boss: Metla. Zasáhnout jde, jen když se jí dráty slepí v karamelu, nebo shora ze stropu, když se roztočí ---- */
const kap1=()=>L.w1.some(w=>w.t==='kap'&&B.x>w.x-.5&&B.x<w.X+.5);
function bos1(dt,V){const f=FAZ(),s=L.bs,st=Q.cas9>0?0:1;if(!L.w1.some(w=>w.t==='stp'))return 0;
 if(B.st==='honi'&&(f===2||f===3&&!B.k3)&&B.t>.5){B.st='toci';B.t=0;B.kl=0;if(!B.n2){B.n2=1;rad(ntx(['Roztočila se. Zdola na ni nemáš, ale strop je volný.','It started spinning. You cannot reach it from below, but the ceiling is free.']),5)}}
 if(B.st!=='toci')return 0;
 B.y=mix(B.y,2.3,Math.min(1,dt*3));const v=(f===3?3.4:2.5)*st,d=P.x-B.x;B.vx1=mix(B.vx1||0,cl(d*1.4,-v,v),Math.min(1,dt*2));B.x=cl(B.x+B.vx1*dt,s.a+3,s.b-3);BT.X=B.x;BT.Y=-9;
 if(Math.random()<dt*22)jis(B.x+(Math.random()-.5)*2,.4,1,C1.sme,6,.13);
 B.od=Math.max(0,(B.od||0)-dt);const K1=B.y+3.7;if(!(B.od>0)&&P.vy<-.5&&Math.abs(d)<1.4&&P.y-RY<K1+.55&&P.y-RY>K1-1.1){B.kb=(B.kb||0)+1;B.od=2.4;B.vx1=-(B.vx1||1)*1.8;bosRana(Math.round(uder()*1.25),'shora',B.x,K1);P.vy=16;P.gr=0;P.sk=0;P.dj=0;P.im=Math.max(P.im,.6);P.l9=.12;sum(200,1.4,.3,.25,110)}
 else if(Math.abs(d)<1.35&&P.y<K1-.6&&P.y>B.y-2.4&&B.y<3.4)naraz(B,'m');
 if(f===3&&B.t>9){B.st='honi';B.t=0;B.k3=1;rad(ntx(['Zase loví. Víš, co jí lepí dráty.','It is hunting again. You know what glues its wires.']),4)}return 1}
/* ---- levely ---- */
const lv1=(i,n,p,r,f)=>LVS[i]={n,p,r,f};
lv1(0,['Noční cukrárna','Sweets at Night'],['Svez se na sušence přes med','Ride a biscuit across the honey'],[[2,['Vlevo jezdíš, vpravo skáčeš. Podrž Skok a vyskočíš výš.','Move on the left, jump on the right. Hold Jump to go higher.']]],()=>{
 zem(-14,14);rada(3.5,8,4);zem(14,19,1.4);bon(16.5,2.3);obl(19,22,3,1.8,1.3);zem(22,40);ck(23.4);pol(24.6,27,2.1);bon(25.8,3);pol(28.4,31.4,4.2);zlat(29.9,5.2);rytir(35,32,38);rada(25,37,4);
 prop(40,59,1);zas(43.4,.2,4.4,3.1);zas(49.4,.5,4.4,3.1,2.2);zas(55.4,.8,4.4,3.1);zas(52.6,2.9,4.4,2.6,0);bon(43.4,1.4,49.4,1.7,55.4,2);zlat(52.6,4);zem(58.8,74,1.2);ck(60.4);srd(64);rec(67);
 zem(74,96);med(74.4,95.6);sus(77,76.6,92.6,2.6);rada(80,90,5,2.4);zem(96,118,1.2);ck(98);zlat(93,4.4);
 rytir(105,101,109,1.2);rytir(111,107,116,1.2);rada(102,113,4,2);prop(118,131,1);zas(121.4,1,4.2,3);zas(127.6,1,4.2,3,2.1);bon(121.4,2.2,127.6,2.2);zem(130.6,170);ck(132.6);rytir(139,135,143);rada(134,143,3);L.cil=149});
lv1(1,['Na kruzích','On the Rings'],['Zvedni si plošinu vlastní vahou','Lift a platform with your own weight'],[[8,['Vyskoč a drž Provázek, zachytíš se kruhu. Ovladačem nahoru a dolů se zkrátí nebo prodlouží.','Jump and hold String to catch the ring. Push the knob up or down to shorten or lengthen it.']]],()=>{
 zem(-14,12);rada(3,8,4);prop(12,21,1);hak(16.6,5.6);obl(13.5,20,5,2.6,-1);zem(21,36);ck(22.4);rytir(28,25,32);rada(24,33,4);
 prop(36,54,1);const A=pro1(40,5.8,45,48.6,.6);bon(40,3.2,42.5,3,46.8,1.8);zem(53.4,72);zav1(55,0,A);ck(57);rada(57.6,61,3);
 const W=pro1(63.6,6,66.8,70.6,2.5,{kl:4,vr:1.2,Y0:.14});zem(72,78,4.9);zav1(73.8,4.9,W);bon(63.6,2.6,66,3.8,69,3.6);zlat(69,6);rada(73.5,77,3,5.8);srd(80);zem(78,92);ck(80.4);rec(84);rytir(86,82.6,90);
 prop(92,122,1);const X=pro1(96,5.8,101,104,1,{kl:3.2}),Y=pro1(108.4,6.6,113.2,116.8,1.5,{kl:4});bon(96,3.2,102.5,2.4,108.4,3.8,115,3.8);zlat(108.4,2);zlat(115,5.4);zem(119.8,160,2.2);zav1(121.6,2.2,X,Y);ck(124);rytir(131,127,136,2.2);rada(126,137,4,3);L.cil=146});
lv1(2,['Hrnec čokolády','The Chocolate Pot'],['Vyzkoušej, co dělá čokoláda','Find out what chocolate does'],[],()=>{
 zem(-14,12);rada(3,8,3);hrn(12);zem(15.4,24.6);ck(16.6);bon(13.7,2.2);stn1(24,25.8,7.6);const A=uz1(23,27);bon(23.4,3,23.4,5,24.9,8.6);zem(24.6,46);zav1(28,0,A);ck(30);rytir(35,32,39);rada(31,39,3);
 hrn(46);bon(47.7,2.2);zem(49.4,56);ck(51);prop(56,80,0);stp1(53.4,80.5,5.6);const Z=uz1(62,74);mle(62.5,2.6,1.1,0,5.4,-6);mle(72,2.6,1.1,1.3,5.4,-6);rada(57,79,8,4.3);zlat(67.3,4.5);zem(80,98);zav1(82,0,Z);ck(84);srd(86);rec(91);rytir(92,88.5,96);
 hrn(98);zem(101.4,109);ck(102.6);prop(109,140,0);stp1(106.6,118,5.6);stp1(118,124,8.4);stp1(124,140.4,5.6);const Q1=uz1(125,137);mle(113.4,3,1.1,0,5.4,-6);mle(130.6,3,1.1,1.5,5.4,-6);rada(109,117,3,4.3);bon(119.4,6.6,122.6,6.6);zlat(121,7.2);rada(126,138,5,4.3);zlat(134.6,4.4);zem(140,190);zav1(142,0,Q1);ck(144);rada(145,151,3);rytir(149,146,154);L.cil=161});
lv1(3,['Želé postel','Jelly Bed'],['Najdi, odkud se dopadá nejtvrději','Find where you land the hardest'],[],()=>{
 zem(-14,34);rada(3,8,3);const a=zel1(13);zas(18.6,2.1,4.2,3);zas(23.4,4.2,4.2,3,2.1);bon(18.6,3.6,23.4,6);const b=zel1(28.6);for(let i=0;i<4;i++)bon(29.4+i*.7,3+i*1.8);zem(34,52,7.4);ck(35.6);rada(37,46,4,8.2);rytir(43,39,49,7.4);zlat(28.6,9.6);
 zem(52,58,0);prop(58,84,2);const c=zel1(63,-1);bon(63,3,65,4.6,67,5.4);pol(68.4,72.2,4.3);zlat(70.3,7);const d=zel1(76.4,-1);bon(74.6,6,76.4,3,79,5.6);zem(82,104,4.4);ck(84);srd(86);rec(90,10.2);rytir(94,88,101,4.4);rada(88,100,4,5.2);ck(53.6);
 zem(104,116,0);pol(106,108.8,2.4);zas(112,4.4,4.2,3);const e=zel1(119,-.6);prop(116,126,2);bon(112,5.8,119,3,121,6);zlat(119,7.8);zem(124.4,170,5);ck(127);rada(128,136,4,5.8);rytir(133,129.6,138,5);L.cil=146});
lv1(4,['Na přeskáčku','Criss-Cross'],['Poleva musí ladit s tím, na co dopadneš','Match your glaze to what you land on'],[],()=>{
 zem(-14,16);rada(3,7,3);fzv(11,1,6.4);jez(16,25,2);obl(17,24,4,.9,1);zem(25,38);ck(26.6);rytir(31,28.6,34.4);fzv(35.6,2,30.4,3.4);jez(38,47,1);obl(39,46,4,.9,1);zem(47,60);ck(48.6);srd(50.4);rec(54);
 font(57,1);prop(60,92,0);jez(60.4,63.6,1);fst(66,99);L.w1.at(-1).ph=99;jez(67.4,71,2);font(73.4,1);jez(74.8,78.4,1);fst(81,99);L.w1.at(-1).ph=99;jez(82.4,86,2);jez(88,92,2);for(const x of[62,69.2,76.6,84.2])bon(x,1);for(const x of[65,73,81])bon(x,3);zlat(73.4,4);zem(92,108);ck(93.6);rytir(100,96,105);rada(95,104,4);
 fst(107,3);prop(108,146,0);jez(108.2,112,1);fst(114.4,3,1.5);jez(116,119.8,2);mle(122.3,3.2,1.4,0,8,-6);jez(123.6,127.4,2);fst(129.6,3);jez(131.2,135,1);mle(137.4,3.2,1.4,1.5,8,-6);jez(138.6,142.6,1);for(const x of[110,118,125.5,133,140.6])bon(x,1);zlat(129.6,4);zlat(114.4,4);zem(145,190);ck(147);rytir(153,150,158);rada(148,158,4);L.cil=164});
lv1(5,['Balicí linka','The Packing Line'],['Projeď pod lisem v krabici','Ride through the press in a box'],[],()=>{
 zem(-14,60);rada(3,8,3);ck(9);const A=lin(12,44,[[19,38]]);bon(16,1.8,42,3,44,3);zlat(28.5,1.3);rada(21,36,4,1.3);zav1(47,0,A);ck(49);rytir(54,51,58);rada(51,57,3);
 zem(60,118);ck(62);srd(64);rec(67);const B9=lin(70,112,[[77,88],[95.5,106]],{v:3.4,per:3});rada(79,86,3,1.3);zlat(91.7,3.8);pol(90.2,93.2,2.1);rada(97,104,3,1.3);zav1(115,0,B9);
 zem(118,130);ck(120);prop(130,144,0);zas(133,.3,4.2,3);zas(137.4,.9,4.2,3,2.1);zas(141.4,.6,4.2,3);zlat(137.4,3.9);bon(133,1.4,141.6,1.6);zem(143.6,190);ck(145.6);rytir(152,149,157);rytir(157,153,161);rada(149,160,4);L.cil=168});
lv1(6,['Vosí hlídka','Wasp Patrol'],['Nalákej vosy do sklenice','Lure the wasps into the jar'],[],()=>{
 zem(-14,60);rada(3,8,3);font(13,1);bon(13,1);const A=skl(24,32.6,19.6,2);srs(38,1.5,12);srs(40.4,2.4,12);rada(25.4,31.2,3,.9);zav1(36.6-1,0,A);mle(7.4,0,1);ck(9.6);zlat(28.3,2.6);rada(39,45,3);
 ck(48);rytir(54,50.6,58);font(59,1);jez(60,72,1);obl(61.4,70.6,4,.9,1.2);srs(76,3.6,13);srs(69,5,9);zem(72,100);mle(74,2.8,1.5,0);ck(78);srd(80);rec(84);vos(90,1.4);pol(92,95,2.6);pol(96.4,99,4.8);zlat(97.7,5.8);vos(94,5);
 zem(100,146);ck(101.6);mle(103.4,0,1);font(107,1);bon(107,1);const B9=skl(115,124,111.4,2);srs(130,1.5,13);srs(131.4,2.5,13);zlat(120,2.7);rada(117,123,3,.9);zav1(127.6,0,B9);ck(136);rada(130,140,4);zem(146,190);rytir(147,143,151);L.cil=158});
lv1(7,['Souflé','The Soufflé'],['Upeč si schod, který unese yoyo','Bake a step that holds a yo-yo'],[],()=>{
 zem(-14,17,0);rada(3,8,3);ck(10);zem(17,20.6,-.6);const A=sou(17.2,3.2,22.4,4.2,3.9,{y:-.4});bon(18.8,2,18.8,3.4,18.8,5);zem(20.6,38,6);zav1(23,6,A);ck(25);rada(26,34,4,6.8);rytir(31,28,36,6);
 zem(38,46,0);ck(39.4);prop(46,58,1);const B9=sou(51,4,46.6,3.4,4.2,{y:-3});bon(53,2.8,56,3.8);zem(58,84,2.8);zav1(63,2.8,B9);ck(68);srd(70);rec(74,8.8);rytir(77,72,81,2.8);zlat(56.4,4.6);rada(70,80,3,3.6);
 zem(84,92,0);ck(85.4);prop(92,122,1);const D9=sou(95,3.4,99.6,4,4.6,{y:-1});const E9=sou(103.4,3.4,108,7,5.6,{y:1.6});zlat(105,9.6);zas(112.4,5.6,4.2,3);zas(117,4.6,4.2,3,2.1);bon(96.7,4.4,105,8,112.6,7.6,117,6.6);zem(120.4,170,4);zav1(122,4,D9,E9);zlat(97,6.2);ck(124);rytir(132,128,137,4);rada(127,137,4,4.8);L.cil=146});
lv1(8,['Šlehárna','The Whisk Room'],['Vyšlehej si cestu a včas přestaň','Whip yourself a path and stop in time'],[],()=>{
 zem(-14,12);rada(2,5,2);const A=mis(12,25,7.4);rada(14,23,4,.9);zem(25,56);zav1(27,0,A);ck(29);met1(36,3.2,1.6);met1(41,3.2,1.6,1.4);rada(33.5,43.6,4);pol(46,49,2.6);pol(50.4,53.4,4.8);zlat(51.9,5.8);rytir(50,46,54);
 ck(55);zem(56,60);const B9=mis(60,75,56.8);zlat(67.5,4);rada(62,73,4,.9);zem(75,101);zav1(77,0,B9);ck(79);srd(81);rec(84);met1(87.4,3,1.5);met1(92,3,1.5,1.2);rada(86,97,4);
 ck(98.4);const C9=mis(101,113,97.4,3.2);zem(113,119);ck(114);const D9=mis(119,132,115.8);rada(103,111,3,.9);rada(121,130,3,.9);zlat(125.5,4);zem(132,190);zav1(134,0,C9,D9);ck(136);rytir(143,139,148);rada(139,149,4);L.cil=156});
lv1(9,['Velká Metla','The Grand Whisk'],['Poraz vládkyni cukrárny a získej její dort','Beat the ruler of the shop and win her cake'],[],()=>{
 zem(-14,30);rada(3,8,4);rytir(14,12,18);met1(22,3,1.6);bon(22,1);zlat(26.4,1);const A=0;mis(30,41,26.4,2.8);zlat(35.5,4);zem(41,61);ck(43);rada(45,53,4);srd(52);rec(15);ck(55);
 hrn(61);zem(64.4,82);hrn(82);zem(85.4,130);kup(71,75.4);stp1(58.6,87.6,9.2);mle(67.8,5,1.7,0,9,0);L.w1.at(-1).fa=3;mle(78.6,5,1.7,2.5,9,0);L.w1.at(-1).fa=3;L.bs={a:59,b:87.4,mx:130};schod(94);rada(92,102,5);L.cil=110});
/* ---- ukázky: jen co věc dělá, ne kde je v levelu potřeba ---- */
const uk1=(i,o)=>UK[i]={...UK[i],...o};
uk1(0,{n:['Mravenec Kostka','Cube the Ant'],kr:[
 {d:'po',t:['Kostka nad hlavou? Neskákej','Cube over his head? Do not jump'],r:()=>['Od cukru se jen odrazíš. Počkej, až ji dá zase před sebe.','You just bounce off the sugar. Wait until he carries it in front of him again.'],b:'nic',f(){zem(-14,40);rytir(9.6,8.4,10.8)}},
 {d:'ok',t:['Teď! Skoč mu na hřbet','Now! Jump on his back'],r:()=>['Zmizí a odrazí tě nahoru. Když držíš Skok, vyletíš výš.','He vanishes and bounces you up. Hold Jump to go higher.'],f(){zem(-14,40);rytir(10,9.6,10.4)},b({x,skoc}){const m=L.mr[0],p=fz1(2.9,m.x*.53);if(m.pr){K.x=1;return}K.x=x<6.6?1:0;if(P.gr&&x>=6.2&&p>1.6&&p<2)ub.g1=1;if(ub.g1){K.x=cl((m.X-x)*1.6,-1,1);if(P.gr)skoc(.2)}},k:()=>L.mr[0].pr>.6},
 {d:'ok',t:['Nebo ho švihni provázkem','Or whip him with the string'],r:V=>[`Taky jen ve chvíli, kdy kostku nedrží. Tvůj provázek měří ${yoM(V.R)}. 1 yo = šířka yoya.`,`Also only while the cube is down. Your string is ${yoM(V.R)} long. 1 yo = one yo-yo wide.`],b({x,chyt}){const m=L.mr[0];if(P.sv>0)K.p=0;K.x=m.pr?1:x<6?1:0;if(!m.pr&&x>5.9&&!(kos1(m)>0)&&P.gr&&!(P.sv>0)&&!K.p){P.dir=1;chyt()}},f(){zem(-14,40);rytir(10,9,11)},k:()=>L.mr[0].pr>.6}]});
uk1(1,{n:['Kruh na závaží','A Ring with a Counterweight'],kr:[
 {d:'ok',t:['Vyskoč a drž Provázek','Jump and hold String'],r:V=>[`Zachytíš se kruhu. S tvým provázkem může být až ${yoM(V.R)} daleko.`,`You catch the ring. Your string reaches ${yoM(V.R)}.`],f(){zem(-14,6);pro1(10,5.8,15,18.4,.5);zem(24,50)},b({x,skoc,chyt}){if(P.la)K.x=0;else if(P.gr&&x>4.4)skoc(.4);else if(!P.gr&&P.cil?.t==='hk')chyt()},k:()=>P.la?.t==='hk'&&L.w1[0].u>.25},
 {d:'ok',n:1,t:['Vis a sleduj, co se děje vedle','Hang on and watch what happens next to you'],r:()=>['Kruh klesá a plošina na druhém konci lana stoupá. Když se pustíš, pomalu klesne zpátky.','The ring sinks and the platform at the other end of the rope rises. Let go and it slowly sinks back.'],b({x}){K.x=0},k:()=>L.w1[0].u>.97}]});
uk1(2,{n:['Čokoláda','Chocolate'],kr:[
 {d:'ok',t:['Spadni do hrnce','Drop into the pot'],r:()=>['Yoyo se obalí čokoládou. Kapky po obvodu ukazují, jak dlouho ještě vydrží.','The yo-yo gets coated in chocolate. The drops around it show how long it will last.'],f(){zem(-14,6);hrn(6);zem(9.4,40)},b(){K.x=P.gl===3?0:1},k:()=>P.gl===3&&P.gr},
 {d:'po',t:['Mléko polevu smyje','Milk washes the glaze off'],r:()=>['Každou, i karamelovou a mátovou.','Any glaze, caramel and mint too.'],f(){zem(-14,4);hrn(4);zem(7.4,40);mle(13)},b({x,skoc}){if(x>5&&x<7.4&&P.gr)skoc(.4)},k:()=>P.x>14.4&&!P.gl}]});
uk1(3,{n:['Želé','Jelly'],kr:[
 {d:'ok',t:['Dopadni na želé','Land on the jelly'],r:()=>['Odrazí tě podle toho, jak tvrdě dopadneš. Pak chvíli tuhne a nepruží.','It bounces you depending on how hard you land. Then it sets for a moment and does not spring.'],f(){zem(-14,40);zel1(9)},b({x,skoc}){const w=L.w1[0];K.x=w.po?0:cl((9-x)*2,-1,1);if(!w.po&&P.gr&&x>5.4)skoc(.4)},k:()=>L.w1[0].po&&P.gr}]});
uk1(4,{n:['Polevy','Glazes'],kr:[
 {d:'po',t:['Bez polevy tě spálí','Without a glaze it burns you'],r:()=>['Karamel i máta. Stojí to jedno srdíčko.','Caramel and mint alike. It costs one heart.'],b:'nic',f(){zem(-14,7);jez(7,15,1);zem(15,40)}},
 {d:'ok',t:['Stejná barva tě unese','The same colour carries you'],r:()=>['Po karamelu jezdí karamelová, po mátě mátová. Vždycky máš jen tu poslední.','Caramel glaze on caramel, mint glaze on mint. You always wear only the last one.'],f(){zem(-14,10);font(5.6,1);jez(10,18,1);zem(18,40)},b:'nic',k:()=>P.x>19},
 {d:'ok',t:['Zvonek přepíná fontánu','The bell switches the fountain'],r:()=>['Cinkni na něj provázkem.','Ring it with your string.'],f(){zem(-14,40);fzv(12,1,7.4,3)},b({x,chyt}){const w=L.w1[0];if(P.sv>0)K.p=0;K.x=x<4.6||w.f.t===2?1:0;if(x>4.5&&w.f.t===1&&P.gr&&!(P.sv>0)&&!K.p){K.x=.5;K.y=.5;chyt()}},k:()=>P.gl===2}]});
uk1(5,{n:['Krabice na pásu','Boxes on the Belt'],kr:[
 {d:'po',t:['Lis tě bez krabice srazí','Without a box the press gets you'],r:()=>['Spadne na všechno, co není zabalené.','It drops on everything that is not packed.'],b:'nic',f(){zem(-14,60);lin(3,40,[[10,30]],{per:6})}},
 {d:'ok',t:['Skoč do krabice','Jump into a box'],r:()=>['Pás tě veze sám. Skokem z ní zase vyletíš.','The belt carries you. Jump to pop out again.'],f(){zem(-14,60);lin(4,34,[],{per:3.4})},b({x,skoc}){const w=L.w1[0];if(P.kr){K.x=1;ub.k1=(ub.k1||0)+1;if(ub.k1>70)skoc(.2);return}if(ub.k1>70){K.x=0;return}const b=w.K.filter(k=>k.x>x+.6).sort((a,c)=>a.x-c.x)[0];if(!b)return;const d=b.x-x;K.x=P.gr?d>3?1:.5:cl((d+w.v*.3)*1.2,-1,1);if(P.gr&&d<3&&d>1.6&&x>3)skoc(.16)},k:()=>ub.k1>71&&P.gr&&!P.kr}]});
uk1(6,{n:['Sršeň a sklenice','The Hornet and the Jar'],e:'vos',kr:[
 {d:'po',t:['Karamel je láká','Caramel attracts them'],r:()=>['Sladké yoyo ucítí na dálku a letí za ním. Umyté nebo bez polevy je nezajímá.','They smell a sweet yo-yo from afar and chase it. A washed or plain one does not interest them.'],f(){zem(-14,40);font(4,1);srs(17,2,12)},b({x}){K.x=x<5.4?1:0},k:()=>L.w1[0].zl&&L.w1[0].X<11},
 {d:'ok',t:['Červené tlačítko sklapne víka','The red button shuts the lids'],r:()=>['Švihni po něm provázkem. Co je uvnitř, zůstane uvnitř.','Whip it with your string. What is inside stays inside.'],f(){zem(-14,40);skl(11,18,7.6,1);srs(14.5,1.6)},b({x,chyt}){const w=L.w1[0];if(P.sv>0)K.p=0;K.x=x<4.6||w.o?1:0;if(x>4.5&&!w.st&&P.gr&&!(P.sv>0)&&!K.p){K.x=.5;K.y=.42;chyt()}},k:()=>L.w1[0].o&&P.x>8},
 {d:'ok',t:['Obyčejnou vosu srazí švih','A whip knocks out a common wasp'],r:V=>[`Letí tam, kam tlačíš ovladač. Tvůj provázek měří ${yoM(V.R)}.`,`It flies where you push the knob. Your string is ${yoM(V.R)} long.`],f(){zem(-14,40);vos(10.5,1.9)},k:()=>L.vo[0].pr>.5}]});
uk1(7,{n:['Souflé','The Soufflé'],kr:[
 {d:'ok',t:['Chyť madlo trouby a drž Provázek','Catch the oven handle and hold String'],r:()=>['Dokud držíš, těsto roste. Když pustíš, pomalu klesá.','The dough rises as long as you hold. Let go and it slowly sinks.'],f(){zem(-14,40);sou(8,3.4,6.4,3.6,3)},b({x,chyt}){const w=L.w1[0];K.x=x<4.4?1:0;if(x>4.3&&w.h<w.H)chyt();if(w.h>=w.H){K.p=0;ub.z1=1}if(ub.z1)K.p=0},k:()=>ub.z1&&L.w1[0].h<2.8},
 {d:'po',t:['Nedrž ho v troubě moc dlouho','Do not bake it too long'],r:()=>['Když zčerná, propadne se a pečeš znovu.','When it turns black it caves in and you bake again.'],f(){zem(-14,40);sou(8,3.4,6.4,3.6,3)},b({x,chyt}){const w=L.w1[0];K.x=x<4.4?1:0;if(x>4.3&&!w.st&&!ub.z2)chyt();if(w.st===2)ub.z2=1},k:()=>ub.z2&&L.w1[0].h<.5}]});
uk1(8,{n:['Šlehací mísa','The Whipping Bowl'],e:'met',kr:[
 {d:'ok',t:['Tlačítko pustí metlu','The button starts the whisk'],r:()=>['Švihni po něm. Světýlka nad ním ukazují, jak je smetana tuhá. Druhý švih metlu vypne.','Whip it. The lights above show how stiff the cream is. A second whip stops the whisk.'],f(){zem(-14,9);mis(9,20,5.4);zem(20,44)},b({x,chyt}){const w=L.w1[0];if(P.sv>0)K.p=0;K.x=x<2.6?1:0;if(x>2.5&&P.gr&&!(P.sv>0)&&!K.p&&(!w.on&&w.u<.2&&!ub.m1||w.on&&w.u>1.02)){ub.m1=1;K.x=.5;K.y=.45;chyt()}},k:()=>ub.m1&&!L.w1[0].on&&L.w1[0].u>.5},
 {d:'po',t:['Metla dole je zeď','A whisk that is down is a wall'],r:()=>['Projedeš, jen když je nahoře. Než spadne, zatřese se.','You can only pass while it is up. It shakes before it drops.'],f(){zem(-14,44);met1(11,3,1.6)},b({x}){const f=fz1(3,0);K.x=x<8?1:x>8.6?1:f>1.75&&f<2.1?1:0},k:()=>P.x>14}]});
uk1(9,{n:['Velká Metla','The Grand Whisk'],e:'bos',kr:[
 {d:'po',t:['Když se zatřese, uhni','When it shakes, dodge'],r:()=>['Padá přesně tam, kde jsi. Na holé podlaze se hned zase zvedne.','It drops exactly where you are. On a bare floor it gets up again at once.'],x:9,f(){zem(-14,60);stp1(-3,-2,9.2);L.bs={a:3,b:25,mx:130}},b({x}){K.x=B.st==='mir'?(x<14?1:-1):B.st==='pada'?(x<14?1:-1):0},k:()=>B.kol>0&&B.st==='zved'&&B.t>.5},
 {d:'ok',t:['Leží? Skoč jí na korunu','Is it down? Jump on its crown'],r:()=>[`Tvoje yoyo jí skokem ubere ${uder()} ze 130, druhý skok hned za ním o čtvrtinu víc.`,`A jump with your yo-yo takes ${uder()} of 130, a second one right after it a quarter more.`],x:9,f(){zem(-14,60);L.bs={a:3,b:25,mx:130}},k:()=>B.hp<130&&B.kb>0}]});
/* rada k levelu: ukáže se, až když si hráč otevře otazník a vrátí se do hry */
const RA1=[['Sušenka medem propluje. Naskoč mravenci na ni a na konci neváhej.','The biscuit sails through the honey. Hop on and do not hesitate at the end.'],
['Dokud visíš na kruhu, plošina na druhém konci lana stoupá. Počkej, až bude nahoře, zhoupni se na ni a hned skoč dál.','While you hang on a ring, the platform at the other end of its rope rises. Wait until it is up, swing onto it and jump on at once.'],
['V čokoládě se udržíš na oplatkové stěně i na stropě. Pod stropem stačí podržet Provázek.','Covered in chocolate you stick to wafer walls and ceilings. Under a ceiling just hold String.'],
['Čím výš začneš padat, tím výš tě želé vrátí.','The higher you fall from, the higher the jelly sends you.'],
['Barvu si můžeš vyměnit i ve vzduchu, když proskočíš fontánou.','You can change colour in mid-air by jumping through a fountain.'],
['Lis na krabice jen přiklepne víko. Vyskoč, než dojedou k balicímu stroji.','The press only taps the box lids. Jump out before the wrapping machine.'],
['Obal se karamelem, ukaž se vosám a proveď je sklenicí. Pak švihni po tlačítku.','Get a caramel glaze, show yourself to the wasps and lead them through the jar. Then whip the button.'],
['Souflé tě vyveze, když si na něj stoupneš a zatáhneš za madlo.','The soufflé lifts you if you stand on it and pull the handle.'],
['Pusť metlu, počkej na všechna světýlka, vypni ji a rozjeď se.','Start the whisk, wait for all the lights, stop it and go.'],
['Nalákej ji nad karamel a uhni. Když se roztočí, vezmi to čokoládou přes strop.','Lure it over the caramel and dodge. When it spins, take the chocolate and the ceiling.']];
