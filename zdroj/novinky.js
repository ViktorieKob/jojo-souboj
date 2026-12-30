/* ===== NOVÉ V OBCHODĚ: po dohraném levelu okénko s tím, co se právě odemklo ke koupi (yoya, provázky, stopy, světla, zrcadla).
   Porovná se, co šlo koupit před levelem a po něm. Čeká v sv.nov, takže se ukáže i v menu, když hráč z tabule odejde dřív. Při testování se nic nehlásí. */
const nvK=()=>{const S=new Set();if(!PL())return S;for(const y of Y)if(y.id!=='start'&&!sv.own[y.id]&&kup(y))S.add('y|'+y.id);for(const s of STR)if(s.id!=='bavlna'&&!sv.str[s.id]&&kup(s))S.add('s|'+s.id);for(const k in KOS)for(const q of KOS[k])if(q.id&&!q.nosh&&vHre(q)&&!kosM(k,q)&&!(q.lvl>lvB()))S.add(k+'|'+q.id);return S},
 nvTest=()=>!!(sv.bk||sv.np||free()),
 nvVec=z=>{const[t,id]=z.split('|');return t==='y'?BY[id]:t==='s'?SBY[id]:KOS[t].find(q=>q.id===id)},
 NVN={y:['Yoyo','Yo-yo'],s:['Provázek','String'],st:['Stopa','Trail'],sv:['Světlo','Light'],po:['Zrcadlo','Mirror']};
function nvNa(P){if(nvTest())return;const N=[...nvK()].filter(k=>!P.has(k));if(N.length)sv.nov=[...new Set([...(Array.isArray(sv.nov)?sv.nov:[]),...N])].slice(-12)}
let nvT=0,nvL=[],nvI=0;
function nvTik(){const c=$('#card');if(!sv.nov?.length||!PL()||nvTest()||document.hidden||!$('#dar').hidden||!(scr==='menu'?c.hidden:scr==='sk'&&!c.hidden&&!c.classList.contains('fin')&&!!c.querySelector('.kn')&&!!skK&&!skK.fi)){nvT=0;return}
 const t=performance.now();if(!nvT)nvT=t;if(t-nvT<(scr==='menu'?700:2400))return;nvT=0;const M=nvK();nvL=sv.nov.filter(k=>M.has(k)&&nvVec(k));sv.nov=[];save();if(nvL.length){nvI=0;nvOkno();[659,784,988].forEach((f,i)=>setTimeout(()=>snd(f,.2,'triangle',f,.06),120+i*100))}}
function nvKresli(c,z,ya){const[t]=z.split('|'),q=nvVec(z),x=c.getContext('2d'),w=c.width,h=c.height;if(KOS[t])return arNahled(c,t,q);x.clearRect(0,0,w,h);if(t==='y')yo3(x,q,w*.5,h*.5,h*.35,{yaw:ya,pit:.14,rot:0,t:1,sl:0});else spool(x,q,w*.48,h*.48,h*.38,{ya,pi:.34,t:1.1})}
function nvOkno(){const e=$('#dar'),z=nvL[nvI],[t]=z.split('|'),q=nvVec(z),jm=v=>KOS[v.split('|')[0]]?tt(nvVec(v).n):nvVec(v).n,ce=KOS[t]?cenaT(q):q.ar?ZAB(19)+' '+q.ar:'<i class="cn"></i>'+kc(q.p);
 e.innerHTML=`<i class="dk"></i><i class="dk d2"></i><div class="dv"><canvas class="nvb" width="${KOS[t]?400:520}" height="${KOS[t]?336:468}"></canvas></div>
 <div class="dt"><h1>${ntx(['Nové v obchodě','New in the shop'])}</h1><p class="dd"><b>${jm(z)}</b><br>${ntx(NVN[t])}, <span style="color:${RAR[q.r][1]}">${RAR[q.r][0]}</span><span class="nvp">${ce}</span></p>${nvL.length>1?`<div class="nvc">${nvL.map((v,i)=>`<button data-nov="${i}" aria-pressed="${i===nvI}" aria-label="${jm(v)}"><canvas width="100" height="88"></canvas></button>`).join('')}</div>`:''}
 <div class="db"><button class="go" data-nov="ob">${ntx(['Podívat se','Take a look'])}</button><button data-nov="ok">${ntx(['Pokračovat','Continue'])}</button></div></div>`;e.hidden=false;
 e.querySelectorAll('.nvc canvas').forEach((c,i)=>nvKresli(c,nvL[i],.62));const b=e.querySelector('.nvb'),t0=performance.now(),kr=()=>{if(e.hidden||!b.isConnected)return;nvKresli(b,z,.62+(matchMedia('(prefers-reduced-motion:reduce)').matches?0:Math.sin((performance.now()-t0)/1300)*.6));if(!KOS[t])requestAnimationFrame(kr)};kr()}
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-nov]');if(!b)return;ev.stopPropagation();const a=b.dataset.nov;snd(520,.1);if(a!=='ob'&&a!=='ok'){nvI=+a;return nvOkno()}const e=$('#dar');e.hidden=true;e.innerHTML='';if(a==='ok')return;
 const[t,id]=nvL[nvI].split('|');tab=t;go('shop');if(KOS[t]){tab=t;kosV[t]=id;shopAll=false}else detail(t,id);shopView()},true);
setInterval(()=>{try{nvTik()}catch(e){console.error(e)}},300);
