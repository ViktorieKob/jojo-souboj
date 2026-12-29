# dá se dostat ke každé pralince? Hledá cestu od poslední vlajky před ní, s tím, co hráč v levelu umí.
# python3 pralinky.py '[0,1]' yoyo provázek paprsek vteřin [číslo pralinky]
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
P=planovac.P
a="const v=hodnota();N.push("
assert P.count(a)==1
P=P.replace(a,"const zz=L.zl[o.z],h9=hodnota(),v=P.x<zz.x-9?h9:zz.x+6-Math.hypot((P.x-zz.x),(P.y-zz.y)*1.4)+(h9-P.x)*.35;if(Q.zl[o.z]&&!P.mr)return JSON.stringify({l:o.l,z:o.z,jde:1,cas:+Q.cas.toFixed(1),h:f.h.concat(i)});N.push(")
P=P.replace("cil,hp:B?.hp,n,h:F[0].h})}","n,zz:L.zl[o.z]})}")
P=P.replace("if(ST==='konec')return JSON.stringify({l:o.l,hotovo:1,","if(ST==='konec')continue;if(0)return JSON.stringify({l:o.l,hotovo:1,")
A=sys.argv+['']*9
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for l in json.loads(A[1]):
        for z in ([int(A[6])] if A[6] else [0,1,2]):
            pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(600);pg.evaluate("window.ST_=1;J.go('menu')");pg.set_default_timeout(400000)
            x=json.loads(pg.evaluate("l=>EV(`(()=>{DE=0;STAV_=-1;level(${l});return JSON.stringify(L.zl.map(z=>Math.max(1,...L.ck.filter(c=>c<z.x-3))))})()`)",l))[z]
            o={'l':l,'z':z,'y':A[2] or 'start','s':A[3] or 'bavlna','w':int(A[4] or 24),'max':900,'cas':int(A[5] or 40),'tr':14,'x':x}
            r=json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[P,o]));r.pop('h',None);print('level',l+1,'pralinka',z+1,'JDE' if r.get('jde') else 'NEJDE',json.dumps(r),flush=True);pg.close()
    b.close()
