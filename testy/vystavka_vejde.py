# Vejde se panel vlastností ve výstavce vždycky? Všechna yoya a provázky, víc telefonů i s výřezem nahoře a lištou dole, každá věta po klepnutí.
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);er=[]
    for vw,vh,a,d in((395,859,59,34),(393,760,0,0),(320,568,20,0),(375,667,20,0),(430,932,59,34),(360,640,24,0)):
        t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace('env(safe-area-inset-top,0px)',f'{a}px').replace('env(safe-area-inset-bottom,0px)',f'{d}px').replace("let lt=0;","window.J={go,setLang,BY,SBY,vsel(t,id){vT=t;if(t==='y')vY=id;else vS=id;vUI()},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
        open(D+'vv.html','w',encoding='utf8').write(t)
        for L in('cs','en'):
            pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}vv.html');pg.wait_for_timeout(400)
            if L=='en':pg.evaluate("J.setLang('en')")
            pg.evaluate("J.sv.t.l=1;J.sv.t.k=1;J.go('vys');J.vsel('y','start')");pg.wait_for_timeout(500)
            print(vw,vh,L,pg.evaluate("""()=>{const q=s=>document.querySelector(s),z=[],V=new Set();let n=0;for(const[t,B]of[['y',J.BY],['s',J.SBY]])for(const k in B){if(B[k].u)continue;J.vsel(t,k);const e=q('#vp');for(const b of[null,...e.querySelectorAll('[data-az=i]')]){if(b)b.click();n++;const r=e.getBoundingClientRect(),m=q('#vm').getBoundingClientRect(),x=q('#vb').getBoundingClientRect();V.add(Math.round(r.top));if(e.scrollHeight>e.clientHeight+1||r.bottom>x.top+1||m.height<100)z.push(k);e.scrollTop=50;if(e.scrollTop)z.push('posun '+k)}}return[n+' stavů',z.length+' špatně',z.slice(0,4),'začátek panelu',[...V],'jeviště',Math.round(q('#vm').getBoundingClientRect().height)]}"""))
            if L=='cs':
                pg.evaluate("J.vsel('y','reflektor')");pg.wait_for_timeout(900);pg.screenshot(path='/tmp/v.png');m=Image.open('/tmp/v.png').convert('RGB');I.append(m)
            pg.close()
    print('chyby',er);h=max(i.height for i in I);o=Image.new('RGB',(sum(i.width+20 for i in I),h));x=0
    for i in I:o.paste(i,(x,0));x+=i.width+20
    o.resize((o.width//2,o.height//2)).save(D+'vv.png');b.close()
