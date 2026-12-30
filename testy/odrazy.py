# KAŽDÉ ODRÁŽEDLO VE VŠECH SVĚTECH: yoyo se musí odrazit samo a stejně vysoko, ať hráč mačká Skok, nebo ne.
# python3 odrazy.py od_levelu do_levelu [yoyo provázek] [index.html]   (0 až 169, od_levelu -1 = jen Honička nic)
# Nad každou věc v levelu pustí yoyo bez dotyku a najde místa, kde ho něco samo vyhodí. Totéž pak zopakuje s mačkáním: při stoupání, těsně nad věcí, s drženým Skokem a pořád dokola.
import sys,json
from playwright.sync_api import sync_playwright
A=sys.argv+['']*6
JS=r"""(l,ey,es)=>{hu=()=>{};rad=()=>{};bosPas=()=>{};window.setTimeout=()=>0;sv.eq=ey;sv.es=es;sv.own[ey]=1;sv.str[es]=1;sv.t={l:1};const sl=skS().l;for(const k in sl)delete sl[k];for(let i=1;i<=l;i++)sl[i]=[1,1,1,1];if(l<5)sl[6]=[1,1,1,1];const OUT=[],vide={};let n9=0;
const POLE=['w1','m2','tk','wm','wq','wz','w9','w8','w7','w6','w5','w4','w3','ku','mr','ze','ry','dy','hk','me'];
const R0=Math.random,T9=T,novo=()=>{let sd=7;Math.random=()=>(sd=(sd*16807)%2147483647)/2147483647;T=T9;DE=0;STAV_=-1;level(l);novy();ST='hra'};novo();
const o9=q=>q.v||q.s===1||q.s===-1||/kan|not|fug/.test(q.t||'')||POLE.some(p=>/^(mr|ku)$/.test(p)&&L[p]?.some(z=>z.x===q.x));const pust=(o,p,i,jak)=>{novo();const q=L[p][i],a=q.x??q.X,b=typeof q.X==='number'&&q.X>a&&q.X-a<9?q.X:a,ytop=Math.max(typeof q.Y==='number'&&q.Y<30?q.Y:0,typeof q.y==='number'&&q.y<30?q.y:0);
 P.x=(a+b)/2+.05;P.y=ytop+5.5;P.vx=P.vy=0;P.gr=0;P.co=0;P.la=null;P.le=null;Q.zi=99;K.x=K.y=K.j=K.p=K.jt=K.pt=0;let v0=0,r=null,top=0,za=0,t1=0;
 for(let t=0;t<720;t++){Q.zi=99;P.im=9;let j=0;if(jak==='stoupá')j=r&&t%16<8?1:0;if(jak==='nad'&&o)j=!r&&P.vy<0&&P.y<o.y0+1.1&&(za||(za=t))&&t-za<8?1:0;if(jak==='drží')j=!r?1:t-r.t<4?1:0;if(jak==='pořád')j=t%16<8?1:0;K.jt=j&&!K.j&&jak!=='drží'?1:0;K.j=j;const y0=P.y,g0=P.gr;v0=P.vy;T+=1/120;krok(1/120);if(ST!=='hra'||P.mr>0||!Number.isFinite(P.y))return r?{...r,v:top-r.y0}:null;
  if(!r){if(P.vy>8.9&&v0<P.vy-7&&P.sk!==1){r={t,y0,vy:P.vy,x:P.x};top=P.y}}else{top=Math.max(top,P.y);if(P.vy<=0&&t>r.t+3)break}}
 Math.random=R0;return r?{...r,v:top-r.y0}:null};
for(const p of POLE)for(let i=0;i<(L[p]||[]).length;i++){const q=L[p][i];if(!q||Array.isArray(q)||typeof(q.x??q.X)!=='number')continue;const k=p+'.'+(typeof q.t==='string'?q.t:typeof q.k==='string'?q.k:'')+(q.vk||'');const kk=k+Math.round((q.y||0));if(vide[kk])continue;vide[kk]=1;let b;try{b=pust(null,p,i,'nic')}catch(e){OUT.push([k,'CHYBA '+String(e.stack).slice(0,160)]);continue}if(!b)continue;n9++;const S=[k+' x'+b.x.toFixed(0)+': samo '+b.v.toFixed(1)];let zle=0;
 for(const jak of['stoupá','nad','drží','pořád']){const s=pust(b,p,i,jak),v=s?s.v:0;const ok=v>b.v-.4||!s&&(jak==='pořád'||o9(q));/* věc mezitím odjela, nebo yoyo odskákalo jinam */if(!ok)zle=1;S.push(jak+' '+(s?v.toFixed(1):'nic')+(ok?'':' !'))}
 OUT.push([S.join(', '),zle?'ŠPATNĚ':''])}
Math.random=R0;return JSON.stringify([n9,OUT])}"""
t=open(A[5] or '/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_};let lt=0;function loop(t)")
f=f'/home/claude/jt/odr{A[1]}{"b" if A[5] else ""}.html';open(f,'w').write(t);n=z=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.set_default_timeout(300000);pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(800);pg.evaluate("window.ST_=1;J.go('menu');J.SK_()")
    for l in range(int(A[1]),int(A[2])+1):
        v,o=json.loads(pg.evaluate("([s,l,y,q])=>EV('('+s+')')(l,y,q)",[JS,l,A[3] or 'start',A[4] or 'bavlna']));n+=v
        for q in o:
            if q[1]:z+=1
            print(f'L{l+1}',*q,flush=True)
    b.close()
print('HOTOVO odrážedel',n,'špatně',z)
