/* ===== DÁRKY: k nové Cukrárně (Krabička s yoyem a Stříbrný balíček) a za registraci (500 coinů a 5 diamantů) =====
   Každý jen jednou. Příznaky jsou v sv.sk.be, protože ty přežijí slučování postupu z více zařízení: s901 = dárek k Cukrárně, s902 = za registraci, s903 = hráč začal až po novince, dárek k ní nedostane.
   S účtem se čeká na načtený postup, bez účtu si to pamatuje i telefon (yoyo-dar), aby odhlášení nerozdávalo dárky znovu. */
/* DAR1 = 1: dárek k celé nové Cukrárně se rozdává (od .104, autorka schválila). 0 = vypnuto. */
let darN=0,DAR1=1;
const darPo=()=>Object.values(skS().l||{}).some(q=>q&&q[0]>0)||sv.lv>1||sv.best>0,
 darZn=()=>{if(!DAR1)return;if(!darPo())sv.nv9=1;else if(sv.nv9){if(!skS().be.s901)skS().be.s903=1;sv.nv9=0;save()}},
 darPr=n=>{darZn();sv.nv9=0;darN=n},
 darOba=f=>{for(const o of[sv,sv.bk])if(o)f(o)};
function darTik(){if(scr!=='menu'||!PL()||sv.np||/* při testování má hra jen zkušební příznaky a dárek by se rozdal znovu */sv.bk||!$('#card').hidden||!$('#dar').hidden||document.hidden)return;if(acc&&cloud!=='ok')return;darZn();const B=skS().be;
 if(acc&&!B.s902){B.s902=1;darOba(o=>{o.coins=(o.coins||0)+500});sv.ar.z+=5;save();return darOkno('r')}
 if(DAR1&&!B.s901&&!B.s903&&darPo()&&(acc||!lget('yoyo-dar'))){B.s901=1;lset('yoyo-dar',1);addPk('krabicka');addPk('stribro');darOkno('s')}}
function darOkno(k){const e=$('#dar'),r=k==='r',n=darN;darN=0;
 e.innerHTML=`<i class="dk"></i><i class="dk d2"></i><div class="dv">${r?`<div class="dc"><span><i class="cn"></i><b data-do="500">0</b></span><span>${ZAB(44)}<b data-do="5">0</b></span></div>`:['krabicka','stribro'].map((p,i)=>`<canvas width="300" height="380" data-dp="${p}" style="--i:${i}"></canvas>`).join('')}</div>
 <div class="dt"><h1>${r?ntx(['Dárek za registraci','Your sign-up gift']):ntx(['Cukrárna je celá nová','The Sweet Shop is all new'])}</h1><p>${r?(n?ntx(['Účet je založený. Tohle máš do začátku.','Your account is ready. Here is something to start with.']):ntx(['Kdo má účet, dostává 500 coinů a 5 diamantů. Tobě patří taky.','Every account gets 500 coins and 5 diamonds. Yours are here.'])):ntx(['Nové místnosti, noví nepřátelé a Velká Metla v plné síle. Dej si svět 1 znovu od prvního levelu, postup ti zůstane.','New rooms, new enemies and the Great Whisk at full strength. Replay world 1 from the first level, your progress stays.'])}</p>${r?'':`<p class="dd">${ntx(['Na cestu máš zdarma','Yours for free'])}: <b>${PACK.krabicka.n}</b> + <b>${PACK.stribro.n}</b></p>`}
 <div class="db">${r?`<button class="go" data-dar="ok">${ntx(['Převzít dárek','Claim your gift'])}</button>`:`<button class="go" data-dar="ot">${ntx(['Otevřít dárky','Open the gifts'])}</button><button data-dar="hr">${ntx(['Hrát svět 1','Play world 1'])}</button><button class="dz" data-dar="ok">${ntx(['Nechat na později','Keep for later'])}</button>`}</div></div>`;
 e.hidden=false;for(const c of e.querySelectorAll('canvas'))drawPack(c.getContext('2d'),c.dataset.dp,150,190,118);
 [523,659,784,1046].forEach((f,i)=>setTimeout(()=>snd(f,.22,'triangle',f,.07),250+i*110));
 if(r){const t0=performance.now(),A=[...e.querySelectorAll('[data-do]')],kr=()=>{const u=Math.min(1,(performance.now()-t0-350)/900);if(u>0)for(const b of A)b.textContent=Math.round(b.dataset.do*(1-(1-u)**3));if(u<1&&!e.hidden)requestAnimationFrame(kr)};kr()}}
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-dar]');if(!b)return;ev.stopPropagation();const a=b.dataset.dar;$('#dar').hidden=true;$('#dar').innerHTML='';snd(520,.1);if(a==='ot'){tab='p';go('shop')}else if(a==='hr'){skW=0;skL=0;go('sk')}else go('menu')},true);
setInterval(()=>{try{darTik()}catch(e){console.error(e)}},600);
