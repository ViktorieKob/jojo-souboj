# opice: mačká náhodně všechno a pak zkusí jet doprava a doleva. Když se živé yoyo nehne, je to zaseknutí.
# python3 opice.py '[0,1,2]' pokusů
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
R="""(o)=>{hu=()=>{};rad=()=>{};bosPas=()=>{};window.setTimeout=()=>0;let sd=o.seed*7919+13;const R=()=>{sd=(sd*1103515245+12345)&0x7fffffff;return sd/0x7fffffff};sv.eq=o.y;sv.es=o.s;sv.own[o.y]=1;sv.str[o.s]=1;sv.t={};{const l=skS().l;for(const k in l)delete l[k];for(let i=1;i<=o.l;i++)l[i]=[1,1,1,1]}DE=0;STAV_=-1;level(o.l);novy();ST='hra';const Z=[];
 const kr=(x,y,j,p,n)=>{for(let i=0;i<n&&ST==='hra';i++){T+=1/120;Q.zi=Math.max(Q.zi,3);K.x=x;K.y=y;K.jt=j&&!K.j?1:0;K.pt=p&&!K.p&&i===0?1:0;K.j=j;K.p=p;krok(1/120)}};
 const mist=L.ck.length?[1,...L.ck]:[1];for(let q=0;q<o.n;q++){na(mist[q%mist.length]);const g=L.so.find(s=>s.g&&s.x<P.x&&s.X>P.x);if(g)P.y=g.Y+RY;
   for(let a=0;a<26;a++)kr([1,1,-1,0,1][R()*5|0],[0,0,1,-1][R()*4|0],R()<.4?1:0,R()<.35?1:0,8+R()*50|0);if(ST!=='hra'){ST='hra';continue}
   kr(0,0,0,0,150);if(P.mr>0)kr(0,0,0,0,120);if(ST!=='hra'){ST='hra';continue}let m=1e9,M=-1e9;const z=()=>{m=Math.min(m,P.x);M=Math.max(M,P.x)};for(const d of[1,-1,1,-1])for(let i=0;i<4;i++){kr(d,0,i===1?1:0,0,30);z()}
   if(!isFinite(P.x+P.y+P.vx+P.vy))Z.push('NaN');else if(M-m<.5&&P.x<L.cil-4)Z.push([+P.x.toFixed(1),+P.y.toFixed(1),'gl'+P.gl,'zl'+(P.zl||0).toFixed(2),P.le?.k||'',P.kb1?'krabice':'',P.la?.t||''].join('/'))}
 return JSON.stringify(Z)}"""
A=sys.argv+['']*4
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.set_default_timeout(300000);er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')");v=0
    for l in json.loads(A[1]):
        for y,s in [('start','bavlna'),('donut','vata')]:
            z=json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[R,{'l':l,'y':y,'s':s,'seed':l+1,'n':int(A[2] or 60)}]))
            if z:v+=len(z);print('LEVEL',l+1,y,'ZASEKNUTÍ',len(z),z[:5],flush=True)
    print('zaseknutí celkem',v,er[:2]);b.close()
