# Mapa světů v aréně: hlavní stránka, mapa, výběr levelu, výhra, další level přes mapu, konec světa a yoyo světa, uložení do účtu. python3 arena_mapa.py SIZE cs|en
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=sys.argv[2]=='en';vw,vh=[(393,760),(320,568)][sz];I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={go,azStart,azKonec,setLang,stav,vem,mSvet,mSel,save,get AZ(){return AZ},get sv(){return sv},get scr(){return scr},get m(){return[mW,mI]}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'am{sz}.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}am{sz}.html');pg.wait_for_timeout(500)
    E=pg.evaluate
    if en:E("J.setLang('en');J.go('menu')")
    def sn(w=900):
        pg.wait_for_timeout(w);x=D+f'am_{sz}.png';pg.screenshot(path=x);I.append(Image.open(x).convert('RGB'))
    sn();pg.click('#mapb');sn(1500);print('mapa',E("[J.scr,...J.m]"));E("J.mSel(1)");sn();print('level 2 zamčený',E("document.querySelector('#mp .go').disabled"))
    E("J.mSvet(1)");sn(1800);E("J.mSvet(3)");sn(1800);E("J.mSvet(0)");E("J.mSel(0)");pg.wait_for_timeout(500);pg.click('#mp .go');pg.wait_for_timeout(500);print('hraju',E("[J.scr,J.AZ.i]"))
    pg.click('#azd [data-az=j]');pg.wait_for_timeout(200);E("J.azKonec(1)");pg.wait_for_timeout(1700);sn(100);pg.click('#card [data-az=n]');sn(1800);print('po výhře',E("[J.scr,...J.m,J.sv.lv]"))
    E("for(let i=2;i<10;i++)J.sv.az2[i]=[1,1,0];J.sv.lv=10;J.save();J.go('map')");sn(1500)
    E("J.azStart(9,1)");pg.wait_for_timeout(300);E("J.AZ.k=0;J.azKonec(1)");pg.wait_for_timeout(1800);pg.click('#card [data-az=s]');sn(1500);print('konec světa',E("[J.scr,!!J.sv.own.reflektor,J.sv.lv]"));sn(4500);print('po oslavě',E("J.scr"))
    E("J.go('map')");sn(1500);print('mapa po světě',E("J.m"));E("J.mSvet(0)");sn(1500)
    E("J.go('vys')");sn(1200);E("document.querySelector('#vp').scrollTop=900");sn(300)
    # otočení na další level i v testovacím režimu, kde se výhra neukládá
    for n in(12,20,13):
        if n==20:continue
        E(f"window.__a=J.sv.t.l;J.sv.t.l=1;J.azStart({n-1},1)");pg.wait_for_timeout(200);E("J.azKonec(1)");pg.wait_for_timeout(1700);pg.click('#card [data-az=%s]'%('n' if n==12 else 's'));pg.wait_for_timeout(1700);print('po výhře',n,'v testu ukazuje level',E("J.m[0]*10+J.m[1]+1"));E("J.sv.t.l=window.__a")
    print('účet nese postup',E("Object.keys(J.stav().az2).length"),'sloučení se starým účtem',E("(()=>{const o=JSON.parse(JSON.stringify(J.stav()));delete o.az2;J.vem(o);return Object.keys(J.sv.az2).length})()"))
    for h in(0,1):E(f"J.sv.hr={h};J.go('menu')");pg.wait_for_timeout(200);E("J.go('map')");pg.wait_for_timeout(400);print('hra',h,'mapa',E("[J.scr,document.querySelector('#mp').innerText.slice(0,60)]"))
    print('chyby',er);w,h=I[0].size;n=7;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width//2,o.height//2)).save(D+f'am{sz}.png');b.close()
