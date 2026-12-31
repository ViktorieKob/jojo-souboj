# obrazovky před levelem: projít „Dál“ od ukázky až do hry u každého levelu, koho v něm potkám musí mít radu, jméno i obrázek. python3 pred_levelem.py [od] [do]
import sys
from playwright.sync_api import sync_playwright
a,z=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,169);n=f'/home/claude/jt/pred{a}.html';ch=0
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open(n,'w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':307});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:250]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+n);pg.wait_for_timeout(900)
    pg.evaluate("()=>{J.G(\"SK_();sv.t={l:1};for(const k of['dvoj','socha','dup','cak','vla','nav','bru','ble','lia','dvo','par','bub','esp','kor','kot','oto','pre'])skS().um[k]=1;for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");ST_=1}")
    for i in range(a,z+1):
        for la in(('cs','en') if i%10==0 else('cs',)):
            er.clear();k=[]
            try:
                pg.evaluate(f"()=>J.G(\"setLang('{la}');skL={i};skPred({i})\")")
                for q in range(5):
                    r=pg.evaluate("()=>{const e=document.querySelector('#skn');if(e.hidden)return 0;const b=e.querySelector('.go');const u=/undefined|NaN|null/.test(e.innerText);const o=[e.className.trim(),u?'undefined':''].join(' ');b.click();return o}")
                    if not r:break
                    k.append(r)
            except Exception as e:er.append(str(e)[:250])
            ok=not er and k and not any('undefined' in q for q in k) and len(k)<5;ch+=not ok
            if not ok:print('CHYBA level',i+1,la,k,er[:1],flush=True)
    b.close()
print('CHYB',ch)
