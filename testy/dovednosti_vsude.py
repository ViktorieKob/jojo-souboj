# každá dovednost musí fungovat i v cizím světě. python3 dovednosti_vsude.py
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
T9="""(()=>{sv.eq='start';sv.es='bavlna';sv.t={};sv.np=null;sv.bk=null;const l=skS().l;for(let i=1;i<=170;i++)l[i]=[1,1,1,1];const R={};
const pokus=(lv,f)=>{DE=0;STAV_=-1;level(lv);novy();ST='hra';na(1);for(const k in K)K[k]=0;const s=n=>{for(let i=0;i<n;i++){T+=1/120;krok(1/120)}};s(40);return f(s)};
const skok=(s)=>{K.j=K.jt=1;s(30)};
for(const lv of [104,0,12,33,46,58,62,71,83,97,113,124,133,142,153]){const o={};
o.socha=pokus(lv,s=>{K.y=-1;s(40);return !!Q.so8||SW===1&&P.so});
o.dup=pokus(lv,s=>{skok(s);K.j=0;K.y=-1;s(24);return P.vy<-15||P.gr});
o.cak=pokus(lv,s=>{skok(s);K.j=0;K.y=-1;K.p=K.pt=1;s(4);K.p=0;return (Q.pl4||[]).length>0});
o.vla=pokus(lv,s=>{skok(s);s(40);return P.vy>-2.8&&P.vy<0&&P.kri===1});
o.bru=pokus(lv,s=>{K.x=.8;s(30);K.y=-.6;s(30);return P.vx>9.5});
o.ble=pokus(lv,s=>{skok(s);K.j=0;s(10);K.y=1;K.p=K.pt=1;s(4);return P.vy>12||!!P.la});
o.lia=pokus(lv,s=>{skok(s);K.j=0;s(10);K.y=.7;K.x=.7;K.p=K.pt=1;s(6);return !!P.la?.h?.dc||!!P.la});
o.par=pokus(lv,s=>{K.x=1;s(30);K.y=.6;K.j=K.jt=1;s(3);return P.vy>15});
o.dvo=pokus(lv,s=>{K.y=-1;K.p=K.pt=1;s(6);K.p=0;K.y=0;const a=!!Q.kl10,x=P.x;s(30);K.x=1;s(60);K.x=0;s(30);const d=P.x-x;K.y=-1;K.p=K.pt=1;s(6);return a&&d>1&&Math.abs(P.x-x)<.6});
o.oto=pokus(lv,s=>{K.x=.7;K.y=-.7;K.p=K.pt=1;s(44);K.p=0;return P.y>2.6&&!P.gr});
o.pre=pokus(lv,s=>{const x=P.x;K.x=1;s(40);skok(s);K.j=0;s(24);K.x=.7;K.y=-.7;K.p=K.pt=1;s(4);K.p=0;const a=!!Q.pr17;s(50);return a&&Math.abs(P.x-x)<4});
R[lv]=Object.entries(o).filter(q=>!q[1]).map(q=>q[0]).join(',')||'vše ok'}return JSON.stringify(R)})()"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    print(pg.evaluate("s=>EV(s)",T9),er[:2]);b.close()
