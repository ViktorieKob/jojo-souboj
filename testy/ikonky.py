from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);t=open('/home/claude/jojo-souboj/index.html').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/med.html','w').write(t)
    for w,h in [(568,320),(667,375),(859,395),(1024,768)]:
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/med.html');pg.wait_for_timeout(1200);R=[]
        for la in ['cs','en']:
            pg.evaluate("s=>J.EV(s)",f"setLang('{la}');lset('yoyo-ikonky',{{}});shopAll=true;tab='y';go('shop');0")
            for tb,n in [('y',3),('s',1)]:
                pg.evaluate("s=>J.EV(s)",f"tab='{tb}';shopView();0")
                for i in range(n):
                    pg.evaluate(f"document.querySelector('[data-lgi=\"{i}\"]').click()")
                    R.append(pg.evaluate("[document.querySelectorAll('.lgs>div').length,[...document.querySelectorAll('.lg9 *')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).length,document.querySelector('.lg9').innerText.match(/undefined|null|NaN/)?1:0]"))
            pg.evaluate("document.querySelector('[data-lgo=\"0\"]').click()");a=pg.evaluate("[document.querySelectorAll('.lgq').length,J.EV(\"tab='y';shopView();document.querySelectorAll('.lg9').length\")]")
            pg.evaluate("s=>J.EV(s)","tab='s';shopView();0");pg.click('[data-lgo="1"]');R.append(a)
        print(w,h,R,er);pg.close()
    b.close()
