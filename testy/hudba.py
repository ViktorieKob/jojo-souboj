# Hudba z nahrávek: načtou se skladby, sedí šev smyčky, přepíná se nabídka a hra, ztiší se v pauze, jde vypnout? A připraví se zvuky? Potřebuje http, proto si pustí vlastní malý server.
from playwright.sync_api import sync_playwright
import http.server,threading,functools
K='/home/claude/jojo-souboj';t=open(K+'/index.html',encoding='utf8').read().replace("let lt=0;","window.J={azNep,HUD,hu,huTik,wake,go,azStart,azKonec,settings,ZVB,map,get AZ(){return AZ},get sv(){return sv},get ac(){return ac}};let lt=0;",1).encode()
class S(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        if s.path.startswith('/hra'):s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.end_headers();s.wfile.write(t)
        else:super().do_GET()
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=K));threading.Thread(target=srv.serve_forever,daemon=True).start()
SEV="""()=>Object.entries(J.HUD).map(([k,q])=>{const b=J.hu.B[k]?.b;if(!b)return k+' chybí';const x=b.getChannelData(0),r=b.sampleRate,A=Math.round(q.a*r),B=Math.round(q.b*r),n=Math.round(.1*r);let c=0,u=0,v=0;for(let i=0;i<n;i++){c+=x[A+i]*x[B+i];u+=x[A+i]**2;v+=x[B+i]**2}return k+' '+b.duration.toFixed(2)+' s, shoda na švu '+(c/Math.sqrt(u*v)).toFixed(3)+', skok '+Math.abs(x[B-1]-x[A]).toFixed(3)})"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':395,'height':859});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'http://127.0.0.1:{srv.server_port}/hra');pg.wait_for_timeout(500)
    st=lambda n:print(n,pg.evaluate("[J.hu.c,!!J.hu.s,+(J.hu.g?.gain.value||0).toFixed(3),J.hu.mf,J.hu.er]"))
    print('před klepnutím',pg.evaluate("J.ac?.state||'ticho'"));pg.mouse.click(200,60);pg.wait_for_timeout(300);pg.evaluate("J.wake();J.sv.t.l=1");pg.wait_for_timeout(5000);st('nabídka')
    print('šev',pg.evaluate(SEV))
    pg.evaluate("J.azStart(3,1)");pg.wait_for_timeout(2500);st('level');pg.evaluate("J.AZ.pz=1");pg.wait_for_timeout(2000);st('pauza');pg.evaluate("J.AZ.pz=0;J.azKonec(1)");pg.wait_for_timeout(2000);st('výhra');pg.evaluate("J.azStart(29,1)");pg.wait_for_timeout(2500);st('level 30');pg.evaluate("J.azNep('lr',360,300)");pg.wait_for_timeout(2500);st('boss');print('šev bosse',pg.evaluate(SEV));pg.evaluate("J.azKonec(1)");pg.wait_for_timeout(1500);st('boss poražen');pg.evaluate("J.go('map')");pg.wait_for_timeout(2500);st('mapa')
    pg.evaluate("J.sv.hu=0");pg.wait_for_timeout(1500);st('vypnutá');pg.evaluate("J.sv.hu=1");pg.wait_for_timeout(2000);st('tichá');print('zvuků',pg.evaluate("J.ZVB.size"));pg.evaluate("J.sv.hu=undefined;J.go('menu');J.settings()");pg.wait_for_timeout(400);pg.screenshot(path='/home/claude/jt/hus.png');print('chyby',er);b.close()
