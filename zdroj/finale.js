/* ===== finále: krátká scéna po výhře, než přijede tabule s výsledky. Yoyo se roztočí, světla vybouchnou a světlo přeběhne po provázku k dalšímu levelu. Klepnutím jde přeskočit ===== */
const FIN={do:.42,vy:1.3,dr:1.75,ko:3.1,pr:.55};/* dopad, výbuch světel, cesta k dalšímu levelu, přejezd na podium, jak dlouho trvá */
const mi9=(a,b,u)=>a+(b-a)*u,finKlid=()=>!!window.matchMedia?.('(prefers-reduced-motion:reduce)').matches,vyh=u=>u<=0?0:u>=1?1:1-Math.pow(1-u,3),mek=u=>u<=0?0:u>=1?1:u*u*(3-2*u);
/* krátký výkřik podle toho, jak se jelo. | = nový řádek */
const finKrik=(r,q)=>ntx(q.sv?['Boss|má dost!','Boss is|toast!']:!r.pad&&r.zl===3&&r.bo>=r.vse?['Dokonalá|jízda!','Perfect|run!']:q.rek?['Rychleji|než minule!','Faster than|last time!']:!r.pad?['Ani|škrábnutí!','Not a|scratch!']:r.zl===3?['Zlatá|trojka!','Golden|three!']:r.bo>=r.vse?['Do|posledního!','Every|last one!']:r.pad>2?['Vydřeno!','Hard-won!']:[['Tohle|sviští!','What a|spin!'],['Roztočeno!','Spun up!'],['Paráda!','Smooth!']][q.i%3]);
function finStart(){const f=skK?.fi;if(!f)return;if(finKlid()){skK.fi=null;return}f.t=f.rot=0;f.s=0;$('#card').classList.add('fin')}
/* přeskočit: rovnou k přejezdu na podium */
function finSkok(){const f=skK?.fi;if(!f||f.t<.5)return;if(f.t<FIN.ko)f.t=FIN.ko}
function finKonec(){const K=skK,f=K.fi;K.fi=null;K.t=.56;K.ro=f.rot-5;K.rv=9;K.kl=performance.now()+320;$('#card').classList.remove('fin');konVejde()}
addEventListener('click',e=>{if(scr!=='sk'&&!skK)return;if(skK?.fi){e.stopPropagation();e.preventDefault();finSkok()}else if(skK?.kl>performance.now()){e.stopPropagation();e.preventDefault()}},true);
addEventListener('keydown',e=>{if(skK?.fi&&(e.key===' '||e.key==='Enter'||e.key==='Escape')){e.preventDefault();finSkok()}},true);
function finKres(dt){const K=skK,f=K.fi,t0=f.t,t=f.t+=dt,s=SKW[K.w||0],c=K.c||SK_().barva,zl=f.zl===3,u=mek((t-FIN.ko)/FIN.pr),kr=a=>t0<a&&t>=a;
 /* odkud kam: uprostřed velké, na konci přesně tam, kde ho čeká podium */
 const R1=Math.min(H*.17,W*.1),D1=Math.min(W*.215,H*.46),f1=H-D1*1.07*DRY-Math.max(12,H*.05),R0=Math.min(H*.235,W*.15),D0=Math.min(W*.3,H*.62),f0=H*.74,X=mi9(W*.5,W*.255+(K.sv?W*.105:0),u),R=mi9(R0,R1*(K.sv?.62:1),u),D=mi9(D0,D1,u),fl=mi9(f0,f1,u),PX=mi9(W*.5,W*.255,u),cy=fl-R*1.02;
 const nab=mek((t-FIN.do)/(FIN.vy-FIN.do)),po=t-FIN.vy,vb=po>0?Math.exp(-po*1.5):0,w=t<FIN.do?9:po<0?6+nab*50:9+47*Math.exp(-po*1.1);f.rot+=w*dt;
 g.fillStyle='#0a0709';g.fillRect(0,0,W,H);g.save();g.globalAlpha=.25+.75*(po>0?1:nab*.35);kulisy(K.ku??s.w,PX,cy,fl,H,c,null);g.restore();
 {const z=g.createLinearGradient(0,fl-8,0,H);z.addColorStop(0,'#0a070900');z.addColorStop(.14,mixc('#0c0a11',c,.17));z.addColorStop(1,mixc('#08060a',c,.04));g.fillStyle=z;g.fillRect(0,fl-8,W,H)}
 /* reflektory se rozsvěcují jeden po druhém, po výbuchu se rozjedou do stran */
 g.globalCompositeOperation='lighter';
 for(let i=0;i<4;i++){const k=FIN.do+.13*i;if(kr(k))snd(196*Math.pow(1.122,i*2),.09,'triangle',120,.05);const a=vyh((t-k)/.22)*(1-u);if(a<=0)continue;const m=(i%2?1:-1)*(i<2?.4:.24);kuzel(W*.5+m*W*1.05,W*.5+m*W*(.18+(po>0?Math.sin(t*1.5+i)*.12+.3*vyh(po*1.6):0)),fl,W*.075,i<2?c:'#fff0d8',(.13+.12*vb)*a)}
 kuzS(PX,X,fl,W*.13,.1+.1*nab+.18*vb,'#eef2ff');g.globalCompositeOperation='source-over';
 deskaSveta(PX,fl,D,c,K.hv-(K.nove?1:0),0);
 /* světelné kruhy kolem roztočeného yoya */
 const krZ=(q,a,l,col)=>{if(a<=.01)return;g.globalAlpha=a;g.strokeStyle=col;g.lineWidth=l;g.beginPath();g.arc(X,cy,q,0,TAU);g.stroke()},paprsky=()=>{g.save();g.globalCompositeOperation='lighter';g.lineCap='round';const a=po<0?nab:Math.max(vb,(1-u)*.3);
  for(let i=0;i<9;i++){const q=R*(1.1+.085*i),st=f.rot*(.33+.045*(i%4))*(i%3===1?-1:1)+i*2.1,l=.6+2.1*nab*(.3+(i*5%7)/7);g.strokeStyle=i%3?c:'#ffffff';g.lineWidth=Math.max(1,R*(.062-.0045*i));for(let k=0;k<5;k++){g.globalAlpha=a*(k+1)/5*(.95-.06*i);g.beginPath();g.arc(X,cy,q,st+l*k/5,st+l*(k+1)/5);g.stroke()}}
  if(po>0)for(const[z,v,l]of[[0,1.5,R*.1],[.1,1.15,R*.05],[.22,.8,R*.03]]){const e=po-z;if(e>0&&e<1.1)krZ(R*(1+vyh(e/1.1)*v*2.3),Math.pow(1-e/1.1,2)*.75,l*(1-e/1.1)+1,z===.1?'#ffffff':c)}g.restore()};
 const pd=cl(t/FIN.do,0,1),y=-R+(cy+R)*(pd<1?pd*pd:1-Math.abs(Math.sin((t-FIN.do)*8))*Math.exp(-(t-FIN.do)*7)*.1),tr=nab*(po<0?1:vb)*R*.018,xx=X+Math.sin(t*71)*tr,yo=cur();
 {const l=g.createLinearGradient(0,0,0,y);l.addColorStop(0,'#ffffff20');l.addColorStop(1,'#ffffffd0');g.strokeStyle=l;g.lineWidth=1.6;g.globalAlpha=cl(1-(t-FIN.vy)*3,0,1);g.beginPath();g.moveTo(X,0);g.lineTo(xx,y);g.stroke();g.globalAlpha=1}
 paprsky();
 const oy={yaw:mi9(.62,.55*Math.sin(T*.7),u),pit:.1,rot:f.rot,t:1,sl:0,w:Math.min(60,w)};
 g.save();g.beginPath();g.rect(0,fl-2,W,H);g.clip();g.globalAlpha=.3;g.translate(0,2*(fl+R*.02));g.scale(1,-1);yo3(g,yo,xx,y,R,oy);g.restore();yo3(g,yo,xx,y,R,oy);
 /* výbuch: záblesk, jiskry a věci ze světa */
 if(po>0){g.save();g.globalCompositeOperation='lighter';if(po<.5){const z=g.createRadialGradient(X,cy,0,X,cy,W*.6),a=Math.pow(1-po/.5,2);z.addColorStop(0,rgbaC('#ffffff',.55*a));z.addColorStop(.3,rgbaC(c,.4*a));z.addColorStop(1,rgbaC(c,0));g.fillStyle=z;g.fillRect(0,0,W,H)}
  for(let i=0;i<44;i++){const a=i*2.39996,v=.55+.45*((i*7)%11)/11,e=vyh(po/1.5),d=R*(1.1+e*4.6*v),x=X+Math.cos(a)*d*1.25,yy=cy+Math.sin(a)*d*.8+po*po*H*.09,al=cl(1.5-po*v*1.1,0,1);if(al<=0||u>.9)continue;g.globalAlpha=al*(.6+.4*Math.sin(t*16+i));g.fillStyle=i%3===0?(zl?'#ffd98a':'#fff'):i%3===1?c:'#fff4de';P4(x,yy,(3+i%4*1.6)*(1-u))}g.restore();
  const n=K.pad?null:s.kon?.pad||'bon';if(n&&u<1)for(let i=0;i<14;i++){const a=-Math.PI*(.12+.76*(i+.5)/14),v=(.9+.35*((i*5)%7)/7)*H*1.15,x=X+Math.cos(a)*v*po*1.05,yy=cy+Math.sin(a)*v*po+H*.95*po*po,z=H*(.045+.013*(i%3));if(yy>H+z)continue;g.save();g.globalAlpha=1-u;g.translate(x,yy);g.rotate(t*(i%2?5:-5)+i);g.scale(Math.cos(t*5+i),1);g.drawImage(kusC(n,i%5),-z,-z,z*2,z*2);g.restore()}}
 /* zlaté věci z levelu dopadnou jedna po druhé, vlevo výkřik podle jízdy, vpravo coiny */
 const od=1-mek((t-FIN.ko)/.25);if(po>0&&od>.01){const Z=Math.min(H*.23,W*.13),dp=ostr();
  for(let i=0;i<3;i++){const k=FIN.vy+.12+i*.2,e=t-k,on=i<f.zl,x=W*.5+(i-1)*Z*1.12,yy=H*.135+(i===1?-1:1)*H*.012;if(on&&kr(k)){snd([659,784,1046][i],.3,'triangle',[659,784,1046][i],.09);snd(140,.1,'triangle',90,.09)}if(e<0)continue;
   const p=vyh(e/.16),z=Z*(on?mi9(2.5,1,p)*(1+.16*Math.sin(Math.min(e,.6)*24)*Math.exp(-e*8)):1),o=kusC(f.mz,undefined,Math.min(256,Math.round(Z*dp/32)*32),on?1:0,.35,f.mk);
   g.save();g.globalAlpha=od*(on?p:.16);if(on){g.globalCompositeOperation='lighter';const q=g.createRadialGradient(x,yy,0,x,yy,Z*.8),a=.28+.6*Math.exp(-e*5);q.addColorStop(0,rgbaC('#ffd98a',a*od));q.addColorStop(1,rgbaC('#ffd98a',0));g.fillStyle=q;g.fillRect(x-Z,yy-Z,Z*2,Z*2);if(e>.12&&e<.6){const b=(e-.12)/.48;g.strokeStyle='#ffe9b8';g.globalAlpha=od*Math.pow(1-b,2);g.lineWidth=Z*.06*(1-b)+1;g.beginPath();g.arc(x,yy,Z*(.4+vyh(b)*.6),0,TAU);g.stroke();g.globalAlpha=od}g.globalCompositeOperation='source-over'}g.drawImage(o,x-z/2,yy-z/2,z,z);g.restore()}
  const il=parseFloat(getComputedStyle($('#sk')).paddingLeft)||16,bx=W*.5-R0*1.45,sL=(il+bx)/2,sP=W-(il+bx)/2,wd=(bx-il)*.96,yy=H*.47;
  const te=(x,y0,v,tx,a,col,q,sk,na=0)=>{if(a<=.01)return;g.save();g.translate(x,y0);g.rotate(na);g.scale(sk,sk);g.globalAlpha=a*od;g.textAlign='center';g.textBaseline='middle';let k=v;const L=tx.split('|');do g.font=`${q} ${k}px Outfit,sans-serif`;while(L.some(l=>g.measureText(l).width>wd)&&(k-=1)>11);g.shadowColor='#000d';g.shadowBlur=k*.45;L.forEach((l,i)=>{const Y=(i-(L.length-1)/2)*k*1.02;const z=g.createLinearGradient(0,Y-k*.5,0,Y+k*.5);z.addColorStop(0,'#ffffff');z.addColorStop(1,col);g.fillStyle=z;g.fillText(l,0,Y)});g.restore()};
  {const e=t-FIN.vy-.05,p=vyh(e/.18);if(kr(FIN.vy+.05))snd(110,.16,'triangle',70,.12);te(sL+Math.sin(e*60)*3*Math.exp(-e*12),yy,H*.105,f.kr,p,mixc(c,'#ffffff',.45),'300',mi9(2.1,1,p),-.05)}
  if(f.co){const e=t-FIN.vy-.55,u9=vyh(e/.7),n=Math.round(f.co*u9),p=vyh(e/.2);if(e>0){if(e<.7&&Math.floor(e*14)!==Math.floor((t0-FIN.vy-.55)*14))snd(700+u9*700,.05,'triangle',900+u9*700,.03);te(sP,yy,H*.13,'+'+n,p,'#ffc94f','300',mi9(1.7,1,p)*(1+.05*Math.exp(-Math.max(0,e-.7)*7)),.04);for(let i=0;i<7;i++){const q=(e-i*.07)/.45;if(q<=0||q>=1)continue;const a=Math.sin(q*Math.PI),x=mi9(X+R,sP-wd*.2,mek(q)),y9=mi9(cy,yy,q)-a*H*.13,r=H*.024;g.save();g.globalAlpha=Math.min(1,a*3)*od;g.translate(x,y9);g.scale(Math.cos(t*14+i),1);g.lineWidth=r*.62;const z=g.createLinearGradient(0,-r,0,r);z.addColorStop(0,'#fff3c4');z.addColorStop(.5,'#ffc94f');z.addColorStop(1,'#a86a12');g.strokeStyle=z;g.beginPath();g.arc(0,0,r*.8,0,TAU);g.stroke();g.restore()}te(sP,yy+H*.095,H*.042,f.co===1?'coin':ntx([f.co<5?'coiny':'coinů','coins']),p,'#ffc94f','400',1)}}}
 /* provázek s levely světa: světlo přeběhne k dalšímu */
 const dk=t-FIN.dr;if(dk>-.25){const a=vyh((dk+.25)/.25)*(1-mek((t-FIN.ko)/.25)),n=10,x0=W*.17,kx=W*.66/(n-1),yy=H*.9,r=Math.min(H*.032,W*.018),e=mek((dk-.15)/.62),P=q=>x0+kx*q,Y9=q=>yy+Math.sin(q/(n-1)*Math.PI)*H*.022,i=f.i,ho=f.ho;
  if(a>.01){g.save();g.lineCap='round';g.globalAlpha=a*.5;g.strokeStyle='#ffffff';g.lineWidth=1.6;g.beginPath();for(let q=0;q<=n-1;q+=.25)g.lineTo(P(q),Y9(q));g.stroke();
   const kam=i<n-1&&f.da?i+e:i;if(i<n-1&&f.da&&e>0){g.globalCompositeOperation='lighter';g.strokeStyle=c;for(const[l,o]of[[r*1.1,.25],[r*.5,.6],[2,1]]){g.globalAlpha=a*o;g.lineWidth=l;g.beginPath();for(let q=0;q<=8;q++)g.lineTo(P(i+e*q/8),Y9(i+e*q/8));g.stroke()}g.globalCompositeOperation='source-over'}
   for(let q=0;q<n;q++){const m=ho[q]||q===i,dl=q===i+1&&f.da&&e>=1,z=r*(q===i&&dk<.15?1+.5*Math.exp(-Math.max(0,dk+.25)*9):dl?1.25+.7*Math.exp(-(dk-.77)*6):1),x=P(q),y9=Y9(q);g.globalAlpha=a;const G9=g.createRadialGradient(x-z*.35,y9-z*.4,0,x,y9,z);if(m||dl){G9.addColorStop(0,'#ffffff');G9.addColorStop(.35,dl?'#ffffff':mixc(c,'#ffffff',.35));G9.addColorStop(1,dl?mixc(c,'#ffffff',.3):mixc(c,'#0a0709',.3))}else{G9.addColorStop(0,'#5b5666');G9.addColorStop(1,'#1b1820')}g.fillStyle=G9;g.beginPath();g.arc(x,y9,z,0,TAU);g.fill();
    if(dl||q===i){g.globalAlpha=a*(dl?1:.75);g.font=`${dl?600:400} ${r*(dl?1.5:1.15)}px Outfit,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(q+1,x,y9-z-r*1.05)}}
   if(i<n-1&&f.da&&e>0&&e<1){g.globalAlpha=a;yo3(g,yo,P(kam),Y9(kam)-r*.2,r*1.5,{yaw:.5,pit:.1,rot:f.rot*.8,t:1,sl:0})}g.restore()}
  if(f.da&&i<n-1){if(kr(FIN.dr+.15))snd(523,.5,'triangle',1046,.05);if(kr(FIN.dr+.77)){snd(1046,.22,'triangle',1318,.08);snd(1568,.3,'triangle',1568,.04)}}}
 /* zvuky: dopad, roztáčení, výbuch */
 if(kr(FIN.do))snd(190,.16,'triangle',120,.14);if(kr(FIN.do+.05))snd(150,FIN.vy-FIN.do,'triangle',620,.06);if(kr(FIN.vy)){[523,659,784,1046].forEach((q,i)=>setTimeout(()=>{if(skK===K)snd(q,.5,'triangle',q,.075)},i*55));}
 if(t>=FIN.ko+FIN.pr)finKonec()}
