# rozbalování: každý balíček a bedýnka projde od klepnutí až po kartu „Tohle máš“, na šířku i na výšku, a obsah sedí. python3 balicky.py [snimek.png] [s|v] [balíček,balíček] (části se dají pustit souběžně)
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
HT='/home/claude/jt/bal%s.html'%'_'.join(sys.argv[2:])
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open(HT,'w').write(t);ch=0;I=[];R=(sys.argv[2:]+['sv'])[0];BA=(sys.argv[3] if len(sys.argv)>3 else 'platno,stribro,zlato,tajna,velka,krabicka,secret').split(',');SN='/tmp/w9/b_%s_%s.png'%(R,BA[0])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for w,h in[q for z,q in(('s',(760,360)),('v',(390,760))) if z in R]:
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+HT);pg.wait_for_timeout(1300)
        E=lambda s:pg.evaluate("s=>J.G(s)",s)
        E("sv.t={l:1};sv.coins=99999;ST_=1");krok=lambda n:E(f"for(let i=0;i<{n};i++){{T+=1/60;g.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);g.globalAlpha=1;g.fillStyle='#0a0709';g.fillRect(0,0,W,H);drawOpen(1/60)}}")
        for k in BA:
            E(f"sv.pk['{k}']=1;openPack('{k}');"+("O.best=5;O.L[0]={t:'y',id:Y.find(y=>y.r===5).id};" if k=='secret' else ''));krok(2);n=E("O.L.length");E("tapOpen()")
            f=k in('zlato','secret','tajna')
            for i in range(40):
                krok(5)
                if f and i in(8,14):pg.screenshot(path=SN);I.append(Image.open(SN).convert('RGB'))
                if E("O.ph")=='item':break
            prvni=E("O.ph");
            if f:
                for m in(5,20,60):krok(m);pg.screenshot(path=SN);I.append(Image.open(SN).convert('RGB'))
            for i in range(n):
                krok(50);v=E("O.ph==='item'?O.i:-1");ch+=v!=i;E("tapOpen()")
            r=E("[O.ph,O.L.length,!!document.querySelector('#card').textContent.trim()]");d=prvni=='item' and r[0]=='end' and r[2];ch+=not d;print('ok   ' if d else 'CHYBA',w,k,n,'věcí',r);E("O=null")
        print(er[:2]);ch+=len(er);pg.close()
    b.close()
if len(sys.argv)>1:
    A=[m for m in I if m.width>m.height];B=[m for m in I if m.width<m.height];o=Image.new('RGB',(2290,1600))
    for k,m in enumerate(A[:15]):o.paste(m.resize((456,216)),(k%5*458,k//5*218))
    for k,m in enumerate(B[:11]):o.paste(m.resize((206,401)),(k*208,660))
    o.save(sys.argv[1])
print('CHYB',ch)
