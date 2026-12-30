/* cíl levelu: provázek vystřelí nad cíl, yoyo udělá dvě světelné smyčky a vyletí nahoru z obrazu. Na to naváže finále (finale.js), kde spadne shora na jeviště */
const CIL={ha:.24,sm:.38,ko:1.4,konec:1750};
function cilStart(){if(finKlid())return 1300;$('#sk').classList.add('fcil');P.fk={t:0,x:P.x,y:P.y,ax:L.cil-.3,ay:P.y+2.75,u:0,H:[],b:0};return CIL.konec}
const cilM=()=>{const f=P?.fk,e=f?.b?f.t-f.b:-1;return e<0||ST!=='konec'?mT(L.cil,L.cz||0,-.6):M(mT(L.cil,(L.cz||0)+Math.abs(Math.sin(Math.min(e,.9)*7))*Math.exp(-e*3)*.5,-.6),mY(Math.sin(e*9)*Math.exp(-e*3)*.5),mS(1+.16*Math.sin(e*22)*Math.exp(-e*5)))};
function cilK(dt){const f=P.fk,t0=f.t,t=f.t+=dt,kr=a=>t0<a&&t>=a;
 if(t<CIL.sm){/* dojede pod cíl, přikrčí se a vystřelí provázek */const u=mek(t/CIL.sm),x=f.x;P.x=mix(f.x,L.cil-2.1,u);P.rot-=(P.x-(f.px??x))/RY;f.px=P.x;P.y=f.y;P.sq=t>CIL.ha*.5&&t<CIL.sm?.22:0;f.u=cl((t-CIL.ha)/(CIL.sm-CIL.ha),0,1);if(kr(CIL.ha)){zvuk('nit',.7,1.1);sum(300,1,.2,.1,900)}f.H.length=0;ocas(dt);return}
 if(f.a0===undefined){f.a0=Math.atan2(P.y-f.ay,P.x-f.ax);f.r0=Math.hypot(P.x-f.ax,P.y-f.ay);f.u=1;P.gr=0;P.sq=0;jis(f.ax,f.ay,14,C.bi,6);cink(784,.05,.6)}
 const D=CIL.ko-CIL.sm,cel=TAU*2-f.a0;
 if(t<CIL.ko){/* smyčky se zrychlují */const s=Math.pow((t-CIL.sm)/D,1.45),a=f.a0+cel*s,r=mix(f.r0,2.15,mek((t-CIL.sm)/.22));P.x=f.ax+Math.cos(a)*r;P.y=Math.max(f.y,f.ay+Math.sin(a)*r);P.rot-=dt*(12+44*s);f.H.push([P.x,P.y]);if(f.H.length>26)f.H.shift();
  const n=Math.floor((a+Math.PI/2)/TAU);if(f.n!==undefined&&n>f.n){sum(320+n*160,1,.2,.14,900);if(!f.b){/* první průjezd rozezní cíl */f.b=t;for(let i=0;i<7;i++)jis(L.cil+(i-3)*.35,(L.cz||0)+1+i*.45,12,BB[i%5],9,.17);cink(523,.06,1);cink(659,.05,1.1);cink(784,.05,1.2)}}f.n=n;if(!f.b&&s>.42){f.b=t;for(let i=0;i<7;i++)jis(L.cil+(i-3)*.35,(L.cz||0)+1+i*.45,12,BB[i%5],9,.17);cink(523,.06,1);cink(784,.05,1.2)}}
 else{/* pustí se a letí vzhůru */if(!f.l){f.l=1;f.ly=P.y;jis(P.x,P.y,30,C.bi,9,.15);cink(1046,.06,1.4);sum(500,1.2,.3,.16,1500);P.rt=0}f.u=0;P.y+=34*dt;P.rot-=dt*60;f.H.push([P.x,P.y]);if(f.H.length>26)f.H.shift();if((f.jz=(f.jz||0)+dt)>.02){f.jz=0;jis(P.x,P.y-.6,3,C.lin,3,.12)}}
 for(const o of P.oc){o[0]=o[2]=P.x;o[1]=o[3]=P.y}}
/* stopa, provázek a kruhy přes scénu. Kreslí se před yoyem */
function cilD(R,lin){const f=P.fk;if(!f)return 0;const A=bodP(f.ax,f.ay),t=f.t,c=JB||SKW[skW].c;
 if(f.H.length>3)stuha(f.H.map(q=>bodP(q[0],q[1])),c,R*1.05);
 g.save();g.globalCompositeOperation='lighter';
 if(f.u>0){const q=bodP(P.x,P.y),z=g.createRadialGradient(A.x,A.y,0,A.x,A.y,R*1.5);z.addColorStop(0,'#ffffffcc');z.addColorStop(.25,rgbaC(c,.5));z.addColorStop(1,rgbaC(c,0));g.globalAlpha=f.u;g.fillStyle=z;g.fillRect(A.x-R*2,A.y-R*2,R*4,R*4);g.globalAlpha=1;g.globalCompositeOperation='source-over';lin([q,{x:q.x+(A.x-q.x)*f.u,y:q.y+(A.y-q.y)*f.u}],R);g.globalCompositeOperation='lighter'}
 for(const[z,X,Y,m]of[[f.b,f.ax,f.ay,1],[f.l?CIL.ko:0,f.ax+2.15,f.ay,1.5]])if(z&&t>z&&t<z+.7){const e=(t-z)/.7,p=bodP(X,Y);for(const[k,l]of[[1,R*.22],[.62,R*.1]]){g.globalAlpha=Math.pow(1-e,2)*.8;g.strokeStyle=k===1?c:'#ffffff';g.lineWidth=l*(1-e)+1;g.beginPath();g.arc(p.x,p.y,R*(1+vyh(e)*6*m)*k,0,TAU);g.stroke()}}
 g.restore();return 1}
/* nakonec se setmí, aby finále navázalo bez střihu */
function cilTma(){const f=P?.fk;if(!f||ST!=='konec')return;const a=cl((f.t-1.5)/.22,0,1);if(a>0){g.save();g.globalAlpha=a;g.fillStyle='#0a0709';g.fillRect(0,0,W,H);g.restore()}}
