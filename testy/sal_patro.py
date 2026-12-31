# sál (stěna, obrazy, lampy) stojí na patře, kde zrovna jsem: plynule nahoru i dolů, při skoku a nad dírou se nehne, po novém pokusu sedí hned. python3 sal_patro.py
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/sal.html','w').write(t);ch=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':400,'height':200});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/sal.html');pg.wait_for_timeout(900)
    pg.evaluate("()=>{ST_=1;J.G(\"SK_();go('sk')\")}");E=lambda s:pg.evaluate("s=>EV(s)",s)
    def ok(n,v):
        global ch;ch+=not v;print('ok   ' if v else 'CHYBA',n,flush=True)
    E("window.kr9=(x,y,n)=>{P.x=x;P.y=y+RY;let m=0;for(let i=0;i<n;i++){cam.x+=cl(x-cam.x,-.2,.2);const a=HL1.y;salY(1/60);m=Math.max(m,Math.abs(HL1.y-a))}return[+HL1.y.toFixed(2),+m.toFixed(2)]}")
    for lv,x0,x1,Y in((10,20,42,7.2),(3,20,42,7),(12,30,60,8),(18,60,100,9.4)):
        E(f"skW={lv//10};level({lv});novy();P.x=cam.x={x0};HL1.q=null")
        ok(f'level {lv+1}: dole stojí dole {(r:=E(f"kr9({x0},0,60)"))}',r[0]==0)
        r=E(f"kr9({x1},{Y},240)");ok(f'level {lv+1}: nahoře vyjede k patru a plynule {r}',abs(r[0]-Y)<.05 and r[1]<.45)
        r=E(f"kr9({x1},{Y}+3,40)");ok(f'level {lv+1}: skok sálem nehne {r}',r[1]<.03)
        r=E(f"kr9({x0},0,240)");ok(f'level {lv+1}: dole zase dole {r}',abs(r[0])<.05 and r[1]<.45)
        r=E(f"P.x={x1};P.y={Y}+RY;cam.x={x1};Q={{...Q}};salY(1/60)");ok(f'level {lv+1}: po návratu na vlajku sedí hned {r}',abs(r-Y)<.05)
    if er:print(er[:3])
    b.close()
print('CHYB',ch+len(er))
