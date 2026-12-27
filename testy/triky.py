# Levely s postavou: python3 triky.py SIZE cs|en OD DO [jen]  (jen = bez obrázků) hra botem jako člověk + náhodné mávání
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=len(sys.argv)>2 and sys.argv[2]=='en';vw,vh=[(393,760),(320,568)][sz]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,trStart,trAuto,trRada,trKresli,trCas,trU,trSpec,trZam,trHodu,setLang,settings,ddVyber,BY,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},ptr(v){ptr=v},vyb(dt){drawVyb(dt)},get TR(){return TR},get sv(){return sv},TLV,SBY};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'tk{sz}.html','w',encoding='utf8').write(t);I=[]
# člověk: jeho prst sleduje radu, ale chvěje se, reaguje pozdě a nůžky hlídá jen podle šikovnosti (sik). Zamotané máchá.
BOT="""([i,rych,chv,sik,max])=>{J.trStart(i,1);const R=J.TR,Q={};R.y0=130;R.y1=560;let t=0,cek=.4,m='',nev=0;while(t<max&&!R.kon){J.T(.016);t+=.016;cek-=.016;const k=R.uz+R.si+(R.zam>0);if(k!==m){m=k;cek=R.uz==='N'?0:.12+Math.random()*.3;nev=Math.random()>sik}
 let f=null;if(R.zam>0){if(cek<0)f=[R.yw[0]+(Math.floor(t/.18)%2?20:-20),20]}else if(cek<0){if(R.uz==='F')f=[R.S[R.si].x+(window.fx=(window.fx||24)*.0+24-(R.th*16+R.vth*7)*sik+(Math.random()-.5)*chv),100];else f=J.trAuto(.016,Q,rych,chv,nev)}
 const u=J.trU();R.fs=f&&{x:u.X+f[0]*u.u,y:u.Y-f[1]*u.u};J.trCas(.016)}return[!!R.kon&&R.S.every(s=>s.G.every(e=>e.d||e.z)),R.hod,R.rez,R.zmo,+t.toFixed(0)]}"""
NAH="""([i,max])=>{J.trStart(i,1);const R=J.TR;R.y0=130;R.y1=560;let t=0,x=200,y=350,a=0,b=0;while(t<max&&!R.kon){J.T(.016);t+=.016;a=a*.9+(Math.random()-.5)*14;b=b*.9+(Math.random()-.5)*14;x=Math.max(10,Math.min(383,x+a));y=Math.max(130,Math.min(560,y+b));R.fs={x,y};J.trCas(.016)}return R.S.every(s=>s.G.every(e=>e.d||e.z))}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}tk{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en');J.go('menu')");pg.wait_for_timeout(200)
    print(er)
    def sn():
        x=D+'tk_.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    w2=len(sys.argv)>3 and int(sys.argv[3])>=10;jen='jen' in sys.argv or 'rada' in sys.argv
    sn();pg.evaluate("J.go('tri')");pg.wait_for_timeout(100);sn();pg.evaluate("window.ST=1;J.sv.t.l=1");pg.wait_for_timeout(80)
    kr="n=>{for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();J.trKresli(.016)}}"
    for i,cs in((x for x in((0,(60,150)),(1,(150,)),(3,(150,)),(5,(140,165)),(7,(100,)),(9,(0,)),(10,(175,230,300)),(12,(230,262)),(15,(240,280,330))) if not jen and (not w2 or x[0]>9))):
        pg.evaluate("i=>{J.trStart(i,1);J.TR.demo=!!J.TLV[i].nov}",i);z=0
        for n in cs:pg.evaluate(kr,n-z+3);z=n;sn()
    # rada po roztočení: každý druh trikového světla v ostré hře
    if 'rada' in sys.argv:
        I.clear()
        for i,uz in((0,'R'),(0,'D'),(1,'D'),(3,'D'),(10,'D'),(10,'T'),(12,'T'),(15,'F')):
            pg.evaluate("([i,u])=>{J.trStart(i,1);const R=J.TR;R.msgT=0;R.uz=u;R.sp=R.sp1;R.hod=u==='R'?0:1;R.ya=u==='T'||u==='F'?.1:1.42}",[i,uz]);pg.evaluate(kr,65 if uz!='F' else 45);sn()
    # zamotání a trik yoya (světelná kresba)
    pg.evaluate("J.trStart(5,1);J.TR.uz='D';J.TR.sp=6;J.TR.hod=1;J.trZam()");pg.evaluate(kr,12);sn()
    for r in([] if w2 or jen else range(5)):
        pg.evaluate("r=>{const y=Object.values(J.BY).find(q=>q.r===r&&q.ab!=='promena');J.sv.eq=y.id;J.trStart(8,1);const R=J.TR;R.uz='D';R.sp=R.sp1;R.hod=1;R.nab=99;R.S[0].N=[];J.trCas(.001);J.trSpec()}",r);pg.evaluate(kr,[50,66,78,95,118][r]);sn()
    pg.evaluate("J.sv.eq='start'")
    # chůze mezi světly
    pg.evaluate("J.trStart(8,1);J.TR.S[0].G.forEach(e=>e.d=1);J.TR.uz='W';J.TR.si=1;J.TR.x0=0;J.TR.W=0;J.TR.toc=1;J.TR.sp=5");pg.evaluate(kr,45);sn()
    pg.evaluate("for(const k of Object.keys(J.BY).slice(3,40))J.sv.own[k]=1;for(const k of Object.keys(J.SBY).slice(0,20))J.sv.str[k]=1;J.trStart(8);J.cls();J.vyb(.016)");pg.wait_for_timeout(80);sn()
    pg.evaluate("J.sv.eq='start'")
    for i in(0,1,3,5,10,12,15):print('ukázka',i+1,pg.evaluate("i=>{J.trStart(i,1);J.TR.demo=true;J.TR.dT=.3;let t=0,m=0;while(J.TR.demo&&t<25){J.T(.016);t+=.016;J.trCas(.016);if(J.TR.demo)m=J.TR.mam}return[+t.toFixed(1),m]}",i))
    for i in range(int(sys.argv[3]) if len(sys.argv)>3 else 0,int(sys.argv[4]) if len(sys.argv)>4 else 20):
        f=lambda q:(lambda A:f"{sum(a[0] for a in A)}/6 roz {sum(a[1] for a in A)/6:.1f} říz {sum(a[2] for a in A)/6:.1f} zam {sum(a[3] for a in A)/6:.1f} {sum(a[4] for a in A)/6:.0f}s")([pg.evaluate(BOT,[i,*q,150]) for _ in range(6)])
        print(i+1,'novacek',f((.65,3.5,.75)),'| bezny',f((1,1.5,.97)),'| NAHODA',sum(pg.evaluate(NAH,[i,90]) for _ in range(6)),'/6')
    pg.wait_for_timeout(1500);pg.evaluate(BOT,[2,1,.5,1,90]);pg.wait_for_timeout(1500);sn();print('chyby',er);w,h=I[0].size;n=7;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width*2//6,o.height*2//6)).save(D+f'tk{sz}.png');b.close()
