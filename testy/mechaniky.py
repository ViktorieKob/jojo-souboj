# matice mechanik: co udělá náraz, kolečko (překřížené i jen dojeté), střela a odraz na každou věc, v daném levelu
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read()
t=t.replace("let lt=0;","window.J={LVD,step,go,newG,BY,TOP,get G(){return G},get sv(){return sv},T(v){if(v!==undefined)T=v;return T},rel(a){G.lock=0;if(G.st!=='out')return;if(a!==undefined)return shoot(a);closeSoon();if(G.st==='out')back()},dej(t,x,y,o){return ddDej(t,{x,y},{still:1,...o})},vec(o){G.dd.vec.push(o)},ven(){ddVen()},start(x,y){doStredu();G.tq=[{x,y}];G.st='out'}};let lt=0;",1)
f='/home/claude/jt/me.html';open(f,'w',encoding='utf8').write(t)
JS=r"""([n,co,jak,N])=>{let ok=0,zt=0,why={};for(let k=0;k<N;k++){J.sv.lv=30;J.go('game');J.newG('run',J.BY.start,n);const G=J.G,D=G.dd,R=()=>Math.random();G.L={...G.L,m:0,v:0,l:0,d:0,z:0,r:0,lov:99,lv0:0,um:-1,vi:0,mr:0,zh:0,tma:G.L.tma};G.en=[];G.fos=[];G.lm=[];D.vec=[];D.hl=[];D.cas0=0;D.B=null;let T0=J.T(),i=0;const X=196,Y=215;G.dd.cil=G.dd.cil||99;
const Z=n>10&&n<=20?290:196;let c={x:Z,y:Y},e;if(co==='lampa'){e={x:c.x,y:c.y,bx:c.x,by:c.y,p:0,on:0,t:0,ph:0,bon:0};G.lm.push(e)}else if(co==='poklad'||co==='klec'){e={k:'H',q:'pk',x:c.x,y:c.y,hx:c.x,hy:c.y,z:co==='klec'?3:0};J.vec(e)}else e=J.dej(co,c.x,c.y,co==='nuzky'||co==='strazce'||co==='mrazik'?{a:0,tt:9,uh:0}:{});
const st=(m=1)=>{for(let j=0;j<m;j++){J.T(T0+i++/60);J.step(1/120);J.step(1/120)}},mv=(x,y,v=600)=>{const q={...f};const d=Math.hypot(x-q.x,y-q.y),s=Math.max(1,Math.round(d/(v/60)));for(let j=1;j<=s;j++){f={x:q.x+(x-q.x)*j/s+(R()-.5)*2,y:q.y+(y-q.y)*j/s+(R()-.5)*2};G.tq.push({...f});st()}};
const start=(x,y)=>{f={x,y};G.lock=0;J.start(x,y);J.ven();st(14)};let f;const l0=G.lives;let fast=0;
if(jak==='naraz'){start(c.x-70,c.y+90);mv(c.x,c.y);mv(c.x+20,c.y-20)}
if(jak==='strela'){start(c.x-110,c.y+120);mv(c.x-60,c.y+65);J.rel(Math.atan2(-65,60));st(40)}
if(jak[0]==='k'){const r=48+R()*26,s=R()<.5?1:-1,a0=n<12?Math.atan2(165,196-Z)+(R()-.5):R()*6.28,ov=jak==='kriz'?.35+R()*.3:-(.12+R()*.16),el=.8+R()*.35;const P=a=>[c.x+Math.cos(a)*r*(1+(R()-.5)*.12),c.y+Math.sin(a)*r*el*(1+(R()-.5)*.12)];start(...P(a0));for(let j=1;j<=22;j++)mv(...P(a0+s*(6.283+ov)*j/22),430);fast=(e.bo||0)>0;st(8);fast=fast||(e.bo||0)>0;if(co!=='lampa'){st(50)}}
if(co==='lampa'?jak[0]==='k'||jak==='strela'?fast||e.bo>0:e.p>0:co==='poklad'?D.nes.length||D.got.pk||!D.vec.includes(e):co==='klec'?jak==='naraz'?e.z<3:e.z<=0:e.dead)ok++;if(G.lives<l0)zt++}return Math.round(ok/N*100)+(zt?'/ztrata '+Math.round(zt/N*100):'')}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(400)
    for n in map(int,sys.argv[1].split(',')):
        print('LEVEL',n,'(naraz | kolecko prekrizene | kolecko dojete blizko | strela), % uspechu')
        for co in ['strep','lampa','poklad','klec','ozubec','nuzky','strazce','mrazik','velky','led','dvojce','rampouch']:
            v=[str(pg.evaluate(JS,[n,co,j,int(sys.argv[2])])) for j in('naraz','kriz','kblizko','strela')];print('  %-9s'%co,' | '.join(v),flush=True)
            od=19 if co=='lampa' else 12 # od kterého levelu má kolečko na věc působit
            if co!='rampouch':
                for x in v[1:3]:
                    if n>=od and int(x.split('/')[0])<90:print('  CHYBA: kolečko tu má fungovat');
                    if n<od and co in('strep','lampa','led','dvojce') and int(x.split('/')[0])>15:print('  CHYBA: kolečko tu ještě fungovat nemá')
            if n<29 and int(v[3].split('/')[0])>0:print('  CHYBA: střela tu ještě být nemá')
    print(er);b.close()
