/* ===== zvuk: hudba z tvojí nahrávky, ostatní krátké šumy a cinknutí ===== */
let ac,ma,hud_=1;try{hud_=+(localStorage.getItem('yoyo-skok-hu')??1)}catch(e){}
function zvStart(){if(!ac){try{ac=new(window.AudioContext||webkitAudioContext)();const b=ac.createBuffer(1,ac.sampleRate,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;ac.sum=b}catch(e){}}ac?.resume?.();if(!ma){ma=new Audio('hra.mp3');ma.loop=true;ma.volume=.22}hud_?ma.play().catch(()=>{}):ma.pause()}
function sum(f,q,v,l,f2=f){if(!ac)return;const t=ac.currentTime,s=ac.createBufferSource(),b=ac.createBiquadFilter(),g=ac.createGain();s.buffer=ac.sum;s.loop=true;b.type='bandpass';b.Q.value=q;b.frequency.setValueAtTime(f,t);b.frequency.exponentialRampToValueAtTime(f2,t+l);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+l);s.connect(b).connect(g).connect(ac.destination);s.start(t,Math.random()*.5);s.stop(t+l)}
function cink(f,v=.05,l=.35){if(!ac)return;const t=ac.currentTime;for(const[m,a]of[[1,1],[2.76,.35],[5.4,.12]]){const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=f*m;g.gain.setValueAtTime(v*a,t);g.gain.exponentialRampToValueAtTime(.0005,t+l/m**.5);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+l)}}
/* ===== hráč ===== */
const K={x:0,y:0,j:0,p:0,jt:0,pt:0},GR=34,RY=.55,HX=.42;
let ST='menu',T=0,P,Q,cam={x:1,y:3,z:0},FXp=[],rT=0;
const novy=()=>{Q={bo:0,zl:[0,0,0],ck:0,cas:0,pad:0,on:[1,0],de:0,br:0,brT:0,jede:0};for(const o of[...L.bo,...L.zl,...L.mr,...L.vo])o.pr=0;for(const m of L.mr)m.X=m.x,m.s=1;for(const v of L.vo)v.X=v.x,v.Y=v.y;Object.assign(L.ko,{x:L.ko.x0,y:L.ko.y0,vx:0,vy:0,hot:0});for(const c of L.ck_)c.on=0;na(1)};
const na=x=>{P={x,y:RY,vx:0,vy:0,gr:0,dir:1,rot:0,gl:0,la:null,sv:0,co:0,bu:0,sq:0,st:vyb().st,run:0,mr:0,im:0,oc:Array.from({length:7},(_,i)=>[x-i*.1,RY,0,0])};if(L.ko.x!==L.ko.x0&&!L.ko.hot)Object.assign(L.ko,{x:L.ko.x0,y:L.ko.y0,vx:0,vy:0});Q.br=Q.brT=0};
L.ck_=L.ck.map(x=>({x,on:0}));
const jis=(x,y,n,c,v=5,r=.13)=>{for(let i=0;i<n;i++){const a=Math.random()*TAU,s=v*(.3+Math.random()*.7);FXp.push({x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s+1.5,z:Math.random()*1.4-.4,c,l:.35+Math.random()*.4,t:0,r:r*(.6+Math.random())})}};
const KB=[C.kre,C.kar,C.mat],BB=[C.mal,C.pis,C.kar,C.mod,C.fia];
function rad(t,s=4){const e=$('#rada');e.textContent=t;e.style.opacity=1;rT=s}
const RAD=[[2,'Vlevo jezdíš, vpravo skáčeš. Podrž Skok a vyskočíš výš.'],[23,'Mravencovi skoč na hřbet.'],[34,'Vyskoč a drž Provázek, zachytíš se kruhu. Pusť ho, až letíš dopředu.'],[49,'Výš se dostaneš, když z provázku rovnou vyskočíš.'],[80.5,'Horký karamel yoyo spálí. S karamelovou polevou po něm ale přejede.'],[98,'Máta potřebuje mátovou polevu, jenže fontána neteče. Pusť ji deskou.'],[120.5,'Pás jede sám, ty jen skákej. U zářícího bonbonu skoč i ve vzduchu.'],[204.5,'Vosa má žihadlo nahoře. Švihni po ní provázkem.'],[212.500,'Zachyť provázkem červené madlo, drž a couvej. Brána se otevře jen na chvíli.']];
/* ===== srážky ===== */
const pevne=(hr)=>{const o=[],x=hr?P.x:L.ko.x;for(const s of L.so)if(s.X>x-3&&s.x<x+3)o.push(s.g||s.w?s:Object.assign(s,{je:1}));if(hr)for(const p of L.po)if(!p.d&&P.gl===p.t&&p.X>x-3&&p.x<x+3)o.push({x:p.x,X:p.X,y:-5,Y:p.y,li:p});const b=Q.br*3.2;if(b<2.9)o.push({x:218.95,X:219.85,y:b,Y:3.2+b,br:1});if(hr){const k=L.ko;o.push({x:k.x-.62,X:k.x+.62,y:k.y-.62,Y:k.y+.62,ko:1})}return o};
function pohyb(e,hx_,hy,dx,dy,so,hr){let r=0;
 e.x+=dx;for(const s of so){if(s.je)continue;if(e.x+hx_>s.x&&e.x-hx_<s.X&&e.y+hy>s.y+.001&&e.y-hy<s.Y-.001){const sch=s.Y-(e.y-hy);if(sch<.32&&!s.ko){e.y=s.Y+hy;continue}if(s.ko&&hr&&P.gr){const k=L.ko,d=Math.sign(dx);if(d&&Math.sign(k.x-e.x)===d){const x0=k.x;posun(k,dx*.62);e.x=k.x-d*(.62+hx_+.001);if(Math.abs(k.x-x0)>1e-5)P.tl=.1;r|=1;continue}}
   if(e.x<(s.x+s.X)/2)e.x=s.x-hx_-.0005;else e.x=s.X+hx_+.0005;r|=1}}
 const sp=e.y-hy;e.y+=dy;for(const s of so){if(e.x+hx_>s.x&&e.x-hx_<s.X&&e.y+hy>s.y&&e.y-hy<s.Y){if(dy<=0&&sp>=s.Y-.06){e.y=s.Y+hy;r|=2;e.na=s}else if(!s.je&&dy>0&&e.y<s.y){e.y=s.y-hy-.001;r|=4}}}return r}
function posun(k,dx){const o=pevne(0);pohyb(k,.62,.62,dx,0,o)}
function pad(d){if(P.mr||ST!=='hra')return;if(P.im>0&&!d)return;if(P.st>0&&!d){P.st--;P.im=1.3;jis(P.x,P.y,26,C.bi,7);sum(900,2,.2,.2,300);return}P.mr=.62;P.la=null;Q.pad++;jis(P.x,P.y,34,d||C.zelS,8,.16);sum(500,1,.3,.35,90);try{navigator.vibrate?.(40)}catch(e){}}
const cil_=()=>{const R=vyb().R,m=L.ma,k=L.ko;if(P.run)return null;const d=(x,y)=>Math.hypot(x-P.x,y-P.y);if(Q.br<1&&!Q.brT&&d(m.x,m.y)<R&&P.x<m.x+.3)return{t:'ma'};if(!Q.on[1]&&!k.hot&&d(k.x,k.y)<R&&!(P.gr&&d(k.x,k.y)<1.5))return{t:'ko'};let b=null,bd=R;for(const h of L.hk){const v=d(h.x,h.y);if(v<R&&h.y>P.y+.4){const w=v-Math.sign(h.x-P.x)*P.dir*1.2;if(w<bd)bd=w,b=h}}return b&&{t:'hk',h:b}};
function skok(v=vyb().j){P.vy=v;P.gr=0;P.co=0;P.bu=0;P.sq=-.25;P.sk=1;sum(260,1.2,.12,.16,760)}
/* ===== krok ===== */
function krok(dt){T+=dt;for(const p of FXp){p.t+=dt;p.vy-=16*dt;p.x+=p.vx*dt;p.y+=p.vy*dt}FXp=FXp.filter(p=>p.t<p.l);if(rT>0&&(rT-=dt)<=0)$('#rada').style.opacity=0;if(!P)return;
 if(ST==='konec'){P.vx*=1-dt*3;P.x+=P.vx*dt;P.rot-=(P.vx+3)*dt/RY;ocas(dt);return}if(ST!=='hra')return;Q.cas+=dt;
 if(P.mr){P.mr-=dt;$('#zt').style.opacity=P.mr<.28?1:0;if(P.mr<=.02){const c=L.ck_.filter(c=>c.on).at(-1);na(c?c.x:1);$('#zt').style.opacity=0;cam.x=P.x+2}return}
 const V=vyb(),c=P.la?null:cil_();P.cil=c;P.im=Math.max(0,P.im-dt);P.tl=Math.max(0,(P.tl||0)-dt);
 if(K.jt)P.bu=.13;K.jt=0;P.bu-=dt;P.co-=dt;
 // provázek
 if(K.pt&&!P.la&&!(P.sv>0)&&!P.run){if(c){P.la={...c,l:0};const h=bod(P.la);P.la.L=Math.hypot(h[0]-P.x,h[1]-P.y);if(c.t==='hk'&&!P.gr)P.la.L=Math.max(1.4,P.la.L*.94);cink(1500,.03,.2);sum(1800,3,.08,.12,700)}else{P.sv=.3;P.hit=0;sum(700,1.5,.14,.2,2400)}}K.pt=0;
 if(P.la&&!K.p){if(P.la.t==='hk'&&!P.gr){P.vy+=2.6;P.vx*=1.06}P.la=null}
 // vodorovně
 const be=P.x>L.be[0]&&P.x<L.be[1];if(be&&(P.gr||P.run)){if(!P.run)P.dir=1;P.run=1}if(!be)P.run=0;
 const tah=P.la&&P.la.t!=='hk',mx=tah?3.6:7.6;if(Math.abs(K.x)>.15&&!tah)P.dir=Math.sign(K.x);
 const vis=P.la?.t==='hk'&&!P.gr;
 if(P.run)P.vx=10.5;else if(vis)P.vx+=K.x*15*dt;else{const t=Math.abs(K.x)>.15?cl(K.x*1.25,-1,1)*mx:0;if(!(Math.abs(P.vx)>mx&&t*P.vx>0&&!P.gr)){const a=(P.gr?(t?52:44):(t?36:9))*dt;P.vx+=cl(t-P.vx,-a,a)}}
 // skok
 if(P.bu>0){const o=!P.gr&&P.co<=0&&L.ob.find(o=>!(o.p>T)&&Math.hypot(o.x-P.x,o.y-P.y)<1.65);if(P.gr||P.co>0)skok();else if(vis){P.la=null;K.p=0;skok(Math.max(P.vy+4,9))}else if(o){o.p=T+1;skok(13.6);jis(o.x,o.y,24,C.zl,8);cink(1200,.05)}}
 if(P.sk&&!K.j&&P.vy>5){P.vy=5;P.sk=0}if(P.vy<=0)P.sk=0;if(P.run&&P.sk)P.sk=0;
 P.vy=Math.max(-24,P.vy-GR*dt);
 // zhoupnutí
 if(P.la?.t==='hk'){const h=P.la.h;if(!P.gr)P.la.L=cl(P.la.L-(Math.abs(K.y)>.35?K.y:0)*4*dt,1.4,V.R);const dx=P.x-h.x,dy=P.y-h.y,d=Math.hypot(dx,dy);if(d>P.la.L){const n=[dx/d,dy/d],v=P.vx*n[0]+P.vy*n[1];if(v>0){P.vx-=v*n[0];P.vy-=v*n[1]}const s=(P.la.L-d)*Math.min(1,dt*30);P.x+=n[0]*s;P.y+=n[1]*s}const v=Math.hypot(P.vx,P.vy);if(v>15){P.vx*=15/v;P.vy*=15/v}}
 if(P.la?.t==='ko'){const k=L.ko,d=k.x-P.x;if(Math.abs(d)>1.15&&Math.hypot(d,k.y-P.y)<V.R+1.5)k.vx=mix(k.vx,-Math.sign(d)*3.4,Math.min(1,dt*8));else if(Math.hypot(d,k.y-P.y)>V.R+1.5)P.la=null}
 if(P.la?.t==='ma'){const d=Math.hypot(L.ma.x-P.x,L.ma.y-P.y),t=cl((L.ma.x-P.x-Math.max(1.2,Math.min(P.la.L,3)))/2.6,0,1);Q.br=Math.max(Q.br-dt*.5,Math.min(Q.br+dt*1.5,t));if(Q.br>=.98){Q.br=1;Q.brT=3.6;P.la=null;cink(900,.07,.6);rad('Otevřeno! Rychle dovnitř.',2)}else if(d>V.R+2)P.la=null}
 else if(Q.brT>0){Q.brT-=dt;if(Q.brT<=0){Q.brT=0;if(P.x>218.2&&P.x<220.6)Q.brT=.2}}else Q.br=Math.max(0,Q.br-dt*1.1);
 // pohyb a země
 const by=P.gr,vy0=P.vy;P.na=null;const r=pohyb(P,HX,RY,P.vx*dt,P.vy*dt,pevne(1),1);if(r&1){if(P.run&&!(P.tl>0)){pad();return}if(!(P.tl>0))P.vx=0}if(r&4)P.vy=Math.min(0,P.vy);
 if(r&2){if(!by&&vy0<-6){P.sq=cl(-vy0/60,.1,.3);sum(170,1,.12,.08,90)}P.vy=0;P.gr=1;P.co=.1}else{if(by&&P.vy<=0)P.co=.1;P.gr=0}
 P.sq*=Math.exp(-dt*11);P.rot-=(vis?P.vx*.6+9*P.dir:P.vx)*dt/RY;
 // kostka cukru
 {const k=L.ko;if(!k.hot){k.vy-=GR*dt;if(P.la?.t!=='ko')k.vx*=Math.exp(-dt*9);const q=pohyb(k,.62,.62,k.vx*dt,k.vy*dt,pevne(0));if(q&2){if(k.vy<-9){sum(120,1,.3,.12,60);jis(k.x,k.y-.6,14,C.cu,4)}k.vy=0}if(q&1)k.vx=0;if(k.y<-.75){jis(k.x,0,20,C.cu,6);Object.assign(k,{x:k.x0,y:k.y0,vx:0,vy:0});P.la=null;rad('Kostka se rozpustila. Nahoře je nová.',3)}if(Math.abs(k.x-L.de.x)<.42&&k.y<1){k.hot=1;k.x=L.de.x;P.la=null;Q.on[1]=1;cink(700,.08,.9);jis(k.x,.3,30,C.mat,6);rad('Teče! Teď do máty.',2.5)}}
  const s=k.hot||P.gr&&Math.abs(P.x-L.de.x)<.8;if(s&&!Q.de)sum(150,2,.2,.1,90);Q.de=s;if(!k.hot)Q.on[1]=0;L.fo[1].on=cl(L.fo[1].on+(s?dt*2:-dt*1.6),0,1)}
 for(const f of L.fo)if(f.on>.6&&Math.abs(P.x-f.x)<.62&&P.y<5&&P.gl!==f.t){P.gl=f.t;jis(P.x,P.y,26,KB[f.t],6);sum(420,1.5,.2,.35,200)}
 for(const p of L.po)if(P.x>p.x-.1&&P.x<p.X+.1&&P.y-RY<p.y-(p.d?.1:.25)&&P.gl!==p.t){jis(P.x,p.y,40,KB[p.t],9,.2);pad(KB[p.t]);return}if(P.y<-8){pad(C.bi);return}
 // sbírání
 for(const b of L.bo)if(!b.pr&&Math.abs(b.x-P.x)<.95&&Math.abs(b.y-P.y)<.95){b.pr=1;Q.bo++;jis(b.x,b.y,7,BB[b.i%5],4,.1);cink(1050*Math.pow(1.122,Q.bo%5),.028,.25)}
 L.zl.forEach((z,i)=>{if(!z.pr&&Math.hypot(z.x-P.x,z.y-P.y)<1.1){z.pr=1;Q.zl[i]=1;jis(z.x,z.y,40,C.zl,8,.16);cink(780,.08,.8);cink(1170,.06,1);rad('Zlatá pralinka!',1.8);hu()}});
 for(const q of L.ck_)if(!q.on&&P.x>q.x-.3&&P.x<q.x+4&&P.gr){q.on=1;P.st=V.st;jis(q.x,2.4,22,C.zelS,5);cink(620,.05,.5)}
 // nepřátelé
 for(const m of L.mr){if(m.pr){m.pr+=dt;continue}m.X+=m.s*1.9*dt;if(m.X>m.b)m.s=-1;if(m.X<m.a)m.s=1;const dx=Math.abs(P.x-m.X),dy=P.y-RY;if(dx<.88&&dy<.95&&dy>-.3){if(P.vy<-.5&&dy>.12){m.pr=.01;poznam('mra',1);P.vy=K.j?13:9.5;P.sk=0;P.gr=0;jis(m.X,.6,22,C.cu,6);sum(240,1.4,.3,.14,120)}else pad()}}
 for(const v of L.vo){if(v.pr){v.pr+=dt;v.Y-=v.pr*14*dt;continue}v.X=v.x+Math.sin(T*1.3)*.9;v.Y=v.y+Math.sin(T*2.6)*.35;if(Math.hypot(v.X-P.x,v.Y-P.y)<.92)pad()}
 if(P.sv>0){P.sv-=dt;const d=Math.sin(cl(P.sv/.3,0,1)*Math.PI)*3.6;P.sd=d;for(const o of[...L.vo,...L.mr])if(!o.pr){const x=o.X,y=o.Y??.5;if((x-P.x)*P.dir>-.3&&(x-P.x)*P.dir<d+.6&&Math.abs(y-P.y)<1.3){o.pr=.01;poznam(o.Y?'vos':'mra',1);jis(x,y,24,o.Y?C.kar:C.cu,7);sum(1100,2,.25,.14,300)}}}
 L.me.forEach((m,i)=>{const a=T*2.1,x=m.x+Math.cos(a)*m.r,y=m.y+Math.sin(a)*m.r*.95;m.X=x;m.Y=y;if(Math.hypot((x-P.x),(y-P.y)*.7)<.95)pad()});
 for(const m of L.mr)if(!m.pr&&Math.abs(P.x-m.X)<6)poznam('mra');for(const v of L.vo)if(Math.abs(P.x-v.x)<6)poznam('vos');for(const m of L.me)if(Math.abs(P.x-m.x)<6)poznam('met');
 for(const s of L.st)if(Math.abs(P.x-s.x)<.62&&P.y-RY<.72&&P.y>0)pad();
 for(const z of L.ze)if(Math.abs(P.x-z.x)<1.1&&P.y-RY<.55&&P.vy<=0){P.vy=20;P.gr=0;P.co=0;P.sk=0;z.t=T;P.sq=-.35;jis(z.x,.6,18,C.malS,7);sum(200,2,.25,.25,900)}
 for(const q of RAD)if(!q.v&&P.x>q[0]){q.v=1;rad(q[1],q[0]>120&&q[0]<130?5.5:6.5)}
 if(P.x>L.cil-3.2&&P.gr){ST='konec';K.x=0;for(let i=0;i<5;i++)jis(L.cil,3+i*.5,24,BB[i],9,.18);cink(523,.07,1.2);cink(784,.06,1.4);cink(1046,.05,1.6);setTimeout(kartaKonec,1300)}
 ocas(dt);hu()}
const bod=l=>l.t==='hk'?[l.h.x,l.h.y-.42]:l.t==='ko'?[L.ko.x,L.ko.y+.3]:[L.ma.x-Q.br*.0,L.ma.y];
function ocas(dt){const o=P.oc;o[0][0]=P.x;o[0][1]=P.y;for(let i=1;i<o.length;i++){const q=o[i],x=q[0],y=q[1];q[0]+=(q[0]-q[2])*.96;q[1]+=(q[1]-q[3])*.96-9*dt*dt;q[2]=x;q[3]=y}for(let n=0;n<6;n++)for(let i=1;i<o.length;i++){const a=o[i-1],b=o[i],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,s=(d-.2)/d;if(d>.2){b[0]-=dx*s;b[1]-=dy*s}if(b[1]<P.y-RY+.06&&P.gr)b[1]=P.y-RY+.06}}
