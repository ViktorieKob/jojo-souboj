/* ===== SLAVNOSTNÍ UKÁZKA SCHOPNOSTI, jeviště =====
   Yoyo přijede na skutečné jeviště a předvede svůj speciál, provázek svůj švih a vlastnost. Všechno dělá herní kód, řídí to jen scénář, takže když se schopnost změní, změní se i ukázka.
   Texty, tlačítka a pořadí jsou v ukazkaveci.js. SLV = běžící ukázka: typ y/s, b = kdy yoyo dojelo, cb(co, číslo) hlásí změnu textu a konec. */
let SLV=null;const LVY={r:[],f(){zem(-14,40);L.cil=64}},SLX=10;
const slM=(d,o)=>{mrav(SLX+d,SLX+d-.35,SLX+d+.35);const m=Object.assign(L.mr.at(-1),{v9:.5,X:SLX+d,s:-1,pr:0},o);return m},slV=(d,y)=>{vos(SLX+d,y);Object.assign(L.vo.at(-1),{X:SLX+d,Y:y,pr:0,f:0})},slB=(d,y,i=0)=>L.bo.push({x:SLX+d,y,X0:SLX+d,Y0:y,i,pr:0,le9:0}),
 slObj=(x,y)=>{jis(x,y,10,C.bi,3,.08);zar(x,y,.3,1.4,C.bi,.6)},slSrd=(x=P.x,y=P.y+2.2)=>{sbCel('srd',x,y,C.cer);jis(x,y,16,C.cer,5,.12);cink(660,.06,.6);cink(880,.05,.8)};
/* speciály: e = koho postavit, k(t) = co dělat t vteřin po dojetí, d = délka, w = kdy speciál spustit */
const SLSP={
 stit:{w:.6,d:4.6,e(){SLV.m=slM(6)},k(t){if(t>1.3&&!SLV.n){SLV.n=1;Object.assign(SLV.m,{a:SLX-.5,b:SLX+7,v9:4.4,s:-1})}if(SLV.n&&P.im>0){SLV.m.s=1;SLV.m.v9=2;SLV.m.a=SLX+5}}},
 lekarna:{w:2.5,d:4.8,e(){SLV.m=slM(5.5)},k(t){if(t>.3&&!SLV.n){SLV.n=1;Object.assign(SLV.m,{a:SLX-.5,b:SLX+7,v9:5,s:-1})}if(P.im>0&&SLV.n===1){SLV.n=2;SLV.m.s=1;SLV.m.v9=2.4;SLV.m.a=SLX+5;for(let i=0;i<14;i++)jis(P.x,P.y+.4,1,C.cer,5,.16)}},po(){slSrd()}},
 uskok:{w:.6,d:4.4,e(){slM(4);slM(6.6);L.st.push({x:SLX+5.3,y:0,pr:0})},k(t){K.x=t>1.1&&P.x<SLX+9?.9:0}},
 stopky:{w:.9,d:4.8,e(){for(const d of[3.2,5,6.8])slM(d,{a:SLX+2.4,b:SLX+7.6,v9:3.4,s:d>5?-1:1});slV(3.6,2.7)},k(t){sl1('p',2.6,t,slSv);sl1('q',3.4,t,slSv)}},
 magnet:{w:.8,d:4,e(){for(let i=0;i<14;i++){const a=i/13*Math.PI;slB(Math.cos(a)*(3.6+i%3*1.1),.8+Math.sin(a)*(1.6+i%3*.7),i)}},k(){}},
 zlato:{w:.6,d:4.6,e(){for(let i=0;i<9;i++)slB(2.5+i*.85,.8+(i%2)*.35,i)},k(t){K.x=t>1.1&&P.x<SLX+11?.8:0;if(Q.zc>(SLV.zc||0)){SLV.zc=Q.zc;jis(P.x,P.y+1,7,C.zl,4,.13);cink(1318+Q.zc*20,.03,.3)}}},
 odraz:{w:.6,d:4.6,e(){SLV.m=slM(3.6);slM(-3)},k(t){K.x=t>1.1&&t<3.4?P.x<SLX+3?.8:-.5:0}},
 jed:{w:.6,d:4.4,e(){slM(3.6);slM(5.2);slM(6.8)},k(t){K.x=t>1.1&&P.x<SLX+9?.75:0}},
 ohen:{w:.6,d:5.6,kx:-.4,e(){for(const d of[-3.4,-4.6,-5.8])slM(d,{v9:0})},k(t){K.x=t>1&&P.x<SLX+7?.85:0;if(t>1.5&&!SLV.n){SLV.n=1;for(const m of L.mr)Object.assign(m,{a:SLX-7,b:SLX+9,v9:3.3,s:1})}}},
 zkrat:{w:.6,d:4.2,e(){slM(3);slM(6);slM(8);slV(5,2.8)},k(t){sl1('p',1.7,t,slSv)}},
 _:{w:.7,d:4.2,e(){slM(3.2);slM(5);slM(-2.9);if(!['vlna'].includes(spD(vyb().ab)))slV(1.9,2.9)},k(){}}};
const sl1=(k,w,t,f)=>{if(t>=w&&!SLV.o[k]){SLV.o[k]=1;f()}},slSv=()=>{P.dir=1;K.y=0;K.p=K.pt=1;SLV.pu=.12};
/* první švih ukáže druh provázku */
const slTy=(ty,r)=>{const a=Math.max(2,Math.min(r-.5,4.6));if(ty==='smy'){slV(1.7,2.7)}else if(ty==='harp'){slM(r*.4);slM(r*.66);slM(r*.92)}else if(ty==='odr'){slM(a*.7);slM(a*.7+2.4);slM(a*.7+4.8)}else if(ty==='bic'||ty==='kruh'){slM(a);slM(a+1.15);slM(a-1.15)}else slM(a)};
/* druhý švih ukáže vlastnost */
const SLFX={sbirka:r=>{for(let i=0;i<4;i++)slB(r*(.34+.15*i),RY+.1,i);L.hr.push({x:SLX+r*.62,y:RY+.35,pr:0});L.zl.push({x:SLX+r*.92,y:RY+.35,pr:0})},coin:r=>slM(r*.8),odraz:r=>{for(const k of[.4,.66,.92])L.st.push({x:SLX+r*k,y:0,pr:0})},pali:r=>{const a=r*.7;slM(a);slM(a+1.2);slM(a+2.1)},mraz:r=>{slM(r*.6);for(const d of[4.4,6])slM(d,{a:SLX+3.2,b:SLX+7,v9:4,s:1})},blesk:r=>{slM(r*.7);slM(r*.7+4.4)},oprava:r=>slM(r*.8),toc:r=>slV(Math.min(2.6,r*.6),3.4),treti:r=>{for(let i=0;i<5;i++)slM(r*.45+i*.62)},jiskra:r=>slM(r*.8)};
function slvSc(){for(const k of['mr','vo','st','bo','hr','zl'])L[k]=[];novy();SLV.o={};SLV.t=SLV.n=SLV.zc=SLV.pu=SLV.zp=0;SLV.b=null;SLV.m=null;SLV.zl9=[0,0,0];FXp=[];RO1=[];SB1=[];cam.x=SLX-1;cam.y=1.2;P.x=SLX-9;for(const o of P.oc)o[0]=o[2]=P.x;const V=vyb();
 if(SLV.typ==='y'){let a=spD(V.ab);SLV.S=SLSP[a]||SLSP._;SLV.S.e()}else{slTy(V.ty,V.sv)}}
/* vrací, jak rychle má čas běžet (zpomalení ve chvíli, kdy se schopnost ukáže) */
function slvKrok(dt){const S=SLV,V=vyb();S.t+=dt;P.dir=S.b===null?1:P.dir;if(S.pu>0&&(S.pu-=dt)<=0)K.p=0;S.zp=Math.max(0,S.zp-dt);
 if(S.b===null){const d=SLX-P.x;K.x=d>1.5?.95:d>.15?.3:0;if(d<=.35&&Math.abs(P.vx)<1.2||S.t>3){S.b=S.t;K.x=0;S.cb('text',0)}return 1}
 const t=S.t-S.b;K.x=0;
 if(S.typ==='y'){const q=S.S;q.k(t);sl1('sp',q.w,t,()=>{Q.nb=V.nb;K.st=1;S.zp=.5;q.po?.();jis(P.x,P.y,26,C.zl,7,.13)});sl1('pas',q.d,t,()=>{S.cb('text',1);if(V.pas==='life')slSrd();else if(V.pas==='pick'||V.pas==='orb')for(let i=0;i<8;i++){const a=i/8*TAU;L.bo.push({x:P.x+Math.cos(a)*2.6,y:P.y+1.4+Math.sin(a)*1.3,i,pr:0,le9:1})}else if(P.gr){K.j=K.jt=1;SLV.sk=.25;jis(P.x,P.y,16,C.zl,5,.12)}});if(S.sk>0&&(S.sk-=dt)<=0)K.j=0;sl1('kon',q.d+2.8,t,()=>S.cb('konec'))}
 else{const F=curS().fx,f=SLFX[F];sl1('a',.55,t,()=>{S.zp=.45;slSv()});
  if(f){sl1('b',2.4,t,()=>{L.mr=L.mr.filter(m=>m.pr);L.vo=[];f(V.sv);for(const A of[L.mr,L.vo,L.st,L.bo,L.hr,L.zl])for(const o of A)if(!o.pr)slObj(o.X??o.x,o.Y??o.y??.5);S.cb('text',1);cink(988,.04,.4)});
   if(F==='toc')sl1('j',3.15,t,()=>{K.j=K.jt=1;S.sk=.25});if(S.sk>0&&(S.sk-=dt)<=0)K.j=0;
   sl1('c',3.45,t,()=>{if(F==='treti')P.kr=2;S.zc=Q.zc;S.zp=.45;slSv()});
   if(t>3.5&&!S.n&&P.hit>0){S.n=1;if(F==='oprava')slSrd();if(F==='jiskra'){const m=L.mr.find(m=>m.pr);for(let i=0;i<2;i++)L.bo.push({x:(m?.X??P.x+2)+i*.4,y:1.2+i*.5,i,pr:0,le9:1})}if(F==='coin')cink(1568,.05,.5)}}
  sl1('kon',f?6.4:3.4,t,()=>S.cb('konec'))}
 return S.zp>0?.42:1}
