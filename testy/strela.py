# level na střelu: hráč vyletí ze středu k nejhustšímu místu a za jízdy pustí. Použití: strela.py LEVEL
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read();i=t.rindex("requestAnimationFrame(loop)");t=t[:i]+"0"+t[i+27:]
t=t.replace("let lt=0;","window.J={LVD,go,newG,BY,step,shoot,TOP,W:()=>W,FL:()=>FL,ddHot,ddCile,get G(){return G},get sv(){return sv},T(v){T=v},zac(x,y){doStredu();G.tq=[{x,y}];G.st='out'}};let lt=0;",1)
open('/home/claude/jt/st.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':760});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/st.html');pg.wait_for_timeout(300)
    print(pg.evaluate("""n=>{const o=[];for(let k=0;k<12;k++){J.sv.lv=60;J.sv.mo=0;J.go('game');J.newG('run',J.BY.start,n);const G=J.G;let T=0,w=0;while(!G.over&&T<100){T+=1/60;J.T(T);w-=1/60;if(G.st==='rest'&&w<0){const q=G.q;let b=0,ba=0;for(let i=0;i<24;i++){const a=i*.262,c=G.en.filter(e=>!e.dead).filter(e=>{const x=e.x-q.x,y=e.y-q.y,u=x*Math.cos(a)+y*Math.sin(a),v=Math.abs(-x*Math.sin(a)+y*Math.cos(a));return u>70&&u<300&&v<34}).length;if(c>b){b=c;ba=a}}if(b>=2){ba+=(Math.random()-.5)*.25;G.sa=ba;J.zac(q.x+Math.cos(ba)*60,q.y+Math.sin(ba)*60);G.sw=.16}}if(G.st==='out'&&(G.sw-=1/60)<0){G.lock=0;J.shoot(G.sa);w=.8}J.step(1/120);if(!G.over)J.step(1/120)}o.push([J.ddHot()?'výhra':'prohra',G.dd.stn||0,T.toFixed(0)+' s'].join(' '))}return o}""",int(sys.argv[1])));b.close()
