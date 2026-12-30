# Editor: žádná záložka nejde posunout do strany a hodnoty, schopnosti i vlastnost se vejdou bez posouvání. Šest telefonů, čeština i angličtina.
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);er=[]
    for vw,vh,a,d in((395,859,59,34),(393,760,0,0),(320,568,20,0),(375,667,20,0),(430,932,59,34),(360,640,24,0)):
        t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace('env(safe-area-inset-top,0px)',f'{a}px').replace('env(safe-area-inset-bottom,0px)',f'{d}px').replace("let lt=0;","window.J={go,setLang,noveO,k(v){edKd=v},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
        open(D+'ev.html','w',encoding='utf8').write(t)
        for L in(("cs","en") if vw in(395,320) else ("cs",)):
            pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ev.html');pg.wait_for_timeout(400)
            if L=='en':pg.evaluate("J.setLang('en')")
            o=[]
            for k in('y','s'):
                pg.evaluate("k=>{J.sv.tu.e=1;J.sv.t.l=1;J.go('ed');J.k(k);J.noveO(1)}",k);pg.wait_for_timeout(150)
                for e in pg.evaluate("[...document.querySelectorAll('#ets [data-et],.ets [data-et]')].map(q=>q.dataset.et)"):
                    pg.click(f'.ets [data-et={e}]');pg.wait_for_timeout(120)
                    q=pg.evaluate("()=>{const e=document.querySelector('#edo');e.scrollLeft=60;const x=e.scrollLeft;e.scrollLeft=0;return[e.scrollWidth-e.clientWidth,x,e.scrollHeight-e.clientHeight]}")
                    u=pg.evaluate("[...document.querySelectorAll('.bor>span,.bor>b')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)")
                    if u:o.append(f'uříznuté {k}{e} {u}')
                    if q[0]>0 or q[1]>0:o.append(f'STRANA {k}{e} {q[0]}')
                    if e in'hof' and q[2]>0:o.append(f'výška {k}{e} +{q[2]}')
                    if L=='cs' and vw in(395,320) and e in'hof':
                        if e=='h':pg.evaluate("()=>document.querySelector('[data-bo][data-bd=\"-1\"]:not(:disabled)').click()")
                        pg.wait_for_timeout(300);pg.screenshot(path='/tmp/v.png');I.append(Image.open('/tmp/v.png').convert('RGB'))
            print(vw,vh,L,o or 'vejde se vše');pg.close()
    print('chyby',er);h=max(i.height for i in I);o=Image.new('RGB',(sum(i.width+16 for i in I),h));x=0
    for i in I:o.paste(i,(x,0));x+=i.width+16
    o.resize((o.width//2,o.height//2)).save(D+'ev.png');b.close()
