# okno aplikace nižší nebo užší než stránka: nic z hry nesmí zůstat za krajem
from playwright.sync_api import sync_playwright
open('/home/claude/jt/ram.html','w').write('<body style="margin:0;background:#333"><div id=o style="position:absolute;top:61px;left:0;overflow:hidden;width:395px;height:798px"><iframe src="file:///home/claude/jojo-souboj/index.html" style="border:0;width:395px;height:859px"></iframe></div>')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':395,'height':859});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/ram.html');pg.wait_for_timeout(3500);f=pg.frames[1]
    M="()=>{const d=Object.getOwnPropertyDescriptor(HTMLElement.prototype,'offsetWidth');const a=document.querySelector('#a');return[a.style.width,a.style.height,[...document.querySelectorAll('#menu button')].filter(b=>b.offsetWidth).map(b=>{const q=b.getBoundingClientRect();return Math.round(q.right)}).reduce((m,v)=>Math.max(m,v),0)]}"
    print(f.evaluate(M));pg.screenshot(path='/tmp/w9/ram.png')
    pg.evaluate("o.style.height='859px';o.style.top='0'");pg.wait_for_timeout(1500);print(f.evaluate(M));pg.evaluate("o.style.height='780px'");pg.wait_for_timeout(1500);print(f.evaluate(M));f.locator('#menu [data-go=svs]').first.click() if f.locator('#menu [data-go=svs]').count() else None;pg.wait_for_timeout(600);pg.screenshot(path='/tmp/w9/ram2.png');b.close()
