# Triky opravdovým tahem v běžící hře: anglicky, Spáč celý, pak přepnutí na levely
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={setLang,settings,go,get TR(){return TR},get G(){return G},get sv(){return sv},get scr(){return scr}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+'tp.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':320,'height':568});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}tp.html');pg.wait_for_timeout(600)
    def sn():
        x=D+'tp_.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    pg.evaluate("J.setLang('en');J.go('menu')");pg.wait_for_timeout(300);sn();pg.click('#play');pg.wait_for_timeout(700);sn();pg.mouse.click(160,250);pg.wait_for_timeout(300)
    def tah(y0,y1):
        pg.mouse.move(200,y0);pg.mouse.down()
        for i in range(1,7):pg.mouse.move(200,y0+(y1-y0)*i/6);pg.wait_for_timeout(16)
        pg.mouse.up()
    for n in range(60):
        q=pg.evaluate("J.TR&&[J.TR.k,J.TR.s,J.TR.kolo,!!J.TR.kon,!!J.TR.demo,J.TR.pau>0]")
        if not q or q[3]:break
        if q[5] or q[0]==1:pg.wait_for_timeout(300);continue
        tah(*((180,330) if q[0]==0 else (380,200)));pg.wait_for_timeout(500)
        if n<2:sn()
    print('kol',n,q,pg.evaluate("J.sv.trk"));pg.wait_for_timeout(300);sn();pg.click('#card [data-tr=s]');pg.wait_for_timeout(300);sn()
    pg.evaluate("J.go('menu');J.settings()");pg.click('[data-hr="1"]');pg.wait_for_timeout(200);sn();pg.evaluate("document.querySelector('#card').hidden=true;J.go('menu')");pg.click('#play');pg.wait_for_timeout(700);sn()
    print('levely',pg.evaluate("[J.sv.hr,J.scr,!!J.G]"),'chyby',er);w,h=I[0].size;o=Image.new('RGB',(w*len(I),h))
    for i,m in enumerate(I):o.paste(m,(i*w,0))
    o.resize((o.width*2//3,h*2//3)).save(D+'tp.png');b.close()
