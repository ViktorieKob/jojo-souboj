# obrazovky na šířku; python3 ob.py ŠxV [které,...]
from playwright.sync_api import sync_playwright
import subprocess,sys
w,h=map(int,sys.argv[1].split('x'));CO=sys.argv[2].split(',') if len(sys.argv)>2 else None
A=[('menu',"J.go('menu')"),('sb0',"J.sb(0,3)"),('sb1',"J.sb(1,1)"),('shop',"J.sho()"),('det',"J.det()"),('vys',"J.go('vys');J.vk()"),('vysp',"J.vysp()"),('set',"J.set()"),
('hra',"J.hr(0,1)"),('l1',"J.hr(0,26)"),('l2',"J.houp()"),('l3',"J.hr(2,10)"),('l4',"J.hr(3,9)"),('l5',"J.hr(4,17)"),('l6',"J.hr(5,72)"),('l7',"J.hr(6,38)"),('l8',"J.hr(7,13)"),('l9',"J.hr(8,25)"),('bos',"J.bos()"),('ma0',"J.go('svs')"),('ma1',"J.go('svs');mSvet(1)"),('u1',"J.uv(0,1,1.2)"),('u2',"J.uv(1,0,1.6)"),('u5',"J.uv(4,0,3)"),('u7',"J.uv(6,0,2)"),('u10',"J.uv(9,1,5)"),('v1',"J.uv2(0)"),('v7',"J.uv2(6)"),('v10',"J.uv2(9)"),('b1',"J.sv.eq='start';J.hr(0,26)"),('b2',"J.sv.eq='zrtunel';J.sv.own.zrtunel=1;J.hr(6,38)"),('b3',"J.sv.eq='makronka';J.hr(5,72)"),('b4',"J.sv.eq='pralinka';J.hr(9,52)"),('pro',"J.pr()"),('sam',"J.sam()"),('zk0',"J.zk(0)"),('zk1',"J.zk(3)"),('zk2',"J.zk(7)"),('kon',"J.kon(1)"),('konc',"J.kon(9)")]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST)return;requestAnimationFrame(loop);const dt=window.DT||Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","""window.J={go,vk(){vT='y';vY=sv.eq;vS=sv.es;vUI()},get sv(){return sv},SK_,BY,SBY,sb(z,i){sbZ=z;sbI=i;go('sb')},sho(){shopAll=true;tab='y';go('shop')},det(){tab='y';shopAll=false;sel='donut';go('shop');detail('y','donut');shopView()},vysp(){vT='s';go('vys')},set(){go('menu');settings()},loop,
hr(l,x){sv.t={...sv.t,l:1};J.L(l);const s=SK_().t;s.na(x);const f=SK_().L.so.filter(q=>q.x<x&&q.X>x&&!q.w).sort((a,b)=>b.Y-a.Y)[0];if(f)s.P.y=f.Y+.55;s.cam.x=x+1.7;for(let i=0;i<14;i++)s.krok(1/120)},L(l){skL=l;skPr=1;go('sk')},uv(l,w,n){sv.t={l:1};skL=l;go('sk');SK_().uvPin(w);for(let i=0;i<n*60;i++)SK_().krok(1/60)},uv2(l){sv.t={l:1};skL=l;go('sk');document.querySelector('[data-np=v]').click()},pr(){J.L(6);skProhra({pr:'vos',pc:46})},sam(){skZ=null;go('lab');zkSama(1)},houp(){J.sv.es="hulka";sv.t={l:1};J.L(1);const s=SK_().t;s.na(35);s.P.y=3.4;s.K.p=s.K.pt=1;for(let i=0;i<40;i++)s.krok(1/120);s.cam.x=37},
bos(){J.hr(9,66);const s=SK_().t;for(let i=0;i<3000&&SK_().B.st!=='uviz';i++){if(SK_().B.st==='mir')s.K.x=-1;s.krok(1/120)}s.K.x=0;for(let i=0;i<60;i++)s.krok(1/120);s.K.p=s.K.pt=1;s.K.x=-1;for(let i=0;i<70;i++)s.krok(1/120)},
zk(q){if(!q)go('lab');const s=SK_().t;for(let i=0;i<q*120;i++){T+=1/120;s.krok(1/120)}},
kon(i){J.L(i);const o=skS();if(i===9)for(let k=1;k<10;k++)o.l[k]=[20,3,0,40];skKonec({i,bo:30,vse:36,zl:3,pad:0,cas:92,co:1});}};let lt=0;function loop(t)""",1);open('/home/claude/jt/ob.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ob.html');pg.wait_for_timeout(1200);print(er[:3]);pg.evaluate("J.go")
    pg.evaluate("Object.assign(J.sv,{coins:4200,sk:{v:2,po:{mra:1,vos:1,bos:1},pn:{mra:4},tr:{},l:{1:[40,1,3,45],2:[30,3,1,62]}}});for(const k of['donut','makronka','pralinka','lizatko'])J.sv.own[k]=1;J.sv.str.vata=J.sv.str.lekorice=J.sv.str.hulka=1;J.sv.eq='donut';J.sv.es='vata'");F=[]
    for n,c in A:
        if CO and n not in CO:continue
        try:pg.evaluate(c)
        except Exception as e:print(n,str(e)[:500]);continue
        pg.wait_for_timeout(1500 if n in('shop','det','vys','vysp') else 500);f=f'/tmp/w9/s_{n}.png';pg.screenshot(path=f);F.append(f)
        if h>w:subprocess.run(['mogrify','-rotate','270',f])
    print(er[:4]);subprocess.run(['montage']+F+['-tile','3x','-geometry','640x+4+4','/tmp/w9/s.png']);b.close()
