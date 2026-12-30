/* ===== CENA A AKCE. ak = {p akční cena, od, do}. Běžná cena leží v z0, y.p / y.ar / y.dia je vždycky to, co se platí dnes.
   Jen function, ne const: návrhy se čtou hned při startu, ještě než se sem dojde ===== */
function akCis(a){if(!a||typeof a!=='object')return null;const p=Math.round(+a.p),D=/^\d{4}-\d\d-\d\d$/;return p>0?{p:Math.min(p,99999),od:D.test(a.od)?a.od:'',do:D.test(a.do)?a.do:''}:null}
function akBez(y){const z=y.z0||y;return z.ar||z.dia||z.p}
function akBezi(a,p,D=dnes()){return!!(a&&a.do&&(!a.od||D>=a.od)&&D<=a.do&&a.p<p)}
function akPoc(y){const z=y.z0;if(!z)return;const a=akBezi(y.ak,akBez(y));y.akc=a?1:0;if(z.ar)y.ar=a?y.ak.p:z.ar;else if(z.dia)y.dia=a?y.ak.p:z.dia;else y.p=a?y.ak.p:z.p}
function akDej(y,o){y.ak=o.ob?akCis(o.ak):null;y.z0={p:y.p,ar:y.ar,dia:y.dia};akPoc(y);return y}
function akVse(){for(const A of[Y,STR,...Object.values(KOS)])for(const y of A)akPoc(y)}
function akDen(d){const[,m,t]=d.split('-');return en?['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m-1]+' '+ +t:+t+'. '+ +m+'.'}
function akPct(n,b){return'−'+Math.max(1,Math.round((1-n/b)*100))+' %'}
function akS(y){return y.akc?`<s class="aks">${kc(akBez(y))}</s>`:''}
function akStit(y){return y.akc?`<i class="akb" aria-label="${ntx(['Akce','Sale'])}">${akPct(y.ak.p,akBez(y))}</i>`:''}
function akR(y){return y.akc?`<small class="akr">${ntx(['Akce','Sale'])} ${akPct(y.ak.p,akBez(y))}, ${ntx(['běžně','usually'])} <s>${kc(akBez(y))}</s>, ${ntx(['do','until'])} ${akDen(y.ak.do)}</small>`:''}
/* co je teď v akci a hráč si to může koupit */
function akL(k){return k==='y'?Y.filter(y=>y.akc&&!sv.own[y.id]&&kup(y)):k==='s'?STR.filter(y=>y.akc&&!sv.str[y.id]&&kup(y)):KOS[k]?kosL(k).filter(q=>q.akc&&!kosM(k,q)&&q.lvl<=lvB()):[]}
function akSek(A,f){return A.length?`<section class="rs aksek"><div class="rh"><div><h2>${ntx(['Akce','Sale'])}</h2></div></div><div class="sg">${A.map(f).join('')}</div></section>`:''}
/* obvyklé ceny podle vzácnosti, změřené na věcech, které ve hře jsou: [coiny od, do], [diamanty od, do] */
function ceRoz(o){const k=o.typ==='s'?1:o.typ==='k'?2:0,D=k===2?[10,25,50,60,200,600][o.r]:DIA[o.r];return o.ob===2?[Math.max(1,Math.round(D*.6)),Math.round(D*1.6)]:[[[200,650],[800,2000],[2400,5000],[6000,12000],[15000,26000],[35000,60000]],[[80,250],[350,900],[1200,2400],[3000,6000],[8000,14000],[16000,24000]],[[240,500],[700,1450],[2000,4200],[4800,9600],[12000,24000],[32000,64000]]][k][o.r]}
/* cena podle bodů: na kolik využila, co její vzácnost dovolí. Vlastnost provázku se počítá taky */
function ceBody(o){const j=o.typ==='s'?1:0,b=boC(boZ(o),o.r,j).reduce((a,c)=>a+c,0)/BOL[j][o.r],t=j?b*.8+(o.fx?.2:0):b,[a,z]=ceRoz({...o,ob:1});return{p:kulC(a+(z-a)*t),di:Math.max(1,Math.round(DIA[o.r]*(.75+.5*t)))}}
function ceTed(o){return o.ob===2?o.di:o.p}
function ceMimo(o){if(!o?.ob||jeU(o)&&jeOdm(zakl(o.id))||o.id==='start'||o.o==='bavlna')return 0;const[a,b]=ceRoz(o),p=ceTed(o);return p<a?-1:p>b?1:0}
function ceStav(o){const m=ceMimo(o),[a,b]=ceRoz(o),z=cenaSama(o),c=o.ob===2?z.di:z.p;return`<span class="${m?'ces':'ceo'}">${ntx(m<0?['Na tuhle vzácnost je to moc levné.','Too cheap for this rarity.']:m>0?['Na tuhle vzácnost je to moc drahé.','Too expensive for this rarity.']:['Cena sedí ke vzácnosti.','The price fits the rarity.'])}</span> ${RAR[o.r][0]}: ${kc(a)} ${ntx(['až','to'])} ${kc(b)}. ${ntx(['Podle toho, co umí:','By what it can do:'])} <b>${kc(c)}</b>.`}
function akStav(o){const a=o.ak,p=ceTed(o),D=dnes();if(!a)return'';const m=a.p>=p?['Akční cena musí být nižší než běžná.','The sale price must be lower than the usual one.']:!a.do?['Nastav, do kdy akce platí.','Set when the sale ends.']:a.od&&a.do<a.od?['Konec je dřív než začátek.','The end is before the start.']:0;if(m)return`<span class="ces">${ntx(m)}</span>`;
 return`<s class="aks">${kc(p)}</s> <b>${kc(a.p)}</b> <i class="akb">${akPct(a.p,p)}</i> `+(D>a.do?ntx(['Akce už skončila, platí běžná cena.','The sale is over, the usual price applies.']):a.od&&D<a.od?ntx([`Začne ${akDen(a.od)} a skončí ${akDen(a.do)}`,`Starts ${akDen(a.od)}, ends ${akDen(a.do)}.`]):ntx([`Platí do ${akDen(a.do)} včetně.`,`Runs until ${akDen(a.do)}, that day included.`]))}
function edCena(){const o=OB();if(jeU(o)&&jeOdm(zakl(o.id))||o.id==='start'||o.o==='bavlna')return edKde();if(!o.ob)return`<p class="esp">${ntx(['V obchodě se tohle neprodává. Prodej zapneš v záložce Kde.','This is not sold in the shop. Turn that on in the Where tab.'])}</p>`;const a=o.ak,I=o.ob===2?ZAB(15):'<i class="cn"></i>';
 return`<div class="ekr"><span>${tt('Cena')}</span><div class="cer"><label class="cei">${I}${o.ob===1?edIn('p',o.p):edIn('di',o.di,4)}</label><button data-vb="au" data-v="1" aria-pressed="${!!o.au}">${ntx(['Počítat sama','Automatic'])}</button></div></div><p class="cst" id="cst">${ceStav(o)}</p>
 <div class="ekr"><span>${ntx(['Akce','Sale'])}</span><div class="vb r2"><button data-akc="0" aria-pressed="${!a}">${tt('Ne')}</button><button data-akc="1" aria-pressed="${!!a}">${ntx(['Zlevnit','Lower the price'])}</button></div></div>${a?`<div class="ekr"><span>${ntx(['Nová cena','New price'])}</span><div class="cer"><label class="cei">${I}${edIn('akp',a.p)}</label>${[20,30,50].map(n=>`<button data-akp="${n}">−${n} %</button>`).join('')}</div></div><div class="ekr ek2"><label>${tt('Od')}<input type="date" data-ei="akod" value="${a.od}"></label><label>${tt('Do')}<input type="date" data-ei="akdo" value="${a.do}"></label></div><p class="cst" id="akst">${akStav(o)}</p>`:''}`}
function akZl(o,n){const v=ceTed(o)*(1-n/100);return Math.max(1,o.ob===2?Math.round(v):v>=20?kulC(v):Math.round(v))}
function akPlus(n){const d=new Date();d.setDate(d.getDate()+n);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function akKlikE(o,d){edZ=1;keS.z=null;if(d.akp&&o.ak)o.ak.p=akZl(o,+d.akp);else if(d.akc==='0')delete o.ak;else if(d.akc==='1'&&!o.ak)o.ak={p:akZl(o,30),od:dnes(),do:akPlus(7)}}
/* psaní do políček: 1 = vyřízeno tady */
function akIn(o,k,v){if(o.ak){if(k==='akod')o.ak.od=v;else if(k==='akdo')o.ak.do=v;else if(k==='akp'){const n=parseInt(v);if(n>0)o.ak.p=Math.min(n,99999)}}ceObnov(o);return/^ak/.test(k)}
function ceObnov(o){const a=$('#cst'),b=$('#akst');if(a)a.innerHTML=ceStav(o);if(b)b.innerHTML=akStav(o)}
function ceTab(){return ntx(['Cena','Price'])+(ceMimo(OB())?' !':'')}
