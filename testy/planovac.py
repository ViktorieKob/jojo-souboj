# plánovač: najde průchod levelem tím, že zkouší krátké tahy dopředu (paprskové hledání). Funguje pro každý level bez vlastního robota.
# python3 planovac.py '[10,11]' [yoyo] [provazek] [paprsek]
import json,sys,time
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_};let lt=0;function loop(t)");open('/home/claude/jt/pl.html','w').write(t)
P="""(o)=>{const T0=T;hu=()=>{};rad=()=>{};bosPas=()=>{};window.setTimeout=()=>0;
 sv.eq=o.y;sv.es=o.s;sv.own[o.y]=1;sv.str[o.s]=1;sv.t={l:o.l>=5?1:0};DE=0;STAV_=-1;
 level(o.l);for(const q of L.po)q.o=0;novy();ST='hra';if(o.l<5)sv.t={};if(o.x){na(o.x);const s=L.so.filter(s=>s.g&&s.x<o.x&&s.X>o.x)[0];if(s)P.y=s.Y+RY}
 const sn=()=>structuredClone({L,P,Q,B,T}),lo=s=>{const c=structuredClone(s);for(const k in L)delete L[k];Object.assign(L,c.L);P=c.P;Q=c.Q;B=c.B;T=c.T;FXp.length=0;ST='hra'};
 const A=[[1,0,0,0],[1,0,1,0],[0,0,0,0],[1,0,0,1],[-1,0,0,0],[1,0,1,1],[1,1,0,1],[0,1,0,1],[-1,0,1,0],[-1,1,0,1],[0,-1,0,0],[.6,0,0,0]],KR=30;
 let F=[{s:sn(),h:[],v:0,k:[0,0]}],best=0,n=0;const zac=performance.now(),cil=L.cil;
 const hodnota=()=>{let v=P.x;if(L.bs&&P.x>L.bs.a){v=L.bs.a+(100-(B?Math.max(0,B.hp):100))*.5+(B&&B.hp<=0?P.x-L.bs.a+50:0)}for(const G of L.vt||[]){v+=(G.n-1)*34;if(!G.o&&Math.abs(G.x-P.x)<32){const k=G.K.find(k=>k.n===G.n);v-=P.x-G.x+Math.abs(k.x-P.x)+4}else if(G.o)v+=20}for(const G of L.w3||[])if(G.t==='kla'){v+=G.j*30;if(!G.o&&Math.abs(G.gx-P.x)<26&&P.x>G.x-2){v-=P.x-G.gx+Math.abs(G.x+G.mel[G.j]*1.5+.75-P.x)*1.5+4}else if(G.o)v+=20}else if(G.t==='kan'){v+=G.D.filter(d=>d.by).length*4;if(G.o)v+=8;else if(P.x>G.D.at(-1).x&&P.x<G.gx)v-=3*(P.x-G.D.at(-1).x)}else if(G.sr&&!G.s.vyp&&P.x<G.s.X&&P.x>G.s.x-4)v+=7;for(const G of L.w4||[])if(G.t==='mal'){const c=G.n.filter(Boolean).length;v+=c*3;if(!G.o&&P.x>G.x-2&&P.x<G.gx){const i=G.n.indexOf(0),X=G.x+(i+.5)/G.n.length*(G.X-G.x);v-=P.x-G.x+Math.abs(X-P.x)*.6;if(Q.ba!==G.c)v-=14}else if(G.o)v+=12}else if(G.t==='vzo'){const d=G.K.filter(k=>k.c===k.cil).length;v+=d*34;if(G.o)v+=20;else if(P.x>G.x-14&&P.x<G.gx){let m=99;for(const k of G.K)if(k.c!==k.cil){if(Q.ba===k.cil)m=Math.min(m,Math.abs(k.x-P.x));else{const zb=(Q.ba&~k.cil)?0:[1,2,4].find(b=>k.cil&b&&!(Q.ba&b));for(const q of L.w4)if(q.t==='kal'&&q.c===zb&&q.x>G.x-15&&q.x<G.gx)m=Math.min(m,Math.abs(q.x-P.x)+12+(zb?0:12))}}v+=G.x-14+34-m*.8-P.x}}else if(G.t==='zlo')v+=G.ran*16+(G.o?20:0);else if(G.rm&&G.o)v+=6;else if(G.t==='stn'&&P.x>=G.x)v+=8;else if(G.t==='stn'&&P.x<G.x&&P.x>G.x-16){v+=Q.ba===G.c?8:(Q.ba&~G.c)&&!L.w4.some(q=>q.t==='kal'&&!q.c&&q.x>P.x-.5&&q.x<G.x)?-14:0}if(L.dy.some(s=>s.k==='skr'&&!s.vyp&&s.x>P.x-1&&s.x<P.x+15))v+=7;if(P.y<-1)v-=40;v-=(Q.zm-Q.zi)*o.tr;return v+Q.bo*.05+Q.zl.reduce((a,b)=>a+b)*.8};
 for(let d=0;d<o.max;d++){const N=[];for(const f of F)for(let i=0;i<A.length;i++){const a=A[i];lo(f.s);const z0=Q.zi;K.x=a[0];K.y=a[1];K.jt=a[2]&&!f.k[0]?1:0;K.pt=a[3]&&!f.k[1]?1:0;K.j=a[2];K.p=a[3];let konec=0;
   for(let q=0;q<KR;q++){T+=1/120;krok(1/120);if(ST!=='hra'){konec=1;break}}n++;
   if(ST==='konec')return JSON.stringify({l:o.l,hotovo:1,cas:+Q.cas.toFixed(1),srdicka:Q.zi+'/'+Q.zm,bon:Q.bo+'/'+L.bo.length,zl:Q.zl.join(''),kroku:n,ms:Math.round(performance.now()-zac),h:f.h.concat(i)});
   if(konec||Q.zi<=0||P.mr>0&&P.y<-6)continue;const v=hodnota();N.push({s:null,h:f.h.concat(i),v,k:[a[2],a[3]],z:sn(),kl:Math.round(P.x*2)+'.'+Math.round(P.y*1.4)+'.'+Q.zi+'.'+(B?Math.round(B.hp/4)+B.st:'')+'.'+(Q.ba||0)+(P.sv>0?'s':'')+'.'+(Math.round(((Q.dob??Q.cas*2))%4))})}
  if(!N.length)return JSON.stringify({l:o.l,konec:'mrtvo',best,d});N.sort((a,b)=>b.v-a.v);const S=new Set(),R=[];for(const q of N){if(S.has(q.kl))continue;S.add(q.kl);R.push({s:q.z,h:q.h,v:q.v,k:q.k});if(R.length>=o.w)break}F=R;best=Math.max(best,R[0].v);
  if(performance.now()-zac>o.cas*1000)break}
 lo(F[0].s);return JSON.stringify({l:o.l,hotovo:0,best:+best.toFixed(1),x:+P.x.toFixed(1),y:+P.y.toFixed(1),cil,hp:B?.hp,n})}"""
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
        for l in json.loads(sys.argv[1]):
            pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
            pg.set_default_timeout(400000);o={'l':l,'y':sys.argv[2] if len(sys.argv)>2 else 'start','s':sys.argv[3] if len(sys.argv)>3 else 'bavlna','w':int(sys.argv[4]) if len(sys.argv)>4 else 10,'max':900,'cas':80,'tr':14}
            r=json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[P,o]));h=r.pop('h',None);print(json.dumps(r,ensure_ascii=False),er[:1],flush=True);json.dump(h,open(f'/home/claude/jt/cesta{l}.json','w'));pg.close()
        b.close()
