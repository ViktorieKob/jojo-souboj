/* ===== obraz ===== */
const LS=nrm([-.42,.80,.62]);let hB='',hZ='';
function lanko(p,k=C.bi,r=.05){for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],dx=b[0]-a[0],dy=b[1]-a[1],dz=(b[2]||0)-(a[2]||0),l=Math.hypot(dx,dy,dz);if(l<1e-3)continue;dr('seg',M(mT(a[0],a[1],a[2]||0),mZ(Math.atan2(dy,dx)-Math.PI/2),mX(Math.asin(cl(dz/l,-1,1))),mS(r,l*1.04,r)),k)}}
function kresli(dt){FR=[];GW=[];const sb=ST==='sbirka',me=ST==='menu'||sb,vi=x=>Math.abs(x-cam.x)<14.5;
 // kamera
 const cx=me?3.4:P.x+(P.run?4.2:P.dir*1.7),cy=me?1.35:Math.max(2.35,P.y+.75+(P.la?.t==='hk'?.8:0)+(P.x>95&&P.x<104&&L.ko.y>3?1.05:0));const k=1-Math.exp(-dt*(P.run?7:4.2));cam.x=mix(cam.x,cx,k);cam.y=mix(cam.y,cy,1-Math.exp(-dt*3.4));cam.z=mix(cam.z,me?1:0,1-Math.exp(-dt*3));if(ST==='konec')cam.x=mix(cam.x,L.cil+1.5,k);
 const z=mix(17.2,8.6,cam.z),E=[cam.x,cam.y+mix(1.5,.75,cam.z),z],VP=mm(persp(.545,W/H,.5,60),oko(E,[cam.x,cam.y-.15,0]));
 const lc=[Math.round(cam.x*8)/8,cam.y,-1],LM=mm(orto(17,13,1,60),oko([lc[0]+LS[0]*30,lc[1]+LS[1]*30,lc[2]+LS[2]*30],lc));
 // hráč
 if(sb){SB.t+=dt;const zam=SB.s>0,q=zam?0:POL()[SB.i],k=1-Math.pow(1-Math.min(1,SB.t*3.2),3);dr('stoj',mT(1.35,0,0),zam?[.3,.3,.35]:BI);vec(SB.z,q,M(mT(1.35,.7,0),mY(SB.z===2?-.5+Math.sin(T*.8)*.35:T*.7),mS(.6+.4*k)),SB.z>1||mam(SB.z,q));zar(1.35,1.4,-1.2,2.4,C.kar,.3);if(!zam&&mam(SB.z,q))for(let i=0;i<7;i++){const a=(T*.35+i*.143)%1;zar(1.35+Math.sin(i*2.4+T*.6)*1.1,.8+a*1.6,Math.cos(i*2.4)*.6,.09*Math.sin(a*Math.PI)+.01,C.zl,1)}}
 else if(!P.mr){const s=P.sq,bl=P.im>0&&Math.sin(T*40)>0;if(!bl){const m=M(mT(P.x,P.y-s*.3,0),mY(me?-.55+Math.sin(T*.7)*.25:-.3*(P.dir>0?1:.2)),mX(.12),mS(1+s*.5,1-s,1+s*.3));dr(YO[sv.y].m,mm(m,mZ(me?T*-1.6:P.rot)));if(P.gl)dr('poleva',mm(m,mZ(P.rot)),KB[P.gl],.12);if(P.st)zar(P.x,P.y,.4,1.25,C.zelS,.5,1)}
  if(P.la){const b=bod(P.la),n=12,v=Math.hypot(b[0]-P.x,b[1]-P.y),pr=P.la.t==='hk'?Math.max(0,P.la.L-v):0,p=[];for(let i=0;i<=n;i++){const t=i/n;p.push([mix(P.x,b[0],t),mix(P.y,b[1],t)-Math.sin(t*Math.PI)*pr*.6,0])}lankoP(p,sv.p);zar(b[0],b[1],.2,.7,C.zelS,.7)}
  else if(P.sv>0){const p=[];for(let i=0;i<=12;i++){const t=i/12;p.push([P.x+P.dir*P.sd*t,P.y+Math.sin(t*7+P.sv*30)*.22*t*(1-t)*3,0])}lankoP(p,sv.p);zar(p[12][0],p[12][1],.1,.6,C.zelS,.9)}else lankoP(P.oc.map((q,i)=>[q[0],q[1],i*.03]),sv.p,.042)}
 // věci
 for(const b of L.bo)if(!b.pr&&vi(b.x))dr('bon',M(mT(b.x,b.y+Math.sin(T*2.4+b.i)*.07,0),mZ(.5),mY(T*2+b.i)),BB[b.i%5],.1);
 for(const q of L.zl)if(!q.pr&&vi(q.x)){dr('zlb',M(mT(q.x,q.y+Math.sin(T*2)*.1,0),mY(T*1.4)),BI,.1);zar(q.x,q.y,-.3,1.5,C.zl,.55)}
 for(const h of L.hk)if(vi(h.x)){const a=P.cil?.h===h||P.la?.h===h;dr('kruh',M(mT(h.x,h.y,0),mY(P.la?.h===h?0:Math.sin(T+h.x)*.4)),BI,a?.5:.1);if(P.cil?.h===h)zar(h.x,h.y,.3,1+.08*Math.sin(T*8),C.zelS,.9,1);zar(h.x,h.y,-.2,1.2,C.zl,a?.6:.25)}
 for(const m of L.mr)if(vi(m.X)&&!(m.pr>.45)){const q=m.pr?1-m.pr/.45:1,b=mm(mT(m.X,0,0),m.s>0?mI():mY(Math.PI));dr('mra',M(b,mT(0,Math.abs(Math.sin(T*14))*.04,0),mS(1+(1-q)*.5,Math.max(.12,q),1)));if(!m.pr)for(let i=0;i<6;i++)dr('noha',M(b,mT(-.25+(i%3)*.27,.32,i<3?.16:-.16),mX(i<3?-.55:.55),mZ(Math.sin(T*14+i*2.1)*.5)))}
 for(const v of L.vo)if(vi(v.X)&&!(v.pr>.8)){const m=M(mT(v.X,v.Y,0),mY(P.x<v.X?0:Math.PI),mZ((v.pr||0)*9));dr('vosa',m);for(const s of[1,-1])dr('kri',M(m,mT(.0,.2,s*.16),mX(s*(.6+Math.sin(T*70)*.6))),BI,.2);zar(v.X,v.Y,-.3,1.1,C.kar,.25)}
 for(const m of L.me)if(vi(m.x)){dr('metla',M(mT(m.X??m.x,m.Y??m.y,0),mZ(Math.cos(T*2.1)*.3),mY(T*15)));dr('seg',M(mT(m.X??m.x,(m.Y??m.y)+.8,0),mS(.09,12,.09)),hx('#c9ced8'))}
 for(const s of L.st)if(vi(s.x)){dr('strep',mT(s.x,0,0));zar(s.x,.4,-.2,1.3,C.cer,.5)}
 for(const s of L.ze)if(vi(s.x)){const q=Math.max(0,.4-(T-(s.t??-9)))*Math.sin((T-(s.t||0))*30)*.8;dr('zele',M(mT(s.x,0,0),mS(1-q*.3,1+q,1-q*.3)))}
 for(const o of L.ob)if(vi(o.x)){dr('orb',M(mT(o.x,o.y,0),mY(T*2),mS(1+.06*Math.sin(T*7))),BI,.2);zar(o.x,o.y,-.2,1.9,C.zl,.75);zar(o.x,o.y,.3,1.05+.25*((T*1.3)%1),C.bi,.6*(1-(T*1.3)%1),1)}
 {const q=L.ko;if(vi(q.x)){dr('kost',M(mT(q.x,q.y,0),mS(1,1,1)),q.hot?hx('#d8fff4'):BI);if(P.cil?.t==='ko')zar(q.x,q.y,.8,1.15,C.zelS,.9,1)}const d=L.de;if(vi(d.x)){dr('kou',M(mT(d.x,Q.de?-.08:.02,0),mS(.95,.13,.95)),C.mat,Q.de?.7:.25);dr('kou',M(mT(d.x,-.03,0),mS(1.15,.08,1.15)),C.zl);for(let x=d.x+1.5;x<105.5;x+=.55)dr('kou',M(mT(x,.0,1.0),mS(.13,.05,.13)),C.mat,Q.de&&((T*3-x)%1+1)%1<.6?1:Q.de?.5:.06)}}
 {const m=L.ma,b=L.br;if(vi(m.x)){const ta=P.la?.t==='ma';dr('mad',M(mT(m.x,m.y,0),mY(ta?-.9:-.4),mZ(ta?.2:Math.sin(T*2)*.08)),BI,P.cil?.t==='ma'?.3:0);lanko([[m.x,m.y+.3,0],[m.x+.3,m.y+.55,-1.2]],C.zl,.04);if(P.cil?.t==='ma')zar(m.x,m.y,.4,.8+.06*Math.sin(T*8),C.zelS,.9,1)}if(vi(b.x)){dr('brana',mT(b.x,Q.br*3.1,0));if(Q.brT>0)for(let i=0;i<8;i++)dr('kou',M(mT(b.x-.62,3.28,1.45-i*.0),mT(-.0+i*.18,.42,0),mS(.075)),C.zelS,i/8<Q.brT/3.6?1:0)}}
 for(const f of L.fo)if(vi(f.x)&&f.on>.02){const k=KB[f.t];for(const y of[0,.17,.33,.5,.66,.83])for(let i=0;i<2;i++)dr('zavoj',M(mT(f.x+Math.sin(T*3+y*9+i)*.03,y*5.15,-.9+i*.75),mS(f.on,.9,1)),k,.15,.34);zar(f.x,.15,.5,1.3,k,.5*f.on);zar(f.x+(Math.sin(T*9)*.4),((1-(T*1.6)%1))*5,.7,.4,k,.7*f.on);zar(f.x-(Math.sin(T*7)*.4),((1-(T*1.6+.5)%1))*5,.7,.4,k,.7*f.on)}
 for(const c of L.ck_)if(vi(c.x)){dr('vlaj',mT(c.x,0,-1.4));dr('lizi',M(mT(c.x,2.55,-1.25),mZ(c.on?T*1.5:0),mS(1.05)),c.on?C.zel:hx('#4a4348'),c.on?.12:0);if(c.on)zar(c.x,2.55,-1.1,1.3,C.zelS,.45)}
 if(vi(L.cil)){dr('dort',mT(L.cil,0,-.6));zar(L.cil,4,-1.8,4.5,C.malS,.35)}
 for(const p of FXp)zar(p.x,p.y,p.z,p.r*(1-p.t/p.l)*1.8,p.c,1);
 for(let i=Math.floor((cam.x-16)/12);i<(cam.x+16)/12;i++){zar(i*12+6,8.1,-5,3.4,hx('#ffc27a'),.4);zar(i*12+6,2.2,-5,3.6,hx('#ffb46a'),.17,2,6)}
 vykres(VP,LM,E,null,1,[.05,.025,.04])}
function vykres(VP,LM,E,o_,lv,bg){const po=lv?L.po:[];
 gl.enable(gl.DEPTH_TEST);gl.disable(gl.BLEND);const D=!lv?[]:DILY.filter(d=>d.X>cam.x-25&&d.x<cam.x+25),J=mI();
 gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,VS,VS);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(P2.p);gl.uniformMatrix4fv(P2.u.LM,false,LM);const kr=(u,o,m)=>{gl.uniformMatrix4fv(u.O,false,m);gl.bindVertexArray(o.v);gl.drawArrays(gl.TRIANGLES,0,o.n)};for(const d of D)kr(P2.u,d.o,J);for(const f of FR)if(f[4]===1)kr(P2.u,D3[f[0]],f[1]);
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);if(o_)gl.viewport(o_.x,o_.y,o_.w,o_.h);else gl.viewport(0,0,cv.width,cv.height);gl.clearColor(...bg,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);const u=P1.u;gl.useProgram(P1.p);gl.uniformMatrix4fv(u.VP,false,VP);gl.uniformMatrix4fv(u.LM,false,LM);gl.uniform3fv(u.E,E);gl.uniform3fv(u.SV,LS);gl.uniform1f(u.T,T%600);gl.bindTexture(gl.TEXTURE_2D,zt_);gl.uniform1i(u.Z,0);
 const na_=(b,e,a,tk)=>{gl.uniform4f(u.B,b[0],b[1],b[2],a);gl.uniform1f(u.e2,e);gl.uniform1f(u.TK,tk)};na_(BI,0,1,0);for(const d of D)kr(u,d.o,J);
 for(const p of po)if(p.X>cam.x-15&&p.x<cam.x+15){na_(KB[p.t].map(v=>v*.62),0,1,1);kr(u,p.o,mT(0,p.y,0))}
 for(const f of FR)if(f[4]===1){na_(f[2],f[3],1,0);kr(u,D3[f[0]],f[1])}
 gl.enable(gl.BLEND);gl.depthMask(false);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);for(const f of FR)if(f[4]<1){na_(f[2],f[3],f[4],0);kr(u,D3[f[0]],f[1])}
 for(const p of po)if(p.X>cam.x-15&&p.x<cam.x+15)for(let x=p.x+.8;x<p.X;x+=2.2){const q=(T*.6+x*.37)%1;zar(x+Math.sin(x*9)*.6,p.y+q*1.1,.2,.16*(1-q)+.05,KB[p.t],.8*(1-q))}
 gl.blendFunc(gl.ONE,gl.ONE);gl.useProgram(P3.p);gl.uniformMatrix4fv(P3.u.VP,false,VP);gl.bindVertexArray(TV.v);for(const w of GW){gl.uniform4f(P3.u.X,w[0],w[1],w[2],0);gl.uniform2f(P3.u.S,w[3],w[4]);gl.uniform4f(P3.u.B,...w[5],w[6]);gl.uniform1f(P3.u.D,w[7]);gl.drawArrays(gl.TRIANGLES,0,6)}gl.depthMask(true)}
/* ===== ovládání ===== */
const pr={},poz=e=>OT?[e.clientY,innerWidth-e.clientX]:[e.clientX,e.clientY],stred=i=>{const e=$(i),r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;return OT?[y,innerWidth-x]:[x,y]};
function dotyk(id,x,y){const p=pr[id];if(p.k==='s'){const c=stred('#pk');K.x=cl((x-c[0])/46,-1,1);K.y=cl((c[1]-y)/46,-1,1);if(Math.abs(K.x)<.18)K.x=0;$('#pk b').style.transform=`translate(${K.x*52}px,${-K.y*14}px)`}}
A.addEventListener('pointerdown',e=>{if(ST!=='hra'||e.target.closest('button'))return;e.preventDefault();const[x,y]=poz(e);let k='s';if(x>W*.5){const a=stred('#bj'),b=stred('#bp');k=Math.hypot(x-a[0],y-a[1])<Math.hypot(x-b[0],y-b[1])*1.06?'j':'p';K[k]=1;K[k+'t']=1;$(k==='j'?'#bj':'#bp').classList.add('on')}pr[e.pointerId]={k};dotyk(e.pointerId,x,y)});
addEventListener('pointermove',e=>{if(pr[e.pointerId])dotyk(e.pointerId,...poz(e))});
const pust=e=>{const p=pr[e.pointerId];if(!p)return;delete pr[e.pointerId];if(p.k==='s'){if(!Object.values(pr).some(q=>q.k==='s')){K.x=K.y=0;$('#pk b').style.transform=''}}else if(!Object.values(pr).some(q=>q.k===p.k)){K[p.k]=0;$(p.k==='j'?'#bj':'#bp').classList.remove('on')}};addEventListener('pointerup',pust);addEventListener('pointercancel',pust);document.addEventListener('touchmove',e=>e.preventDefault(),{passive:false});
const KL={ArrowLeft:['x',-1],ArrowRight:['x',1],ArrowUp:['y',1],ArrowDown:['y',-1],a:['x',-1],d:['x',1],' ':['j'],w:['j'],x:['p'],Shift:['p']};addEventListener('keydown',e=>{const q=KL[e.key];if(!q||e.repeat||ST!=='hra')return;e.preventDefault();if(q[1])K[q[0]]=q[1];else{K[q[0]]=1;K[q[0]+'t']=1}});addEventListener('keyup',e=>{const q=KL[e.key];if(q){if(q[1]){if(K[q[0]]===q[1])K[q[0]]=0}else K[q[0]]=0}});
/* ===== obrazovky ===== */
function hu(){const b=`Bonbony ${Q.bo} / ${L.bo.length}`,z=Q.zl.join('');if(b!==hB)$('#bo').textContent=hB=b;if(z!==hZ){hZ=z;[...$('#zl').children].forEach((e,i)=>e.className=Q.zl[i]?'y':'')}$('#bp').classList.toggle('m',!!P.cil);$('#bp').style.opacity=P.run?.35:1}
const V_=()=>`<button class="vy" data-sb="2"><span>Yoyo <b>${YO[sv.y].n}</b></span><span>Provázek <b>${PR[sv.p].n}</b></span></button>`,SBT=`<button data-sb="0">Sbírka: postavy a trofeje</button>`;
function menu(){ST='menu';$('#sb').hidden=true;novy();P.x=1.2;$('#hud').hidden=$('#ov').hidden=true;$('#rada').style.opacity=0;const k=$('#karta');k.hidden=false;k.innerHTML=`<div><h1>YOYO</h1><p>Zkušební level: Cukrárna</p>${V_()}<button class="go">Hrát</button>${SBT}</div>`}
function hraj(){novy();for(const r of RAD)r.v=0;ST='hra';$('#karta').hidden=true;$('#hud').hidden=$('#ov').hidden=false;$('#hu').textContent=hud_?'Hudba zapnutá':'Hudba vypnutá';hB=hZ='';K.x=K.y=K.j=K.p=K.jt=K.pt=0;hu()}
function kartaKonec(){$('#ov').hidden=true;$('#hud').hidden=true;$('#rada').style.opacity=0;const no=odmeny(),k=$('#karta'),m=Q.cas/60|0,s=String(Math.floor(Q.cas%60)).padStart(2,'0');k.hidden=false;k.innerHTML=`<div><h2>Cukrárna projetá</h2><dl><dt>Bonbony</dt><dd>${Q.bo} / ${L.bo.length}</dd><dt>Zlaté pralinky</dt><dd>${Q.zl.reduce((a,b)=>a+b)} / 3</dd><dt>Pády</dt><dd>${Q.pad}</dd><dt>Čas</dt><dd>${m}:${s}</dd></dl>${no.length?`<button class="no" data-sb="1">${no.length===1?'Nová trofej':'Nové trofeje'}: <b>${no.map(k=>TR.find(t=>t.k===k).n).join(', ')}</b></button>`:SBT}<button class="go">Znovu</button></div>`}
A.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;zvStart();if(b.closest('#sb')||b.dataset.sb)return;if(b.className==='go')hraj();else if(b.id==='kon')menu();else if(b.id==='hu'){hud_=hud_?0:1;try{localStorage.setItem('yoyo-skok-hu',hud_)}catch(e){}b.textContent=hud_?'Hudba zapnutá':'Hudba vypnutá';zvStart()}});
document.addEventListener('visibilitychange',()=>{if(document.hidden)ma?.pause();else if(hud_&&ma)ma.play().catch(()=>{})});
addEventListener('resize',rozmer);rozmer();nahledy();menu();let lt=0,ak=0;
function smy(t){if(!window.ST_)requestAnimationFrame(smy);const d=Math.min(.05,(t-lt)/1000||0);lt=t;ak+=d;while(ak>1/120){krok(1/120);ak-=1/120}kresli(d)}
requestAnimationFrame(smy);
