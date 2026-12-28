from playwright.sync_api import sync_playwright
import subprocess
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);F=[]
    for w,h in((395,859),(320,568),(568,320)):
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/skok/index.html');pg.wait_for_timeout(600);pg.evaluate("kresli(.016)");f=f's_{w}a.png';pg.screenshot(path=f);F.append(f)
        pg.locator('.go').click();pg.evaluate("window.ST_=1");pg.wait_for_timeout(80)
        def mid(q):r=pg.locator(q).bounding_box();return r['x']+r['width']/2,r['y']+r['height']/2
        ot=h>w
        x,y=mid('#pk');pg.mouse.move(x,y);pg.mouse.down();
        if ot:pg.mouse.move(x,y+44)
        else:pg.mouse.move(x+44,y)
        k=pg.evaluate("[K.x,K.y]");pg.evaluate("for(let i=0;i<90;i++)krok(1/120)");X=pg.evaluate("P.x");pg.mouse.up()
        x,y=mid('#bj');pg.mouse.move(x,y);pg.mouse.down();pg.evaluate("for(let i=0;i<20;i++)krok(1/120)");Y=pg.evaluate("[P.y,K.j,K.p]");pg.mouse.up()
        x,y=mid('#bp');pg.mouse.move(x,y);pg.mouse.down();q=pg.evaluate("[K.j,K.p,K.pt]");pg.mouse.up()
        print(w,h,k,X,Y,q,er);pg.evaluate("na(98);cam.x=99;cam.y=2.35;for(let i=0;i<30;i++)krok(1/120);kresli(.016)");f=f's_{w}b.png';pg.screenshot(path=f);F.append(f)
        pg.evaluate("ST='konec';kartaKonec()");f=f's_{w}c.png';pg.screenshot(path=f);F.append(f)
        if w==395:
            print('troj',pg.evaluate("[50,120,230].map(x=>DILY.filter(d=>d.X>x-25&&d.x<x+25).reduce((a,d)=>a+d.o.n/3,0)|0)"))
            print('pralinky',pg.evaluate("""()=>{const o=[];for(const[x0,h,z]of[[52.8,1,1],[222.8,3,2]])for(const kt of[0,1]){kit=kt;let ok=0;for(let s=60;s<330;s+=5){ST='menu';hraj();Q.brT=99;Q.br=1;na(x0-1);K.x=1;K.jt=K.j=1;let g=0;for(let i=0;i<500&&!P.mr;i++){if(i===40)K.p=K.pt=1;if(i>45&&P.la&&P.la.h===L.hk[h])g=1;if(i===s){K.jt=K.j=1}krok(1/120);if(i===30)K.j=0;if(Q.zl[z]){ok++;break}}}o.push(ok)}return o}"""))
    subprocess.run(['montage']+F+['-tile','9x','-geometry','x560+4+4','s.png']);b.close()
