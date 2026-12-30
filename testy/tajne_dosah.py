# dosáhne první yoyo dvojitým skokem na každou tajnou věc? zkouší různá místa odrazu a okamžik druhého skoku. python3 tajne_dosah.py [od světa] [do světa]
import sys
from playwright.sync_api import sync_playwright
a,z=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,17);n=f'/home/claude/jt/dos{a}.html'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={go,SK_,G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open(n,'w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':375});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+n);pg.wait_for_timeout(900)
    pg.evaluate("window.ST_=1;J.go('menu');J.SK_();J.G(\"sv.eq='start';sv.sk=null;for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];skS().um.dvoj=1\")")
    ne=[]
    for w in range(a,z):
        for l in range(10):
            r=pg.evaluate("([w,l])=>EV(`(()=>{const w=${w};skW=w;skS().re={};hraj(${w*10+l});const R=L.re[0];if(!R)return'NENÍ';L.mr=[];L.vo=[];L.me=[];B=null;for(let od=0;od<=9;od+=.6)for(const zn of od?[-1,1]:[1])for(const kd of[1,-3]){if(R.pr)return 1;{const X0=R.x+zn*od,z=L.so.filter(s=>!s.w&&s.x<=X0&&s.X>=X0&&s.Y<R.y-.8).sort((a,b)=>b.Y-a.Y)[0];if(!z)continue;na(X0);P.y=z.Y+1.1;P.vy=0;K.j=0;for(let i=0;i<70&&!P.gr;i++){P.x=X0;P.vx=0;P.im=1;krok(1/120)}if(!P.gr||R.pr)continue}let u=0;for(let i=0;i<(w===11?420:230)&&!R.pr;i++){if(w===11){K.y=cl(R.y-P.y,-1,1);if(i%26===0){K.j=K.jt=1}if(i%26===8)K.j=0;K.x=cl((R.x-P.x)*1.4,-1,1);P.im=1;krok(1/120);continue}if(P.gr&&!u){K.j=K.jt=1;u=1}if(u===1&&P.vy<kd&&!P.gr){K.j=0;u=2}else if(u===2){K.j=K.jt=1;u=3}K.x=cl((R.x-P.x)*1.4,-1,1);P.im=1;krok(1/120)}}K.j=0;return R.pr?1:'nedosáhl, y '+R.y.toFixed(1)+' x '+R.x.toFixed(0)})()`)",[w,l])
            if r!=1:ne.append((w+1,l+1,r))
    ut=pg.evaluate("EV(`(()=>{const o=[];for(let n=0;n<170;n++){skW=n/10|0;hraj(n);for(const a of[L.re,L.hr])for(const q of a)if(L.so.some(s=>!s.dy&&s.g&&s.x<q.x&&s.X>q.x&&s.y<q.y&&s.Y>q.y+.1))o.push(n+1)}return o})()`)") if a==0 else []
    print('utopené v podlaze:',ut);ne+=ut
    print(f'světy {a+1} až {z}, nedosažené:',ne,er[:2]);b.close()
print('CHYB',len(ne)+len(er))
