# přehraje cestu, kterou našel plánovač, a vypíše, kudy a na čem jela: python3 prehraj.py level od_x do_x [yoyo] [provázek]
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac as p1
from playwright.sync_api import sync_playwright
l=int(sys.argv[1]);a,b=float(sys.argv[2]),float(sys.argv[3]);h=json.load(open(f'/home/claude/jt/cesta{l}.json'))
R=p1.P[:p1.P.index(" let F=[{s:sn()")]+""" const V=[];for(const i of o.h){const a=A[i],k=window.k9||[0,0];K.x=a[0];K.y=a[1];K.jt=a[2]&&!k[0]?1:0;K.pt=a[3]&&!k[1]?1:0;K.j=a[2];K.p=a[3];window.k9=[a[2],a[3]];const z=Q.zi;for(let q=0;q<KR;q++){T+=1/120;krok(1/120);if(ST!=='hra')break}V.push([+Q.cas.toFixed(2),+P.x.toFixed(1),+P.y.toFixed(1),P.gr?(P.na?.k||'z'):P.la?'la':P.le?'le':'-',P.gl,Q.zi<z?'!'+(Q.pr||''):'']);if(ST!=='hra')break}return JSON.stringify(V)}"""
with sync_playwright() as p:
    B=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=B.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    o={'l':l,'y':sys.argv[4] if len(sys.argv)>4 else 'start','s':sys.argv[5] if len(sys.argv)>5 else 'bavlna','x':0,'h':h}
    for q in json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[R,o])):
        if a<=q[1]<=b:print(*q)
