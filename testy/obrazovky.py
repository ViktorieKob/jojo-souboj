# obrazovky na šířku; python3 ob.py ŠxV [které,...]
from playwright.sync_api import sync_playwright
import subprocess,sys
w,h=map(int,sys.argv[1].split('x'));CO=sys.argv[2].split(',') if len(sys.argv)>2 else None
A=[('menu',"J.go('menu')"),('svs',"J.go('svs')"),('sb0',"J.sb(0,0)"),('sb1',"J.sb(1,1)"),('shop',"J.sho()"),('det',"J.det()"),('vys',"J.go('vys');J.vk()"),('vysp',"J.vysp()"),('set',"J.set()"),
('hra',"J.go('sk')"),('hra2',"J.hr(41)"),('hra3',"J.hr(98)"),('hra4',"J.hr(134)"),("houp","J.houp()"),("hra5","J.hr(26)"),("hra6","J.hr(211)"),("hra7","J.hr(256)"),("hra8","J.hr(86)"),('kon',"J.kon()")]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST)return;requestAnimationFrame(loop);const dt=window.DT||Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","""window.J={go,vk(){vT='y';vY=sv.eq;vS=sv.es;vUI()},get sv(){return sv},SK_,BY,SBY,sb(z,i){sbZ=z;sbI=i;go('sb')},sho(){shopAll=true;tab='y';go('shop')},det(){tab='y';shopAll=false;sel='donut';go('shop');detail('y','donut');shopView()},vysp(){vT='s';go('vys')},set(){go('menu');settings()},loop,
hr(x){go('sk');const s=SK_().t;s.na(x);s.P.y=x===41?3.2:s.P.y;s.cam.x=x+1.7;for(let i=0;i<14;i++)s.krok(1/120)},houp(){J.sv.es="hulka";go("sk");const s=SK_().t;s.na(43);s.P.y=3;s.K.p=s.K.pt=1;for(let i=0;i<40;i++)s.krok(1/120);s.cam.x=45},kon(){go('sk');skKonec({bo:66,vse:66,zl:3,pad:0,cas:92,co:1});}};let lt=0;function loop(t)""",1);open('/home/claude/jt/ob.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ob.html');pg.wait_for_timeout(1200);print(er[:3]);pg.evaluate("J.go")
    pg.evaluate("Object.assign(J.sv,{coins:4200,sk:{po:{mra:1,vos:1},pn:{mra:4},tr:{dort:1},l:{1:[40,1,3,95]}}});for(const k of['donut','makronka','pralinka','lizatko'])J.sv.own[k]=1;J.sv.str.vata=J.sv.str.lekorice=J.sv.str.hulka=1;J.sv.eq='donut';J.sv.es='vata'");F=[]
    for n,c in A:
        if CO and n not in CO:continue
        try:pg.evaluate(c)
        except Exception as e:print(n,str(e)[:500]);continue
        pg.wait_for_timeout(1500 if n in('shop','det','vys','vysp') else 500);f=f'/tmp/w9/s_{n}.png';pg.screenshot(path=f);F.append(f)
        if h>w:subprocess.run(['mogrify','-rotate','270',f])
    print(er[:4]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/s.png']);b.close()
