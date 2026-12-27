# ukazatel ze skutečného provázku: různé provázky, otáčky a prasklé prameny. Použití: provazek.py VELIKOST
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
si=int(sys.argv[1]);w,h=[(393,760),(320,568)][si]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,newG,BY,SBY,step,LVD,kr(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H);drawGame();ddNad();hud()},T(v){T+=v},get G(){return G},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
f=f'/home/claude/jt/pr{si}.html';open(f,'w',encoding='utf8').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(500);pg.evaluate("window.ST=1");pg.wait_for_timeout(100)
    for n,sid,sp,cut in((6,'bavlna',1,0),(14,'bavlna',.6,1),(10,'nylon',.8,0),(20,'tkanicka',.85,1),(22,'trikolora',.5,2),(36,'lanko',.9,2),(42,'rosa',.18,1),(57,'duha',.7,3)):
        pg.evaluate("([n,s,sp,c])=>{J.sv.lv=60;J.sv.es=s;J.sv.str[s]=1;J.go('game');J.newG('run',J.BY.start,n);const G=J.G;for(let i=0;i<20;i++){J.T(.016);J.step(.016)}G.st='out';G.tq=[];G.spin=sp;J.kr();for(let k=0;k<c;k++){G.dur--;J.T(.35);J.kr()}for(let i=0;i<30;i++){J.T(.004);G.spin=sp;J.kr()}}",[n,sid,sp,cut])
        x=f'/home/claude/jt/pr{si}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    print('chyby',er);o=Image.new('RGB',(w*4,h*2))
    for i,m in enumerate(I):o.paste(m,(i%4*w,i//4*h))
    o.save(f'/home/claude/jt/pr{si}.png');b.close()
