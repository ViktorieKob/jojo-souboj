# honička: roboti s různou výbavou jedou, dokud diamant neuteče. Měří metry, chycené diamanty a čas
import sys,json
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_};let lt=0;function loop(t)");open('/home/claude/jt/ho.html','w').write(t)
V=json.loads(sys.argv[1]) if len(sys.argv)>1 else [['start','bavlna'],['donut','vata'],['pila','lekorice'],['titan','duha']]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ho.html');pg.wait_for_timeout(900);pg.evaluate("window.ST_=1;J.go('menu');J.SK_()")
    for y,s in V:
        for w in(1,0):
            r=pg.evaluate("""([y,s,w])=>EV(`(()=>{sv.own['${'y9'}']=0;sv.eq='Y9';sv.es='S9';sv.own['Y9']=1;sv.str['S9']=1;const R=[];for(let k=0;k<5;k++){hraj(0,4);const o={};let n=0,pd=0,la=0,D=[];while(ST==='hra'&&n<120*240){const d0=H9.D;if(n%(W9?3:9)===0)honBot(o);else if(o.h>0&&n%3===0)o.h-=0;T+=1/120;krok(1/120);if(P.y<-6&&!la){pd++;la=1}else if(P.y>0)la=0;n++}R.push([honM(),H9.n,H9.d,Math.round(n/120),H9.u])}return R})()`.replaceAll('Y9',y).replaceAll('S9',s).replace('W9',w))""",[y,s,w])
            print(y,s,'dobrý' if w else 'pomalý','[metry, chyceno, diamantů, vteřin, jevišť]',r)
    print(er[:3]);b.close()
