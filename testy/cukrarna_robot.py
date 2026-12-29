# roboti pro hlavolamy, které plánovač nezvládne: druhá půlka levelu 2 (dva kruhy) a sklenice s vosami v levelu 7
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
R="""(o)=>{hu=()=>{};rad=t=>{};bosPas=()=>{};window.setTimeout=()=>0;sv.eq=o.y;sv.es=o.s;sv.own[o.y]=1;sv.str[o.s]=1;sv.t={};{const l=skS().l;for(const k in l)delete l[k];for(let i=1;i<=o.l;i++)l[i]=[1,1,1,1]}DE=0;STAV_=-1;level(o.l);novy();ST='hra';na(o.x);const g=L.so.find(s=>s.g&&s.x<o.x&&s.X>o.x);if(g)P.y=g.Y+RY;let hj=0;const V=[];const S={};
 for(let i=0;i<120*o.t&&ST==='hra';i++){T+=1/120;const x=P.x,p0=K.p;K.x=K.y=0;let j=0,p=0;const c=(h)=>{if(hj<=0){hj=h;j=1}};
  if(o.l===1){const A=L.w1.filter(w=>w.t==='pro'&&w.h.x>o.x&&w.h.x<o.X),n=A.find(w=>!w.o),w=P.la?A.find(w=>w.h===P.la.h):null;
   if(w){p=1;if(w.u<.999){K.x=0;}else{K.x=P.vx>0?1:-1;if(x>w.h.x+2.2&&P.vx>1&&P.y>w.h.y-3)p=0}}
   else if(P.gr){const t=n?n.h.x:130;if(P.na?.k==='pla'){const e=P.na.X-.3;K.x=x<e?1:0;if(x>P.na.X-1)c(.35);K.x=1}else{K.x=1;if(n&&n.X<76&&n.h.x-x<3.2&&n.h.x>x)c(.35);if(L.so.some(s=>s.g&&x>s.x&&x<s.X&&s.X-x<.7))c(.35)}}
   else{K.x=1;const g=n&&A.find(w=>w.h===P.cil?.h);if(g&&!g.o&&P.vy<4&&x<g.h.x)p=1;const pl=A.map(w=>w.s).find(s=>!s.vyp&&x>s.x-2&&x<s.X);if(pl&&P.vy<0)K.x=x<(pl.x+pl.X)/2?.6:-.2}}
  if(o.l===6){const J=L.w1.find(w=>w.t==='skl'&&!w.o&&w.X+14>x);if(!J)K.x=1;else{const f=L.fo.filter(f=>f.x<J.x).at(-1),W=L.w1.filter(w=>w.t==='srs'&&!w.st&&w.x>J.x&&w.x<J.X+14),inn=W.filter(w=>w.X>J.x+.4&&w.X<J.X-.4).length;
    if(P.gl!==1){S.v=0;K.x=Math.sign(f.x-x)}else if(!S.v){K.x=1;if(W.every(w=>w.zl)||x>J.X+3)S.v=1}else{const t=J.zx-1.6;K.x=x>t?-1:0;if(inn>=J.n&&P.gr&&x<J.x){K.x=.5;K.y=(J.Y-P.y)/(J.zx-x)*.5;p=p0?0:1}if(x<=t+.3&&!W.some(w=>w.zl)&&(S.n=(S.n||0)+1)>120){S.v=0;S.n=0}}}}
  if(o.l===8){const M=L.w1.find(w=>w.t==='mis'&&!w.o&&w.X>x&&w.zx-x<9),W=L.w1.find(w=>w.t==='met'&&w.x>x-1.1&&w.x-x<2.9);K.x=1;
    if(W&&W.x>x+1.2){const f=fz1(W.per,W.ph);if(!(f>W.dn+.25&&f<W.per-.6))K.x=0}
    if(M&&x<M.x&&!(P.sv>0)){const t=M.zx-1.4;if(M.go&&!M.on&&M.u>.5)K.x=1;else{K.x=Math.abs(t-x)>.4?Math.sign(t-x):0;S.r=(S.r||0)+1/120;if(!K.x&&P.gr&&S.r>.35&&(!M.on&&!M.go||M.on&&M.u>1.05+.3*Math.random())){K.x=.5;K.y=(M.Y-P.y)/(M.zx-x)*.5;p=p0?0:1;if(p){S.r=0;if(M.on)M.go=1}}}}
    if(M&&M.go&&M.u<.2&&x<M.x&&!M.on)M.go=0;
    if(P.gr&&L.so.some(s=>s.g&&s.x>x&&s.x-x<1.4&&s.Y>P.y-RY+.3)||L.tk.some(t=>t.t==='sach'))0}
  if(P.gr&&L.zr.length===0)0;hj-=1/120;K.jt=j;K.j=hj>0?1:0;K.pt=p&&!p0?1:0;K.p=p;const z=Q.zi;krok(1/120);if(Q.zi<z)V.push('ztráta '+(Q.pr||'')+' x '+P.x.toFixed(1)+' t '+Q.cas.toFixed(1));if(o.tr&&i%30===0)V.push([Q.cas.toFixed(2),P.x.toFixed(1),P.y.toFixed(1),P.gl,P.la?.t||'',L.w1.filter(w=>w.t==='srs').map(w=>w.X.toFixed(0)).join('/')].join(','));if(P.x>o.X){V.push('HOTOVO za '+Q.cas.toFixed(1)+' s, srdíček '+Q.zi+'/'+Q.zm);break}}
 V.push('konec '+P.x.toFixed(1)+' '+ST);return JSON.stringify(V)}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    for y,s in [('start','bavlna'),('donut','vata')]:
        for l,x,X in [(1,57,76),(1,88,126),(6,2,46),(6,101,136),(8,1,134)]:
            q=json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[R,{'y':y,'s':s,'l':l,'x':x,'X':X,'t':60,'tr':len(sys.argv)>1}]));print(l,y,q if len(sys.argv)<2 else '\n'.join(q[:int(sys.argv[1])]))
    print(er[:2]);b.close()
