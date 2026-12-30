# všechny obrazovky ve všech světech: žádná chyba při kreslení. python3 obrazovky_svety.py [soubor]
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/jojo-souboj/index.html'
t=open(f,encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/os.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:260]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/os.html');pg.wait_for_timeout(700);E=lambda s:pg.evaluate("s=>J.EV(s)",s);n=0
    for w in range(16):
        E(f"(()=>{{sv.t={{}};sv.sk=null;for(let i=1;i<={w*10+4};i++)skS().l[i]=[30,3,0,20];save()}})()")
        for o in ['menu','svs','vys','shop','lab','sb']:
            k=len(er);E(f"go('{o}')");pg.wait_for_timeout(230)
            if len(er)>k:print('svět',w+1,o,er[k][:220]);n+=1
    print('chyb',n);b.close()
