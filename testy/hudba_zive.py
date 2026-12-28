# hudba ve skutečné hře: hraje v levelu, u bosse, v honičce, v menu zmlkne a hraje Suno; posuvník ji vypne
import http.server,threading,functools,os
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jojo-souboj/_z.html','w').write(t)
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/jojo-souboj');http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8766),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('http://127.0.0.1:8766/_z.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    pg.mouse.click(300,120);pg.wait_for_timeout(2500)
    def mer(n,ms=5000):
        E("{const c=ac;if(!window.AN){window.AN=c.createAnalyser();AN.fftSize=8192}naVyst().connect(AN)}");v=[]
        for _ in range(ms//500):pg.wait_for_timeout(500);v.append(round(E("(()=>{const x=new Float32Array(8192);AN.getFloatTimeDomainData(x);let s=0;for(const q of x)s+=q*q;return Math.sqrt(s/8192)})()"),3))
        print(n,v,E("huKde()+' nástroje '+NAS9.st+' suno '+(hu.c||'-')+' takt '+NAS9.takt+' '+NAS9.er"))
    mer('menu',1500);E("sv.t={l:1};skL=0;skPr=1;go('sk')");pg.wait_for_timeout(2500);mer('level 1');E("SK_().t.na(26)");mer('nepřítel',3000)
    E("skL=9;skPr=1;go('sk')");pg.wait_for_timeout(800);E("SK_().t.na(66)");mer('boss');E("go('menu')");pg.wait_for_timeout(1500);mer('zpět v menu',1500);E("honR=2;skZ=null;go('sk')");mer('honička',3000);E("sv.vh=0");mer('vypnutá hudba',2000);print(er[:3]);b.close()
os.remove('/home/claude/jojo-souboj/_z.html')
