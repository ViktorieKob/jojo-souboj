# Stopy, světla a zrcadla v aréně jsou vidět a nic nemění. A přechody v editoru: ukázka běží živě, zmizí na jiné záložce i při odchodu.
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,noveO,k(v){edKd=v},azStart,azKresli,azVl,KOS,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},get AZ(){return AZ},get sv(){return sv},get scr(){return scr}};let lt=0;",1)
open(D+'oz.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}oz.html');pg.wait_for_timeout(400)
    pg.evaluate("J.sv.t.l=1;J.sv.tu.e=1;J.go('ed');J.k('y');J.noveO(1)");pg.wait_for_timeout(200);E=pg.evaluate
    pg.click('[data-et=o]');pg.wait_for_timeout(900);a=E("[J.AZ.ed,J.AZ.t]");pg.wait_for_timeout(600);print('běží živě',a[0],E("J.AZ.t")>a[1]);pg.click('#epa button:nth-child(3)');pg.wait_for_timeout(300);print('po klepnutí',E("J.AZ.ed"));pg.click('[data-et=h]');pg.wait_for_timeout(200);print('jiná záložka',E("J.AZ"));pg.click('[data-et=o]');pg.wait_for_timeout(200);pg.click('#ed [data-az=t]');pg.wait_for_timeout(400);print('vyzkoušet',E("[J.scr,J.AZ.demo,!!J.AZ.ed]"));pg.click('[data-az=b]');pg.wait_for_timeout(300);print('zpět',E("[J.scr,J.AZ&&J.AZ.ed]"));E("J.go('menu')");pg.wait_for_timeout(200);print('odchod',E("[J.scr,J.AZ]"))
    E("window.ST=1");pg.wait_for_timeout(60);v0=E("JSON.stringify(J.azVl())")
    ks=E("Object.fromEntries(Object.keys(J.KOS).map(k=>[k,J.KOS[k].map(q=>q.id)]))");print({k:len(v) for k,v in ks.items()})
    for i in range(max(len(v) for v in ks.values())):
        o={k:v[i%len(v)] for k,v in ks.items()}
        E("""o=>{for(const k in o){J.sv.ar.e[k]=o[k];if(o[k])J.sv.ar.k[k+o[k]]=1}J.azStart(0,1);const A=J.AZ;A.msg='';A.sn=99;for(let i=0;i<34;i++){J.T(.016);A.cil=[360+Math.sin(i*.09)*75,470-Math.cos(i*.09)*60];if(i>31)J.cls();J.azKresli(.016)}}""",o)
        if i%3==0:pg.screenshot(path=D+'oz1.png');I.append(Image.open(D+'oz1.png').convert('RGB').crop((40,130,353,560)))
        if E("JSON.stringify(J.azVl())")!=v0:print('MĚNÍ HODNOTY',o)
    print('chyby',er);w,h=I[0].size;n=6;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.save(D+'oz.png');b.close()
