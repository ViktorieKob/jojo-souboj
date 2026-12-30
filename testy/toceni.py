# zvuk roztočeného yoya: hraje jen když se yoyo opravdu rychle točí, sám utichne, je tichý, v levelu nehraje a vypnutý zvuk ho vypne
import http.server,threading,functools
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)").encode();CH=[]
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        if s.path=='/_t.html':s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(t)
        else:super().do_GET()
    def log_message(*a):0
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/jojo-souboj'));threading.Thread(target=s.serve_forever,daemon=True).start()
def ma(k,x,*a):
    print('ok   ' if x else 'CHYBA',k,*a,flush=True)
    if not x:CH.append(k)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':560,'height':300});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'http://127.0.0.1:{s.server_port}/_t.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    def sila():
        # jen zvuk yoya, bez hudby
        E("if(TOC.Z&&window.TA!==TOC.Z.a){window.TA=TOC.Z.a;window.TN=ac.createAnalyser();TN.fftSize=8192;TA.connect(TN)}");pg.wait_for_timeout(500);return E("(()=>{if(!TOC.Z||!window.TN)return 0;const x=new Float32Array(8192);TN.getFloatTimeDomainData(x);let s=0;for(const q of x)s+=q*q;return Math.sqrt(s/8192)})()")
    pg.mouse.click(280,30);pg.wait_for_timeout(1500);ma('menu v klidu mlčí',sila()<.0005)
    E("hk0=0;hw=100");pg.wait_for_timeout(900);v=sila();ma('menu roztočené zní',.002<v<.05,round(v,4),'otáčky',round(E('TOC.w')))
    E("sv.mu=1");pg.wait_for_timeout(400);ma('vypnutý zvuk',E("!TOC.Z"));E("sv.mu=0;hw=0;hk0=0");pg.wait_for_timeout(3500);ma('samo utichne',E("!TOC.Z"),round(E('TOC.w'),1))
    E("go('lab')") if 0 else E("sv.t={l:1};skL=0;skPr=1;go('sk')");pg.wait_for_timeout(1200);ma('v levelu mlčí',E("!TOC.Z&&TOC.w===0"))
    E("SK_().konec();skKonec({i:3,bo:9,vse:30,zl:3,pad:0,cas:70,co:1})");m=0
    for _ in range(12):pg.wait_for_timeout(250);m=max(m,E("TOC.x"))
    ma('finále zní',m>.2,round(m,2));b.close()
print(er[:3]);print('CHYB',len(CH)+len(er))
