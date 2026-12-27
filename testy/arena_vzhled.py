# Propojení: materiály provázků ve hře, spouštěč speciálu, výstavka, obchod, editor, vyzkoušení a návrat. python3 arena_vzhled.py SIZE cs|en
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=sys.argv[2]=='en';vw,vh=[(393,760),(320,568)][sz];I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,azStart,azKresli,azNep,azKlik,azZkus,setLang,noveO,k(v){edKd=v},BY,SBY,AZF,azMat,vsel(t,id){vT=t;if(t==='y')vY=id;else vS=id;vUI()},T(v){T+=v},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},get AZ(){return AZ},get sv(){return sv},get scr(){return scr},get ED(){return ED},get EP(){return EP}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'av{sz}.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}av{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en');J.go('menu')")
    def sn():
        x=D+f'av_{sz}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    pg.evaluate("J.sv.t.l=1;J.sv.tu.e=1;J.sv.t.e=1;J.sv.t.k=1;window.ST=1");pg.wait_for_timeout(80)
    for m,y,co in(('ohen','lava',0),('led','kobra',0),('blesk','tygr',0),('svit','meteorit',0),('puls','reflektor',0),('ohen','meteorit',1),('led','kraken',1)):
        pg.evaluate("""([m,y,co])=>{J.sv.es=Object.values(J.SBY).find(s=>J.azMat(s)===m).id;J.sv.eq=y;J.azStart(4,1);const A=J.AZ;A.msg='';A.K=[];A.E=[];A.sn=99;A.x=360;A.y=500;A.cam=[360,500];A.H=Array.from({length:90},(_,q)=>[360-Math.sin(q*.07)*70,500+q*3]);for(const[x,v]of[[300,410],[330,420],[440,400],[460,560]]){J.azNep('uz',x,v);const e=A.E[A.E.length-1];e.z=0;e.hp=e.hm=9;e.w=9}A.nab=co?A.V.nb:7;A.ko9=Array.from({length:A.nab},(_,i)=>i%4);A.im=1;
          for(let i=0;i<70;i++){J.T(.016);if(i>67)J.cls();if(i<58){const a=i/50*6.6+2;A.cil=[330+Math.cos(a)*62,430+Math.sin(a)*62]}J.azKresli(.016)}if(co){J.azKlik('x');for(let i=0;i<20;i++){J.T(.016);if(i>17)J.cls();J.azKresli(.016)}}}""",[m,y,co]);sn()
    pg.evaluate("window.ST=0;location.reload()");pg.wait_for_timeout(700)
    if en:pg.evaluate("J.setLang('en')")
    pg.evaluate("J.sv.t.l=1;J.sv.tu.e=1;J.sv.t.e=1;J.sv.t.k=1;J.go('vys');J.vsel('y','meteorit')");pg.wait_for_timeout(700);sn()
    pg.evaluate("J.vsel('s','dech')");pg.wait_for_timeout(500);sn()
    pg.click('#vb [data-a=vzk]');pg.wait_for_timeout(1500);print('zkouška',pg.evaluate("[J.scr,J.AZ.demo,J.AZ.V.mat]"));sn();pg.click('[data-az=h]');pg.wait_for_timeout(700);print('sama',pg.evaluate("[J.scr,J.AZ.demo||'',J.AZ.zk]"));pg.click('#are [data-az=s]');pg.wait_for_timeout(300);print('zpět',pg.evaluate("J.scr"))
    pg.evaluate("J.go('shop')");pg.wait_for_timeout(500);pg.evaluate("document.querySelector('#shop [data-t][data-id]')?.click()");pg.wait_for_timeout(500);print('obchod',pg.evaluate("!!document.querySelector('#shop .azi')"));sn()
    pg.click('#shop [data-a^=try]');pg.wait_for_timeout(600);print('obchod zkouška',pg.evaluate('J.scr'));pg.click('[data-az=b]');pg.wait_for_timeout(300);print('zpět',pg.evaluate('J.scr'));pg.evaluate("[...document.querySelectorAll('#shop [data-tab]')].find(e=>e.dataset.tab==='s')?.click();document.querySelector('#shop [data-t=s]')?.click()");pg.wait_for_timeout(500);sn()
    for k in('y','s'):
        pg.evaluate("k=>{J.go('ed');J.k(k);J.noveO(1)}",k);pg.wait_for_timeout(500);sn()
        pg.click('[data-et=h]');pg.wait_for_timeout(300);sn();i0=pg.evaluate("JSON.stringify(J.ED||J.EP).length");pg.click('#ed [data-az=t]');pg.wait_for_timeout(900);print('editor',k,pg.evaluate("[J.scr,J.AZ.demo]"));pg.click('[data-az=b]');pg.wait_for_timeout(300);print('zpět',pg.evaluate("[J.scr,JSON.stringify(J.ED||J.EP).length]"),i0)
    print('chyby',er);w,h=I[0].size;n=5;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width//2,o.height//2)).save(D+f'av{sz}.png');b.close()
