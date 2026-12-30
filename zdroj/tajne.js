/* ===== tajné sady: 5 tajných věcí v jednom světě = Tajná bedýnka, 10 = trofej, aspoň jedna z 5, 10 a 15 světů = Velká tajná bedýnka =====
   o.re[level] = mám tajnou věc, o.be = které bedýnky už hráč dostal (s1..s17 za svět, v5 v10 v15 za různé světy) */
const TJV=[5,10,15],tjSvetu=()=>SKW.reduce((a,_,w)=>a+(skRe(w)>0?1:0),0),tjCil=()=>TJV.find(m=>m>tjSvetu())||TJV.at(-1),tjIk={};
const tjBed=k=>tjIk[k]??=(()=>{const c=document.createElement('canvas');c.width=c.height=96;drawPack(c.getContext("2d"),k,48,48,31);return c.toDataURL()})();
/* co hráč právě dostal: zavolá se po každém dohraném levelu, takže dostane i to, co našel dřív */
function tjOdm(o,bal){SKW.forEach((_,w)=>{const k='s'+(w+1);if(!o.be[k]&&skRe(w)>=5){o.be[k]=1;bal('tajna',[ntx(SKW[w].n)+': 5 tajných věcí',ntx(SKW[w].n)+': 5 secret items'])}});for(const m of TJV)if(!o.be['v'+m]&&tjSvetu()>=m){o.be['v'+m]=1;bal('velka',[`Tajné věci z ${m} světů`,`Secret items from ${m} worlds`])}}
/* mapa: cestička k odměnám beze slov. Proužek má 10 dílků, v půlce čeká bedýnka, na konci trofej; co je získané, svítí. Klepnutí otevře Sbírku, záložku Tajné */
const tjMapa=w=>{const n=skRe(w),im=(k,p,t)=>`<img class="tjo${n>=p?' y':''}" src="${k}" style="left:${p*10}%" alt="${t} ${Math.min(n,p)} / ${p}">`;return`<button class="tjc9" data-tjs="${w}">${ikIm(ikSb(w)[2],ntx(VO(w).re))}<b>${n}</b><span><u>${Array.from({length:10},(_,i)=>`<i${i<n?' class="y"':''}></i>`).join('')}</u>${im(tjBed('tajna'),5,PACK.tajna.n)}${im(tjTrof(w),10,ntx(['Trofej','Trophy']))}</span></button>`};
const tjTrof=w=>tjIk['t'+w]??=(()=>{const c=document.createElement('canvas');c.width=c.height=96;c.getContext('2d').drawImage(SK_().obr(1,skTr(w)[2],1,160,.3),0,0,96,96);return c.toDataURL()})();
document.addEventListener('click',e=>{const b=e.target.closest('[data-tjs]');if(b){skW=+b.dataset.tjs;sbZ=2;sbI=0;sbT=0;snd(480,.08);go('sb')}});
/* sbírka, záložka Tajné: deset míst světa, u nalezené se dá číst, dole co za ně bude */
const tjPol=()=>Array.from({length:SKN},(_,i)=>{const m=!!skS().re[skW*10+i+1],s=tjStr(skW,i);return{i,k:'tj'+i,tj:1,m,n:m?s.n:['Ještě chybí','Still missing'],p:s.p}});
const tjObr=(S,ya)=>SK_().kus(SK_().sbn(skW)[2],S,ya,1,undefined,1.75,.68);
function tjPanel(q){const n=skRe(skW),v=tjSvetu(),c=tjCil(),t9=skTr(skW)[2],L=veL(skW*10+q.i)?ntx(SK_().LVS[skW*10+q.i].n):'';
 const r=(im,a,b,u,t)=>`<div${a>=b?' class="y"':''}><img src="${im}" alt=""><b>${a>=b?ntx(['Máš','Got it']):a+' / '+b}</b><span>${u}<br>${t}</span></div>`,zd=ntx(['z tohoto světa','from this world']);
 return`<p class="sm">Level ${q.i+1}${L?', '+L:''}</p><h2>${ntx(q.n)}</h2><p class="tjt">${q.m?ntx(q.p):skUmi('dvoj')?ntx(['Visí vysoko, dosáhneš na ni dvojitým skokem. Pak ji dones k vlajce nebo do cíle a neztrať cestou srdíčko.','It hangs high, reach it with a double jump. Then carry it to a flag or the finish without losing a heart.']):ntx(['Dosáhneš na ni až dvojitým skokem. Naučíš se ho po 5. levelu Cukrárny.','You need the double jump to reach it. You learn it after level 5 of the Sweet Shop.'])}</p>
 <div class="tjr">${r(tjBed('tajna'),Math.min(n,5),5,zd,ntx(['Tajná bedýnka','Secret Chest']))}${r(tjBed(t9.b),n,10,zd,ntx(['Trofej a balíček','Trophy and pack']))}${r(tjBed('velka'),v,c,ntx(['různé světy','different worlds']),ntx(['Velká bedýnka','Grand Chest']))}</div>`}
