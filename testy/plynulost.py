# PLYNULOST: pomalý počítač (kreslí jen procesor) si musí sám ubrat na ostrosti a zrychlit. Když ubrání nepomáhá (úsporný režim, 30 snímků), musí zůstat ostrá. Rychlý počítač nic nemění
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/ply.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':960,'height':500},device_scale_factor=1.25);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ply.html');pg.wait_for_timeout(1500);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    E("window.requestAnimationFrame=()=>0")
    def sim(jm,fce,ok,n=900):
        global ch
        r=E("(()=>{Object.assign(KVA,{k:1,t:0,D:[],pr:0,do:0,dob:0});KVA.s='';let t=performance.now(),mn=1;for(let i=0;i<%d;i++){const ms=%s;t+=ms;kvaTik(ms,t);mn=Math.min(mn,KVA.k)}return [KVA.k,mn]})()"%(n,fce));d=ok(*r);ch+=not d;print('ok ' if d else 'NE ',jm,r)
    sim('rychlý počítač','16.7',lambda k,m:m==1);sim('144 snímků','6.9',lambda k,m:m==1);sim('jen občasné škubnutí','i%9?16.7:80',lambda k,m:m==1)
    sim('pomalý, ubrání pomáhá','45*KVA.k*KVA.k',lambda k,m:k<.8);sim('úsporný režim iPhonu','33.3',lambda k,m:k==1);b.close()
    # opravdové kreslení na procesoru
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':960,'height':500},device_scale_factor=1.25);pg=c.new_page();pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ply.html');pg.wait_for_timeout(1500);E("sv.t={l:1};skL=0;skPr=1;go('sk')")
    F="new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>3000?r(n/3):requestAnimationFrame(f)};f()})";E('window.__k=kvaTik;kvaTik=()=>{}');pg.wait_for_timeout(5000);z=pg.evaluate(F);E('kvaTik=window.__k');pg.wait_for_timeout(16000);k=pg.evaluate(F);o=E("KVA.k+' '+cv.width");d=k>z*1.15;ch+=not d;print('ok ' if d else 'NE ','level na procesoru: snímků za vteřinu',round(z,1),'→',round(k,1),o);pg.screenshot(path='/tmp/w9/ply.png');b.close()
print(er[:2]);print('CHYB',ch+len(er))
