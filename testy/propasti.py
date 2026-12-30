# propast s kroužkem nesmí jít přeskočit: musí být širší, než kam doletí nejsilnější yoyo se všemi dovednostmi. python3 propasti.py [hledej 1,14,16,19,33 yoyo provazek]
# 1. změří všechny levely, 2. s "hledej" kroužky schová a zkusí propast přeletět všemi možnými tahy
import sys,json
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
MIN=23.5
M="""(()=>{window.setTimeout=()=>0;const O=[];for(let n=0;n<170;n++){if(!SK_().LVS[n])continue;hraj(n);if(L.m2.length||L.tk.some?.(t=>t.t==='nic'))0;const S=L.so.filter(s=>!s.vyp&&s.X-s.x>.5&&s.Y>-4&&s.Y<6);for(const h of L.hk){if(h.m||L.w1.some(w=>w.h===h)||S.some(s=>s.x<h.x&&s.X>h.x))continue;const l=Math.max(...S.filter(s=>s.X<=h.x).map(s=>s.X)),r=Math.min(...S.filter(s=>s.x>=h.x).map(s=>s.x));O.push([n+1,h.x,+(r-l).toFixed(1)])}}return O})()"""
H="""(n,y,s)=>{window.setTimeout=()=>0;hu=()=>{};rad=()=>{};sv.eq=y;sv.es=s;sv.own[y]=1;sv.str[s]=1;sv.t={};const l9=skS().l;for(let i=1;i<=170;i++)l9[i]=[1,1,1,1];DE=0;STAV_=-1;level(n);const h=L.hk.find(h=>!L.w1.some(w=>w.h===h)),S=L.so.filter(s=>!s.vyp&&s.X-s.x>.5&&s.Y>-4&&s.Y<6),l=Math.max(...S.filter(s=>s.X<=h.x).map(s=>s.X)),r=Math.min(...S.filter(s=>s.x>=h.x).map(s=>s.x));L.hk=L.hk.filter(q=>q.x<l||q.x>r);for(const q of L.po)q.o=0;novy();ST='hra';na(l-6);
const sn=()=>structuredClone({L,P,Q,B,T}),lo=s=>{const c=structuredClone(s);for(const k in L)delete L[k];Object.assign(L,c.L);P=c.P;Q=c.Q;B=c.B;T=c.T;FXp.length=0;ST='hra'};
const A=[[1,0,0,0],[1,0,1,0],[1,0,1,1],[1,1,0,1],[1,.7,1,0],[1,-1,1,1]];let F=[{s:sn(),k:[0,0]}],m=0;const t0=performance.now();
for(let d=0;d<26&&performance.now()-t0<45000;d++){const N=[];for(const f of F)for(const a of A){lo(f.s);K.x=a[0];K.y=a[1];K.jt=a[2]&&!f.k[0]?1:0;K.pt=a[3]&&!f.k[1]?1:0;K.j=a[2];K.p=a[3];for(let q=0;q<20;q++){T+=1/120;krok(1/120);if(P.gr&&P.x>r-.4)return 'PRESKOCENO '+P.x.toFixed(1);if(P.y<-2)break}m=Math.max(m,P.y>-.5?P.x-l:0);if(P.y<-2||P.mr>0)continue;N.push({s:sn(),v:P.x+P.y*1.1+(P.vy>0?P.vy*.25:0),k:[a[2],a[3]],q:Math.round(P.x*3)+'.'+Math.round(P.y*2)+'.'+Q.vz9+P.dj+a[2]+a[3]})}N.sort((a,b)=>b.v-a.v);const Z=new Set();F=N.filter(n=>!Z.has(n.q)&&Z.add(n.q)).slice(0,26);if(!F.length)break}
return 'nejde, nejdal '+m.toFixed(1)+' z '+(r-l).toFixed(1)}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page();pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')");pg.set_default_timeout(200000);ch=0
    if len(sys.argv)<2:
        O=pg.evaluate("s=>EV(s)",M)
        for n,x,w in O:
            if w<MIN:ch+=1
            print('ok   ' if w>=MIN else 'CHYBA',f'level {n} kroužek {x}: propast {w}')
    else:
        for n in json.loads('['+sys.argv[1]+']'):
            r=pg.evaluate("([f,n,y,s])=>EV('('+f+')')(n,y,s)",[H,n]+sys.argv[2:4]);ch+=r.startswith('PRES');print('level',n+1,sys.argv[2],r,flush=True)
    print('CHYB',ch);b.close()
