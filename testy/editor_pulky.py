# levá a pravá půlka zvlášť: python3 editor_pulky.py [soubor]
import sys,subprocess
from playwright.sync_api import sync_playwright
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/jojo-souboj/index.html'
t=open(f,encoding='utf8').read().replace("let lt=0;","window.J={go,EV:s=>eval(s),noveO,k(v){edKd=v}};let lt=0;",1);open('/home/claude/jt/pu.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pu.html');pg.wait_for_timeout(700);E=lambda s:pg.evaluate("s=>J.EV(s)",s);F=[]
    def sh():
        pg.wait_for_timeout(700);g=f'/tmp/w9/p{len(F)}.png';pg.screenshot(path=g);F.append(g)
    kl=lambda q:pg.evaluate("q=>document.querySelector(q).click()",q)
    E("sv.tu.e=1;go('ed');edKd='y';noveO(0);edT='v';edL=0;edUI()");sh()
    kl('[data-vb=pul][data-v="2"]');E("ED.a='#e0244f';ED.L=[{t:'hvezdy',n:7,w:60,k:0,z:0,c:'#ffd23f',d:null}];edZm();edUI()");sh();E("yaw=.2");sh()
    kl('.esb [data-et=k]');kl('[data-e=blizko]');E("ED.dr.push({t:'srdce',c:'#ffffff',w:30,k:1,m:0,a:100,z:0,e:bodE([128,760])},{t:'pero',c:'#2fd6cf',w:8,k:1,m:0,a:100,z:0,e:bodE([700,560,760,620,800,700])});dkVse();dkZa()");sh();kl('#dk [data-d=ven]');sh()
    print(E("(()=>{const o=cistN(JSON.parse(JSON.stringify(ED)));return[JSON.stringify(o.pr)===JSON.stringify(ED.pr),o.ps,o.dr.length,edPul()].join()})()"))
    kl('.esb [data-et=v]');kl('[data-vb=pul][data-v="1"]');sh();print(E("[ED.a,ED.ps,ED.pr.a].join()"))
    kl('[data-vb=pul][data-v="0"]');print(E("$('#edm')?.textContent+' '+!!ED.pr"));kl('[data-vb=pul][data-v="0"]');sh();print(E("!!ED.pr"))
    E("edOrig('donut');edT='v';edUI()");kl('[data-vb=pul][data-v="2"]');E("ED.v='hvezda';ED.pal=palPro(ED.v,['#2b3fae','#ffffff','#ffd23f']);edZm(true);edUI();yaw=.2");sh();print(E("JSON.stringify(cistU(ED).pr).slice(0,90)"),er[:3])
    subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/p.png']);b.close()
