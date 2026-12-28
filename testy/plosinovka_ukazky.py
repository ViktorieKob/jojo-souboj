# každá živá ukázka před levelem musí předvést přesně to, co je u kroku napsané; s různou výbavou
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace("let lt=0;function loop(t)","window.J={go,SK_};let lt=0;function loop(t)");open('/home/claude/jt/uk.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':395,'height':859});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/uk.html');pg.wait_for_timeout(900);pg.evaluate("window.ST_=1;J.go('menu');J.SK_()")
    zle=0;n=0
    for y,s in(('start','bavlna'),('donut','vata'),('makronka','guma'),('pralinka','vlasec'),('titanovy','lekorice')):
        if not pg.evaluate("y=>EV('!!BY[\"'+y+'\"]')",y):continue
        for r in pg.evaluate("""([y,s])=>EV(`(()=>{sv.own['${y}']=1;sv.str['${s}']=1;sv.eq='${y}';sv.es='${s}';sv.t={...sv.t,l:1};const o=[];UK.forEach((u,i)=>{skL=Math.min(i,9);skZ=null;sv.sk={v:2,um:{dvoj:1}};sv.skt={v:2,um:{dvoj:1}};go('sk');uvStart(i);const kr=u.kr;for(let w=0;w<kr.length;w++){U.pin=undefined;if(!kr[w].n)uvSpust(w);let c=0,ok=0;while(c<14){T+=1/60;c+=1/60;if(U.w!==w)break;uvKrok(1/60);for(let q=0;q<2;q++)krok(1/120);if(U.kon>0&&!ok){ok=1;const splneno=kr[w].d==='po'?!!U.hit:!U.hit&&!!U.ok;o.push([i+1,w+1,splneno,+c.toFixed(1)]);if(!(kr[w+1]&&kr[w+1].n))break}}if(!ok)o.push([i+1,w+1,false,99])}});return o})()`)""",[y,s]):
            n+=1
            if not r[2]:zle+=1;print('NESEDÍ',y,s,'level',r[0],'krok',r[1],r[3])
    print('ukázek',n,'špatně',zle,er[:3]);b.close()
