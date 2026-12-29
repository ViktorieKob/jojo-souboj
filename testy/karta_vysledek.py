import sys
from playwright.sync_api import sync_playwright
t=open(sys.argv[1],encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={go,SK_,skS,skKonec,EV:s=>eval(s)};let lt=0;function loop(t)").replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1);open('/home/claude/jt/ko9.html','w').write(t)
O="for(let i=1;i<10;i++)sv.sk.l[i-1]=[1,3,1,50];"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    n=0
    for vw in[(395,859),(320,568),(390,664)]:
      for en in(1,):
        for i,r in((9,"{i:9,bo:15,vse:15,zl:3,pad:1,cas:92,co:1}"),(29,"{i:29,bo:15,vse:15,zl:3,pad:0,cas:92,co:1}"),(4,"{i:4,bo:9,vse:30,zl:2,pad:1,cas:70,co:1}")):
            pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ko9.html');pg.wait_for_timeout(700)
            E=lambda s:pg.evaluate("s=>J.EV(s)",s)
            if en:E("setLang('en')")
            E("sv.sk={v:2,po:{},pn:{},tr:{},l:{},um:{},re:{}};for(let q=0;q<%d;q++)sv.sk.l[skG(0,q)]=[1,3,1,50];for(let q=1;q<=%d;q++)sv.sk.re[q]=1;skL=%d;skPr=1;go('sk')"%(i,i+1 if i>8 else 0,i));pg.wait_for_timeout(300)
            E("SK_().konec();skKonec(%s)"%r);pg.wait_for_timeout(11000)
            print(vw,en,i,E("(()=>{const k=$('#card .kn'),c=$('#card').getBoundingClientRect(),r=k.getBoundingClientRect(),B=[...k.querySelectorAll('button')].map(b=>b.getBoundingClientRect());return JSON.stringify({z:k.style.zoom,vejde:r.top>=c.top-1&&r.bottom<=c.bottom+1&&B.every(q=>q.bottom<=c.bottom+1),ryc:[...k.querySelectorAll('b,span,button,h1')].filter(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth).map(e=>e.textContent.slice(0,20)),nv:k.querySelectorAll('.skn div').length,h:Math.round(r.height)})})()"),er[:1])
            if 1:
                f=f'/tmp/w9/ko_{n}.png';pg.screenshot(path=f);n+=1
            pg.close()
    b.close()
