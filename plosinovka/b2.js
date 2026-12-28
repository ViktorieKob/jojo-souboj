/* ===== Cukrárna: barvy a modely ===== */
const C={cok:hx('#4a2418'),cokT:hx('#2c130e'),cokS:hx('#7a4128'),kre:hx('#f6e3c6'),mal:hx('#c8285a'),malS:hx('#ff86a8'),pis:hx('#8fbf6a'),kar:hx('#f2760a'),mat:hx('#3fe6c0'),zl:hx('#dd9c3c'),bi:hx('#fff6ea'),cu:hx('#fffdf8'),lek:hx('#1c1014'),zel:hx('#2fae86'),zelS:hx('#8ff0cf'),fia:hx('#6a3fb0'),mod:hx('#4a8fe0'),cer:hx('#d81f3a')};
const D3={};const mod=(n,f)=>{const g=new G3();f(g);D3[n]=nahr(g)};
// yoyo: osa míří ke kameře, dvě půlky, mezera pro provázek, osm kamínků, aby bylo vidět otáčení
mod('yoyo',g=>{for(const s of[1,-1]){const m=M(mX(Math.PI/2*s),mT(0,0,0));g.lat([[.10,.05],[.20,.07],[.50,.13],[.55,.20],[.555,.27],[.52,.35],[.43,.40]],36,C.zel,.95,0,m).lat([[.43,.40],[.41,.43],[.36,.43],[.34,.40]],36,C.zl,1,0,m).lat([[.34,.40],[.30,.375],[0,.36]],36,C.cokT,.8,0,m).lat([[.13,.36],[.12,.45],[.07,.48],[0,.485]],8,C.zl,1,0,m);for(let i=0;i<8;i++)g.lat([[.055,.36],[.05,.42],[0,.45]],6,i%4?C.zelS:C.malS,1,.25,M(m,mY(i/8*TAU),mT(.235,0,0)))}g.val(.12,.12,C.zl,.8,0,M(mX(Math.PI/2),mT(0,-.06,0)))});
mod('poleva',g=>{g.lat([[.47,-.34],[.575,-.2],[.59,0],[.575,.2],[.47,.34]],30,BI,1,0,mX(Math.PI/2));for(let i=0;i<7;i++){const a=i/7*TAU;g.kou(.10,BI,1,0,M(mT(Math.cos(a)*.52,Math.sin(a)*.52,.24),mS(1,1,.6)),8)}});
mod('seg',g=>g.val(1,1,BI,.35,0,mI(),7));mod('kou',g=>g.kou(1,BI,.8,0,mI(),16));
mod('kruh',g=>g.tor(.42,.075,C.zl,1));mod('tyc',g=>g.val(.045,1,C.zl,.9));
mod('bon',g=>{g.kou(.23,BI,1);for(const s of[1,-1])g.lat([[.03,.18],[.19,.40],[.15,.38],[0,.30]],9,BI,.9,0,mZ(s*Math.PI/2));g.tor(.232,.02,C.bi,.8,0,mY(1.2),20,5)});
mod('zlb',g=>{g.lat([[0,-.36],[.30,-.30],[.36,-.05],[.27,.18],[.10,.32],[0,.36]],10,C.zl,1,.12);g.lat([[.30,-.36],[.45,-.12],[.42,-.12],[.28,-.34]],14,C.cokS,.6);g.kou(.09,C.malS,1,.2,mT(0,.38,0),8)});
mod('mra',g=>{g.kou(.34,C.lek,1,0,M(mT(-.36,.36,0),mS(1.15,.9,.9)));g.kou(.2,C.lek,1,0,mT(.06,.34,0));g.kou(.25,C.lek,1,0,M(mT(.42,.42,0),mS(1,.95,1)));for(const s of[1,-1]){g.kou(.075,C.kar,1,.8,mT(.55,.5,s*.15),8);g.val(.02,.32,C.lek,.8,0,M(mT(.5,.6,s*.08),mZ(-.6),mX(s*.4)),5)}g.box(-.62,.6,-.2,-.2,.98,.2,.05,C.cu,.4)});
mod('noha',g=>g.val(.028,.36,C.lek,.8,0,mX(Math.PI),6));
mod('vosa',g=>{g.lat([[0,-.5],[.13,-.42],[.27,-.2],[.30,0],[.26,.2],[.12,.36],[0,.4]],14,(i)=>i%2?C.lek:C.kar,.95,0,mZ(Math.PI/2));g.kou(.2,C.lek,1,0,mT(-.5,.04,0));for(const s of[1,-1])g.kou(.075,C.cer,1,.7,mT(-.62,.1,s*.11),8);g.lat([[.05,.2],[.035,.36],[0,.62]],7,C.bi,1,.4,mT(.12,0,0))});
mod('kri',g=>g.kou(.3,hx('#cfe9ff'),1,.25,M(mT(0,.3,0),mS(.55,1,.12)),10));
mod('strep',g=>{for(const[x,z,h,r,t]of[[0,.1,1.05,.26,.05],[-.28,-.15,.72,.2,.28],[.27,-.1,.8,.2,-.25],[.05,.45,.6,.17,-.1],[-.05,-.5,.7,.19,.12]])g.lat([[r,0],[r*.8,h*.45],[0,h]],5,hx('#ff2347'),1,.2,M(mT(x,0,z),mZ(t)))});
mod('kost',g=>{g.box(-.62,-.62,-.62,.62,.62,.62,.09,C.cu,.35);for(const s of[1,-1])g.box(-.38,-.38,.6*s-.05,.38,.38,.6*s+.05,.04,hx('#f0d9dc'),.4)});
mod('metla',g=>{for(let i=0;i<5;i++)g.tor(.62,.032,hx('#cfd4de'),1,0,M(mY(i/5*Math.PI),mS(.72,1.25,1)),22,5);g.kou(.12,C.zl,1,0,mT(0,-.78,0),8)});
mod('mad',g=>{g.tor(.3,.065,C.cer,1,.15);g.tor(.3,.02,C.zl,1,0,mT(0,0,.07))});
mod('brana',g=>{for(let i=0;i<4;i++)g.box(-.34,i*.8,-1.6,.34,i*.8+.77,1.0,.09,i%2?C.kre:C.mal,.7);for(let i=0;i<4;i++)g.lat([[.16,0],[.1,.1],[0,.12]],6,C.zl,1,0,M(mT(0,i*.8+.4,1.0),mX(Math.PI/2)))});
mod('zele',g=>g.lat([[.95,0],[1,.12],[.9,.36],[.7,.5],[0,.53]],20,hx('#ff2f6e'),1,.18));
mod('orb',g=>{g.lat([[0,-.42],[.36,-.16],[.42,0],[.36,.16],[0,.42]],8,C.zl,1,.35);g.tor(.62,.04,C.bi,1,.6,mI(),28,6)});
mod('vlaj',g=>{g.val(.05,2.5,C.zl,1);g.kou(.12,C.zl,1,0,mT(0,2.55,0),10);g.lat([[.4,0],[.36,.1],[.1,.16]],14,C.cok,.8)});
mod('lizi',g=>{for(let i=0;i<5;i++)g.tor(.09+i*.09,.05,i%2?C.bi:BI,.9,0,mI(),26,6);g.lat([[0,-.04],[.5,-.03],[.5,.03],[0,.04]],26,BI,.8,0,mX(Math.PI/2))});
mod('dort',g=>{g.lat([[0,0],[1.1,0],[1.0,.12],[.22,.3],[.2,1.0],[2.1,1.15],[2.2,1.28],[0,1.3]],36,C.zl,1);for(const[r,y,h,k]of[[1.8,1.3,.95,C.mal],[1.3,2.25,.85,C.kre],[.82,3.1,.75,C.mal]]){g.lat([[r,y],[r,y+h-.12],[r-.12,y+h],[0,y+h]],36,k,.85);for(let i=0;i<Math.round(r*11);i++){const a=i/Math.round(r*11)*TAU;g.kou(.1,C.bi,.8,0,mT(Math.cos(a)*r,y+.08,Math.sin(a)*r),7);g.lat([[.075,0],[.07,-.2-.22*((i*7)%5)/5],[0,-.3-.22*((i*7)%5)/5]],6,C.kre,1,0,mT(Math.cos(a)*(r+.0),y+h-.05,Math.sin(a)*(r+.0)))}}g.kou(.26,C.cer,1,.1,mT(0,4.05,0));g.val(.02,.5,C.pis,.5,0,M(mT(0,4.25,0),mZ(-.4)),5)});
mod('zavoj',g=>{for(let i=0;i<14;i++){const x=-.55+i/14*1.1;g.q([x,0,.55],[x+.09,0,.55],[x+.09,1,.55],[x,1,.55],BI,.9,.35)}});
/* ===== level ===== */
const L={so:[],hk:[],bo:[],zl:[],st:[],po:[],mr:[],vo:[],me:[],ob:[],ze:[],ck:[],fo:[],ta:[]};
const zem=(a,b,y,d=-9)=>L.so.push({x:a,X:b,y:d,Y:y,g:1}),pol=(a,b,y,t=.7)=>L.so.push({x:a,X:b,y:y-t,Y:y}),bon=(...p)=>{for(let i=0;i<p.length;i+=2)L.bo.push({x:p[i],y:p[i+1],i:L.bo.length})},rada=(a,b,n,y)=>{for(let i=0;i<n;i++)bon(mix(a,b,n<2?.5:i/(n-1)),y)},obl=(a,b,n,y,h)=>{for(let i=0;i<n;i++){const t=(i+.5)/n;bon(mix(a,b,t),y+Math.sin(t*Math.PI)*h)}},hak=(x,y)=>L.hk.push({x,y});
// 1 rozjezd
zem(-14,14,0);rada(3.5,8,4,.8);zem(14,19,1.4);bon(16.5,2.3);obl(19,22,3,1.8,1.3);zem(22,38,0);L.mr.push({x:28,a:24.5,b:32});pol(25.5,28.7,2.6);rada(26.3,27.9,2,3.4);pol(30.6,33.4,4.7);L.zl.push({x:32,y:5.6});L.ck.push(35);
// 2 houpání
hak(42.5,5.6);obl(39.5,46,5,2.6,-1);zem(47,53,0);L.ck.push(48.4);bon(51.5,.8);hak(57.6,5.9);obl(54.5,60.6,4,2.8,-1);hak(64.6,5.9);obl(61.8,67.6,4,2.9,-1);L.zl.push({x:61.1,y:5.5});L.po.push({x:38,X:47,y:-3,t:1,d:1},{x:53,X:69,y:-3,t:1,d:1});zem(69,88,0);L.ck.push(71);L.mr.push({x:76,a:73.5,b:80});rada(74,79,3,.8);
// 3 polevy: karamel a máta
L.ck.push(82);L.fo.push({x:85.4,t:1,on:1});L.po.push({x:88,X:97,y:-.12,t:1});obl(89,96,4,.8,1.4);zem(97,108.6,0);pol(99.1,104.2,4.5);L.ko={x:100.3,y:5.12,x0:100.3,y0:5.12,vx:0,vy:0};L.de={x:102.3};L.fo.push({x:106.4,t:2,on:0});L.po.push({x:108.6,X:117.6,y:-.12,t:2});obl(109.6,116.6,4,.8,1.4);zem(117.6,157,0);L.ck.push(119.5);
// 4 pás: jede sám
L.be=[126,198.500];for(const x of[137,149])L.st.push({x,y:0});rada(130,134,3,.8);obl(134.5,139.5,3,1.4,1.2);obl(146.5,151.5,3,1.4,1.2);zem(161,168,1.2);obl(156.8,161.4,3,1.8,1.2);L.ob.push({x:174.4,y:3.3});bon(171.5,3.6);bon(177.5,4.8,180.5,4.2);zem(179,199,0);L.ze.push({x:185.5,y:0});for(let i=0;i<4;i++)bon(186.4+i*1.0,2.6+i*1.15-i*i*.1);pol(192,200,4.6);rada(195,199,3,5.4);
// 5 vosa, madlo a brána, poslední houpání
zem(199,223,0);L.ck.push(204);L.vo.push({x:210,y:1.15});L.ma={x:216.3,y:1.7};L.br={x:219.4};L.so.push({x:218.95,X:219.85,y:3.2,Y:16,w:1});hak(227.4,5.8);obl(224.4,230.4,4,2.8,-1);hak(234.4,5.8);obl(231.6,237,4,2.8,-1);L.zl.push({x:230.9,y:5.7});L.po.push({x:223,X:239,y:-3,t:2,d:1});zem(239,275,0);L.ck.push(241);L.mr.push({x:246,a:243.5,b:250},{x:249,a:243.5,b:250});L.me.push({x:253.5,y:3.1,r:2.0});rada(244,250,3,.8);L.cil=261;
/* ===== statická scéna po dílech ===== */
const DILY=[];(()=>{const DL=16,B={},K=x=>{const i=Math.floor(x/DL);return B[i]??=new G3()};
 for(const s of L.so){for(let x=s.x;x<s.X-.01;){const X=Math.min(s.X,Math.floor(x/4+1.0001)*4),g=K((x+X)/2),z=-2.6,Z=1.15,a=x,b=X;
  if(s.w){for(let y=s.y;y<s.Y;y+=1.2)g.box(a,y,z,b,Math.min(s.Y,y+1.17),Z,.1,C.cok,.75);x=X;continue}
  const bot=Math.max(s.y,s.Y-(s.g?7:9)),be=s.g&&a>=L.be[0]-.1&&b<=L.be[1]+2;
  // poleva nahoře
  g.box(a,s.Y-.2,z-.06,b,s.Y,Z+.07,.07,be?C.lek:s.g?C.kre:C.malS,be?.8:.75);
  if(be)for(let q=a+.2;q<b-.1;q+=.8)g.box(q,s.Y-.02,z,q+.34,s.Y+.012,Z+.08,.01,C.zl,.9,.12);
  else for(let q=a+.14;q<b-.1;q+=.29){const h=.14+rs()*.42;if(rs()<.8)g.lat([[.115,0],[.105,-h],[.06,-h-.09],[0,-h-.11]],7,s.g?C.kre:C.malS,.85,0,mT(q,s.Y-.13,Z+.02))}
  // vrstvy dortu nebo tabulka čokolády
  if(s.g){let y=s.Y-.2,i=0;while(y>bot){const h=[1.25,.22,1.0,.3][i%4],k=[C.cok,C.mal,C.cokS,C.kre][i%4];if(i%2)g.box(a,y-h,z,b,y,Z,.05,k,.55);else for(let q=a;q<b-.01;q+=2)g.box(q,y-h,z,Math.min(b,q+2),y,Z,.06,k,.35);y-=h;i++}}
  else{for(let q=a;q<b-.01;q+=1){const e=Math.min(b,q+1);if(e-q<.1)continue;g.box(q,bot,z,e,s.Y-.2,Z,.07,C.cok,.85);if(e-q>.6)g.box(q+.17,bot+.1,Z-.05,e-.17,s.Y-.34,Z+.05,.05,C.cokS,.9)}}
  x=X}}
 // pozadí: noční cukrárna s regály, okny a lustry
 for(let i=-2;i<25;i++){const x=i*12,g=K(x+5.9);g.box(x,-9,-11.6,x+12,17,-11,.02,hx('#5a1c3c'),.3);for(const q of[0,6]){g.box(x+q+.5,-8.5,-11.1,x+q+5.500,-1.4,-10.8,.12,hx('#6d2448'),.5);g.box(x+q-.12,-9,-11,x+q+.12,17,-10.6,.05,C.zl,.9)}
  g.box(x,-1.2,-11,x+12,-.9,-10.3,.08,C.zl,.9);
  if(((i%3)+3)%3===1){for(let r=0;r<2;r++){const X=x+3+r*6;g.box(X-1.9,.6,-11,X+1.9,9.4,-10.7,.05,hx('#1c3272'),.9,.35);g.lat([[1.9,0],[1.9,.3],[0,.3]],28,hx('#1c3272'),.9,.35,M(mT(X,9.3,-11),mX(Math.PI/2)));for(const w of[-1.9,0,1.9])g.box(X+w-.1,.4,-10.8,X+w+.1,9.6,-10.5,.04,C.zl,.9);for(const h of[.5,3.6,6.6,9.4])g.box(X-1.95,h-.08,-10.8,X+1.95,h+.08,-10.5,.04,C.zl,.9);g.tor(1.9,.1,C.zl,.9,0,mT(X,9.3,-10.65),30,6)}}
  else for(let r=0;r<3;r++){const y=.4+r*3.3;g.box(x+.7,y-.18,-11,x+11.3,y,-8.9,.06,hx('#7a4128'),.6);g.box(x+.7,y-.22,-8.95,x+11.3,y+.03,-8.85,.03,C.zl,.95);for(let q=0;q<6;q++){const X=x+1.7+q*1.75,k=[C.mal,C.pis,C.kar,C.fia,C.mod,C.kre][rs()*6|0],t=rs();const m=mT(X,y,-9.8);if(t<.36){g.lat([[.5,0],[.55,.2],[.55,1.2],[.35,1.5]],14,k,.95,.05,m);g.lat([[.4,1.45],[.42,1.65],[.1,1.75],[.1,1.9],[0,1.95]],14,C.zl,1,0,m)}else if(t<.62){g.lat([[.5,0],[.12,.1],[.1,.55],[.75,.62],[.75,.68],[0,.68]],18,C.zl,1,0,m);g.lat([[.6,.68],[.6,1.15],[.5,1.25],[0,1.25]],18,k,.7,0,m);g.kou(.14,C.cer,1,0,mT(X,y+1.35,-9.8),8)}else if(t<.85){for(let w=0;w<3;w++)g.lat([[.36-w*.03,0],[.45-w*.03,.1],[.45-w*.03,.18],[.36-w*.03,.24],[.42-w*.03,.3],[.42-w*.03,.4],[0,.52]],12,[k,C.malS,C.pis][w],.7,0,mT(X,y+w*.46,-9.8))}else{for(let w=0;w<3;w++){g.val(.03,1.2,C.bi,.5,0,mT(X-.35+w*.35,y,-9.8),5);g.lat([[0,-.05],[.3,-.05],[.3,.05],[0,.05]],14,[k,C.cer,C.kar][w],.9,0,M(mT(X-.35+w*.35,y+1.4,-9.8),mX(Math.PI/2)))}}}}
  // lustr
  const X=x+6;g.val(.03,8,C.zl,.8,0,mT(X,8.9,-5),6);g.lat([[.08,1.0],[.2,.85],[.95,.1],[1,0],[.9,.02],[.1,.7]],22,C.zl,1,0,mT(X,8,-5));g.kou(.3,hx('#ffe2a8'),1,1,mT(X,8.1,-5),12)}
 // věci v popředí a okolo: háky, trubka od desky k fontáně, sloupky fontán, výztuhy
 for(const h of L.hk){const g=K(h.x);g.val(.05,14,C.zl,.9,0,mT(h.x,h.y+.45,-.0),8);g.kou(.12,C.zl,1,0,mT(h.x,h.y+.5,0),10)}
 for(const f of L.fo){const g=K(f.x),k=f.t===1?C.kar:C.mat;g.box(f.x-1,5.3,-1.4,f.x+1,6.1,1.1,.14,C.cok,.9);g.box(f.x-.8,5.1,-1.1,f.x+.8,5.32,.95,.05,C.zl,1);g.kou(.35,k,1,.5,mT(f.x,5.75,1.1),14);g.tor(.36,.06,C.zl,1,0,mT(f.x,5.75,1.2));g.val(.12,12,C.zl,.9,0,mT(f.x,6,-.4),8);g.box(f.x-.9,-.01,-1.5,f.x+.9,.03,1.1,.01,k,.9,.35)}
 {const g=K(L.br.x);g.box(L.br.x-.75,-.02,-2.7,L.br.x-.45,3.3,1.3,.06,C.zl,1);g.box(L.br.x+.45,-.02,-2.7,L.br.x+.75,3.3,1.3,.06,C.zl,1);g.box(L.br.x-.8,3.1,-2.7,L.br.x+.8,3.45,1.35,.08,C.zl,1);for(let q=L.ma.x;q<L.br.x-.6;q+=.32)g.tor(.13,.035,C.zl,1,0,mT(q+.3,L.ma.y+.55+(q-L.ma.x)*.42,-1.2),10,5)}
 for(let x=140;x<L.be[1];x+=9){const g=K(x);for(const z of[-1.8]){g.val(.09,1.3,C.zl,.9,0,mT(x,x>157&&x<179?-4:0,z-1.2),8)}}
 for(const i in B)DILY.push({x:i*DL,X:(+i+1)*DL,o:nahr(B[i])})})();
for(const p of L.po){const g=new G3(),n=Math.ceil((p.X-p.x)/.6);for(let i=0;i<n;i++){const a=mix(p.x,p.X,i/n),b=mix(p.x,p.X,(i+1)/n);g.q([a,0,1.1],[b,0,1.1],[b,0,-2.6],[a,0,-2.6],BI,1,.12);g.q([a,-5,1.1],[b,-5,1.1],[b,0,1.1],[a,0,1.1],BI,1,.1)}p.o=nahr(g)}
