import subprocess,sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={go,setLang,noveO,EV:s=>eval(s),k(v){edKd=v},get sv(){return sv}};let lt=0;",1);open('/home/claude/jt/ev.html','w').write(t)
w,h=map(int,sys.argv[1].split('x'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ev.html');pg.wait_for_timeout(700);F=[]
    def s():
        f=f'/tmp/w9/e{len(F)}.png';pg.wait_for_timeout(500);pg.screenshot(path=f);F.append(f)
    pg.evaluate("J.sv.tu.e=1;J.sv.t.l=1;J.go('ed')");s()
    for k in('y','s','po'):
        pg.evaluate("k=>{J.go('ed');J.k(k);J.noveO(1)}",k);pg.wait_for_timeout(200)
        for e in pg.evaluate("[...document.querySelectorAll('.ets [data-et]')].map(q=>q.dataset.et)"):
            pg.evaluate("e=>document.querySelector('.ets [data-et='+e+']').click()",e)
            if k=='y' and e=='z':
                for v in('s','m','v','k'):
                    pg.evaluate("e=>document.querySelector('.esb [data-et='+e+']').click()",v);s()
            else:s()
            q=pg.evaluate("()=>{const e=document.querySelector('#edo');return e?[e.scrollWidth-e.clientWidth,e.scrollHeight-e.clientHeight]:0}");print(k,e,q)
    print(er[:3]);subprocess.run(['montage']+F+['-tile','4x','-geometry','480x+4+4','/tmp/w9/e.png']);b.close()
