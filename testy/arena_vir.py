# skutečný dotyk ve světech 4 až 6: podržení prstu roztočí vír a puštění ho vypustí, kolečko se vozí, plamen se chytí. + obrázky ze hry
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=0;I=[]
src=open('arena_kroky.py').read();exec(src[src.index("t=open("):src.index("open(D+f'ak")]);t=t.replace("if(window.ST)return;requestAnimationFrame(loop)","requestAnimationFrame(loop);if(window.ST)return");open(D+'vv.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);cx=b.new_context(viewport={'width':395,'height':859},has_touch=True,is_mobile=True);pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}vv.html');pg.wait_for_timeout(500);c=cx.new_cdp_session(pg)
    def T(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[] if k=='touchEnd' else [{'x':x,'y':y}]})
    pg.evaluate("J.sv.t.l=1;J.azStart(51,1);J.AZ.im=1e9");pg.wait_for_timeout(300);T('touchStart',200,500)
    for i in range(24):T('touchMove',200+(i%2),500);pg.wait_for_timeout(50)
    print('drží: vír',pg.evaluate("J.AZ.vi.toFixed(2)"));T('touchEnd');pg.wait_for_timeout(120);print('pustil: vír',pg.evaluate("[J.AZ.vi,J.AZ.vyb>0]"))
    pg.evaluate("J.azStart(30,1);J.AZ.im=1e9;J.AZ.GR.push({x:J.AZ.x,y:J.AZ.y-60,s:0})");pg.wait_for_timeout(200);T('touchStart',200,560)
    for i in range(14):T('touchMove',200,560-i*9);pg.wait_for_timeout(30)
    T('touchEnd');print("kolečko na provázku nebo ve stroji",pg.evaluate("!!J.AZ.kol||J.AZ.po>0"))
    pg.evaluate("window.ST=1");pg.wait_for_timeout(100)
    for q in ([32,260],[35,260],[39,1],[42,260],[47,260],[49,1],[52,260],[55,230],[59,1]):
        pg.evaluate("""([i,n])=>{J.azStart(i,1);const A=J.AZ;A.im=1e9;A.uk=A.L.uk.findIndex(u=>u[0]==='w');A.po=1;if(n===1){A.uk=1;J.azNep(A.L.bo,410,430);const e=A.E[0];e.z=0;n=170}for(let q=0;q<n;q++){J.T(.016);A.hor=A.sw==='oh'?5:0;if(A.sw==='st'){if(!A.kol)A.GR.length&&(A.GR[0].x=A.x,A.GR[0].y=A.y,A.GR[0].nb=0);A.cil=[A.x+Math.cos(q*.11)*22,A.y+Math.sin(q*.17)*22]}if(A.sw==='mo'&&q>n-70)A.cil=[A.x,A.y];if(q>n-3)J.cls();if(q>n-40)J.azKresli(.016);else J.azKrok(.016)}}""",q);pg.screenshot(path=D+'tt.png');I.append(Image.open(D+'tt.png').convert('RGB'))
    print(er);w,h=I[0].size;o=Image.new('RGB',(w*9,h));[o.paste(m,(i*w,0)) for i,m in enumerate(I)];o.save(D+'sv.png');b.close()
