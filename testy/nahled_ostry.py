# Náhled před levelem i level sám musí mít plné rozlišení, i když se mezitím kreslí malé obrázky novinek
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/ost.html','w',encoding='utf8').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_context(viewport={'width':960,'height':450},device_scale_factor=1.25).new_page();pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ost.html');pg.wait_for_timeout(1500);E=lambda s:pg.evaluate("s=>J.G(s)",s)
    E("$('#dar').hidden=true;kvaTik=()=>{};sv.t={l:1};0")
    for i in(0,1,12,35,101,163):
        E("skL=%d;skPr=0;go('sk')"%i);pg.wait_for_timeout(5000 if i==0 else 1700);a=E("$('#skc').width/$('#skc').getBoundingClientRect().width");
        if i==0:pg.screenshot(path='/tmp/w9/ost.png')
        E("skPr=1;go('sk')");pg.wait_for_timeout(1000);c=E("$('#skc').width/$('#skc').getBoundingClientRect().width");d=abs(a-1.25)<.02 and abs(c-1.25)<.02;ch+=not d;print('ok   ' if d else 'CHYBA','level',i+1,'bodů na pixel: náhled',round(a,2),'level',round(c,2))
    b.close()
print('CHYB',ch)
