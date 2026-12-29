# obchod: druhá yoya světů se odemykají podle světa, tlačítko nesmí překrývat hodnoty, editor Kde
import sys,subprocess
from playwright.sync_api import sync_playwright
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/jojo-souboj/index.html'
t=open(f,encoding='utf8').read().replace("let lt=0;","window.J={go,EV:s=>eval(s),setLang};let lt=0;",1);open('/home/claude/jt/ob.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);F=[]
    for w,h in[(859,395),(568,320)]:
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ob.html');pg.wait_for_timeout(700);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
        pg.evaluate("J.setLang&&J.setLang('en')");w>600 and pg.add_style_tag(content="#a{--ib:21px!important;--L:59px!important;--R:59px!important}")
        E("sv.t={};sv.coins=2000;go('shop');shopAll=false;tab='y';sel='makronka';shopView()");pg.wait_for_timeout(500);g=f'/tmp/w9/o{len(F)}.png';pg.screenshot(path=g);F.append(g)
        print(w,E("$('#buy').textContent"),'|',E("(()=>{const a=$('#pan').getBoundingClientRect(),b=$('#buy button').getBoundingClientRect();return a.bottom<=b.top+1})()"),E("['makronka','prevodovka','vlnobiti','strojek','perla','rachejtle'].filter(i=>BY[i]).map(i=>i+':'+kup(BY[i])+'/'+odL(BY[i])+'/'+odkud(BY[i])).join(' ; ')"))
        E("sv.tu.e=1;go('ed');edKd='y';edOrig('makronka');edT='g';edUI()");pg.wait_for_timeout(500);g=f'/tmp/w9/o{len(F)}.png';pg.screenshot(path=g);F.append(g);print(E("$('#edo').textContent.slice(0,200)"))
        print(E("(()=>{const st=JSON.parse(JSON.stringify(cistU({...uZaklad('makronka'),lvl:71,ob:0})));const a=[st.lvl,st.ob];ED.lvl=5;ED.p=900;upravY('makronka',{...ED},1,false);const r=[BY.makronka.lvl,BY.makronka.p,BY.makronka.src,kup(BY.makronka),odL(BY.makronka)];upravY('makronka',null,0,false);return JSON.stringify([a,r,BY.makronka.sw])})()"),E("edOrig('perla');edT='g';edUI();$('#edo').textContent"),er[:2])
    subprocess.run(['montage']+F+['-tile','2x','-geometry','760x+4+4','/tmp/w9/o.png']);b.close()
