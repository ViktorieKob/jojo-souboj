/* rekvizity světů: h = věc, za kterou se chytá provázek, v = kontrolní bod místo vlajky (rozsvítí se), t = místo střepů. Každý svět má vlastní */
const REK=[];REK[11]={h:'hakm',v:'vlam',t:'trnm',vy:2.2};
const vlaR=c=>{const r=REK[SW];dr(r.v,mT(c.x,0,-1.35),c.on?BI:[.42,.42,.46],c.on?.16:0);if(c.on)zar(c.x,r.vy||2.4,-1.0,1.6,C.zelS,.6)};
/* závora: cestu dál otevře až splněný úkol, přeskočit ani přeletět ji nejde. W = věci, které musí být hotové (.o) */
mod('zvrP',g=>{for(let i=0;i<4;i++)g.tor(.2,.055,C5[i%2?'cer':'pap']||C.bi,1,.12,M(mT(0,.13+i*.25,0),mY(i%2?Math.PI/2:0)),14,6)});
REK[4]={zv:'zvrP'};
const zavR=(x,Y,...W)=>{const s={x:x-.18,X:x+.18,y:Y,Y:60,w:1,dy:1,vyp:0};L.so.push(s);(L.zr??=[]).push({x,Y,s,W,u:0,n:0})},
 /* po postavení levelu: k úkolům, které šlo přeskočit, přidá závoru na druhém břehu; vysoké brány protáhne až ke stropu */
 zavSt=()=>{for(const s of L.so)if(s.w&&s.Y>=6.9)s.Y=60;if(DE)return;for(const w of L.w5)if(w.ln){const g=L.so.filter(s=>s.g&&s.x>w.s.x+1).sort((a,b)=>a.x-b.x)[0];if(g)zavR(g.x+.9,g.Y,w)}},
 zavK=dt=>{for(const z of L.zr||[]){const o=z.W.every(w=>w.o);z.u=mix(z.u,o?1:0,Math.min(1,dt*5));z.s.vyp=o?1:0;if(o&&!z.n){z.n=1;zvuk('spinac',.6)}if(!o&&z.n)z.n=0;if(!o&&P&&P.x>z.x-1.4&&P.x<z.x&&!(z.h>T)){z.h=T+5;rad(ntx(['Nejdřív splň úkol, pak se cesta otevře.','Finish the task first, then the way opens.']),2.4)}}},
 zavKr=vi=>{for(const z of L.zr||[])if(vi(z.x)&&z.u<.97){const m=REK[SW]?.zv;for(let j=0;j<3;j++){const Z=-1.1+j*1.05;if(m)for(let y=0;y<9;y++)dr(m,M(mT(z.x+Math.sin(T*1.4+j+y*.35)*.05*(1+y*.1),z.Y+y+z.u*9,Z)));}zar(z.x,z.Y+1.2,.8,1.5,C.cer,.35*(1-z.u),0,2)}};
