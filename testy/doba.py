# třetí svět: plošiny se rozsvěcují na dobu hudby, která opravdu zní (odchylka v dobách)
import http.server,threading,functools,os
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jojo-souboj/_z.html','w').write(t)
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/jojo-souboj');http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8768),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':568,'height':320});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('http://127.0.0.1:8768/_z.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    pg.mouse.click(80,280);pg.wait_for_timeout(1200);E("sv.t={l:1};skL=20;skZ=null;skPr=1;go('sk')");pg.wait_for_timeout(6000)
    for _ in range(6):
        pg.wait_for_timeout(700);print(E("(()=>{const c=((NAS9.takt*8+NAS9.k)-(NAS9.nx-ac.currentTime)/NAS9.st8)/2;let d=(c-SK_().t.Q.dob)%4;if(d>2)d-=4;if(d<-2)d+=4;return +d.toFixed(2)+' '+NAS9.i+' '+!!NAS9.B.kla+' '+scr})()"))
    print(er[:2]);b.close()
os.remove('/home/claude/jojo-souboj/_z.html')
