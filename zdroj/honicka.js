/* ===== HONIČKA: světy, které mám odemčené, věci na cestě a odměny za výdrž =====
   Každý svět má svoje: co zpomalí na zemi (lz), jednu další nepříjemnost a jedno vlastní vylepšení. Turbo, magnet a štít jsou všude. */
const HOV=[/* [barva louže, její jméno], [druh, jméno] zhoršení, [druh, jméno] vylepšení */
 [['#e8a020',['Med','Honey']],['tez',['Kynuté těsto','Rising Dough']],['dvoj',['Dvojitá porce','Double Helping']]],
 [['#d8c9a0',['Rozlitý vosk','Spilled Wax']],['tma',['Zhasnuté lampy','Lamps Out']],['zpom',['Diamant zkameněl','Diamond Turned to Stone']]],
 [['#7a5ac8',['Pomalé tempo','Slow Tempo']],['krat',['Prasklá struna','Snapped String']],['pera',['Vysoké cé','High C']]],
 [['#f2efe6',['Lepidlo','Glue']],['tma',['Rozlitá čerň','Spilled Black']],['dvoj',['Zlatý rám','Golden Frame']]],
 [['#d9b98a',['Lepicí páska','Sticky Tape']],['krat',['Nůžky','Scissors']],['lano',['Nekonečná stužka','Endless Ribbon']]],
 [['#6b4a2a',['Zpožděné hodiny','Late Clock']],['tez',['Olověné závaží','Lead Weight']],['zpom',['Zastavený čas','Stopped Time']]],
 [['#e8f6ff',['Hluboký sníh','Deep Snow']],['krat',['Zmrzlý provázek','Frozen String']],['pera',['Sněhulákův odraz','Snowman Spring']]],
 [['#ff6fb8',['Žvýkačka','Chewing Gum']],['tma',['Výpadek proudu','Power Cut']],['lano',['Prodlužovačka','Extension Cord']]],
 [['#5a3d22',['Bahno','Mud']],['tez',['Kokos na zádech','Coconut on Your Back']],['lano',['Dlouhá liána','Long Vine']]],
 [['#c9d2f5',['Zamlžené sklo','Foggy Glass']],['tma',['Zatažené závěsy','Drawn Curtains']],['dvoj',['Dvojitý odraz','Double Reflection']]],
 [['#1c1a1e',['Mazut','Heavy Oil']],['tez',['Ocelová matice','Steel Nut']],['pera',['Píst v patách','Piston Heels']]],
 [['#2f8a5a',['Chaluhy','Seaweed']],['tma',['Oblak inkoustu','Ink Cloud']],['zpom',['Protiproud','Countercurrent']]]];
/* druhy: d = kolik vteřin, z = 1 zhoršení, c barva, i ikona, t co dělá */
const HOE={turbo:{d:2.6,c:'#ffcf5a',i:'M4 5l7 7-7 7M12 5l7 7-7 7',n:['Turbo','Turbo'],t:['Letíš na diamant, nic tě nezastaví','You fly at the diamond, nothing stops you']},
 magnet:{d:8,c:'#ff6f7e',i:'M5 4v8a7 7 0 0 0 14 0V4h-4.500v8a2.500 2.500 0 0 1-5 0V4ZM5 8h4.500M14.500 8H19',n:['Magnet','Magnet'],t:['Bonbony přiletí samy','Candies come to you']},
 stit:{d:0,c:'#8fe3ff',i:'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6Z',n:['Štít','Shield'],t:['Jeden náraz ti neuškodí','One hit will not hurt']},
 dvoj:{d:9,c:'#ffd76a',i:'M4 9a3 3 0 1 1 5 2l-5 6h6M14 9l6 8M20 9l-6 8',t:['Každý bonbon tě přiblíží dvakrát tolik','Every candy brings you twice as close']},
 lano:{d:10,c:'#9be36a',i:'M3 18c7 0 3-12 10-12h7M17 3l3 3-3 3',t:['Na diamant dosáhneš z větší dálky','You reach the diamond from farther away']},
 pera:{d:9,c:'#7fe0c0',i:'M7 20h10M7 17l10-3M7 13l10-3M12 7V2M9 5l3-3 3 3',t:['Skáčeš o hodně výš','You jump much higher']},
 zpom:{d:5,c:'#a9c8ff',i:'M12 3a9 9 0 1 0 .1 0M9.500 8.500v7M14.500 8.500v7',t:['Diamant stojí skoro na místě','The diamond barely moves']},
 med:{d:2.4,z:1,c:'#ff9a4a',i:'M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11M9 14a3 3 0 0 0 3 3',t:['Jedeš pomaleji a diamant ujíždí','You go slower and the diamond pulls away']},
 tez:{d:6,z:1,c:'#c08cff',i:'M7.500 10h9l3 10h-15ZM12 10a3 3 0 1 0-.1 0',t:['Ztěžkneš a skočíš níž','You get heavy and jump lower']},
 krat:{d:7,z:1,c:'#ff7a9a',i:'M4 12h6M14 12h6M10 7v10M14 7v10',t:['Provázek dosáhne jen na kousek','Your string reaches only a little']},
 tma:{d:6,z:1,c:'#8f8aa8',i:'M19 14A8 8 0 1 1 10 4a7 7 0 0 0 9 10',t:['Vidíš jen kousek před sebe','You see only a little ahead']}};
/* odměny za vzdálenost v jedné jízdě: [yo, diamanty]. Dál pak každých 5 000 yo dalších 40 */
const HOM=[[400,1],[800,2],[1300,3],[2000,5],[3000,8],[4500,12],[6500,18],[9000,25],[12000,35]],honCil=i=>i<HOM.length?HOM[i]:[12000+(i-HOM.length+1)*5000,40];
/* balíček jen jednou za život, za rekord */
const HOB=[[2500,'stribro'],[6000,'zlato'],[15000,'secret']];
const honMam=()=>Math.min(SKW.filter(s=>s.l).length,(skHot()/10|0)+1,HOV.length),honMa=k=>H9?.e?.[k]?.t>0;
/* další jeviště: nejdřív ten, ve kterém zrovna jsem, pak odemčené dokola a nikdy dvakrát za sebou */
function honSvet(){const n=honMam();if(!H9.ws)H9.ws=[];if(!H9.ws.length){H9.ws=Array.from({length:n},(_,i)=>i).sort(()=>Math.random()-.5);if(n>1&&H9.ws[0]===H9.w)H9.ws.push(H9.ws.shift())}return H9.w=H9.ws.shift()}
/* získat věc. Nové zhoršení vystřídá předchozí, aby se nesečetly do neřešitelna */
function honDej(k,n){const q=HOE[k],nm=n||q.n;if(q.z&&(H9.tu>0||P.im>.2&&k!=='med'))return;if(q.z&&P.st>0){P.st--;jis(P.x,P.y,24,C.lin,7);zvuk('sklo',.5);rad(ntx(['Štít to odrazil','The shield blocked it']),1.4);return}
 if(q.z)for(const j in H9.e)if(HOE[j].z)delete H9.e[j];if(k==='stit')P.st=Math.min(2,P.st+1);else H9.e[k]={t:q.d,m:q.d,n:nm};if(k==='turbo')H9.tu=q.d;if(k==='magnet')Q.sp.magnet=Math.max(Q.sp.magnet||0,q.d);if(q.z){zvuk('rana',.35);sum(200,1.4,.3,.2,90)}else{zvuk('spinac',.9);cink(988,.05,.4);cink(1319,.05,.5)}rad(ntx(nm)+': '+ntx(q.t).replace(/^./,c=>c.toLowerCase())+'.',1.9)}
/* každý krok: odpočet, louže, odměny */
function honVeci(dt){const h=H9;for(const k in h.e){const e=h.e[k];e.t-=dt;if(e.t<=0)delete h.e[k]}if(h.tu>0&&h.e.turbo)h.e.turbo.t=h.tu;
 for(const l of L.lz)if(!l.o&&P.gr&&P.x>l.x&&P.x<l.X&&P.y-RY-l.y<.3){l.o=1;honDej('med',HOV[SW][0][1]);jis(P.x,P.y-.4,20,l.c,4,.12)}
 if(honMa('med')&&P.gr&&Math.random()<dt*22)jis(P.x-.2,P.y-.45,1,honLc(),1.6,.09);
 const m=honM();while(m>=honCil(h.mi)[0]){const[y,d]=honCil(h.mi);h.mi++;h.vyd+=d;h.d+=d;if(!honPujc()){sv.ar.z+=d;save()}huCink([72,76,79,84]);Q.vl=.4;for(let i=0;i<4;i++)jis(P.x+1,P.y+1,12,[C.zl,C.bi,C.zelS,C.mod][i],8,.15);rad(ntx([`${kc(y)} yo! Za výdrž máš ${d} ${honSk(d)}.`,`${kc(y)} yo! You earned ${d} ${honSk(d)} for going the distance.`]),2.8)}
 for(const[y,k]of HOB)if(m>=y&&!honPujc()&&!(sv.ar.hb||[]).includes(k)){(sv.ar.hb??=[]).push(k);addPk(k);save();h.bal=(h.bal||[]).concat(k);rad(ntx([`${kc(y)} yo! Máš balíček navíc.`,`${kc(y)} yo! You earned a pack.`]),3)}}
const honLc=()=>hx(HOV[SW][0][0]);
/* ---- modely ---- */
mod('hoD',g=>{/* skleněný žeton s broušenou obrubou */g.lat([[0,-.05],[.5,-.05],[.56,0],[.5,.05],[0,.05]],8,hx('#17131c'),1,.03,mX(Math.PI/2));g.lat([[.5,-.09],[.62,-.03],[.62,.03],[.5,.09]],8,BI,1,.35,mX(Math.PI/2));for(let i=0;i<8;i++)g.kou(.045,BI,1,.6,M(mZ((i+.5)*TAU/8),mT(.6,0,0)),6)});
mod('hoZ',g=>{/* zhoršení: ostnatá obruba */g.lat([[0,-.05],[.46,-.05],[.5,0],[.46,.05],[0,.05]],20,hx('#1a0f14'),1,.03,mX(Math.PI/2));g.lat([[.46,-.08],[.53,0],[.46,.08]],20,BI,1,.35,mX(Math.PI/2));for(let i=0;i<10;i++)g.lat([[.1,0],[0,.24]],4,BI,1,.3,M(mZ(i*TAU/10),mT(0,.5,0)))});
mod('hoL',g=>{/* louže: rozteklý okraj s leskem */const P9=[],n=30;for(let i=0;i<n;i++){const a=i/n*TAU,r=1+.07*Math.sin(a*5)+.05*Math.sin(a*8+1);P9.push([Math.cos(a)*r,Math.sin(a)*r])}for(let i=0;i<n;i++){const a=P9[i],b=P9[(i+1)%n];g.t([0,.05,0],[b[0]*.88,.05,b[1]*.88],[a[0]*.88,.05,a[1]*.88],[0,1,0],[0,1,0],[0,1,0],BI,1,.12);g.q([a[0]*.88,.05,a[1]*.88],[b[0]*.88,.05,b[1]*.88],[b[0],0,b[1]],[a[0],0,a[1]],BI,1,.12)}for(const[x,z,r]of[[-.35,.2,.16],[.3,-.25,.11],[.45,.35,.08]])g.kou(r,BI,1,.4,M(mT(x,.05,z),mS(1,.3,1)),9)});
/* nepřátelé každého světa: [po zemi, ve vzduchu] */
const HON9=[['mra','vosa'],['kus','kma'],['fal3','pal3'],['kan4','zlo4'],['raz5','drk5'],['bud6','kuk6'],['tuc7','sov7'],['krs8','dro8'],['chaj','kytj'],['tvaz','disz'],['sroq','konq'],['krbm','fugm']];
const honModM=()=>DE===4&&SW?HON9[SW][0]:'mra',honModV=()=>DE===4&&SW?HON9[SW][1]:'vosa';
function honKresV(vi){for(const l of L.lz)if(vi((l.x+l.X)/2)){dr('hoL',M(mT((l.x+l.X)/2,l.y+.012,.35),mS((l.X-l.x)/2,1+.1*Math.sin(T*3+l.x),.95)),l.c,.18);zar((l.x+l.X)/2,l.y+.15,.6,1.3,l.c,.3)}
 for(const k of L.pk)if(!k.pr&&Math.abs(k.x-cam.x)<15){const q=HOE[k.k],y=k.y+Math.sin(T*2.6+k.x)*.12;k.yy=y;dr(q.z?'hoZ':'hoD',M(mT(k.x,y,0),mY(Math.sin(T*1.7+k.x)*.35),mZ(q.z?T*.7:0),mS(q.z?1.05:1.15)),hx(q.c),.4);zar(k.x,y,-.3,q.z?1.3:1.8,hx(q.c),q.z?.4:.75)}}
/* ikony kreslené přes 3D žetony a tma kolem yoya */
const HOP={},honP2=k=>HOP[k]??=new Path2D(HOE[k].i);
function honNad(){for(const k of L.pk)if(!k.pr&&k.yy!==undefined&&Math.abs(k.x-cam.x)<12){const p=bodP(k.x,k.yy,.1),u=bodP(k.x+1,k.yy,.1).x-p.x,s=u*.62/24;g.save();g.translate(p.x,p.y);g.scale(s,s);g.translate(-12,-12);g.lineWidth=2.3;g.lineCap=g.lineJoin='round';g.strokeStyle='#fff';g.stroke(honP2(k.k));g.restore()}
 if(honMa('tma')){const e=H9.e.tma,a=Math.min(1,e.t*2,(e.m-e.t)*3)*.93,p=bodP(P.x+2.6,P.y),u=bodP(P.x+3.6,P.y).x-p.x,z=g.createRadialGradient(p.x,p.y,u*3.4,p.x,p.y,u*7.6);z.addColorStop(0,'rgba(8,6,9,0)');z.addColorStop(1,`rgba(8,6,9,${a})`);g.fillStyle=z;g.fillRect(0,0,W,H)}}
/* nahoře uprostřed: co zrovna působí, prstenec ubývá a uprostřed jsou vteřiny */
let honEk='';function honIko(){const A=Object.entries(H9.e).sort((a,b)=>(HOE[a[0]].z||0)-(HOE[b[0]].z||0));if(P.st)A.unshift(['stit',{t:0,m:0,n:HOE.stit.n}]);const k=A.map(([k,e])=>k+Math.ceil(e.t*10)+(k==='stit'?P.st:'')).join();if(k===honEk)return;honEk=k;$('#hoe').innerHTML=A.map(([k,e])=>{const q=HOE[k],u=e.m?e.t/e.m:1;return`<span class="${q.z?'z':''}${e.m&&e.t<1.2?' ko':''}" style="--k:${q.c};--u:${(u*360).toFixed(0)}deg"><i><svg viewBox="0 0 24 24"><path d="${q.i}"/></svg></i><b>${k==='stit'?P.st+'×':Math.max(1,Math.ceil(e.t))+' s'}</b><em>${ntx(e.n)}</em></span>`}).join('')}
