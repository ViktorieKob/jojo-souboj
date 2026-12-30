/* sbírání: kousek poskočí a vletí do yoya, s každým dalším v řadě stoupá tón a přibývá jisker. Řada se přeruší po vteřině bez sběru */
const SBT=[0,2,4,7,9];
function sbVzal(b){const n=Q.rn9=T-(Q.rt9??-9)<1.05?(Q.rn9||0)+1:1;Q.rt9=T;const c=BB[b.i%5];jis(b.x,b.y,5+Math.min(5,n),c,3.6+Math.min(3,n*.25),.1);jis(b.x,b.y,3,C.bi,2.2,.07);(Q.sb9??=[]).push({x:b.x,y:b.y,i:b.i,t:0,n});
 if(!(T-(Q.rz9??-9)<.05)){Q.rz9=T;const s=Math.min(n-1,11);zvuk('koralek',.3,1.1);huCink([72+12*(s/5|0)+SBT[s%5]],DE?.03:.055)}
 if(n%5===0){Q.rx9={n,t:0};if(!DE){jis(P.x,P.y,12,C.zl,5,.1);huCink([84,88,91],.035,.05)}}
 if(!DE)$('#skb').animate?.([{transform:'scale(1)'},{transform:'scale(1.16)',color:'#ffe9b8'},{transform:'scale(1)'}],{duration:190,easing:'ease-out'})}
/* kreslí se se scénou */
function sbKr(dt){if(!Q.sb9?.length)return;for(const o of Q.sb9){o.t+=dt;const u=Math.min(1,o.t/.42),v=u*u,x=mix(o.x,P.x,v),y=mix(o.y,P.y,v)+Math.sin(u*Math.PI)*.95,s=(1+.45*Math.sin(Math.min(1,u*2.2)*Math.PI))*(1-.75*v);if(SW)dr(SVK[SW].mo[0],M(mT(x,y,.35),mY(u*11+o.i),mS(s)),BI,.35);else dr('bon',M(mT(x,y,.35),mZ(.5),mY(u*11+o.i),mS(s)),BB[o.i%5],.3);zar(x,y,.2,1.1*(1-v)+.2,BB[o.i%5],.7*(1-v));if(u<.6)zar(o.x,o.y,0,.4+u*2.6,BB[o.i%5],.55*(1-u/.6),1)}Q.sb9=Q.sb9.filter(o=>o.t<.42)}
/* každý pátý kousek v řadě se ukáže u yoya */
function sbNad(R){const o=Q.rx9;if(!o||DE)return;o.t+=1/60;const e=o.t/.8;if(e>=1){Q.rx9=null;return}const q=bodP(P.x,P.y),k=R*(.95+.5*Math.exp(-o.t*14)),z=vyh(Math.min(1,e*2));g.save();g.globalAlpha=Math.min(1,(1-e)*2.4);g.font=`400 ${k}px Outfit,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.shadowColor='#000c';g.shadowBlur=8;g.fillStyle='#ffe2a0';g.fillText(o.n+'×',q.x+R*1.35,q.y-R*(1.3+z*.9));g.restore()}
