/* rekvizity světů: h = věc, za kterou se chytá provázek, v = kontrolní bod místo vlajky (rozsvítí se), t = místo střepů. Každý svět má vlastní */
const REK=[];REK[11]={h:'hakm',v:'vlam',t:'trnm',vy:2.2};
const vlaR=c=>{const r=REK[SW];dr(r.v,mT(c.x,0,-1.35),c.on?BI:[.42,.42,.46],c.on?.16:0);if(c.on)zar(c.x,r.vy||2.4,-1.0,1.6,C.zelS,.6)};
/* závora: cestu dál otevře až splněný úkol, přeskočit ani přeletět ji nejde. W = věci, které musí být hotové (.o) */
mod('zvrP',g=>{for(let i=0;i<4;i++)g.tor(.2,.055,C5[i%2?'cer':'pap']||C.bi,1,.12,M(mT(0,.13+i*.25,0),mY(i%2?Math.PI/2:0)),14,6)});
REK[4]={zv:'zvrP'};
const zavR=(x,Y,...W)=>{const s={x:x-.18,X:x+.18,y:Y,Y:60,w:1,dy:1,vyp:0};L.so.push(s);(L.zr??=[]).push({x,Y,s,W,u:0,n:0})},
 /* čím se level hraje: druh věci a jaká část se v každém úseku musí opravdu použít. Druhy: hk háčky, ze želé, jez polevy, be pásy, vo vosy, dy.x plošiny, ostatní podle t v seznamu světa */
 UKL={1:[['hk',.5]],2:[['jez',1],['hk',.5]],3:[['ze',.5]],4:[['jez',1],['hk',.5]],5:[['be',1]],6:[['vo',.5],['hk',.5]],7:[['hk',.5]],8:[['hk',.5]],
 13:[['dy.pis',.3],['hk',.5]],14:[['hk',.5]],15:[['dy.obt',.3]],17:[['dy.pan',.4]],
 20:[['dy.bli',.4]],22:[['bub',.5]],23:[['dy.str',.4]],24:[['trb',.4]],26:[['gra',1]],28:[['dy.bli',.3]],
 30:[['dy.bpl',.4]],34:[['por',.6]],35:[['tec',.5]],37:[['ram',1]],
 42:[['dy.str',.4]],43:[['dy.pmo',.4]],44:[['dy.kar',.3]],45:[['dy.let',1]],47:[['hk',.5]],
 50:[['dy.ruc',.3]],51:[['dy.kol',.2]],52:[['dy.zbo',.3]],53:[['dy.kyp',.5]],55:[['dy.dvi',.3]],56:[['dy.psk',.5]],57:[['stp',.5]],
 61:[['dy.kra',.3]],62:[['dy.rap',.5]],63:[['dy.ten',.2]],64:[['dy.kra',.3]],65:[['dy.sko',1]],66:[['dy.zrc',.3]],68:[['dy.zai',.04]],
 70:[['trb',.5]],72:[['dy.vag',.3]],73:[['dy.blk',.3]],74:[['dy.tax',.4]],77:[['bst',1]],
 80:[['hk',.5]],81:[['dy.krk',.4]],83:[['kvt',.5]],84:[['dy.klj',.2]],85:[['dy.plj',.3]],87:[['dy.bal',1]],
 94:[['vym',.5]],96:[['prv',1]],98:[['dy.sch',1]],
 100:[['try',.4]],101:[['dy.pisq',.5]],102:[['ven',1]],103:[['set',1]],104:[['trb',1]],105:[['kla',1]],106:[['ina',.5]],107:[['dy.matq',.5]],108:[['dy.vorq',1]],
 111:[['pru',.3]],113:[['spu',.5]],114:[['med',.4]],115:[['dy.plam',.3]],116:[['vir',.5]],118:[['pon',1]]},
 ukVec=k=>k.startsWith('dy.')?L.dy.filter(s=>s.k===k.slice(3)):k==='jez'?L.po.filter(p=>!p.d):k==='be'?L.be:['hk','ze','vo'].includes(k)?L[k]:SW<2&&SW?[]:(L[['','','w3','w4','w5','w6','w7','w8','w9','wz','wq','wm'][SW]]||[]).filter(w=>w.t===k&&!w.jen),
 ukX=o=>Array.isArray(o)?o[0]:o.X!==undefined&&o.k?(o.x+o.X)/2:o.x??0,
 zavSt=()=>{for(const s of L.so){if(s.w&&s.Y>=6.9&&!s.kom)s.Y=60;/* silná překážka je pevná ze všech stran */if(!s.g&&!s.w&&!s.dy&&s.Y-s.y>=1.15)s.pd=1}if(DE)return;const zem9=L.so.filter(s=>s.g).sort((a,b)=>a.x-b.x),za=x=>zem9.find(s=>s.x>x);
  if(STAV_!==48)for(const w of L.w5)if(w.ln){const g=za(w.s.x+1);if(g)zavR(g.x+.9,g.Y,w)}
  L.uk=[];for(const[k,c]of[...(UKL[typeof L.i9==='number'?L.i9:-1]||[]),...(L.tk.some(t=>t.t==='spl')?[['dy.spl',1]]:[])]){const U=new Map();for(const o of ukVec(k)){const x=ukX(o),g=za(k==='pon'?o.X-1:x),b=g?g.x+.9:L.cil-6;if(b>L.cil-4)continue;if(!U.has(b))U.set(b,{x:b,Y:g?g.Y:0,V:[]});U.get(b).V.push(o);L.uk.push([k,o])}for(const u of U.values()){zavR(u.x,u.Y,...u.V);const z=L.zr.at(-1);z.kolik=Math.max(1,Math.ceil(u.V.length*c-.001));z.kd=k}}},
 /* co se zrovna opravdu použilo */
 ukUz=dt=>{const p=Q.up9??={x:P.x,vy:0},sk=Math.abs(P.x-p.x)>1.6;for(const[k,o]of L.uk||[]){if(o.po)continue;let a=0;if(k==='hk')a=P.la?.t==='hk'&&P.la.h===o;else if(k==='kla')a=P.la?.h===o.h;else if(k==='ze')a=T-(o.t??-9)<.1;else if(k==='vo')a=o.pr>0;else if(k==='be')a=P.run&&P.x>o[0]&&P.x<o[1];else if(k==='jez')a=P.gr&&P.gl===o.t&&P.x>o.x&&P.x<o.X;else if(k.startsWith('dy.'))a=P.gr&&P.na===o;
   else if(k==='bub')a=p.vy<-1&&P.vy>6&&Math.abs(P.x-o.x)<1.9;else if(k==='trb')a=SW===2?!P.gr&&P.vy>1.5&&Math.abs(P.x-o.x)<1.3:SW===7?P.tr8===o:Q.po11?.w===o;else if(k==='gra')a=P.gr&&P.x>o.x&&P.x<o.X;else if(k==='por')a=sk&&Math.abs(p.x-o.x)<1.5;else if(k==='tec')a=o.z>0;else if(k==='ram')a=o.o;
   else if(k==='stp'||k==='vym'||k==='ven'||k==='spu')a=o.pr>0;else if(k==='bst')a=P.gr&&Math.abs(P.x-o.x)<1.4;else if(k==='kvt')a=o.in>0;else if(k==='prv')a=sk&&Math.abs(P.x-o.k)<1;else if(k==='try')a=o.f>0&&!P.gr&&Math.abs(P.x-o.x)<1&&P.y-RY>o.y+.3;else if(k==='set')a=o.f===1;else if(k==='ina')a=o.z;else if(k==='pru')a=P.x>o.x&&P.x<o.X&&P.y>o.y&&P.y<o.Y;else if(k==='med')a=T-(o.s||-9)<.1;else if(k==='vir')a=Q.vi12?.w===o;else if(k==='pon')a=Q.pn12===o;if(a){if(Array.isArray(o))o.po=1;else o.po=1}}p.x=P.x;p.vy=P.vy},
 zavK=dt=>{if(Q.cas<dt*2.5)for(const[,o]of L.uk||[])o.po=0;ukUz(dt);for(const z of L.zr||[]){const o=z.kolik?z.W.filter(w=>w.po).length>=z.kolik:z.W.every(w=>w.o);z.u=mix(z.u,o?1:0,Math.min(1,dt*5));z.s.vyp=o?1:0;if(o&&!z.n){z.n=1;if(Math.abs(P.x-z.x)<12)zvuk('spinac',.5)}if(!o&&z.n)z.n=0;if(!o&&P&&Math.abs(P.x-z.x)<1.4&&P.x<z.x&&!(z.h>T)){z.h=T+5;const u=LVS[L.i9]?.p||['Splň úkol','Finish the task'];rad(ntx([`Závora se otevře až po úkolu. Vrať se kousek zpátky: ${u[0][0].toLowerCase()+u[0].slice(1)}.`,`The gate opens after the task. Go back a little: ${u[1][0].toLowerCase()+u[1].slice(1)}.`]),3.4)}}},
 zavKr=vi=>{for(const z of L.zr||[])if(vi(z.x)&&z.u<.97){const m=REK[SW]?.zv;for(let j=0;j<3;j++){const Z=-1.1+j*1.05;if(m)for(let y=0;y<9;y++)dr(m,M(mT(z.x+Math.sin(T*1.4+j+y*.35)*.05*(1+y*.1),z.Y+y+z.u*9,Z)));}zar(z.x,z.Y+1.2,.8,1.5,C.cer,.35*(1-z.u),0,2)}};
