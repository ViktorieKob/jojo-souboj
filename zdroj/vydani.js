/* ===== CO JE VENKU: tvůrkyně si sama vybírá, které světy a levely lidé hrají. Ostatní mají nápis Coming soon =====
   Nastavení leží mezi návrhy (id VYID), uložit ho smí jen účet tvůrkyně. v = pro každý svět číslo, bit = level.
   Svět, který v seznamu ještě není, je zamčený. Bez nastavení je venku všechno. VYJ = zkouška jen v tomhle zařízení */
const VYID='n_vydanilevelu',vyCis=v=>Array.isArray(v)?v.slice(0,200).map((n,i)=>((n|0)&1023)|(i?0:1)):null;
let VYD=vyCis(lget('yoyo-venku')),VYJ=vyCis(lget('yoyo-venku-ja')),vyN=null,vyM='',vyB=0;
/* i = pořadí levelu od nuly. Kdo má v Testování Všechny levely, hraje i zamčené */
const veL=i=>{const Z=VYJ||VYD;return!Z||!!sv.t.l||!!((Z[i/SKN|0]||0)>>i%SKN&1)},veSv=w=>{for(let i=0;i<SKN;i++)if(veL(w*SKN+i))return true;return false},CSOON='Coming soon',
 vePred=i=>{while(--i>=0)if(veL(i))return i;return-1},veDal=i=>{const m=skVse();while(++i<m)if(veL(i))return i;return-1};
function vyVem(a){const q=a.find(q=>q.id===VYID),n=q?vyCis(q.data?.vy?.v):null,z=JSON.stringify(n)!==JSON.stringify(VYD);VYD=n;lset('yoyo-venku',n);if(z)vyObnov();return a.filter(q=>q.id!==VYID)}
function vyObnov(){if(scr==='menu')menu();else if(scr==='svs'){for(const k in PMA)delete PMA[k];svUI()}else if(scr==='shop')shopView();else if(scr==='sb'){sbK='';sbUI()}}
const vySv=()=>SKW.filter(s=>s.l).length,vyPlno=()=>Array.from({length:vySv()},()=>1023),vyPoc=Z=>Z.reduce((a,n)=>{for(;n;n&=n-1)a++;return a},0);
function vyOtevri(){if(!sv.tu.e&&!sv.tu.o)return;const Z=VYJ||VYD||vyPlno();vyN=Array.from({length:vySv()},(_,w)=>Z[w]||0);vyM='';venUI()}
function venUI(){const c=$('#card'),y=c.querySelector('.vyl')?.scrollTop||0,n=vyPoc(vyN),m=vyN.length*SKN,T=(d,t,k='',x='')=>`<button data-vk="${d}" class="${k}" ${x}>${t}</button>`;
 card(`<div class="vyp">${T('zpet',tt('Zpět'))}<h2>${ntx(['Co je venku','What is out'])}</h2><p>${ntx([`Lidé hrají <b>${n}</b> z ${m} levelů. Ostatní mají nápis ${CSOON}.`,`People can play <b>${n}</b> of ${m} levels. The rest say ${CSOON}.`])}</p><p class="vym" role="status">${vyM||(VYJ?ntx(['Teď to zkoušíš jen ty v tomhle zařízení.','Only you are trying this, on this device.']):sv.t.l?ntx(['Máš zapnuté Všechny levely, proto hraješ i zamčené.','All levels is on, so you can play locked ones too.']):'')}</p><span></span>${VYJ?T('zrus',ntx(['Zrušit zkoušku','Stop trying'])):T('ja',ntx(['Zkusit jen u mě','Try only for me']))}${T('vsem',ntx(['Uložit pro všechny','Save for everyone']),'go',vyB?'disabled':'')}</div>
<div class="vyl">${vyN.map((v,w)=>`<div class="vyr" style="--q:${SKW[w].c}"><b>${w+1}. ${ntx(SKW[w].n)}</b><div>${Array.from({length:SKN},(_,i)=>`<button data-vl="${w*SKN+i}" aria-pressed="${!!(v>>i&1)}" ${w+i?'':'disabled'} aria-label="${tt('Level')} ${w*SKN+i+1}">${i+1}</button>`).join('')}</div><button data-vw="${w}" class="${v===1023?'ven':v?'cast':''}">${v===1023?ntx(['Venku','Out']):v>(w?0:1)?ntx(['Část','Part']):w?CSOON:ntx(['Jen 1','Only 1'])}</button></div>`).join('')}</div>`);c.className='vyd';c.querySelector('.vyl').scrollTop=y}
async function vyUloz(){if(!ACC||!acc){vyM=ntx(['Pro všechny to jde uložit jen na webu, přihlášená.','Saving for everyone works only on the web, signed in.']);return venUI()}if(vyB)return;vyB=1;vyM=tt('Ukládám…');venUI();const v=vyN.slice();
 try{await rpc('yoyo_navrh_uloz',{token:acc.k,id:VYID,data:{typ:'k',k:'st',id:'vydani',n:'Vydání',r:0,ob:0,bl:[],smz:1,vy:{v}},stav:1});VYD=v;VYJ=null;lset('yoyo-venku',v);lset('yoyo-venku-ja',null);vyM=ntx(['Uloženo. Lidé to uvidí, jakmile si hru znovu otevřou.','Saved. People will see it when they open the game again.']);snd(600,.3,'triangle',1200)}
 catch(e){vyM=e?.code==='NESMI'?ntx(['Tenhle účet to nesmí měnit.','This account cannot change this.']):emsg(e)}vyB=0;if(!$('#card').hidden&&$('#card').className==='vyd')venUI()}
document.addEventListener('click',e=>{const b=e.target.closest('#card.vyd button,[data-vk=otevri]');if(!b||b.disabled)return;const d=b.dataset;
 if(d.vk==='otevri'){snd(600,.12);return vyOtevri()}if(d.vk==='zpet'){vyN=null;snd(500,.05);testCard();return vyObnov()}
 if(d.vl!==undefined){const i=+d.vl;vyN[i/SKN|0]^=1<<i%SKN}else if(d.vw!==undefined){const w=+d.vw;vyN[w]=vyN[w]===1023?(w?0:1):1023}
 else if(d.vk==='ja'){VYJ=vyCis(vyN);lset('yoyo-venku-ja',VYJ);sv.t.l&&(vyM=ntx(['Vypni si ještě v Testování Všechny levely, jinak zámky neuvidíš.','Also turn off All levels in Testing, or you will not see the locks.']));snd(600,.12);return venUI()}
 else if(d.vk==='zrus'){VYJ=null;lset('yoyo-venku-ja',null);vyM='';const Z=VYD||vyPlno();vyN=vyN.map((_,w)=>Z[w]||0);snd(500,.05);return venUI()}else if(d.vk==='vsem')return vyUloz();
 if(VYJ&&d.vk===undefined){VYJ=vyCis(vyN);lset('yoyo-venku-ja',VYJ)}vyM='';snd(500,.05);venUI()});
