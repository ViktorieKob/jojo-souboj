# začít znovu: úplně od nuly smaže i plošinovku, „nechat levely" ji nechá
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/od.html','w').write(t)
N="(()=>{sv.t={};sv.bk=null;sv.np=null;sv.skt=null;sv.sk=null;const o=skS();for(let i=1;i<=12;i++)o.l[i]=[30,3,0,20];o.tr.dort=1;o.re[2]=1;sv.coins=999;sv.own.donut=1;sv.ar.z=50;save()})()"
S="(()=>JSON.stringify({levelu:Object.keys(skS().l).length,trofeji:Object.keys(skS().tr).length,receptu:Object.keys(skS().re).length,coiny:sv.coins,yoyi:Object.keys(sv.own).length,dia:sv.ar.z,ulozeno:Object.keys(stav().sk?.l||{}).length,hot:skHot()}))()"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:700]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/od.html');pg.wait_for_timeout(700);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    E(N);print('před',E(S));E("odNuly(1);go('menu')");print('od nuly',E(S));pg.reload();pg.wait_for_timeout(700);print('po novém spuštění',E(S))
    E(N);E("odNuly(0);go('menu')");print('nechat levely',E(S));E("sv.t={l:1};pujc();");print(er[:2]);b.close()
