# výpis bran a toho, co je otevírá: python3 brany.py "4,7"
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(800);pg.evaluate("window.ST_=1;J.go('menu')")
    for l in sys.argv[1].split(','):
        print('LEVEL',l,pg.evaluate("l=>EV('(l=>{DE=0;level(l);novy();const f=v=>+(+v).toFixed(1);return JSON.stringify({cil:L.cil,brany:L.zr.map(z=>[f(z.x),z.kd||\"most\",z.kolik,z.W.map(w=>f(ukX(w)))]),zeme:L.so.filter(s=>s.g).map(s=>[f(s.x),f(s.X),f(s.Y)]),steny:L.so.filter(s=>s.w&&!L.zr.some(z=>z.s===s)).map(s=>[f(s.x),f(s.X),f(s.y),f(s.Y)]),plos:L.so.filter(s=>!s.g&&!s.w).map(s=>[f(s.x),f(s.X),f(s.y),f(s.Y),s.k||\"\",s.pd?1:0]),hk:L.hk.map(h=>[f(h.x),f(h.y)]),jez:L.po.map(q=>[f(q.x),f(q.X),q.t,q.d||0]),os:L.os?.map?.(o=>[f(o.x),f(o.X)])})})('+l+')')",l))
    b.close()
