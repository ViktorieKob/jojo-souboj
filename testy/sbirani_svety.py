# animace sbírání: v každém světě běžný kousek, zlatý, tajný i srdíčko; nic nespadne a všechno po sobě uklidí. python3 sbirani_svety.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/sbs.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':667,'height':375});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/sbs.html');pg.wait_for_timeout(800)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.t={l:1};sv.eq='donut';sv.own.donut=1;SK_();go('sk')\");document.querySelector('#skn').hidden=true;for(const e of document.querySelectorAll('#sk .sko,#skh2,#skr,#skk'))e.style.display='none'}")
    for w in range(17):
        pg.evaluate("w=>EV(`(()=>{skW=${w};DE=0;STAV_=-1;level(${w?w*10+1:0});novy();ST='hra';L.mr=[];L.vo=[];L.bo.length=0;cam.x=P.x+1.7;cam.y=2.35})()`)",w)
        for zl in(0,1):
            pg.evaluate("([z])=>{J.G('g.clearRect(0,0,W,H)');EV(`(()=>{SB1=[];FXp=[];Q.ZL9=[];const x=P.x+1.5,y=P.y+1.1;if(${z})sbRoz(x,y,0,1);else sbVzal({x,y,i:1});for(let i=0;i<${z?13:9};i++){T+=1/60;FR=[];GW=[];sbKr(1/60);for(const f of FXp){f.t+=1/60;f.x+=f.vx/60;f.y+=f.vy/60}}FXp=FXp.filter(f=>f.t<f.l);kresli(1/60)})()`)}",[zl])
            if len(sys.argv)>1:pg.screenshot(path='/tmp/w9/sbs1.png');I.append(Image.open('/tmp/w9/sbs1.png').convert('RGB').crop((150,60,480,300)))
        r=pg.evaluate("()=>EV(`(()=>{sbCel(SBN(SW)[2],P.x+1,P.y+1,C.zl);sbCel('srd',P.x-1,P.y+1,C.cer);const n=SB1.length,vel=SB1.every(p=>p.s<=1.3&&(p.q.includes('_k')||p.s<=1&&(p.s<.4||p.q==='obal9')));for(let i=0;i<150;i++){T+=1/60;FR=[];GW=[];sbKr(1/60)}return[n>0,vel,!SB1.length&&!Q.sb9.length&&!Q.ZL9.length&&!Q.CE9.length]})()`)")
        if not all(r):ch+=1;print('CHYBA svět',w+1,r)
    print(er[:3]);b.close()
if I:
    W,H=I[0].size;o=Image.new('RGB',(W*6,H*-(-len(I)//6)))
    for k,m in enumerate(I):o.paste(m,(k%6*W,k//6*H))
    o.save(sys.argv[1])
print('CHYB',ch+len(er))
