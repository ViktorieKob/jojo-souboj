# Aréna: python3 arena.py SIZE cs|en [jen] [OD DO]. Obrázky + hra botem jako člověk (reakce se zpožděním) + náhodné mávání
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=sys.argv[2]=='en';jen='jen' in sys.argv;vw,vh=[(393,760),(320,568)][sz];a=[int(x) for x in sys.argv[3:] if x.isdigit()] or [0,10]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,azStart,azKrok,azKresli,azSpec,azVl,azTyp,azVar,azNep,azKry,azNapo,azDemoSc,ddVyber,settings,setLang,BY,SBY,AZL,T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},vyb(d){drawVyb(d)},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'ar{sz}.html','w',encoding='utf8').write(t);I=[]
BOT="""([i,rk,um,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,c=0,cil=null,cp=null,ua=0,sm=1;const ry=260+um*130;while(t<max&&!A.k){J.T(.016);t+=.016;c-=.016;const V=A.V,z=A.E.filter(e=>!(e.z>0)&&!e.pod),u=A.L.uk[A.uk][0];
 if(c<=0){c=rk*(.6+Math.random()*.8);let fx=0,fy=0;for(const e of[...z,...A.S.map(s=>({x:s.x+s.vx*.25,y:s.y+s.vy*.25,r:5}))]){const dx=A.x-e.x,dy=A.y-e.y,l=Math.hypot(dx,dy)||1,d=l-(e.r||5)-V.R,m=e.t&&J.azVar(e)<.35?0:1;if(d<26){fx+=dx/l*(26-d)/9*um*m;fy+=dy/l*(26-d)/9*um*m}}
  const ob=z.filter(e=>!e.st&&e.t!=='boss').map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((a,b)=>a[0]-b[0])[0],T=u==='v'?A.P:z.filter(e=>e.st||e.t==='boss'),r=T.map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((a,b)=>a[0]-b[0])[0];
  if(A.nab>=V.nb&&z.length>1)J.azSpec();cp=null;
  if((u==='v'||u==='b'||!ob)&&r&&A.e>=.94&&(u==='v'||J.azVar(r[1])<.3)){fx+=(r[1].x-A.x)/r[0]*1.5;fy+=(r[1].y-A.y)/r[0]*1.5}
  else if(ob&&(ob[1].t==='jh'||ob[1].t==='kl')){const e=ob[1],k=e.t==='jh';if(e.tah){const a=t*2.2;fx+=Math.cos(a);fy+=Math.sin(a)}else if(e.sto){const x=k?e.x-Math.cos(e.a)*66:e.x+Math.cos(e.kn)*42,y=k?e.y-Math.sin(e.a)*66:e.y+Math.sin(e.kn)*42,l=Math.hypot(x-A.x,y-A.y)||1;if(k&&l<22){fx+=A.vx/200;fy+=A.vy/200}else{fx+=(x-A.x)/l*1.6;fy+=(y-A.y)/l*1.6}}}
  else if(ob&&(u!=='k'||ob[0]<120)&&ob[0]<260){if(cp!==ob[1]&&Math.abs(A.tw||0)>2)sm=A.tw>0?-1:1;cp=ob[1]}
  else{const k=A.K.map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((a,b)=>a[0]-b[0])[0];if(k){fx+=(k[1].x-A.x)/(k[0]||1);fy+=(k[1].y-A.y)/(k[0]||1)}}
  fx+=(360-A.x)/900;fy+=(500-A.y)/1200;const l=Math.hypot(fx,fy)||1;cil=[fx/l,fy/l]}
 let dx,dy;if(cp&&cp.hp>0){const R=cp.r+V.R*.8+16,a=Math.atan2(A.y-cp.y,A.x-cp.x),d=Math.hypot(A.x-cp.x,A.y-cp.y),b=a+.55*sm+(Math.random()-.5)*(1-um)*.8;const tx=cp.x+cp.vx*.15+Math.cos(b)*R,ty=cp.y+cp.vy*.15+Math.sin(b)*R;const l=Math.hypot(tx-A.x,ty-A.y)||1;dx=(tx-A.x)/l;dy=(ty-A.y)/l;if(d<R*.8){dx+=Math.cos(a);dy+=Math.sin(a)}}else if(cil){dx=cil[0];dy=cil[1]}
 if(dx!==undefined)A.cil=[A.x+dx*ry/30,A.y+dy*ry/30];J.azKrok(.016)}return[A.kw?1:0,A.hit,A.km,t|0,A.ch]}"""
SPL="""([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,c=0,ci=[0,0];while(t<max&&!A.k){J.T(.016);t+=.016;c-=.016;if(c<=0){c=.25+Math.random()*.35;const Z=[...A.E.filter(e=>!(e.z>0)),...A.K,...A.P].map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((a,b)=>a[0]-b[0]).slice(0,5),e=Z[Math.random()*Z.length|0];if(e){const a=Math.atan2(e[1].y-A.y,e[1].x-A.x)+(Math.random()-.5);ci=[Math.cos(a),Math.sin(a)]}}const b=c*2.5;A.cil=[A.x+(ci[0]*Math.cos(b)-ci[1]*Math.sin(b))*15,A.y+(ci[0]*Math.sin(b)+ci[1]*Math.cos(b))*15];J.azKrok(.016)}return A.kw?1:0}"""
KRO="""([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,a=0,cx=A.x,cy=A.y;while(t<max&&!A.k){J.T(.016);t+=.016;a+=.016*5.5;const Z=[...A.E.filter(e=>!(e.z>0)),...A.LM.filter(l=>!l.on),...(A.L.uk[A.uk]?.[0]==='v'?A.P:[]),...(A.L.uk[A.uk]?.[0]==='k'?A.K:[])].map(e=>[Math.hypot(e.x-cx,e.y-cy),e]).sort((p,q)=>p[0]-q[0])[0];if(Z&&Z[0]>4){cx+=(Z[1].x-cx)/Z[0]*1.3;cy+=(Z[1].y-cy)/Z[0]*1.3}A.cil=[cx+Math.cos(a)*52,cy+Math.sin(a)*52];if(A.nab>=A.V.nb)J.azSpec();J.azKrok(.016)}return A.kw?1:0}"""
NAH="""([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,a=0;while(t<max&&!A.k){J.T(.016);t+=.016;a+=(Math.random()-.5)*.6;A.cil=[A.x+Math.cos(a)*20,A.y+Math.sin(a)*20];J.azKrok(.016)}return A.kw?1:0}"""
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
        for i,(yy,ss,co) in enumerate([] if 'navod' in sys.argv else [] if 'rychle' in sys.argv and 0 else [('start','bavlna',''),('reflektor','lanko',''),('kobra','polarni',''),('tygr','skokan','dash'),('meteorit','kotva','spec'),('kraken','duha','spec'),('casovir','vlasec','boss')]):
            r=pg.evaluate("""([i,y,s,co])=>{J.sv.eq=y;J.sv.es=s;J.azStart(co==='boss'?9:Math.min(8,i+4),1);const A=J.AZ;A.msg='';A.x=360;A.y=500;A.cam=[360,500];A.H=Array.from({length:60},(_,q)=>[360-20*Math.sin(q*.09)*3,500+q*4]);A.ko9=[0,1,2,3,0,1,2];A.nab=7;A.E=[];const N=co==='boss'?['uz','jh']:['uz','jh','kl','na','je'];N.forEach((n,j)=>{const a=j*1.25+.5;J.azNep(n,360+Math.cos(a)*(100+j*9),500+Math.sin(a)*(100+j*9))});if(co==='boss'){A.uk=1;J.azNep('boss',470,390)}for(const e of A.E)e.z=0;A.zi=9;if(co==='dash')A.e=1;if(co==='')A.kr9=1;if(co==='spec'){A.nab=99;J.azSpec()}return[A.V.typ,A.V.ab]}""",[i,yy,ss,co]);pg.evaluate("([n,sm])=>{const A=J.AZ,e=A.E[0];for(let i=0;i<n;i++){J.T(.016);if(i>n-3)J.cls();if(sm&&i<60){const a=i/52*7;A.cil=[e.x+Math.cos(a)*48,e.y+Math.sin(a)*48]}else if(!sm)A.cil=[A.x+9,A.y+2];if(A.SM.length&&!A.cekej){A.cekej=i;n=Math.min(n,i+7)}A.im=1;J.azKresli(.016)}}",[90 if co=='' else 22,co=='']);sn();print(yy,ss,r)
        # živé ukázky všech novinek a nápověda
        pg.evaluate("J.sv.eq='start';J.sv.es='bavlna'")
        for i,n in((0,85),(1,115),(2,150),(3,90),(5,100),(6,190),(8,110),(9,120)):
            pg.evaluate("i=>J.azStart(i,2)",i);pg.evaluate(kr,n);sn()
        pg.evaluate("J.azStart(9,1);J.cls();J.azKresli(.016);J.azNapo()");pg.wait_for_timeout(100);sn()
        pg.evaluate("for(const k of Object.keys(J.BY).slice(3,60))J.sv.own[k]=1;for(const k of Object.keys(J.SBY).slice(0,30))J.sv.str[k]=1;J.sv.eq='start';J.sv.es='bavlna';J.azStart(6);J.cls();J.vyb(.016)");pg.wait_for_timeout(80);sn()
    pg.evaluate("J.sv.eq='start';J.sv.es='bavlna'")
    print('ukázky',pg.evaluate("[0,1,2,3,4,5,6,8,9].map(i=>{J.azStart(i,2);const A=J.AZ;let t=0,s0=A.dt9,ok=0;while(t<40&&!ok){J.T(.016);J.azKrok(.016);t+=.016;if(A.dk>0)ok=1}return A.demo+' '+t.toFixed(1)}).join(', ')"))
    for i in range(*a[:2]):
        f=lambda q:(lambda A:f"{sum(x[0] for x in A)}/10 zásahů {sum(x[1] for x in A)/10:.1f} kombo {sum(x[2] for x in A)/10:.0f} {sum(x[3] for x in A)/10:.0f}s")([pg.evaluate(BOT,[i,*q,150]) for _ in range(10)])
        print(i+1,*([] if 'slepe' in sys.argv else ['novacek',f((.42,.55)),'| bezny',f((.2,.9))]),'| zbrkly',sum(pg.evaluate(SPL,[i,120]) for _ in range(10)),'/10 | JEN KROUŽÍ',sum(pg.evaluate(KRO,[i,120]) for _ in range(10)),'/10 | NAHODA',sum(pg.evaluate(NAH,[i,120]) for _ in range(10)),'/10')
    if not jen:pg.evaluate(BOT,[0,.2,.9,90]);pg.wait_for_timeout(1500);sn()
    print('chyby',er)
    if I:
        w,h=I[0].size;n=5;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
        for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
        o.resize((o.width//2,o.height//2)).save(D+f'ar{sz}.png')
    b.close()
