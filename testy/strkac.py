# python3 strkac.py [svět 1 až 12]: do každé věci ve světě narazit zleva, zprava a spadnout na ni; snímky do /tmp/w9/strkac{SV+1}.png, prohlédnout očima
import subprocess,json,sys
SV=int(sys.argv[1])-1 if len(sys.argv)>1 else 0
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","window.LP=loop;if(!window.ST_)requestAnimationFrame(loop);const dt=window.ST_?0.0001:Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop,SK_,EV:s=>eval(s)};let lt=0;function loop(t)");open(f'/home/claude/jt/strk{SV}.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file:///home/claude/jt/strk{SV}.html');pg.wait_for_timeout(900);F=[];vid=set()
    for l in range(SV*10,SV*10+10):
        pg.evaluate("s=>{window.ST_=0;J.EV(s)}","sv.t={l:1};for(let i=1;i<=119;i++)skS().l[i]=[1,1,1,1];skL=%d;skPr=1;skZ=null;go('sk')"%l);pg.wait_for_timeout(350);pg.evaluate("window.ST_=1;LP(performance.now())")
        W=json.loads(pg.evaluate("""EV(`(()=>{const O=[];for(const p of ['w1','m2','tk','zr','wm','wq','wz','w9','w8','w7','w6','w5','w4','w3','ku','ka','ry','ls','pd','dy','va','vt','dn','mr','vo','me','ob','ze','fo'])for(const o of L[p]||[]){if(Array.isArray(o)||typeof(o.x??o.X)!=='number')continue;O.push([p+'.'+(typeof o.t==='string'?o.t:typeof o.k==='string'?o.k:''),o.x??o.X,typeof o.X==='number'&&o.X>o.x?o.X:o.x??o.X,0])}return JSON.stringify(O)})()`)"""))
        for t9,x,X,y in W:
            if t9 in vid or t9 in('w1.stp','w1.stn','w1.mle','w1.uz','w1.tyc','w1.med','w1.fst','w1.kap'):continue
            vid.add(t9)
            for nm,js,kx in(('L',f'P.x={x}-3.2',1),('S',f'P.x={(x+X)/2};P.y+=5',0)):
                pg.evaluate("([js,kx])=>EV(`(()=>{novy();ST='hra';P.la=null;P.gl=0;P.vx=P.vy=0;${js.replace('P.y+=5','')};const s=L.so.filter(s=>s.g&&s.x<P.x&&s.X>P.x)[0];P.y=(s?s.Y:0)+RY+.05;${js.includes('P.y+=5')?'P.y+=4.5':''};K.x=${kx};K.y=K.j=K.p=0;for(let q=0;q<100;q++){T+=1/120;Q.zi=99;P.im=.1;krok(1/120)}P.im=0;P.mr=0;K.x=0;cam.x=P.x;cam.y=Math.max(2.35,P.y+.75)})()`)",[js,kx]);pg.evaluate("LP(performance.now())");pg.wait_for_timeout(50)
                f=f'/tmp/w9/s{SV}_{len(F):03d}.png';pg.screenshot(path=f,clip={'x':230,'y':90,'width':400,'height':250});subprocess.run(['convert',f,'-fill','white','-undercolor','#000a','-pointsize','20','-annotate','+6+22',f'{l+1} {t9} {nm}',f]);F.append(f)
    print(len(F),er[:2]);subprocess.run(['montage']+F+['-tile','8x','-geometry','250x+2+2',f'/tmp/w9/strkac{SV+1}.png']);b.close()
