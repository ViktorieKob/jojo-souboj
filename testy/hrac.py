# HRÁČ, ne robot: vidí hru o čtvrt vteřiny pozdě, mačká nepřesně, jde zamýšlenou cestou. Každý level hraje mnohokrát.
# python3 hrac.py '[0,1]' [pokusů] [yoyo] [provázek] [podrobně]
import json,sys,collections
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
A=sys.argv+['']*6;N=int(A[2] or 12);js=open('/home/claude/jojo-souboj/testy/hrac.js',encoding='utf8').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.set_default_timeout(300000);er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    for l in json.loads(A[1]):
        R=[json.loads(pg.evaluate("([s,o])=>EV('('+s+')')(o)",[js,{'l':l,'y':A[3] or 'start','s':A[4] or 'bavlna','seed':i+1,'X':{3:143,6:154,8:152}.get(l),'t':240,'zas':25}])) for i in range(N)]
        ok=[r for r in R if r['k']=='dosel'];kde=collections.Counter(z for r in R for z in r['z']);jak=collections.Counter(f"{r['k']} krok {r.get('krok')} x {r.get('x')}" for r in R if r['k']!='dosel')
        print(f"LEVEL {l+1}: došel {len(ok)}/{N}, ztracených srdcí průměr {sum(len(r['z']) for r in R)/N:.1f}, čas {sum(r['t'] for r in ok)/max(1,len(ok)):.0f} s, pralinky {[sum(int(r['zl'][j]) for r in ok) for j in range(3)]}",flush=True)
        if kde:print('   srdce:',dict(kde.most_common(7)))
        if jak:print('   konec:',dict(jak.most_common(5)))
        if A[5]:
            for r in R:print('  ',r)
    print(er[:2]);b.close()
