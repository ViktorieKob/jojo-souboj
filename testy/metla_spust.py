# spouštění ze stropu k roztočené Metle: s jakým posunem a rychlostí to vezme srdíčko (má být nikdy, dokud yoyo nestojí na zemi vedle ní)
import json,sys
sys.path.insert(0,'/home/claude/jojo-souboj/testy')
import planovac
from playwright.sync_api import sync_playwright
R="""()=>{hu=()=>{};rad=t=>{};bosPas=()=>{};sv.t={};const V=[];for(const od of[0,2.1])for(const vy of[0,-3,-9])for(let o=-2.4;o<=2.41;o+=.3)for(const sm of[0,1,-1]){DE=0;STAV_=-1;level(9);novy();ST='hra';na(66);B.st='toci';B.hp=70;B.t=1;B.x=72;B.y=2.3;B.vx1=2;B.kl=0;B.od=od;P.x=72+o;P.y=8.2;P.vy=vy;P.vx=0;P.im=0;P.gl=0;P.la=null;P.le=null;const z=Q.zi,h=B.hp;let kdy=0,vz=0;for(let i=0;i<150;i++){T+=1/120;K.x=sm;K.y=K.j=K.jt=K.p=K.pt=0;P.im=0;krok(1/120);if(Q.zi<z&&!kdy){kdy=i;vz=+(P.y-RY).toFixed(1)}}V.push([od,vy,+o.toFixed(1),sm,Q.zi-z,Math.round(h-B.hp),kdy])}return JSON.stringify(V)}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    V=json.loads(pg.evaluate("s=>EV('('+s+')')()",R));print('pokusů',len(V),'srdíčko vzalo',sum(v[4]<0 for v in V),'zásahů koruny',sum(v[5]>0 for v in V))
    for v in V:
        if v[4]<0:print(v)
    b.close()
