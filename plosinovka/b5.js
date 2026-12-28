/* ===== výbava a sbírka světa Cukrárna ===== */
const CB={ru:hx('#ff7fae'),bi:C.bi,cv:hx('#e2203f'),te:hx('#c98242'),ma:hx('#a9cf7c'),mt:hx('#d8436f'),vr:hx('#ffb3d1'),vm:hx('#9fdcff')};
const osa=s=>mX(Math.PI/2*s);
// 1 lízátko: spirála v cukrovém skle
mod('y1',g=>{for(const s of[1,-1]){const m=osa(s);g.lat([[.10,.04],[.22,.06],[.50,.12],[.565,.20],[.565,.27],[.52,.33]],40,CB.cv,1,.05,m);const n=12,p=Array.from({length:n+1},(_,i)=>[.52*(1-i/n),.33+.07*Math.sin(i/n*Math.PI/2)]);g.lat(p,60,(i,j)=>[CB.bi,CB.cv,CB.bi,CB.ru][Math.floor((((s>0?j:60-j)/60*2+i*.085)%1)*4)%4],1,.04,m);g.kou(.075,CB.ru,1,.1,M(m,mT(0,.40,0)),10)}g.val(.12,.12,C.bi,.8,0,M(mX(Math.PI/2),mT(0,-.06,0)))});
// 2 donut: těsto, poleva, sypání
mod('y2',g=>{let q=3;const r=()=>(q=(q*16807)%2147483647)/2147483647;for(const s of[1,-1]){g.tor(.335,.205,CB.te,.25,0,mT(0,0,s*.23),34,12);const G=M(mT(0,0,s*.275),mS(1,1,1));for(let i=0;i<34;i++){const a=i/34*TAU,w=.19+.022*Math.sin(a*7);g.kou(w,CB.ru,1,0,M(G,mT(Math.cos(a)*.335,Math.sin(a)*.335,0),mS(1,1,.98)),10)}for(let i=0;i<34;i++){const a=r()*TAU,b=(r()-.5)*1.9,R=.335+Math.sin(b)*.195,z=s*(.275+Math.cos(b)*.195);g.val(.017,.085,[C.kar,CB.bi,C.mod,C.pis,C.fia,C.cer][i%6],.8,.1,M(mT(Math.cos(a)*R,Math.sin(a)*R,z),mZ(r()*TAU),mT(0,-.04,0)),6)}g.tor(.125,.035,C.zl,1,0,mT(0,0,s*.36),20,6)}g.val(.12,.72,C.zl,.9,0,M(mX(Math.PI/2),mT(0,-.36,0)))});
// 3 makronka: dvě skořápky, krajka a krém
mod('y3',g=>{for(const s of[1,-1]){const m=osa(s),k=s>0?CB.ma:CB.mt;g.lat([[.10,.03],[.30,.06],[.47,.08],[.49,.13]],36,C.bi,.6,0,m);for(let i=0;i<30;i++){const a=i/30*TAU;g.kou(.05+.012*(i%3),k,.2,0,M(m,mT(Math.cos(a)*.51,.17,Math.sin(a)*.51)),7)}g.lat([[.53,.19],[.555,.25],[.53,.34],[.44,.42],[.28,.475],[0,.49]],36,k,.42,0,m);for(let i=0;i<5;i++){const a=i/5*TAU+.3;g.box(-.07,0,-.028,.07,.02,.03,.006,C.zl,1,.12,M(m,mY(a),mT(.30,.462,0),mZ(-.28),mY(i*1.3)))}for(let i=0;i<3;i++)g.kou(.075,CB.mt,.9,0,M(m,mY(i/3*TAU),mT(.085,.5,0)),9);g.lat([[0,0],[.05,.05],[.10,.0]],5,C.pis,.7,0,M(m,mT(0,.55,0),mS(1,.6,1)))}g.val(.13,.14,C.bi,.7,0,M(mX(Math.PI/2),mT(0,-.07,0)))});
// 4 pralinka v zlatém papírku: skládaný vějíř kolem broušeného bonbonu
mod('y4',g=>{for(const s of[1,-1]){const m=osa(s),n=26;g.lat([[.10,.04],[.24,.06],[.44,.11],[.50,.18],[.46,.26]],36,C.cok,.95,0,m);for(let j=0;j<n;j++){const P=(j,k)=>{const a=j/n*Math.PI,R=k?(j%2?.60:.50):.30,y=k?(j%2?.34:.27):.24;return[Math.cos(a*2)*R,y,Math.sin(a*2)*R]},f=(a,b,c,d)=>g.q(a,b,c,d,j%2?C.zl:hx('#ffdf9a'),1,.05,m);f(P(j,0),P(j+1,0),P(j+1,1),P(j,1))}g.lat([[.35,.24],[.36,.33],[.27,.43],[.14,.47],[0,.47]],8,(i,j)=>j%2?CB.cv:CB.ru,1,.1,m);g.tor(.345,.028,C.zl,1,0,M(m,mT(0,.30,0),mX(Math.PI/2)),30,6)}g.val(.12,.12,C.zl,.8,0,M(mX(Math.PI/2),mT(0,-.06,0)))});
// stojan a trofeje
mod('stoj',g=>g.lat([[0,0],[.62,0],[.56,.08],[.14,.18],[.12,.52],[1.05,.62],[1.1,.69],[1.02,.70],[0,.70]],40,C.zl,1));
mod('t_doza',g=>{const m=mI();for(let i=0;i<34;i++){const a=i*2.4,r=.42*Math.sqrt((i%11+.5)/11);g.kou(.16,BB[i%5],1,.1,mT(Math.cos(a)*r,.17+Math.floor(i/11)*.26,Math.sin(a)*r),9)}g.lat([[.62,0],[.66,.06],[.62,.1]],30,C.zl,1,0,m).lat([[.6,1.12],[.66,1.16],[.62,1.3],[.2,1.42],[0,1.44]],30,C.zl,1,0,m).kou(.12,C.cer,1,0,mT(0,1.54,0),10)});
mod('t_sklo',g=>g.lat([[.58,.05],[.62,.2],[.62,.98],[.56,1.14]],30,hx('#cfe6ff'),1,.05));
mod('t_kor',g=>{g.lat([[.52,0],[.56,.05],[.54,.22],[.50,.22]],30,C.zl,1);for(let i=0;i<8;i++){const a=i/8*TAU,m=M(mY(a),mT(.53,.2,0));g.lat([[.13,0],[.07,.3],[0,.48]],6,C.zl,1,.04,m);g.kou(.065,i%2?C.cer:C.cu,1,.1,M(m,mT(0,.5,0)),8)}for(let i=0;i<5;i++)g.box(-.14,-.14,-.14,.14,.14,.14,.03,C.cu,.4,0,M(mY(i*1.3),mT(.22,.14+.0*i,0),mZ(i)));g.box(-.16,-.16,-.16,.16,.16,.16,.03,C.cu,.4,0,M(mT(0,.36,0),mY(.6),mZ(.4)))});
mod('t_tre',g=>{g.lat([[0,0],[.46,0],[.42,.07],[.1,.15],[.085,.42],[.34,.62],[.50,.95],[.52,1.12],[.46,1.12],[.42,.98],[0,.8]],36,C.zl,1);for(const s of[1,-1])g.tor(.19,.035,C.zl,1,0,mT(s*.56,.86,0),20,6);for(let i=0;i<3;i++)g.lat([[.44-i*.12,0],[.46-i*.12,.08],[.34-i*.12,.2],[0,.2]],16,C.bi,.6,0,mT(0,1.06+i*.15,0));g.kou(.19,C.cer,1,.05,mT(0,1.62,0),16);g.val(.02,.42,C.pis,.5,0,M(mT(0,1.76,0),mZ(-.35)),5)});
mod('ot',g=>{g.tor(.34,.09,BI,.8,0,M(mT(0,.98,0)),24,8);g.box(-.1,.5,-.09,.1,.75,.09,.04,BI,.8);g.kou(.12,BI,.8,0,mT(0,.22,0),12);g.box(-.46,.62,-.1,-.2,.98,.1,.04,hx('#0b0709'),0)});
/* data: čísla níže jsou skutečná, hra je používá */
const YO=[{n:'Základní',m:'yoyo',j:13.5,st:0,p:'Klasika z jevištního zákulisí.',z:'Máš od začátku.'},
{n:'Lízátko',m:'y1',j:13.9,st:0,p:'Červenobílá spirála v cukrovém skle. Když se točí, zatočí se ti hlava.',z:'Za dojetí levelu.',k:'dort'},
{n:'Donut',m:'y2',j:14.2,st:1,p:'Nadýchané těsto, růžová poleva a sypání, které nikdy neodpadne.',z:'Za tři zlaté pralinky.',k:'pral'},
{n:'Makronka',m:'y3',j:14.5,st:1,p:'Pistáciová zepředu, malinová zezadu, uprostřed krém. A plátky zlata.',z:'Za všechny bonbony v levelu.',k:'doza'},
{n:'Pralinka',m:'y4',j:14.8,st:2,p:'Broušený bonbon ve zlatém papírku, který se při jízdě třpytí.',z:'Za level bez jediného pádu.',k:'tres'}],
PR=[{n:'Bavlnka',R:5.6,p:'Obyčejný bílý provázek.',z:'Máš od začátku.'},
{n:'Lékořice',R:6.4,p:'Dva černé prameny zapletené do sebe. Voní po anýzu.',z:'Za dojetí levelu.',k:'dort'},
{n:'Cukrová hůlka',R:7.2,p:'Tvrdý proužkovaný cukr, který se ohýbá jen tobě.',z:'Za tři zlaté pralinky.',k:'pral'},
{n:'Cukrová vata',R:8,p:'Růžové a modré obláčky. Lehké jako nic a dosáhnou nejdál.',z:'Za deset sražených mravenců.',k:'kor'}],
PO=[{k:'mra',m:'mra',n:'Mravenec Kostka',p:'Nosí cukr z cukrárny domů. Jednu kostku za druhou, celou noc.',z:'Skoč mu na hřbet, nebo ho švihni provázkem.'},
{k:'vos',m:'vosa',n:'Vosa Medula',p:'Hlídá sladké jako poklad a žihadlo nosí nahoře.',z:'Neskákej na ni. Švihni po ní provázkem.'},
{k:'met',m:'metla',n:'Metla Šlehalka',p:'Šlehá, i když v míse nic není. Nikdo neví, kdo ji zapnul.',z:'Porazit nejde. Počkej, až se zvedne, a projeď pod ní.'}],
TR=[{k:'dort',n:'Narozeninový dort',p:'Dojeď level až do konce.',m:'dort'},
{k:'pral',n:'Zlatá bonboniéra',p:'Najdi všechny tři zlaté pralinky v jedné jízdě.',m:'zlb'},
{k:'doza',n:'Plná dóza',p:'Posbírej v jedné jízdě všechny bonbony.',m:'t_doza'},
{k:'tres',n:'Třešnička na dortu',p:'Projeď level bez jediného pádu.',m:'t_tre'},
{k:'kor',n:'Koruna z cukru',p:'Sraz deset mravenců.',m:'t_kor',c:10}];
const SV=['Cukrárna','Muzeum','Hudba','Galerie'];
let sv={y:0,p:0,po:{},po_n:{},tr:{}};try{sv=Object.assign(sv,JSON.parse(localStorage.getItem('yoyo-skok')||'{}'))}catch(e){}
const uloz=()=>{try{localStorage.setItem('yoyo-skok',JSON.stringify(sv))}catch(e){}},vyb=()=>({R:PR[sv.p].R,j:YO[sv.y].j,st:YO[sv.y].st}),poznam=(k,n)=>{if(!sv.po[k]||n){sv.po[k]=1;if(n)sv.po_n[k]=(sv.po_n[k]||0)+1;uloz()}};
/* provázky: stejná čára, čtyři různé materiály */
function lankoP(p,id,r=.05){if(!id)return lanko(p,C.bi,r);const q=[],K_={1:.13,2:.15,3:.17}[id];let zb=0;for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],l=Math.hypot(b[0]-a[0],b[1]-a[1],(b[2]||0)-(a[2]||0));if(l<1e-4)continue;let t=zb;for(;t<l;t+=K_)q.push([0,1,2].map(e=>mix(a[e]||0,b[e]||0,t/l)));zb=t-l}q.push(p.at(-1).slice(0,2).concat(p.at(-1)[2]||0));const n=q.length;
 if(id===2){for(let i=1;i<n;i++)lanko([q[i-1],q[i]],i%2?CB.cv:CB.bi,r*1.35)}
 else if(id===1){for(const s of[0,Math.PI]){const w=q.map((v,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(n-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,o=Math.sin(i*1.05+s)*r*.95;return[v[0]-dy/l*o,v[1]+dx/l*o,v[2]+Math.cos(i*1.05+s)*r*.95]});lanko(w,s?hx('#3a1c30'):hx('#150a12'),r*.95)}}
 else{lanko(p,C.bi,r*.5);q.forEach((v,i)=>{const h=Math.sin(i*12.9)*43758.5,f=h-Math.floor(h);dr('kou',M(mT(v[0]+(f-.5)*.07,v[1]+Math.sin(i*5.3)*.045,v[2]+Math.cos(i*3.7)*.05),mS(.085+f*.06)),i%5<3?CB.vr:CB.vm,.16)})}}
/* ===== stránka Sbírka ===== */
const ZAL=['Postavy','Trofeje','Yoya','Provázky'],SB={z:0,s:0,i:0,t:0},POL=()=>SB.z===0?[...PO,0,0]:SB.z===1?TR:SB.z===2?YO:PR,mam=(z,q)=>!!q&&(z===0?!!sv.po[q.k]:z===1?!!sv.tr[q.k]:!q.k||!!sv.tr[q.k]);
const spir=()=>Array.from({length:70},(_,i)=>{const t=i/69,a=t*TAU*3.2;return[Math.cos(a)*(.66-.0*t),.12+t*1.05,Math.sin(a)*.66]});
// nakreslí jednu věc ze sbírky na počátek, výška asi 1,4
function vec(z,q,mm_,znam){const T_=znam?BI:[.05,.035,.05],d=(n,m,b=BI,e=0,a=1)=>dr(n,mm(mm_,m),znam?b:T_,znam?e:0,a);if(!q){d('ot',mT(0,.05,0),znam?BI:[.3,.22,.28]);return}
 if(z===2){d(q.m,M(mT(0,.66,0),mX(.1),mS(1.12),mZ(-T*1.3)))}
 else if(z===3){const id=PR.indexOf(q),n=FR.length;lankoP(spir(),id,.075);for(let i=n;i<FR.length;i++)FR[i][1]=mm(mm_,FR[i][1]);d('kruh',M(mT(0,1.38,0),mS(.5)));d('tyc',M(mT(0,0,0),mS(1.3,1.2,1.3)))}
 else if(q.m==='mra'){d('mra',mS(1.15));for(let i=0;i<6;i++)d('noha',M(mS(1.15),mT(-.25+(i%3)*.27,.32,i<3?.16:-.16),mX(i<3?-.55:.55),mZ(Math.sin(T*6+i*2.1)*.25)))}
 else if(q.m==='vosa'){const m=M(mT(0,.75+Math.sin(T*2)*.08,0),mS(1.25));d('vosa',m);for(const s of[1,-1])d('kri',M(m,mT(0,.2,s*.16),mX(s*(.6+Math.sin(T*50)*.5))),BI,.2)}
 else if(q.m==='metla')d('metla',M(mT(0,.72,0),mS(.72),mY(T*4)));
 else if(q.m==='dort')d('dort',mS(.33));
 else if(q.m==='zlb'){for(let i=0;i<3;i++)d('zlb',M(mY(i/3*TAU),mT(.42,.34,0),mS(.9)),BI,.05)}
 else{d(q.m,mS(q.m==='t_tre'?.82:.95));if(q.m==='t_doza')d('t_sklo',mS(.95),BI,0,znam?.22:.6)}}
const NAH={};
function nahledy(){const S=132,c0=document.createElement('canvas');c0.width=c0.height=S;const x=c0.getContext('2d'),T0=T;T=.6;for(let z=0;z<4;z++)for(const[i,q]of[...[PO,TR,YO,PR][z],0].entries())for(const zn of[0,1]){if(z>1&&!zn)continue;FR=[];GW=[];vec(z,q,mY(z===2?-.45:z?.3:-.5),zn);const E=[0,1.55,4.6],VP=mm(persp(.45,1,.5,30),oko(E,[0,.66,0])),LM=mm(orto(3,3,1,60),oko([LS[0]*20,LS[1]*20,LS[2]*20],[0,.6,0]));vykres(VP,LM,E,{x:0,y:cv.height-S,w:S,h:S},0,[.055,.03,.045]);x.drawImage(cv,0,0,S,S,0,0,S,S);NAH[z+'_'+(q?i:'x')+'_'+zn]=c0.toDataURL('image/png')}T=T0}
function sbirka(z=SB.z){SB.z=z;ST='sbirka';$('#karta').hidden=$('#hud').hidden=$('#ov').hidden=true;$('#rada').style.opacity=0;const k=$('#sb');k.hidden=false;const zam=SB.s>0,P_=zam?[0,0,0,0,0]:POL();SB.i=Math.min(SB.i,P_.length-1);const q=P_[SB.i],m=mam(z,q);
 const st=(a,b)=>`<span>${a} <b>${b}</b></span>`;let d;
 if(zam)d=`<h2>${SV[SB.s]}</h2><p>Tenhle svět se teprve chystá. Bude mít vlastní postavy, trofeje, yoya i provázky.</p>`;
 else if(!q)d=`<h2>Neznámá postava</h2><p>Potkáš ji v některém dalším levelu Cukrárny.</p>`;
 else if(z===0)d=m?`<h2>${q.n}</h2><p>${q.p}</p><p class="t">${q.z}</p>${q.k==='met'?'':`<div class="st">${st('Sraženo',sv.po_n[q.k]||0)}</div>`}`:`<h2>Neznámá postava</h2><p>Objeví se tu, až ji v levelu potkáš.</p>`;
 else if(z===1)d=`<h2>${q.n}</h2><p>${q.p}</p><p class="t">${m?'Získaná trofej':q.c?`Zatím ${Math.min(q.c,sv.po_n.mra||0)} z ${q.c}`:'Ještě ji nemáš'}</p>`;
 else{const na_=z===2?sv.y===SB.i:sv.p===SB.i;d=`<h2>${q.n}</h2><p>${q.p}</p><div class="st">${z===2?st('Skok',(q.j*q.j/68).toFixed(1).replace('.',','))+st('Vydrží nárazů',q.st):st('Dosah',String(q.R).replace('.',','))}</div><p class="t">${m?'Získané':q.z}</p><button class="go" data-na="1" ${na_?'disabled':''}>${na_?'Nasazené':m?'Nasadit':'Nasadit na zkoušku'}</button>`}
 k.innerHTML=`<div class="hr"><button data-dom="1">Domů</button><span class="sve"><button data-sv="-1" aria-label="Předchozí svět">‹</button><b>${SV[SB.s]}</b><button data-sv="1" aria-label="Další svět">›</button></span></div><div class="pa"><div class="ta">${ZAL.map((n,i)=>`<button data-z="${i}" aria-pressed="${i===z}">${n}</button>`).join('')}</div><div class="mr">${P_.map((q,i)=>{const zn=z>1?1:mam(z,q)?1:0;return`<button data-i="${i}" aria-pressed="${i===SB.i}" aria-label="${q&&(z>0||zn)?q.n:'Neznámé'}"><img alt="" src="${NAH[z+'_'+(q?(z?i:PO.indexOf(q)):'x')+'_'+(q?zn:0)]}"></button>`}).join('')}</div><div class="de">${d}</div></div>`;SB.t=0}
A.addEventListener('click',e=>{const b=e.target.closest('#sb button,[data-sb]');if(!b)return;const D=b.dataset;if(D.sb){SB.s=0;SB.i=0;sbirka(+D.sb)}else if(D.dom)menu();else if(D.sv){SB.s=(SB.s+ +D.sv+SV.length)%SV.length;SB.i=0;sbirka()}else if(D.z){SB.i=0;sbirka(+D.z)}else if(D.i){SB.i=+D.i;sbirka()}else if(D.na){if(SB.z===2)sv.y=SB.i;else sv.p=SB.i;uloz();cink(880,.05,.5);sbirka()}});
// trofeje po dojetí
function odmeny(){const n=[],d=k=>{if(!sv.tr[k]){sv.tr[k]=1;n.push(k)}};d('dort');if(Q.zl.every(v=>v))d('pral');if(Q.bo===L.bo.length)d('doza');if(!Q.pad)d('tres');if((sv.po_n.mra||0)>=10)d('kor');uloz();return n}
