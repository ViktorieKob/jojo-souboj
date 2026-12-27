# návody: projede každou ukázku ve skutečné hře, hlídá kroky, ztráty a přetečení textu
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
si=int(sys.argv[1]);KS=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else None;EN=len(sys.argv)>3
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read()
t=t.replace("let lt=0;","window.J={DN,NOV,DOD,LVD,ddZnam,setLang,step,go,ddKarta,ddUk,set(n,k){ddKn=n;ddNn=[k];ddNi=0},get G(){return G},get sv(){return sv},T(v){if(v!==undefined)T=v;return T}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1)
w,h=[(393,760),(320,568)][si];f=f'/home/claude/jt/n{si}{EN}.html';open(f,'w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(500);E=pg.evaluate;I=[]
    E("e=>{J.sv.lv=31;J.sv.zv={0:1,1:1,2:1};if(e)J.setLang('en')}",EN)
    for n,A in E("()=>Object.entries(J.NOV)"):
        for k in A:
            if KS and k not in KS:continue
            E("([n,k])=>{J.go('game');J.set(+n,k);J.ddKarta()}",[n,k])
            # rychlá simulace celé ukázky
            r=E("""()=>{const g=J.G,S={},ev=[];let i=0,sm=0,lost=0,sp=1;const T0=J.T();while(J.G===g&&i<60*25){J.T(T0+i/60);J.step(1/120);if(J.G!==g)break;J.step(1/120);if(J.G!==g)break;S[g.dm.s]??=+(i/60).toFixed(1);lost=g.lost;sp=Math.min(sp,g.spin);sm=Math.max(sm,g.dd.mam+g.dd.got.pk+g.dd.got.kl+g.dd.got.ne);i++}return{S,t:+(i/60).toFixed(1),lost,mam:sm,lit:g.lm.filter(l=>l.on).length+'/'+g.lm.length,sp:+sp.toFixed(2),dur:g.dur}}""")
            o=E("()=>{const c=document.querySelector('#card'),h=c.querySelector('h1').getBoundingClientRect(),k=c.querySelector('.dkh').getBoundingClientRect(),b=c.querySelector('.dkb').getBoundingClientRect();return[Math.round(k.top),Math.round(b.bottom),c.scrollHeight-c.clientHeight,c.scrollWidth-c.clientWidth,Math.max(...[...c.querySelectorAll('h1')].map(h=>h.scrollWidth-h.clientWidth)),parseInt(h.height)]}")
            print(n,k,r,'text od',o,flush=True)
            if len(sys.argv)>2:
                E("k=>J.ddUk(k)",k);
                for q in range(6):
                    pg.wait_for_timeout(100);E("s=>{for(let i=0;i<s*120;i++)J.step(1/120)}",r['t']/7.5);pg.wait_for_timeout(60);x=f'/home/claude/jt/n.png{si}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    print(E(open('/home/claude/jojo-souboj/testy/pravidla.js').read()));print('chyby',er[:4])
    if I:
        R=-(-len(I)//6);o=Image.new('RGB',(w*6,h*R))
        for i,m in enumerate(I):o.paste(m,(i%6*w,i//6*h))
        o.save(f'/home/claude/jt/n{si}.png')
    b.close()
