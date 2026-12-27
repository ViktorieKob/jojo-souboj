# Aréna opravdovými tahy v běžící hře: jízda za prstem, švih = průraz, výhra prvního levelu, přepnutí her
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={settings,go,get AZ(){return AZ},get G(){return G},get TR(){return TR},get sv(){return sv},get scr(){return scr}};let lt=0;",1)
open(D+'ap.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':320,'height':568});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ap.html');pg.wait_for_timeout(600)
    pg.click('#play');pg.wait_for_timeout(400);print(pg.evaluate("[J.scr,J.AZ.x,J.AZ.y]"))
    pg.mouse.move(160,300);pg.mouse.down();pg.mouse.move(280,300,steps=30);pg.wait_for_timeout(700);print('jízda doprava',pg.evaluate("[J.AZ.x|0,J.AZ.y|0,J.AZ.pn]"))
    pg.evaluate("window.d0=[J.AZ.x,J.AZ.pn]");pg.mouse.move(160,300,steps=2);pg.mouse.up();pg.wait_for_timeout(500);print('švih vlevo',pg.evaluate("[J.AZ.x-window.d0[0]|0,window.d0[1],J.AZ.pn]"))
    print('snímek ms',pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>++n<12?requestAnimationFrame(f):r((performance.now()-t)/12|0);f()})"))
    pg.evaluate("J.AZ.uk=1;J.AZ.po=11");pg.wait_for_timeout(200);pg.evaluate("J.AZ.E.forEach(e=>{e.x=J.AZ.x+60;e.y=J.AZ.y;e.z=0})");pg.wait_for_timeout(5000);print(pg.evaluate("[J.AZ&&J.AZ.k,document.querySelector('#card h1')?.textContent,J.sv.az]"))
    for h in('0','1','2'):
        pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu');J.settings()");pg.click(f'[data-hr="{h}"]');pg.wait_for_timeout(150);pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu')");pg.click('#play');pg.wait_for_timeout(500);print('hra',h,pg.evaluate("[J.sv.hr,J.scr,!!J.G]"))
    print('chyby',er);b.close()
