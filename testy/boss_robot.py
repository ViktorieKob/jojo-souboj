# boss druhého a dalších světů: hraje robot, který je i v ukázce. python3 boss_robot.py level x yoyo provazek
import sys,json
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for y,s in [('start','bavlna'),('faraon','bavlna'),('donut','vata')]:
        pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
        print(y,s,pg.evaluate("([l,x,y,s])=>EV(`(()=>{sv.eq='${y}';sv.es='${s}';sv.own['${y}']=1;sv.str['${s}']=1;sv.t={l:1};DE=0;STAV_=-1;level(${l});novy();ST='hra';na(${x});let t=0;const o={},Z=[];let hp=100;for(;t<240&&ST==='hra'&&B.hp>0;t+=1/120){T+=1/120;if(!P.mr)bosBot(h=>{if(P.gr){K.j=K.jt=1;o.h=h}},()=>{if(!K.p){K.p=K.pt=1}},o);if(B.st==='cek')K.x=1;if(o.h>0)o.h-=1/120;else K.j=0;krok(1/120);if(B.hp!==hp){Z.push(Math.round(t)+':'+B.hp);hp=B.hp}}return JSON.stringify({vyhra:B.hp<=0,cas:Math.round(t),srdicka:Q.zi+'/'+Q.zm,Z:Z.join(' ')})})()`)",[int(sys.argv[1]),float(sys.argv[2]),y,s]),er[:1]);pg.close()
    b.close()
