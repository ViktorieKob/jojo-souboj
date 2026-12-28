# každý speciál se opravdu projeví: spustí ho u nepřátel a vypíše, co udělal
from playwright.sync_api import sync_playwright
import subprocess
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,loop};let lt=0;function loop(t)");open('/home/claude/jt/sp.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/sp.html');pg.wait_for_timeout(900);pg.evaluate("window.ST_=1;J.go('menu')");F=[]
    for a in pg.evaluate("EV('Object.keys(SPT)')"):
        r=pg.evaluate("""a=>EV(`(()=>{ST='nic';sv.t={...sv.t,l:1};skL=0;skPr=1;go('sk');na(123);P.y=RY;for(const m of L.mr)m.X=m.x;cam.x=126;const y=cur(),o=y.ab;y.ab='${a}';for(let i=0;i<60;i++){T+=1/120;krok(1/120)}for(const m of L.mr)m.X=m.x;Q.nb=99;K.st=1;const s0=P.st,k0=Q.pad;const n=()=>[...L.mr,...L.vo,...L.st].filter(o=>o.pr).length,A=[];let hit=0;
          for(let i=0;i<30;i++){T+=1/120;krok(1/120)}kresli(.016);window.SN=1;
          return JSON.stringify({trva:Q.sp,narazy:Q.zi+P.st-3-s0,srazeno:n(),strel:Q.sr.length,zach:Q.zach})})()`)""",a);f=f'/tmp/w9/z{len(F)}.png';pg.screenshot(path=f);F.append(f)
        d=pg.evaluate("""a=>EV(`(()=>{const y=cur();let bod=0;K.x=1;for(let i=0;i<150&&!P.mr;i++){T+=1/120;krok(1/120)}K.x=0;const r='po 1,3 s: srazeno '+[...L.mr,...L.vo,...L.st].filter(o=>o.pr).length+', padu '+Q.pad;y.ab='stit';return r})()`)""",a);print(a.ljust(8),r,d)
    print(er[:3]);subprocess.run(['montage']+F+['-crop','560x300+190+60','+repage','-tile','6x','-geometry','330x+3+3','/tmp/w9/z.png']);b.close()
