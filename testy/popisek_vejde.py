# popisek pod názvem yoya (vzácnost, „s tímhle hraješ“, Design: přezdívka) se musí vejít celý a nepřekrývat název: jeviště i obchod, nejdelší názvy a přezdívky. python3 popisek_vejde.py [snimek.png|-] [844x390 …]
import sys
Z=[tuple(map(int,q.split('x'))) for q in(sys.argv[2:] or['844x390','1000x460','667x375','568x320','1280x720','395x859','320x568'])]
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';I=[];ch=0;PN='pov'+str(Z[0][0])+'.html'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1).replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)").replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1);open(D+PN,'w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);er=[]
    for w,h in Z:
        for la in('cs','en'):
            pg=b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}{PN}');pg.wait_for_timeout(500)
            pg.evaluate('()=>{ST_=1}');r=pg.evaluate("""async la=>{J.EV(`sv.t={l:1,k:1};setLang('${la}');0`);const R=[];let n=0;const S=(k,e)=>{n++;const b=e.querySelector('b'),s=e.querySelector('span');if(!b||!s)return R.push(k+' chybí');const g=document.createRange(),q=x=>{g.selectNodeContents(x);return g.getBoundingClientRect()},A=q(b),B=q(s),P=e.getBoundingClientRect();if(A.right>B.left+1&&A.left<B.right-1&&A.bottom>B.top+3&&B.bottom>A.top+3)R.push(k+' překryv');if(s.scrollWidth>s.clientWidth+1||B.right>P.right+2)R.push(k+' uříznuto '+s.innerText);if(b.scrollWidth>b.clientWidth+1||A.right>P.right+2)R.push(k+' název '+b.innerText);};
             J.EV("window.ID9=Y.filter(y=>!y.u).sort((a,b)=>b.n.length-a.n.length).slice(0,9).map(y=>y.id)");await document.fonts.ready;
             for(const nv of[0,'Kája','Wmwmwm Mwmwmwmwmwm'])for(const id of ID9){J.EV(`BY['${id}'].nvr=${nv?`'${nv}'`:'undefined'};sv.own['${id}']=1`);
              for(const eq of nv===0?['start']:[id,'start']){J.EV(`sv.eq='${eq}';if(scr!=='vys')go('vys');vT='y';vY='${id}';vUI();0`);const v=document.querySelector('#vp');S('jeviště '+id+(nv||''),v.querySelector('.vh1'));await 0;J.EV('skVejde();0');const k=v.querySelector('.sk9'),d=k?k.offsetTop+k.offsetHeight-v.clientHeight:0;if(d>1)R.push('jeviště '+id+(nv||'')+' přetéká '+d)}}
             J.EV("go('shop')");for(const id of ID9){J.EV(`sel='${id}';shopAll=false;tab='y';shopView();0`);const e=document.querySelector('#pan .hd');if(e)S('obchod '+id,e.querySelector('div'));}
             return[n,R.length,[...new Set(R)].slice(0,6)]}""",la);ch+=r[1];print(w,h,la,r,flush=True)
            if la=='cs' and len(sys.argv)>1 and sys.argv[1]!='-':
                for y,nv in(('faraon','Kája'),('faraon','Wmwmwm Mwmwmwmwmwm')):
                    pg.evaluate('()=>{ST_=0;J.EV("requestAnimationFrame(loop)")}');pg.evaluate("([y,n])=>{J.EV(`BY['${y}'].nvr='${n}';sv.eq='${y}';go('vys');vT='y';vY='${y}';vUI();0`)}",[y,nv]);pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/w9/pov{Z[0][0]}.png');I.append(Image.open(f'/tmp/w9/pov{Z[0][0]}.png').convert('RGB').resize((int(w*420/h),420)))
            pg.close()
    b.close()
if I:
    o=Image.new('RGB',(max(I[k].width+I[k+1].width for k in range(0,len(I),2)),420*len(I)//2))
    for k,m in enumerate(I):o.paste(m,(I[k-1].width if k%2 else 0,k//2*420))
    o.save(sys.argv[1])
print('CHYB',ch+len(er),er[:2])
