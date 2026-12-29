# živé ukázky: každý krok ok/n se musí opravdu splnit, krok "pozor" má skončit nárazem. python3 ukazky_svety.py od do
import sys
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for y,s in [('start','bavlna'),('donut','vata'),('faraon','lekorice')]:
        pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
        print(y,s,pg.evaluate("([a,b,y,s])=>EV(`(()=>{sv.eq='${y}';sv.es='${s}';sv.own['${y}']=1;sv.str['${s}']=1;sv.t={l:1};const Z=[];for(let i=${a};i<=${b};i++){skW=i>10?1:0;uvStart(i);const kr=UK[i].kr;let w0=-1,S={};for(let t=0;t<14*kr.length*120&&Object.keys(S).length<kr.length;t++){T+=1/120;uvKrok(1/120);if(U.kon>0&&S[U.w]===undefined){S[U.w]=U.ok?1:0}krok(1/120)}Z.push(UK[i].n[0]+': '+kr.map((q,w)=>q.d==='po'?(S[w]===undefined?'?':'po'):S[w]?'ok':'NE').join(' '))}return Z.join(' | ')})()`)",[int(sys.argv[1]),int(sys.argv[2]),y,s]),er[:1]);pg.close()
    b.close()
