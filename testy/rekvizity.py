# KAŽDÁ REKVIZITA V KAŽDÉM SVĚTĚ, ne jen to, jak je to správně. Pouštět po každé změně i u každé nové věci.
# python3 rekvizity.py od_levelu do_levelu [yoyo provázek]   (0 až 119)
# U každého druhu věci v levelu: narazit zleva i zprava, spadnout doprostřed i na kraj, nechat stát, tlačit, skákat, švihat, zběsile mačkat.
# Hlídá: pád programu, nesmyslná čísla, yoyo uvnitř pevné věci, zaseknutí, blikání, odmrštění mimo svět.
import sys,json,collections
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
from playwright.sync_api import sync_playwright
A=sys.argv+['']*6
JS=r"""(l,ey,es)=>{sv.eq=ey;sv.es=es;sv.own[ey]=1;sv.str[es]=1;sv.t={l:1};for(let i=1;i<=l;i++)skS().l[i]??=[1,1,1,1];const OUT=[],vide={};
const POLE=['w1','m2','tk','zr','wm','wq','wz','w9','w8','w7','w6','w5','w4','w3','ku','ka','ry','ls','pd','dy','va','vt','dn','hk','st','po','mr','vo','me','ob','ze','fo','be'];
const zac=()=>{DE=0;STAV_=-1;level(l);novy();ST='hra'};zac();const V=[];
for(const p of POLE)for(const[i,o]of(L[p]||[]).entries()){const q=Array.isArray(o)?{x:o[0],X:o[1]}:o;if(typeof(q.x??q.X)!=='number')continue;const k=p+'.'+(q.t&&typeof q.t==='string'?q.t:q.k&&typeof q.k==='string'?q.k:'')+(q.vk?q.vk:'');if(vide[k])continue;vide[k]=1;V.push([p,i,k])}
const ven=()=>{for(const s of L.so)if(!s.vyp&&(s.g||s.w||s.pd)&&P.x>s.x+.1&&P.x<s.X-.1&&P.y>s.y+.1&&P.y<s.Y-.1)return s;return null};
for(const[p,i,k]of V)for(const zp of['zleva','zprava','shora','na kraj','stojí','tlačí','skáče','švihá','zběsile']){let ch=null;try{novy();ST='hra';Q.zi=999;const o0=L[p][i],o=Array.isArray(o0)?{x:o0[0],X:o0[1],y:0}:o0;const xa=o.x??o.X,xb=typeof o.X==='number'&&o.X>xa?o.X:xa,xs=(xa+xb)/2,yy=typeof o.Y==='number'?o.Y:typeof o.y==='number'?o.y:0;
  const zeme=x=>{const s=L.so.filter(s=>s.g&&s.x<=x&&s.X>=x).sort((a,b)=>b.Y-a.Y)[0];return s?s.Y:0};
  P.la=null;P.le=null;P.gl=o.t===1||o.t===2?o.t:0;if(P.gl){P.g0=P.gl;P.gt=P.gm=20}P.vx=P.vy=0;P.im=0;P.mr=0;K.x=K.y=K.j=K.p=0;
  if(zp==='zleva'||zp==='tlačí'||zp==='skáče'||zp==='švihá'||zp==='zběsile')P.x=xa-3;else if(zp==='zprava')P.x=xb+3;else if(zp==='na kraj')P.x=xb+.45;else P.x=xs;
  P.y=zp==='shora'||zp==='na kraj'||zp==='stojí'?Math.min(12,Math.max(yy,zeme(P.x))+3.2):zeme(P.x)+RY+.05;let uv=0,uvm=0,gr0=P.gr,gz=0,n=zp==='stojí'?600:420,sm=0,lx=P.x,z=new Map(),r=l*131+i*17+zp.length*7+1;const R=()=>(r=(r*16807)%2147483647)/2147483647;
  for(let t=0;t<n&&ST==='hra';t++){if(zp==='zleva')K.x=1;if(zp==='zprava')K.x=-1;if(zp==='tlačí')K.x=xs>P.x?1:-1;if(zp==='skáče'){K.x=Math.sign(xs-P.x)||1;const j=t%46<22;K.jt=j&&!K.j;K.j=j?1:0}if(zp==='švihá'){K.x=t<40?1:0;const c=t%60===20;if(t%60===0)K.p=0;if(c){K.p=1;K.pt=1;K.x=.6;K.y=yy>P.y+1?.6:0}}if(zp==='zběsile'&&t%9===0){K.x=[-1,0,1][R()*3|0];K.y=[-1,0,1][R()*3|0];const j=R()<.4?1:0;K.jt=j&&!K.j;K.j=j;const q=R()<.35?1:0;K.pt=q&&!K.p;K.p=q}
   T+=1/120;krok(1/120);if(!Number.isFinite(P.x+P.y+P.vx+P.vy)){ch='nesmyslná poloha';break}
   if(P.y>40||Math.abs(P.vx)>45||P.vy>60){ch='odmrštění '+P.vx.toFixed(0)+'/'+P.vy.toFixed(0)+' y '+P.y.toFixed(0);break}
   if(!(P.mr>0)){const s=ven();if(s){uv++;uvm=Math.max(uvm,uv);if(uv>30){ch='uvnitř pevné věci '+[s.x,s.X,s.y,s.Y].map(v=>(+v).toFixed(1)).join(' ');break}}else uv=0}
   if(zp==='stojí'&&t>180&&!(P.mr>0)){if(P.gr!==gr0)gz++;gr0=P.gr;sm+=Math.abs(P.x-lx);if(typeof o0==='object')for(const q in o0){const v=o0[q];if(v===0||v===1||v===true||v===false){const e=z.get(q)||[v,0];if(e[0]!==v){e[0]=v;e[1]++}z.set(q,e)}else if(typeof v==='number'){const e=z.get('~'+q)||[v,0];if(Math.abs(v-e[0])>.14&&!/^(X|x|Y|y|a|f|r|ph|v|vy|vx|rg|kd|kb|h|ti)$/.test(q))e[1]++;e[0]=v;z.set('~'+q,e)}}}lx=P.x}
  if(!ch&&zp==='stojí'){if(gz>24)ch='bliká zem/vzduch '+gz+'×';for(const[q,e]of z)if(e[1]>(q[0]==='~'?9:14))ch=(ch?ch+', ':'')+'bliká '+q+' '+e[1]+'×'}
  if(!ch&&ST==='hra'&&!(P.mr>0)){/* dá se odtud odjet? */const x0=P.x,y0=P.y;let mx=0;K.p=0;for(const sm of[1,-1,1])for(let t=0;t<300&&ST==='hra';t++){K.x=sm;K.y=0;const j=t%50<24;K.jt=j&&!K.j;K.j=j?1:0;K.p=t%50===30?1:0;K.pt=K.p;T+=1/120;krok(1/120);mx=Math.max(mx,Math.abs(P.x-x0));if(P.mr>0)mx=9}if(mx<.7)ch='zaseknuto v '+x0.toFixed(1)+'/'+y0.toFixed(1)}
 }catch(e){ch='CHYBA '+String(e.stack||e).split('\n').slice(0,3).join(' | ').slice(0,260);try{zac()}catch(_){}}
 if(ch)OUT.push([k,zp,+(L[p]?.[i]?.x??0),ch])}return JSON.stringify([V.length,OUT])}"""
if __name__=='__main__':
    t=open(A[5] or '/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_};let lt=0;function loop(t)")
    f=f'/home/claude/jt/rek{A[1]}.html';open(f,'w').write(t);n=0;ch=0
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.set_default_timeout(500000);pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(800);pg.evaluate("window.ST_=1;J.go('menu');J.SK_()")
        for l in range(int(A[1]),int(A[2])+1):
            v,o=json.loads(pg.evaluate("([s,l,y,q])=>EV('('+s+')')(l,y,q)",[JS,l,A[3] or 'start',A[4] or 'bavlna']));n+=v
            G=collections.OrderedDict()
            for k,zp,x,c in o:G.setdefault((k,c.split(' v ')[0][:46]),[]).append(f'{zp} x{x:.0f}' if len(G)<99 else zp);ch+=1
            print(f'L{l+1}: {v} druhů věcí',flush=True)
            for (k,c),z in G.items():print('   ',k,'→',c,'|',', '.join(z)[:120],flush=True)
        b.close()
    print('HOTOVO věcí',n,'nálezů',ch)
