# Kostka v editoru: 6 hodů za sebou, musí se měnit vzor, materiál, barvy i vlastnosti
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={edOpen,edEdit,noveO,go,sv,losuj,k(v){edKd=v},get ED(){return ED}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open('/home/claude/jt/ed9.html','w',encoding='utf8').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ed9.html');pg.wait_for_timeout(400)
    pg.evaluate("J.sv.tu.e=1;J.sv.t.e=1;J.go('ed');J.k('y');J.noveO(1)")
    for i in range(6):
        pg.wait_for_timeout(700);pg.screenshot(path='/home/claude/jt/e_.png');I.append(Image.open('/home/claude/jt/e_.png').convert('RGB'));print(pg.evaluate("[J.ED.r,J.ED.m,J.ED.L.map(q=>q.t).join('+'),J.ED.ab,J.ED.pas].join(' ')"));pg.click('[data-e=losuj]')
    def oh():
        pg.screenshot(path='/home/claude/jt/e_.png',clip={'x':0,'y':80,'width':393,'height':190});return Image.open('/home/claude/jt/e_.png').convert('RGB')
    from PIL import ImageChops
    import numpy as np
    pg.wait_for_timeout(600);pg.evaluate("J.ED.r=1");pg.wait_for_timeout(200);a=oh().crop((110,20,280,170));a.save('/home/claude/jt/e1.png');pg.wait_for_timeout(1200);b2=oh().crop((110,20,280,170));b2.save('/home/claude/jt/e2.png');print('bez doteku změna',np.asarray(ImageChops.difference(a,b2)).mean().round(2))
    pg.mouse.move(196,180);pg.mouse.down();pg.mouse.move(320,120,steps=8);pg.mouse.up();c=oh().crop((110,20,280,170));print('po otočení změna',np.asarray(ImageChops.difference(a,c)).mean().round(2))
    print('chyby',er);o=Image.new('RGB',(393*6,760))
    for i,m in enumerate(I):o.paste(m,(i*393,0))
    o.save('/home/claude/jt/ed.png');b.close()
