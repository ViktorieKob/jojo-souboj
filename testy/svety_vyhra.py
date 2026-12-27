# výhra bosse každého světa: karta, odměna, další svět; druhy levelů 1 a 2 nad 30; mapa
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
si=int(sys.argv[1]);w,h=[(393,760),(320,568)][si];en=len(sys.argv)>2
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read()
t=t.replace("let lt=0;","window.J={finish,go,newG,BY,setLang,intro,step,get G(){return G},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
f=f'/home/claude/jt/v{si}.html';open(f,'w',encoding='utf8').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(500);E=pg.evaluate
    if en:E("()=>J.setLang('en')")
    def s():n=f'/home/claude/jt/v{si}_.png';pg.screenshot(path=n);I.append(Image.open(n).convert('RGB'))
    for n in(40,50,60):
        E("n=>{J.sv.mo=0;J.sv.lv=n;J.sv.own={start:1};J.sv.eq='start';J.go('game');J.newG('run',J.BY.start,n)}",n);pg.wait_for_timeout(400);E("()=>J.finish(true)")
        for d in(1500,2500,2500):
            pg.wait_for_timeout(d);s()
        print(n,E("()=>[J.sv.lv,Object.keys(J.sv.own),J.sv.eq,document.body.innerText.replace(/\\s+/g,' ').slice(0,260)]"))
    for mo in(1,2):
        for n in(34,57):
            E("([m,n])=>{J.sv.mo=m;J.sv.lv=60;J.go('game');J.newG('run',J.BY.start,n)}",[mo,n]);pg.wait_for_timeout(900);s();print(mo,n,E("()=>[!!J.G.dd,J.G.st]"))
    print('chyby',er[:5]);o=Image.new('RGB',(w*len(I),h))
    for i,m in enumerate(I):o.paste(m,(i*w,0))
    o.resize((o.width//2,h//2)).save(f'/home/claude/jt/v{si}.png');b.close()
