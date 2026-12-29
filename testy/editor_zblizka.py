import sys,time
from playwright.sync_api import sync_playwright
t=open(sys.argv[2] if len(sys.argv)>2 else '/tmp/w9/ed17.html',encoding='utf8').read().replace("let lt=0;","window.J={go,setLang,noveO,EV:s=>eval(s),k(v){edKd=v},get sv(){return sv}};let lt=0;",1);open('/home/claude/jt/dk.html','w').write(t)
w,h=map(int,sys.argv[1].split('x'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/dk.html');pg.wait_for_timeout(700)
    n=0
    def s():
        global n
        pg.wait_for_timeout(350);pg.screenshot(path=f'/tmp/w9/dk{n}.png');n+=1
    pg.evaluate("J.sv.tu.e=1;J.sv.t.l=1;J.go('ed');J.k('y');J.noveO(0);J.EV(\"ED.L=[];ED.a='#2b3fae';ED.b='#17171c';edZm()\")");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('.ets [data-et=z]').click()");pg.evaluate("document.querySelector('.esb [data-et=k]').click()");s()
    pg.evaluate("document.querySelector('[data-e=blizko]').click()");s()
    bx=pg.evaluate("(()=>{const r=document.querySelector('#dk .dpl').getBoundingClientRect();return[r.left,r.top,r.width,r.height]})()");print(bx);cx=bx[0]+pg.evaluate("J.EV('DK.sx')");cy=bx[1]+bx[3]/2;R=pg.evaluate("J.EV('dkM()*DK.B.R')")
    import math
    def tah(P):
        pg.mouse.move(*P[0]);pg.mouse.down()
        for q in P[1:]:pg.mouse.move(*q)
        pg.mouse.up()
    def st(t,c,W,k=1,m=0):pg.evaluate(f"J.EV(\"DKN.t='{t}';DKN.c='{c}';DKN.w={W};DKN.k={k};DKN.m={m};dkUI()\")")
    A=lambda a0,a1,r0,r1,n=24:[(cx+math.sin(a0+(a1-a0)*i/n)*(r0+(r1-r0)*i/n)*R,cy-math.cos(a0+(a1-a0)*i/n)*(r0+(r1-r0)*i/n)*R) for i in range(n+1)]
    st('provaz','#ffd23f',5);tah(A(0,6.28,.9,.9,60));st('spic','#ff5fb0',9,8);tah(A(0,.5,.2,.8));st('hv','#ffffff',4,8);tah(A(.55,.56,.62,.63,2));st('duha','#ffffff',4);tah(A(0,6.2,.3,.3,40));st('srdce','#ff3b4e',14);tah([(cx,cy),(cx+1,cy)]);s()
    pg.evaluate("J.EV('dkPoh(4,'+[%f,%f].join()+')')"%(cx-bx[0]+R*.5,cy-bx[1]-R*.2));st('pero','#2fd6cf',1.5);tah([(cx-60+i*4,cy+math.sin(i*.5)*24) for i in range(30)]);st('koz','#8a5330',3);tah([(cx-60+i*4,cy+50) for i in range(30)]);st('guma','#fff',2);tah([(cx-20+i*3,cy-50+i*4) for i in range(22)]);s()
    pg.evaluate("document.querySelector('#dk [data-d=ven]').click()");s()
    pg.evaluate("document.querySelector('[data-e=blizko]').click();document.querySelector('#dk [data-d=z1]').click()");st('ret','#ffd23f',6,3);tah([(cx-150+i*6,cy) for i in range(50)]);st('kvitky','#ffffff',7,6,1);tah([(cx,cy+60),(cx+1,cy+60)]);st('stuha','#ff5fb0',4);tah([(cx-150+i*6,cy-50+math.sin(i*.3)*15) for i in range(50)]);s()
    pg.evaluate("document.querySelector('#dk [data-d=skr]').click()");s()
    pg.evaluate("document.querySelector('#dk [data-d=ven]').click();document.querySelector('.esb [data-et=v]').click()");s()
    print(pg.evaluate("J.EV('JSON.stringify(ED.dr).length+\" \"+ED.dr.length+\" \"+(JSON.stringify(cistN(JSON.parse(JSON.stringify(ED))).dr)===JSON.stringify(ED.dr))')"),er[:3]);b.close()
