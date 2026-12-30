from playwright.sync_api import sync_playwright
import subprocess
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={go,SK_,get sv(){return sv},get scr(){return scr}};let lt=0;function loop(t)");open('/home/claude/jt/tok.html','w').write(t)
F=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for w,h in((395,859),(859,395)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/tok.html');pg.wait_for_timeout(1200)
        def bod(q):# skutečný střed na skle telefonu
            return pg.evaluate("""q=>{const e=[...document.querySelectorAll(q)].find(e=>e.offsetParent);if(!e)return null;const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,o=document.querySelector('#a').classList.contains('otc');return o?[innerWidth-y,x]:[x,y]}""",q)
        def tuk(q):
            m=bod(q)
            if not m:print('NENÍ',q);return
            pg.touchscreen.tap(*m);pg.wait_for_timeout(450)
        S=lambda:pg.evaluate("J.scr")
        L=[S()]
        for q in('#mapb','#svs [data-svk="1"]','#svs [data-svk="-1"]','#svsb','[data-sbz="1"]','[data-sbi="0"]','.sbo','#vys [data-vt="s"]','#vys [data-go="menu"]','.nav [data-go="shop"]'):tuk(q);L.append(S())
        # posun obchodu
        m=bod('#all .t');c9=pg.evaluate("document.querySelector('#all').scrollTop");ot=h>w
        cdp=c.new_cdp_session(pg)
        x,y=(120,430) if ot else (430,330);cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
        for i in range(8):
            if ot:x+=22
            else:y-=22
            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y}]});pg.wait_for_timeout(16)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(500)
        print('posun',c9,pg.evaluate("document.querySelector('#all').scrollTop"),S())
        tuk('#shop [data-tab="s"]');tuk('#all .t.own');L.append(S());pg.screenshot(path=f'/tmp/w9/t{w}a.png');tuk('#shop [data-a="sback"]');tuk('#shop [data-a="sback"]');L.append(S())
        tuk('.nav [data-go="lab"]');L.append(S()+'/zk '+str(pg.evaluate("document.querySelector('.zkl').innerText.slice(0,40)")));tuk('[data-zkk="y"][data-zks="1"]');L.append(pg.evaluate("document.querySelector('.zkl h2').textContent"));tuk('.zkh [data-go]');L.append(S())
        tuk('#play');L.append(S());pg.wait_for_timeout(900);tuk('[data-np="v"]');tuk('[data-np="h"]');pg.wait_for_timeout(500)
        a=bod('#skk');d=[a[0],a[1]+45] if ot else [a[0]+45,a[1]];cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':d[0],'y':d[1],'id':1}]});pg.wait_for_timeout(900);j=bod('#skj');cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':d[0],'y':d[1],'id':1},{'x':j[0],'y':j[1],'id':2}]});pg.wait_for_timeout(250);r=pg.evaluate("EV('[P.x,P.y,K.x,K.j]')");cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});print('hra',r);pg.screenshot(path=f'/tmp/w9/t{w}b.png')
        pg.evaluate("EV('na(157)')");pg.evaluate("EV('K.x=1')");pg.wait_for_function("!!document.querySelector('#card .kn')?.offsetHeight",timeout=60000);pg.wait_for_timeout(1200);print('konec',pg.evaluate("[document.querySelector('#card').hidden,JSON.stringify(J.sv.sk),J.sv.coins,!!J.sv.own.donut]"));pg.screenshot(path=f'/tmp/w9/t{w}c.png')
        tuk('#card [data-go="svs"]');L.append(S());tuk('#svs [data-go="menu"]');tuk('#gear');L.append(S());pg.evaluate("document.querySelector('#card').hidden=true");pg.wait_for_timeout(300);tuk('#play');pg.wait_for_timeout(900);L.append(S());pg.screenshot(path=f'/tmp/w9/t{w}d.png');pg.evaluate("J.go('menu')");tuk('#mapb');L.append(S());pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/w9/t{w}e.png');print(L,er[:3])
        for k in 'abcde':
            f=f'/tmp/w9/t{w}{k}.png'
            if ot and k in'abc':subprocess.run(['mogrify','-rotate','270',f])
            F.append(f)
        c.close()
    b.close()
subprocess.run(['montage']+F+['-tile','5x','-geometry','x380+4+4','/tmp/w9/t.png'])
