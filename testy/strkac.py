# do každé věci v Cukrárně narazit zleva, zprava a spadnout na ni; snímky do /tmp/w9/strkac.png, prohlédnout očima
import subprocess,json
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST_)requestAnimationFrame(loop);const dt=window.ST_?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/strk.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/strk.html');pg.wait_for_timeout(900);F=[];vid=set()
    for l in range(10):
        pg.evaluate("s=>{window.ST_=0;J.EV(s)}","sv.t={l:1};for(let i=1;i<=9;i++)skS().l[i]=[1,1,1,1];skL=%d;skPr=1;skZ=null;go('sk')"%l);pg.wait_for_timeout(350);pg.evaluate("window.ST_=1;LP(performance.now())")
        W=json.loads(pg.evaluate("EV(`JSON.stringify([...L.w1.map((w,i)=>[w.t,w.x,w.X??w.x,w.y||0]),...L.fo.map(f=>['fondue',f.x,f.x,0])])`)"))
        for t9,x,X,y in W:
            if t9 in vid or t9 in('stp','stn','mle','uz','tyc','med','fst','kap'):continue
            vid.add(t9)
            for nm,js,kx in(('L',f'P.x={x}-3.2',1),('P',f'P.x={X}+3.2',-1),('S',f'P.x={(x+X)/2};P.y+=5',0)):
                pg.evaluate("([js,kx])=>EV(`(()=>{novy();ST='hra';P.la=null;P.gl=0;P.vx=P.vy=0;${js.replace('P.y+=5','')};const s=L.so.filter(s=>s.g&&s.x<P.x&&s.X>P.x)[0];P.y=(s?s.Y:0)+RY+.05;${js.includes('P.y+=5')?'P.y+=4.5':''};K.x=${kx};K.y=K.j=K.p=0;for(let q=0;q<100;q++){T+=1/120;P.im=.1;krok(1/120)}P.im=0;K.x=0;cam.x=P.x;cam.y=Math.max(2.35,P.y+.75)})()`)",[js,kx]);pg.evaluate("LP(performance.now())");pg.wait_for_timeout(50)
                f=f'/tmp/w9/s{len(F):02d}.png';pg.screenshot(path=f,clip={'x':230,'y':90,'width':400,'height':250});subprocess.run(['convert',f,'-fill','white','-undercolor','#000a','-pointsize','20','-annotate','+6+22',f'{l+1} {t9} {nm}',f]);F.append(f)
    print(len(F),er[:2]);subprocess.run(['montage']+F+['-tile','6x','-geometry','330x+2+2','/tmp/w9/strkac.png']);b.close()
