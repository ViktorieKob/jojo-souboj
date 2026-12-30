/* tajná věc v levelu: po sebrání ji yoyo nese a musí ji donést k vlajce nebo do cíle. Ztracené srdíčko ji vrátí na místo */
const tjJm=()=>ntx(VO(SW).r1).replace('!','');
function tjVzal(h){if(DE||typeof STAV_!=='number')return rad(ntx(VO(SW).r1),2);if(skS().re[STAV_+1])return rad(tjJm()+': '+ntx(['tenhle kousek už máš.','you already have this one.']),2.4);Q.tn=h;hB='';hu();rad(ntx(VO(SW).r1)+' '+ntx([TJR[SW]+' k vlajce nebo do cíle a neztrať cestou srdíčko.','Carry it to a flag or the finish without losing a heart.']),4.5)}
const TJR=['Dones ho','Dones ho','Dones ho','Dones ji','Dones ho','Dones ho','Dones ho','Dones ji','Dones ji','Dones ho','Dones ji','Dones ji','Dones ho','Dones ho','Dones ji','Dones ji','Dones ho'];
function tjZtr(){const h=Q.tn;if(!h)return;Q.tn=null;h.pr=0;h.rd=1;for(let i=0;i<8;i++)jis(P.x,P.y,1,C.zl,5,.12);jis(h.x,h.y,14,C.zl,4,.1);hB='';hu();rad(tjJm()+': '+ntx(['ztracené srdíčko, kousek je zpátky na svém místě.','you lost a heart, so it is back in its place.']),3)}
/* doneseno: uloží se a hráč vidí, kolik chybí k odměně */
function tjMam(cil){if(!Q?.tn)return;Q.tn=null;skS().re[STAV_+1]=1;skU();const n=skRe(SW),z=n<5?5:10;hB='';if(cil)return;hu();jis(P.x,P.y,18,C.zl,6,.12);huCink([76,81,84,88],.05,.08);const e=$('#skt');e?.animate?.([{transform:'scale(1)'},{transform:'scale(1.7)'},{transform:'scale(1)'}],{duration:420});
 rad(`${tjJm()} ${n} / ${z}. `+(n===5?ntx(['Tajná bedýnka je tvoje, čeká v cíli.','The Secret Chest is yours, it waits at the finish.']):n===10?ntx(['Celá sada! Trofej čeká v cíli.','The whole set! The trophy waits at the finish.']):n<5?ntx([`Ještě ${5-n} a dostaneš Tajnou bedýnku.`,`${5-n} more for a Secret Chest.`]):ntx([`Ještě ${10-n} a dostaneš trofej.`,`${10-n} more for the trophy.`])),4)}
/* nesená věc krouží kolem yoya */
function tjNes(){if(!Q?.tn||ST==='konec')return;const a=T*3.2,x=P.x+Math.cos(a)*.95,y=P.y+.25+Math.sin(a*2)*.18,z=Math.sin(a)*.6;dr(SBN(SW)[2],M(mT(x,y,z),mY(T*2.4),mS(.5)),BI,.18,.999);zar(x,y,z,.8,C.zl,.55)}
/* vlajka a srdíčko patří NA podlahu: na vyvýšené podlaze bývaly utopené v ní a srdíčko nešlo sebrat */
function naZem(){vzh1();const z=x=>L.so.reduce((m,s)=>s.g&&!s.dy&&s.x<=x&&s.X>=x?Math.max(m,s.Y):m,0);for(const c of L.ck_)if(typeof c==='object')c.z=z(c.x);for(const h of L.hr)h.y=Math.max(h.y,z(h.x)+.95);L.cz=z(L.cil)/* cíl stojí na podlaze i ve vyvýšeném konci */}
