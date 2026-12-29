# který bonbon hráč nikdy nesebral: python3 bonbony_vse.py '[levely]' pokusů yoyo provázek
import json,sys,collections
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
A=sys.argv+['']*5;N=int(A[2] or 6);js=open('/home/claude/jojo-souboj/testy/hrac.js',encoding='utf8').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.set_default_timeout(300000);pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    for l in json.loads(A[1]):
        C=collections.Counter();M=0
        for i in range(N):
            R=json.loads(pg.evaluate("([s,o])=>{const r=EV('('+s+')')(o);return JSON.stringify([JSON.parse(r).k,EV('L.bo.map(b=>[b.X0??b.x,b.Y0??b.y,b.pr?1:0])'),EV('vyb().sb')])}",[js,{'l':l,'y':A[3] or 'start','s':A[4] or 'bavlna','seed':i+1,'X':{3:143,6:154,8:152}.get(l),'t':240,'zas':25}]));M+=1
            for x,y,v in R[1]:C[(x,y)]+=v
        print('LEVEL',l+1,'dosah',round(R[2],2),'nikdy:',[f'{x:.1f}/{y:.1f}' for (x,y),v in sorted(C.items()) if not v],flush=True)
    b.close()
