import sys,subprocess
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST_)requestAnimationFrame(loop);const dt=window.ST_?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/med.html','w').write(t)
SC=eval(open(sys.argv[1]).read())
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':859,'height':395},device_scale_factor=2);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/med.html');pg.wait_for_timeout(900);F=[]
    for i,(l,js,k,tm,cx) in enumerate(SC):
        pg.evaluate("s=>{window.ST_=0;J.EV(s)}","sv.eq='donut';sv.es='vata';sv.own.donut=1;sv.str.vata=1;sv.t={l:1};skL=%d;skPr=1;skZ=null;go('sk')"%l);pg.wait_for_timeout(350);pg.evaluate("window.ST_=1;LP(performance.now())");pg.wait_for_timeout(100)
        pg.evaluate("([js,k,n,cx])=>EV(`(()=>{P.zp12=P.zp13=1;${js};cam.x=P.x+1.7;cam.y=Math.max(2.35,P.y+.75);K.x=${k[0]};K.y=${k[1]};K.j=${k[2]};K.p=${k[3]};for(let i=0;i<${n};i++){T+=1/120;krok(1/120)}cam.x=${cx};cam.y=Math.max(B&&B.st!=='cek'?3.2:2.35,P.y+.75+(P.la?.8:0))})()`)",[js,k,int(tm*120),cx])
        pg.evaluate("LP(performance.now())");pg.wait_for_timeout(100);f=f'/tmp/w9/a{i:02d}.png';pg.screenshot(path=f,clip={'x':60,'y':0,'width':740,'height':395});F.append(f)
    print(er[:3]);subprocess.run(['montage']+F+['-tile','3x','-geometry','700x+3+3','/tmp/w9/akce25.png']);b.close()
