# ukázky: co se v nich stane, obrázky; python3 d.py 0|1 [levely...]
from playwright.sync_api import sync_playwright
import sys,subprocess
D='/home/claude/jt/';sz=int(sys.argv[1]);LV=[int(x) for x in sys.argv[2:] if x.isdigit()] or [10,12,20,22,24,30,32,36,40,42,44,50,52,54]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","window.LP=loop;if(!window.ST)requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={azStart,azKrok,azNapo,azDemoSc,T(v){T+=v},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
open(D+'w8.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);w,h=[(395,859),(320,568),(393,760)][sz]
    pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}w8.html');pg.wait_for_timeout(500);pg.evaluate("J.sv.t.l=1;window.ST=1")
    F=[]
    if 'T' in sys.argv:
        print(pg.evaluate("()=>{J.azStart(24,2);const A=J.AZ;A.wl=0;J.azDemoSc();A.E[0].x+=900;A.E[0].hp=1;const o=[];for(let i=0;i<150;i++){J.T(.016);J.azKrok(.016);if(A.E[0])A.E[0].x=700,A.E[0].y=40;if(i%4==0&&A.sl)o.push([A.x-360|0,A.y-500|0,A.sl.od||0,A.IC.length].join(','))}return o.join(' ')}"));sys.exit()
    for lv in LV:
        pg.evaluate(f"J.azStart({lv},2)");n=pg.evaluate("J.AZ.kr9.length")
        print(lv+1,pg.evaluate("""()=>{const A=J.AZ,o=[],N=A.kr9.length*3;let t=0,b=0,t0=0;while(t<140&&o.length<N){J.T(.016);const w=A.jen;J.azKrok(.016);t+=.016;if(A.dk>0&&!b){b=1;const z=A.E.filter(e=>e.hp>0).length;J.azKrok(.001);o.push(w+' '+(t-t0).toFixed(1)+'s „'+A.vys+'“ zbylo '+z+(A.dz?' ZÁSAH':''))}if(!(A.dk>0)&&b){b=0;t0=t}}return A.demo+': '+o.join(' | ')}"""))
        for k in range(n):
            if not pg.evaluate("k=>AZDNx(k)",k) if False else False:continue
            jm=pg.evaluate("k=>J.AZ.kr9[k].w",k)
            if len(jm)<2 and not(jm=='c' and lv in(12,44,54)):continue
            pg.evaluate("k=>{const A=J.AZ;A.wl=k;J.azDemoSc();let t=0;const M=A.jen==='c'?1:1.5;while(t<M){J.T(.016);J.azKrok(.016);t+=.016}window.LP(performance.now())}",k);pg.wait_for_timeout(90);x=f'{D}w8_{lv}_{k}.png';pg.screenshot(path=x);F.append(x);pg.evaluate("J.AZ.wl=undefined")
    print('chyby',er[:4])
    if F:
        n=len(F);c=8;R=-(-n//c);subprocess.run(['montage']+F+['-tile',f'{c}x','-geometry',f'{w//2 if w>350 else 240}x+3+3',D+'w8.png'])
    b.close()
