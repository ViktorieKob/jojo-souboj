# Triky: SIZE obrázky | hra botem jako prst (chvění, pomalejší i rychlejší). python3 triky.py 0 [en]
import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=len(sys.argv)>2;vw,vh=[(393,760),(320,568)][sz]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,trStart,trTah,trKresli,trCas,trU,settings,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},ptr(v){ptr=v},get TR(){return TR},get sv(){return sv},get TRY(){return TRY}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'tk{sz}.html','w',encoding='utf8').write(t);I=[]
BOT="""([i,rych,chv,max,mode])=>{J.trStart(i,1);let t=0,cek=0,kk=-1;while(t<max&&J.TR&&!J.TR.kon){const R=J.TR,K=R.K;J.T(.016);t+=.016;
 if(mode==='nah'){const a=window.na=(window.na||0)+(Math.random()-.5)*1.6;J.ptr({});J.trTah(Math.cos(a)*rych*.016*J.trU().u/1.35,Math.sin(a)*rych*.016*J.trU().u/1.35)}
 else{if(kk!==R.t0){kk=R.t0;cek=.25+Math.random()*.4}cek-=.016;if(cek<0&&!K.drz&&!(R.pau>0)){const s=Math.min(.98,R.s),a=K.p(s),b=K.p(s+.02),m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,an=Math.atan2(-(b[1]-a[1]),b[0]-a[0])+(Math.random()-.5)*chv,v=rych*.016*J.trU().u/1.35;J.ptr({});J.trTah(Math.cos(an)*v,Math.sin(an)*v)}else J.ptr(null)}
 J.trCas(.016)}J.ptr(null);const R=J.TR;return[J.TRY[i].id,!!R.kon,R.chyb,+t.toFixed(1),+R.sp.toFixed(2),R.kolo,R.hot]}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}tk{sz}.html');pg.wait_for_timeout(400)
    print(er)
    if en:pg.evaluate("J.sv.lang='en'")
    def sn():
        x=D+'tk_.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    sn();pg.evaluate("window.ST=1");pg.wait_for_timeout(80)
    kr="n=>{for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();J.trKresli(.016)}}"
    for i,cs in((0,(40,90)),(1,(60,95)),(2,(110,190)),(3,(90,130,165)),(4,(140,200,250))):
        pg.evaluate("i=>J.trStart(i)",i);z=0
        for n in cs:pg.evaluate(kr,n-z);z=n;sn()
    pg.evaluate("J.trStart(3,1)");pg.evaluate(kr,110);sn()
    pg.evaluate("J.go('tri')");pg.wait_for_timeout(100);sn()
    for i in range(6):
        for r,c in((170,.5),(300,1.1)):print(pg.evaluate(BOT,[i,r,c,90,'']))
        print('  NAHODA',[(lambda q:(q[1],q[2]))(pg.evaluate(BOT,[i,250,0,60,'nah'])) for _ in range(4)])
    # člověk, který kreslí kolo svojí velikostí a tempem
    for R,tm in((45,.9),(80,1.1),(120,1.5)):print('kolo prstem',R,tm,pg.evaluate('''([R,tm])=>{J.trStart(3,1);let t=0,u=0;while(t<60&&!J.TR.kon){const Q=J.TR,K=Q.K;J.T(.016);t+=.016;let x=0,y=0;if(!(Q.pau>0)&&Q.t0){if(K.kruh){const a=.9-u;x=Math.cos(a-1.57+1.0)*R*6.283/tm*.016;y=-Math.sin(-a+1.57-1.0)*0+Math.sin(a-1.57+1.0)*R*6.283/tm*.016;const h=1.07+u;x=Math.cos(h)*R*6.283/tm*.016;y=-Math.sin(h)*R*6.283/tm*.016;u+=6.283/tm*.016}else{u=0;const s=Math.min(.98,Q.s),a=K.p(s),b=K.p(s+.02),m=Math.hypot(b[0]-a[0],b[1]-a[1]);x=(b[0]-a[0])/m*7;y=-(b[1]-a[1])/m*7}J.ptr({});J.trTah(x,y)}J.trCas(.016)}J.ptr(null);return[J.TR.kon,J.TR.chyb,t]}''',[R,tm]))
    pg.wait_for_timeout(100);sn();pg.evaluate("J.go('menu');J.settings()");pg.wait_for_timeout(100);sn();print('chyby',er);w,h=I[0].size;n=8;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width*2//7,o.height*2//7)).save(D+f'tk{sz}.png');I[7].save(D+'big.png');b.close()
