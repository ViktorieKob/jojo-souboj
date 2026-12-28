# skutečný tah prstem na ledu: rozjezd, puštění, skluz; pomalé puštění neklouže; dotyk skluz zastaví
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=0;I=[]
src=open('arena_kroky.py').read();exec(src[src.index("t=open("):src.index("open(D+f'ak")]);t=t.replace("if(window.ST)return;requestAnimationFrame(loop)","requestAnimationFrame(loop);if(window.ST)return");open(D+'t.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);cx=b.new_context(viewport={'width':395,'height':859},has_touch=True,is_mobile=True);pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}t.html');pg.wait_for_timeout(500)
    pg.evaluate("J.sv.t.l=1;J.azStart(20,1);J.AZ.im=1e9;J.AZ.L.vl=null;J.AZ.IC=[];J.AZ.L.ic=0;J.AZ.sn=1e9");pg.wait_for_timeout(400);c=cx.new_cdp_session(pg)
    def T(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[] if k=='touchEnd' else [{'x':x,'y':y}]})
    def tah(n,d,w):
        T('touchStart',200,500)
        for i in range(n):T('touchMove',200+i*d*.6,500-i*d);pg.wait_for_timeout(w)
    P="[J.AZ.x|0,J.AZ.y|0,!!J.AZ.sl]"
    tah(12,16,16);T('touchEnd');pg.wait_for_timeout(60);print('po puštění',pg.evaluate(P));pg.wait_for_timeout(400);print('klouže dál',pg.evaluate(P));T('touchStart',200,500);pg.wait_for_timeout(60);print('dotyk zastaví',pg.evaluate(P));T('touchEnd')
    tah(12,8,16);pg.wait_for_timeout(500);T('touchEnd');pg.wait_for_timeout(60);print('pomalé puštění',pg.evaluate(P))
    pg.evaluate("window.ST=1");pg.wait_for_timeout(100)
    for q in ([20,0,200,0],[21,1,250,1],[23,1,300,1],[25,0,160,1],[27,1,200,2],[29,0,1,0]):
        pg.evaluate("""([i,s,n,vl])=>{J.azStart(i,1);const A=J.AZ;A.uk=A.L.uk.findIndex(u=>u[0]==='w');A.po=vl;A.im=1e9;A.x=360;A.y=560;A.cam=[360,520];if(i===29){J.azNep('lr',400,440);A.uk=1;A.E[0].z=0;n=60}for(let q=0;q<n;q++){J.T(.016);if(i===23&&q===n-70)A.RA.push({x:300,y:470,t:0});if(s&&q===n-12)A.sl={x:-300,y:-620,t:0};if(q>n-3)J.cls();if(q>n-40)J.azKresli(.016);else J.azKrok(.016)}}""",q);pg.screenshot(path=D+'tt.png');I.append(Image.open(D+'tt.png').convert('RGB'))
    print(er);w,h=I[0].size;o=Image.new('RGB',(w*6,h));[o.paste(m,(i*w,0)) for i,m in enumerate(I)];o.save(D+'led.png');b.close()
