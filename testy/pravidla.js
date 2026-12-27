// kontrola: nejvýš jedna novinka na level a nic, co ještě nebylo vysvětlené
()=>{const o=[];for(let n=1;n<=30;n++){const L=J.LVD[n-1],w=(n-1)/10|0,U=[];const p=(c,...k)=>c&&U.push(...k);if((J.NOV[n]||[]).length>1)o.push(n+': víc novinek');
p(L.sv||L.h,w===2?'ohne':'svetlo');p((L.sv||L.h)&&(L.um??3)>0,'utok');p(L.zh,'zhasina');p(L.pk,'poklad');p(L.kl,'klec');p(L.zam,'zamek');p(L.ryc,'vledu');p(L.ne,L.ne?.[0]);p(L.nx,L.nx?.[0]);p(L.o||L.z,'odrazh');p(L.v,'velky');p(L.d,'dvojce');p(L.l,'led');p(L.r,'rampouch');p(L.vi,'vitr');p(L.t,'tvrdy');p(L.zr,'odraz');p(L.mr,'svet3');p(L.lov<99,'lovec');
for(const k of U)if(!(J.DOD[k]<=n))o.push(n+': '+k+' ještě nezná');for(const k of J.ddZnam(n))if(!J.DN[k])o.push(n+' chybí '+k);for(const k of J.NOV[n]||[])if(!['tah','otac','kruh','svetrik','svih','special','dvesvetla','boss1','boss2','boss3','vledu'].includes(k)&&!U.includes(k)&&!(k==='zhasina'&&L.zh))o.push(n+': novinka '+k+' v levelu není')}
return o.length?o:'pravidla v pořádku'}
