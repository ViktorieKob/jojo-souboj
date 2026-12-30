# obrazovka před levelem: vejde se všechno, ve všech levelech, obou jazycích a na všech velikostech? python3 pred_levelem.py [snímky]
import sys,json
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={go,EV:s=>eval(s)};let lt=0;function loop(t)").replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1);open('/home/claude/jt/pl9.html','w').write(t)
JS="""(()=>{const Z=[],e=$('#skn');for(let i=0;i<SK_().LVS.length;i++){skL=i;skP={i,s:2,j:0};skW=i/10|0;try{skPUI()}catch(x){Z.push([i+1,'CHYBA '+x]);continue}const z=[];for(const q of e.querySelectorAll('.unq')){if(q.scrollHeight>q.clientHeight+1)z.push('sloupec '+(q.scrollHeight-q.clientHeight))}for(const v of e.querySelectorAll('.unv')){const s=v.querySelector('span');if(s.offsetHeight>v.clientHeight+1)z.push('řádek '+s.textContent.slice(0,30)+' +'+(s.offsetHeight-v.clientHeight))}const r=e.querySelector('.r'),t=e.querySelector('.unt'),u=e.querySelector('.und');if(t.offsetTop+t.offsetHeight+r.offsetTop>u.offsetTop)z.push('hlavička '+(t.offsetTop+t.offsetHeight+r.offsetTop-u.offsetTop)+' '+t.textContent.slice(0,40));if(r.scrollWidth>r.clientWidth+1)z.push('hlavička šířka');if(z.length)Z.push([i+1,z.join('; ')])}return JSON.stringify(Z)})()"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);n=0
    for vw in[(395,859),(320,568),(375,667),(360,740),(430,932),(768,1024)]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl9.html');pg.wait_for_timeout(700);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
        for l in('cs','en'):
            for y,s in(('donut','bavlna'),('start','bavlna')):
                E(f"setLang('{l}')");E(f"sv.eq='{y}';sv.es='{s}';sv.own.donut=1;sv.str.levandule=1;sv.t={{l:1}};skL=11;go('sk')");pg.wait_for_timeout(300)
                E("skPred(11);skP.s=2;SK_().uvStop();skPUI()");pg.wait_for_timeout(200);R=json.loads(E(JS));n+=len(R);print(vw,l,y,len(R),R[:4])
                if y=='start':# všechna yoya a všechny provázky, kvůli dlouhým jménům a popisům speciálů
                    q=json.loads(E("(()=>{const Z=[],e=$('#skn');for(const[k,A]of[['eq',Y],['es',STR]])for(const o of A){sv[k]=o.id;sv[k==='eq'?'own':'str'][o.id]=1;skP={i:12,s:2,j:0};skPUI();const d=[...e.querySelectorAll('.unv')].map(v=>v.querySelector('span').offsetHeight-v.clientHeight).filter(q=>q>1);if(d.length)Z.push([o.n,d])}return JSON.stringify(Z)})()"));n+=len(q);print('   yoya a provázky',len(q),q[:6])
                if len(sys.argv)>1 and y=='donut':E("skP={i:%d,s:2,j:0};skPUI()"%(13 if l=='en' else 60));pg.wait_for_timeout(200);pg.screenshot(path=f'/tmp/w9/pl_{vw[0]}_{l}.png')
        if er:print(er[:2]);n+=1
        pg.close()
    print('HOTOVO chyb',n);b.close()
