# výbava před levelem: které yoyo a provázek hra doporučí, jestli karta nepřetéká a jestli jde hrát. Použití: vybava.py VELIKOST [en]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
si=int(sys.argv[1]);en=len(sys.argv)>2;w,h=[(393,760),(320,568)][si]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={intro,setLang,finish,vySer,vyPotreby,LVD,BY,SBY,Y,STR,get G(){return G},get sv(){return sv},get V(){return ddVb}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
f=f'/home/claude/jt/vb{si}.html';open(f,'w',encoding='utf8').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(500);E=pg.evaluate
    if en:E("()=>J.setLang('en')")
    E("()=>{J.sv.lv=60;J.intro(3)}");pg.wait_for_timeout(300);print('jedno yoyo: výběr se neukáže',E("!J.V"))
    E("()=>{J.sv.own={start:1,tresen:1,reflektor:1,mandarinka:1,kastan:1,plechovka:1,cihla:1};J.sv.str={bavlna:1,nylon:1,merunka:1,trikolora:1,tkanicka:1};J.sv.coins=2000}")
    for n in range(1,61):print(n,E("n=>{const R=J.vySer(n);return R.YY.slice(0,3).map(y=>y.n)+' | '+R.SS.slice(0,2).map(y=>y.n)+' | obchod '+(R.obchod?.n||'-')+' | '+R.P.map(q=>q.slice(0,2).map(z=>z.t)).join(' / ')}",n))
    for n in(4,12,23,32,42,57,60):
        E("n=>{J.sv.eq='start';J.sv.es='bavlna';J.intro(n)}",n);pg.wait_for_timeout(500)
        def s():x=f'/home/claude/jt/vb.png{si}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
        s();pg.click('[data-vb=t1]');pg.wait_for_timeout(600);s();pg.click('[data-vb=t0]');pg.mouse.move(w*.5,h*.25);pg.mouse.down();pg.mouse.move(w*.2,h*.25,steps=6);pg.mouse.up();pg.wait_for_timeout(300);pg.wait_for_timeout(300);s();print('  posun na',E("()=>J.V.i"));pg.click('[data-vb=d]');pg.wait_for_timeout(200)
        print(n,'pretece',E("()=>[...document.querySelectorAll('#card *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&getComputedStyle(e).display!=='inline').map(e=>e.className||e.tagName).slice(0,4)"),'scena',round(E("()=>J.V.t")))
        pg.click('[data-vb=h]');pg.wait_for_timeout(300);print('   hraje',E("()=>[J.sv.eq,J.sv.es,!!J.G?.dd]"))
        for _ in range(3):
            if E("document.querySelector('#card').hidden"):break
            pg.locator('#card .go').first.click();pg.wait_for_timeout(300)
        print('   v levelu',E("()=>[J.G.lvl,J.G.y.id,!document.querySelector('#hud').hidden]"))
    E("()=>J.finish(false)");pg.wait_for_timeout(1500);s();pg.click('[data-a=vyb]');pg.wait_for_timeout(400);s();pg.click('[data-vb=h]');pg.wait_for_timeout(300);print('po prohře rovnou hraje',E("()=>[J.G.lvl,!J.G.dm,document.querySelector('#card').hidden]"))
    print('chyby',er[:4]);o=Image.new('RGB',(w*8,h*3))
    for i,m in enumerate(I[:24]):o.paste(m,(i%8*w,i//8*h))
    o.resize((o.width*3//5,o.height*3//5)).save(f'/home/claude/jt/vb{si}.png');b.close()
