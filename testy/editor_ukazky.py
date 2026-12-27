# Ukázky schopností v editoru: každý speciál, stálá schopnost i vlastnost provázku má scénku v aréně. Vypíše, co se v ní stalo, a složí obrázky. python3 editor_ukazky.py SIZE cs|en
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
D='/home/claude/jt/';sz=int(sys.argv[1]);en=sys.argv[2]=='en';vw,vh=[(395,800),(320,568)][sz];I=[]
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={go,setLang,noveO,edDemo,azEdKresli,edUI,AZA,PAS,SFX,epUI:typeof epUI==='undefined'?0:epUI,k(v){edKd=v},T(v){T+=v},st(d){azEdV9(()=>azKrok(d));return!AZ.eKon},vyb(d,k){if(d==='ab'||d==='pas'){edT='o';edUI();document.querySelector(`#edp [data-vb=${d}][data-v=${k}]`).click()}else{edT='f';edUI();document.querySelector(`#edp [data-pf='${k}']`).click()}},cls(){g.fillStyle='#0a0709';g.fillRect(0,0,W,H)},get AZ(){return AZ},get sv(){return sv},get scr(){return scr}};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:90%}",1)
open(D+f'eu{sz}.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':vw,'height':vh});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}eu{sz}.html');pg.wait_for_timeout(400)
    if en:pg.evaluate("J.setLang('en')")
    pg.evaluate("J.sv.t.l=1;J.sv.tu.e=1;window.ST=1");pg.wait_for_timeout(60);se=set()
    for typ in('y','s'):
        pg.evaluate("k=>{J.go('ed');J.k(k);J.noveO(1)}",typ);pg.wait_for_timeout(150)
        for d,k in pg.evaluate("t=>t==='y'?[...Object.keys(J.AZA).map(k=>['ab',k]),...Object.keys(J.PAS).map(k=>['pas',k])]:[['fx',''],...Object.keys(J.SFX).map(k=>['fx',k])]",typ):
            r=pg.evaluate("""([d,k])=>{J.vyb(d,k);const A=J.AZ;if(!A||!A.ed)return'NEBĚŽÍ';const n0=A.E.length,p0=A.P.length;let t=0,f=0;while(t<16){t+=.02;J.T(.02);if(!J.st(.02))break;if(!f&&(A.sp9||A.ch||A.dz))f=t;if(f&&t>f+(d==='ab'?1.5:.5)||!f&&t>1.6&&d==='pas'&&!/finis|life|crit|fl2|hold|free|navrat/.test(k)||!f&&t>1&&/crit|fl2|hold|free/.test(k))break}if(A.sp9)A.sp9.t=t-f;J.cls();J.azEdKresli(.016);J.cls();J.azEdKresli(.016);return[t.toFixed(1),'na začátku',n0,p0]}""",[d,k]);x=D+f'eu_{sz}.png';pg.screenshot(path=x);m=Image.open(x).convert('RGB');y1=pg.evaluate("document.querySelector('#edp').getBoundingClientRect().top");I.append(m.crop((0,40,vw,int(y1))))
            q=pg.evaluate("""()=>{const A=J.AZ,z=A.V.zi;let t=0;while(t<16&&!A.eKon){J.T(.02);J.st(.02);t+=.02}const o=[A.ch,A.E.filter(e=>e.hp>0).length,A.P.length,A.cn,A.nab,+A.e.toFixed(2),A.zi+'/'+z,+t.toFixed(1)];J.azEdKresli(.016);return[...o,J.AZ!==A&&J.AZ.ed===A.ed]}""")
            print(d,k,r,'| smyček',q[0],'zbylo',q[1],'sklenic',q[2],'coinů',q[3],'korálků',q[4],'věnec',q[5],'životy',q[6],'délka',q[7],'opakuje',q[8])
    print('chyby',er);w,h=I[0].size;n=9;R=-(-len(I)//n);o=Image.new('RGB',(w*n,h*R))
    for i,m in enumerate(I):o.paste(m,(i%n*w,i//n*h))
    o.resize((o.width//2,o.height//2)).save(D+f'eu{sz}.png');b.close()
