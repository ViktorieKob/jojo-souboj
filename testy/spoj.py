# provázek nad yoyem musí být všude jeden: Zkušebna, obchod a hlavní obrazovka s různými provázky
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={go,BY,SBY,STR,set(y,s){sel=y;selS=s},ya(v){yaw=v},get sv(){return sv}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
f='/home/claude/jt/sp.html';open(f,'w',encoding='utf8').write(t);I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' and 'net::' not in m.text else 0);pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file://'+f);pg.wait_for_timeout(500)
    pg.evaluate("()=>{J.sv.lv=60;for(const s of J.STR)J.sv.str[s.id]=1;for(const y in J.BY)J.sv.own[y]=1}")
    for y,s in(('vitraz','pulduha'),('reflektor','neonduha'),('kastan','neonduha'),('start','bavlna'),('start','trikolora'),('start','zatoka'),('reflektor','lanko'),('start','neonka'),('start','perlicka'),('start','zlata'),('start','hrom'),('start','rosa')):
        pg.evaluate("([y,s])=>{J.go('lab');J.set(J.BY[y]?y:'start',s);J.ya(.5)}",[y,s]);pg.wait_for_timeout(450)
        x='/home/claude/jt/sp_.png';pg.screenshot(path=x,clip={'x':90,'y':0,'width':213,'height':400});I.append(Image.open(x).convert('RGB'))
    print('chyby',er[:5]);w,h=I[0].size;o=Image.new('RGB',(w*6,h*2))
    for i,m in enumerate(I):o.paste(m,(i%6*w,i//6*h))
    o.resize((o.width*2//3,o.height*2//3)).save('/home/claude/jt/sp.png');b.close()
