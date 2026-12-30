# rozbitý rytíř, kterého potřebuje kamenná deska, se musí vrátit, i když u něj hráč stojí. python3 rytir_zpet.py
import sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    print(pg.evaluate("""()=>EV(`(()=>{const Z=[];for(let l=0;l<120;l++){sv.t={l:1};skL=l;skPr=1;skZ=null;go('sk');for(const w of L.m2.filter(w=>w.t==='des'&&w.q==='ryt'))for(const u of[0,6]){const m=L.ry.find(m=>m.a<w.x&&m.b>w.x);P.x=m.x+u;P.y=6;P.zp12=1;m.pr=.01;Q.nespec=1;for(let i=0;i<840;i++){T+=1/120;P.x=m.x+u;P.y=6;P.vy=0;P.im=9;krok(1/120)}Z.push('L'+(l+1)+' x'+w.x+' odstup '+u+(m.pr?' ZŮSTAL ROZBITÝ':' ok'))}}return Z.join(' | ')})()`)"""));b.close()
