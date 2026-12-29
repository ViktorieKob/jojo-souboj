# kam nejdál se dá doletět se VŠEMI dovednostmi a libovolnými tahy (hledání, ne jeden pokus). Drží se i Skok, kombinuje se všechno.
import sys
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
T9="""(y,s)=>{window.setTimeout=()=>0;hu=()=>{};rad=()=>{};sv.eq=y;sv.es=s;sv.own[y]=1;sv.str[s]=1;sv.t={};const l=skS().l;for(let i=1;i<=119;i++)l[i]=[1,1,1,1];DE=0;STAV_=-1;LVS[3]={n:['x','x'],p:['x','x'],r:[],f(){zem(-14,10);L.cil=400;zem(300,420)}};level(3);L.zr=[];L.tk=[];novy();ST='hra';na(4);
const sn=()=>structuredClone({L,P,Q,B,T}),lo=s=>{const c=structuredClone(s);for(const k in L)delete L[k];Object.assign(L,c.L);P=c.P;Q=c.Q;B=c.B;T=c.T;FXp.length=0;ST='hra'};
const A=[[1,0,0,0],[1,0,1,0],[1,0,1,1],[1,1,0,1],[1,.7,1,0],[1,.6,1,0],[1,-1,1,1],[1,.8,0,1]];let F=[{s:sn(),k:[0,0],h:[]}],m=0,cas=0;
for(let d=0;d<26;d++){const N=[];for(const f of F)for(const a of A){lo(f.s);K.x=a[0];K.y=a[1];K.jt=a[2]&&!f.k[0]?1:0;K.pt=a[3]&&!f.k[1]?1:0;K.j=a[2];K.p=a[3];for(let q=0;q<20;q++){T+=1/120;krok(1/120);if(P.y<RY&&P.x>10)break}if(P.y<RY-.02&&P.x>10||P.mr>0){if(P.x-10>m){m=P.x-10;cas=f.h}continue}N.push({h:f.h.concat([[P.x.toFixed(1),P.y.toFixed(1),P.vy.toFixed(0),(P.at||0).toFixed(1),Q.vz9||0,P.dj,P.la?'LA':'',a.join('')].join(' ')]),s:sn(),v:P.x+P.y*1.1+(P.vy>0?P.vy*.25:0),k:[a[2],a[3]],q:Math.round(P.x*3)+'.'+Math.round(P.y*2)+'.'+Q.vz9+P.dj+a[2]+a[3]})}N.sort((a,b)=>b.v-a.v);const S=new Set();F=N.filter(n=>!S.has(n.q)&&S.add(n.q)).slice(0,40);if(!F.length)break}
return m.toFixed(1)+(window.TRC?' '+cas.join(' | '):'')}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for y,s in[('start','bavlna'),('donut','vata'),('titan','duha'),('faraon','lekorice')]:
        pg=b.new_page();pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')");pg.set_default_timeout(200000);print(y,s,pg.evaluate("([f,y,s])=>EV('('+f+')')(y,s)",[T9,y,s]),flush=True);pg.close()
    b.close()
