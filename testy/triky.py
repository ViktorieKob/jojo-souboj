# Levely s postavou: python3 triky.py SIZE cs|en OD DO [jen]  (jen = bez obrázků) hra botem jako člověk + náhodné mávání
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=len(sys.argv)>2 and sys.argv[2]=='en';vw,vh=[(393,760),(320,568)][sz]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,trStart,trTah,trKresli,trCas,trU,trSpec,trZam,trHodu,setLang,settings,ddVyber,BY,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},ptr(v){ptr=v},vyb(dt){drawVyb(dt)},get TR(){return TR},get sv(){return sv},TLV,SBY};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'tk{sz}.html','w',encoding='utf8').write(t);I=[]
# člověk: roztáčí švihy, pak podle zbylých krystalů volí trik; táhne nepřesně a se zpožděním, nůžky hlídá podle šikovnosti (sik)
BOT="""([i,rych,chv,sik,max])=>{J.trStart(i,1);let t=0,cek=.4,min='',plan=1;while(t<max&&J.TR&&!J.TR.kon){const R=J.TR,S=R.S[R.si],E=R.E,u=J.trU().u;J.T(.016);t+=.016;cek-=.016;
 const Z=S.G.filter(e=>!e.d&&!e.z&&!e.sp&&!e.fp).map(e=>[e.x-S.x,e.y]),sp=S.G.some(e=>!e.d&&e.sp),tk=S.T||(S.T=(J.TLV[i].s[R.si])),FP=S.G.some(e=>!e.d&&e.fp),HJ=/[HJ]/.test(tk)&&S.G.some(e=>!e.d&&!e.z&&e.y>69&&e.y<107&&e.x-S.x>-19&&e.x-S.x<25&&!e.fp),K=/K/.test(tk)&&Z.some(z=>z[1]>110||z[0]<12),V=/V/.test(tk)&&Z.some(z=>z[1]>15&&z[0]>40),P=Z.some(z=>z[1]<10),go=(x,y,k=1)=>{const a=Math.atan2(y,x)+(Math.random()-.5)*chv,v=rych*k*.016*u/1.3;J.ptr({});J.trTah(Math.cos(a)*v,Math.sin(a)*v,.016)};
 const st=R.uz+(E?E.t:'')+R.si+(R.zam>0?'z':'');if(st!==min){min=st;cek=R.uz==='N'||E?0:.1+Math.random()*.25;plan=Math.random()<sik}
 if(R.uz==='W'||cek>0||R.tr9){J.ptr(null);J.trCas(.016);continue}
 if(R.uz==='R'||R.uz==='N'||E&&E.hod){const f=t%.42;if(f<.24)go(0,1,1.25);else J.ptr(null)}
 else if(R.zam>0)go(Math.floor(t/.18)%2?1:-1,0)
 else if(E&&E.auto)J.ptr(null)
 else if(R.uz==='F')go(R.th+R.vth*.5>0?-1:1,0,Math.min(.5,Math.abs(R.th+R.vth*.5)*sik))
 else if(R.uz==='T'){const q=S.G.filter(e=>!e.d&&!e.z&&!e.fp&&e.y>69&&e.y<107&&Math.abs(e.x-S.x-3)<22),N=S.N[0],bl=N&&plan&&N.y<92&&N.vy<0;if(!q.length&&FP){if(R.hy<=0||R.hy>14)go(0,-1);else J.ptr(null)}else if(!q.length||bl&&!R.hy)go(0,1);else{const d=q[0].x-R.yw[0];if(Math.abs(d)>3)go(Math.sign(d),0,.6);else if(q[0].y>90&&R.hy<=0)go(0,-1);else J.ptr(null)}}
 else if(E){if(E.nav||!K&&R.s>.24)J.ptr(null);else{const s=Math.min(.97,R.s),a=E.p(s),b=E.p(s+.02);go(b[0]-a[0],-(b[1]-a[1]))}}
 else{const N=S.N[0];let ok=1;if(N&&plan){ok=N.a?1:N.b===40?N.y>70||P&&V===false&&N.y>70:N.b===22?N.y>146&&N.vy>0||N.y>150:N.y>114&&N.vy>0||N.y>124;if(N.b===22&&!K)ok=1}
  if((HJ||FP)&&(!N||!plan||N.b!==34||N.y>95&&N.vy>0)){if(R.f>1)go(-1,0);else go(-1,0)}else if(HJ||FP)J.ptr(null);else if(sp&&!Z.length)J.ptr(null);else if(ok&&P)go(1,0);else if(ok&&(V||K))go(1,-1);else J.ptr(null)}
 J.trCas(.016)}J.ptr(null);const R=J.TR;return[!!R.kon&&R.S.every(s=>s.G.every(e=>e.d||e.z)),R.hod,R.rez,R.zmo,+t.toFixed(0)]}"""
NAH="""([i,max])=>{J.trStart(i,1);let t=0,a=0;while(t<max&&!J.TR.kon){J.T(.016);t+=.016;a+=(Math.random()-.5)*1.4;J.ptr({});const v=250*.016*J.trU().u/1.3;J.trTah(Math.cos(a)*v,Math.sin(a)*v);J.trCas(.016)}return J.TR.S.every(s=>s.G.every(e=>e.d||e.z))}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}tk{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en');J.go('menu')");pg.wait_for_timeout(200)
    print(er)
    def sn():
        x=D+'tk_.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    w2=len(sys.argv)>3 and int(sys.argv[3])>=10;jen='jen' in sys.argv
    sn();pg.evaluate("J.go('tri')");pg.wait_for_timeout(100);sn();pg.evaluate("window.ST=1;J.sv.t.l=1");pg.wait_for_timeout(80)
    kr="n=>{for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();J.trKresli(.016)}}"
    for i,cs in((x for x in((0,(60,150)),(1,(150,)),(3,(150,)),(5,(140,165)),(7,(100,)),(9,(0,)),(10,(175,230,300)),(12,(230,262)),(15,(240,280,330))) if not jen and (not w2 or x[0]>9))):
        pg.evaluate("i=>J.trStart(i,2)",i);z=0
        for n in cs:pg.evaluate(kr,n-z+3);z=n;sn()
    # zamotání a trik yoya (světelná kresba)
    pg.evaluate("J.trStart(5,1);J.TR.uz='D';J.TR.sp=6;J.TR.hod=1;J.trZam()");pg.evaluate(kr,12);sn()
    for r in([] if w2 or jen else range(5)):
        pg.evaluate("r=>{const y=Object.values(J.BY).find(q=>q.r===r&&q.ab!=='promena');J.sv.eq=y.id;J.trStart(8,1);const R=J.TR;R.uz='D';R.sp=R.sp1;R.hod=1;R.nab=99;R.S[0].N=[];J.trCas(.001);J.trSpec()}",r);pg.evaluate(kr,[50,66,78,95,118][r]);sn()
    pg.evaluate("J.sv.eq='start'")
    # chůze mezi světly
    pg.evaluate("J.trStart(8,1);J.TR.S[0].G.forEach(e=>e.d=1);J.TR.uz='W';J.TR.si=1;J.TR.x0=0;J.TR.W=0;J.TR.toc=1;J.TR.sp=5");pg.evaluate(kr,45);sn()
    pg.evaluate("for(const k of Object.keys(J.BY).slice(3,40))J.sv.own[k]=1;for(const k of Object.keys(J.SBY).slice(0,20))J.sv.str[k]=1;J.trStart(8);J.cls();J.vyb(.016)");pg.wait_for_timeout(80);sn()
    pg.evaluate("J.sv.eq='start'")
    for i in(0,1,3,5,7,10,12,15):print('ukázka',i+1,pg.evaluate("i=>{J.trStart(i,2);let t=0,m=0;while(J.TR.demo&&t<25){J.T(.016);t+=.016;J.trCas(.016);if(J.TR.demo)m=J.TR.mam}return[+t.toFixed(1),m]}",i))
    for i in range(int(sys.argv[3]) if len(sys.argv)>3 else 0,int(sys.argv[4]) if len(sys.argv)>4 else 20):
        f=lambda q:(lambda A:f"{sum(a[0] for a in A)}/6 roz {sum(a[1] for a in A)/6:.1f} říz {sum(a[2] for a in A)/6:.1f} zam {sum(a[3] for a in A)/6:.1f} {sum(a[4] for a in A)/6:.0f}s")([pg.evaluate(BOT,[i,*q,150]) for _ in range(6)])
        print(i+1,'novacek',f((170,1.2,.75)),'| bezny',f((280,.7,.97)),'| NAHODA',sum(pg.evaluate(NAH,[i,90]) for _ in range(6)),'/6')
    pg.wait_for_timeout(1500);pg.evaluate(BOT,[2,280,.5,1,90]);pg.wait_for_timeout(1500);sn();print('chyby',er);w,h=I[0].size;n=7;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width*2//6,o.height*2//6)).save(D+f'tk{sz}.png');b.close()
