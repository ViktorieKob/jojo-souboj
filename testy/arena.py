# Aréna: python3 arena.py SIZE cs|en [jen] [OD DO]. Obrázky + hra botem jako člověk (reakce se zpožděním) + náhodné mávání
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=sys.argv[2]=='en';jen='jen' in sys.argv;vw,vh=[(393,760),(320,568)][sz];a=[int(x) for x in sys.argv[3:] if x.isdigit()] or [0,5]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,azStart,azKrok,azKresli,azSpec,azPruraz,azVl,azTyp,azNep,azKry,ddVyber,settings,setLang,BY,SBY,AZL,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},vyb(d){drawVyb(d)},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'ar{sz}.html','w',encoding='utf8').write(t);I=[]
BOT="""([i,rk,um,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,c=0,cil=null;while(t<max&&!A.k){J.T(.016);t+=.016;c-=.016;if(c<=0){c=rk*(.6+Math.random()*.8);const V=A.V;let fx=0,fy=0;const z=A.E.filter(e=>!(e.z>0));for(const e of[...z,...A.S.map(s=>({x:s.x+s.vx*.25,y:s.y+s.vy*.25,r:5}))]){const dx=A.x-e.x,dy=A.y-e.y,l=Math.hypot(dx,dy)||1,d=l-(e.r||5)-V.R;if(d<95){const w=(95-d)/95*2.6*um;fx+=dx/l*w;fy+=dy/l*w}}
 const u=A.L.uk[A.uk][0],Q=u==='v'?A.P:u==='b'?A.E.filter(e=>e.t==='boss'):u==='z'&&z.length&&z.some(e=>Math.hypot(e.x-A.x,e.y-A.y)>V.L)?z:A.K;let b=null,m=1e9;for(const q of Q){const d=Math.hypot(q.x-A.x,q.y-A.y);if(d<m){m=d;b=q}}
 if(b&&(u==='v'||u==='b'||u==='z'&&b.st)&&m<150&&A.pn>0&&Math.random()<um){J.azPruraz(b.x-A.x,b.y-A.y)}else if(b){const k=Q!==A.K&&u!=='v'&&m<V.L*.7?-.4:1;fx+=(b.x-A.x)/m*k;fy+=(b.y-A.y)/m*k}
 const near=z.filter(e=>Math.hypot(e.x-A.x,e.y-A.y)<e.r+V.R+16).length;if(near&&A.pn>0&&Math.random()<um*.5){const l=Math.hypot(fx,fy)||1;J.azPruraz(fx/l,fy/l)}
 fx+=(450-A.x)/900;fy+=(625-A.y)/1200;const l=Math.hypot(fx,fy)||1;cil=[A.x+fx/l*90,A.y+fy/l*90];if(A.nab>=V.nb&&z.length>1)J.azSpec()}A.cil=cil;J.azKrok(.016)}return[A.kw?1:0,A.hit,A.km,t|0,A.sk]}"""
NAH="""([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,a=0;while(t<max&&!A.k){J.T(.016);t+=.016;a+=(Math.random()-.5)*.6;A.cil=[A.x+Math.cos(a)*90,A.y+Math.sin(a)*90];if(Math.random()<.01)J.azPruraz(Math.cos(a),Math.sin(a));J.azKrok(.016)}return A.kw?1:0}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}ar{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en');J.go('menu')");pg.wait_for_timeout(200)
    print(er)
    def sn():
        x=D+f'ar_{sz}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    if not jen:sn();pg.evaluate("J.go('tri')");pg.wait_for_timeout(100);sn()
    pg.evaluate("window.ST=1;J.sv.t.l=1");pg.wait_for_timeout(80)
    kr="n=>{for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();J.azKresli(.016)}}"
    if not jen:
        # záběry: rozestavěná scéna, útok každým druhem provázku, průraz, speciály, boss
        for i,(yy,ss,co) in enumerate([('start','bavlna',''),('reflektor','lanko',''),('kobra','polarni',''),('tygr','skokan','dash'),('meteorit','kotva','spec'),('kraken','duha','spec'),('casovir','vlasec','boss')]):
            r=pg.evaluate("""([i,y,s,co])=>{J.sv.eq=y;J.sv.es=s;J.azStart(co==='boss'?4:Math.min(4,i),1);const A=J.AZ;A.msg='';A.x=450;A.y=600;A.cam=[450,600];A.E=[];const N=co==='boss'?['nz','rk']:['rk','nz','bo','o','jz'];N.forEach((n,j)=>{const a=j*1.25+.5;J.azNep(n,450+Math.cos(a)*(100+j*9),600+Math.sin(a)*(100+j*9))});if(co==='boss'){A.uk=1;J.azNep('boss',560,470)}for(const e of A.E)e.z=0;A.zi=9;A.cd=.1;if(co==='dash')J.azPruraz(1,.5);if(co==='spec'){A.nab=99;J.azSpec()}return[A.V.typ,A.V.ab]}""",[i,yy,ss,co]);pg.evaluate(kr,9 if co in('','boss') else 10 if co=='dash' else 14);sn();print(yy,ss,r)
        pg.evaluate("for(const k of Object.keys(J.BY).slice(3,60))J.sv.own[k]=1;for(const k of Object.keys(J.SBY).slice(0,30))J.sv.str[k]=1;J.sv.eq='start';J.sv.es='bavlna';J.azStart(3);J.cls();J.vyb(.016)");pg.wait_for_timeout(80);sn()
    pg.evaluate("J.sv.eq='start';J.sv.es='bavlna'")
    for i in range(*a[:2]):
        f=lambda q:(lambda A:f"{sum(x[0] for x in A)}/10 zásahů {sum(x[1] for x in A)/10:.1f} kombo {sum(x[2] for x in A)/10:.0f} {sum(x[3] for x in A)/10:.0f}s")([pg.evaluate(BOT,[i,*q,150]) for _ in range(10)])
        print(i+1,'novacek',f((.42,.55)),'| bezny',f((.2,.9)),'| NAHODA',sum(pg.evaluate(NAH,[i,120]) for _ in range(10)),'/10')
    if not jen:pg.evaluate(BOT,[0,.2,.9,90]);pg.wait_for_timeout(1500);sn()
    print('chyby',er)
    if I:
        w,h=I[0].size;n=5;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
        for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
        o.resize((o.width//2,o.height//2)).save(D+f'ar{sz}.png')
    b.close()
