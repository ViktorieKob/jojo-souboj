# HUDBA NESMÍ SAMA PŘESTAT: napodobí, co dělá iPhone (přerušení, zaseknuté hodiny, zavřený zvuk, nedokončené stahování, návrat z pozadí) a pokaždé musí hudba zase hrát
import http.server,threading,functools
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)").encode()
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        if s.path=='/_z.html':s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(t)
        else:super().do_GET()
    def log_message(*a):0
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/jojo-souboj'));threading.Thread(target=s.serve_forever,daemon=True).start();ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'http://127.0.0.1:{s.server_port}/_z.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    def sila():
        E("{const v=scr==='sk'?NAS9.g:hu.f;if(v&&window.ANv!==v){window.ANv=v;window.AN=ac.createAnalyser();AN.fftSize=8192;v.connect(AN)}}");m=0
        for _ in range(8):pg.wait_for_timeout(200);m=max(m,E("(()=>{if(!window.AN)return 0;const x=new Float32Array(8192);AN.getFloatTimeDomainData(x);let s=0;for(const q of x)s+=q*q;return Math.sqrt(s/8192)})()"))
        return m
    def over(jm,cek=2500,tuk=1):
        global ch
        if tuk:pg.mouse.click(430,30)
        pg.wait_for_timeout(cek);v=sila();ok=v>.002;ch+=not ok;print('hraje  ' if ok else 'TICHO !',jm,round(v,4),E("ac.state+', nový zvuk '+ZH.nove+'×'"),flush=True)
    pg.mouse.click(430,30);over('menu',3000)
    for kde in('menu','level'):
        if kde=='level':E("sv.t={l:1};skL=0;skPr=1;go('sk')");over('level 1',4000)
        E("ac.suspend()");over(kde+': přerušení, bez dotyku',2500,0)
        E("ac.resume=()=>Promise.reject(1);ac.suspend()");pg.wait_for_timeout(500)
        for _ in range(3):pg.mouse.click(430,30);pg.wait_for_timeout(600)
        over(kde+': zvuk nejde pustit')
        E("{const c=ac.currentTime;Object.defineProperty(ac,'currentTime',{get:()=>c})}");pg.wait_for_timeout(2300);over(kde+': hodiny stojí')
        E("ac.close()");over(kde+': zvuk zavřený',2500)
        E("Object.defineProperty(document,'hidden',{get:()=>window.SKR,configurable:true});window.SKR=true;document.dispatchEvent(new Event('visibilitychange'))");pg.wait_for_timeout(800);E("window.SKR=false;document.dispatchEvent(new Event('visibilitychange'))");over(kde+': návrat z pozadí',2500,0)
    E("NAS9.st=1;NAS9.B=null;NAS9.od=performance.now()-31000");over('level: nástroje se nestáhly celé',4000,0)
    print(er[:3]);b.close()
print('CHYB',ch+len(er))
