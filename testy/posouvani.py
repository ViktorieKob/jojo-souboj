# Nic se nesmí dát posunout do strany jen o kousek. Projde všechny obrazovky, klepne na každý druh tlačítka a hledá místa, která jdou posouvat, i když to nemá smysl.
# python3 posouvani.py [šířka výška]   telefon na výšku, hra otočená, s výřezem jako na iPhonu
import sys,json
from playwright.sync_api import sync_playwright
CAST=int(sys.argv[3]) if len(sys.argv)>3 else -1
VEL=[(402,874,62,34),(375,667,20,0),(360,740,24,0),(874,402,0,21)] if len(sys.argv)<3 else [(int(sys.argv[1]),int(sys.argv[2]),62,34)]
Z=[('menu',"go('menu')"),('svs',"go('svs')"),('sb',"go('sb')"),('vys',"go('vys')"),('shop seznam',"shopAll=true;tab='y';go('shop')"),('shop detail',"tab='y';go('shop');detail('y','citronek');shopView()"),('shop provázek',"tab='s';go('shop');detail('s','lekorice');shopView()")]
Z+=[(f'shop {k}',f"shopAll=true;tab='{k}';go('shop')") for k in('s','st','sv','po','p')]
Z+=[(f'vys {k}',f"go('vys');vT='{k}';vUI()") for k in('s','st','sv','po')]
Z+=[(f'editor {k}',f"go('ed');schovejO();ven('');edKd='{k}';edAu='v';edUI()") for k in('y','s','st','sv','po')]
Z+=[(f'editor nové {k} {t}',f"go('ed');edKd='{k}';noveO(1);edT='{t}';uiO()") for k,T in(('y','smvkhogu'),('s','zbhfgu'),('st','zgu'),('sv','zgu'),('po','zgu')) for t in T]
Z+=[('level',"go('sk')"),('karta',"go('menu');$('#card').hidden=false")]
if 0<=CAST<100:Z=Z[CAST::6]
RYCH='rychle' in sys.argv
SCAN=r"""()=>{const R=[];for(const e of document.querySelectorAll('#a *')){if(!e.clientWidth||!e.clientHeight)continue;const c=getComputedStyle(e);if(c.visibility==='hidden')continue;const dx=e.scrollWidth-e.clientWidth,dy=e.scrollHeight-e.clientHeight,X=/auto|scroll/.test(c.overflowX),Y=/auto|scroll/.test(c.overflowY),j=(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).join('.'):'')||e.tagName;
 if(X&&dx>0){const pruh=c.display.includes('flex')&&c.flexDirection==='row'&&c.flexWrap==='nowrap'||c.overflowY==='hidden';if(!pruh||dx<24)R.push(j+' ↔'+dx+(pruh?' pruh':''))}if(Y&&dy>0&&dy<12)R.push(j+' ↕'+dy)}return R}"""
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1)
C={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for w,h,a,d in VEL:
        open(f'/home/claude/jt/pos{CAST}.html','w').write(t.replace('env(safe-area-inset-top,0px)',f'{a}px').replace('env(safe-area-inset-bottom,0px)',f'{d}px'))
        pg=b.new_page(viewport={'width':w,'height':h},has_touch=True);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:160]));pg.on('dialog',lambda q:q.dismiss());pg.route('**fonts.g*/**',lambda r:r.abort())
        pg.goto(f'file:///home/claude/jt/pos{CAST}.html');pg.wait_for_timeout(900);n=0
        E=lambda s:pg.evaluate("s=>{try{J.EV(s+';0')}catch(e){return String(e)}}",s)
        def najdi(kde):
            for r in pg.evaluate(SCAN):C.setdefault(r,set()).add(f'{w}: {kde}')
        def zac(js):
            E("$('#card').hidden=true;sv.t={l:1,e:1,c:1,k:1};lset('yoyo-ikonky',{})");return E(js)
        for nm,js in Z:
            q=zac(js);pg.wait_for_timeout(90)
            if q:print('NEJDE',nm,q);continue
            najdi(nm);n+=1
            if nm=='karta' or RYCH:continue
            K=pg.evaluate("""()=>{const s=new Set,R=[];[...document.querySelectorAll('#a button')].forEach((e,i)=>{if(!e.offsetParent||e.disabled)return;const k=e.closest('[id]')?.id+Object.entries(e.dataset).map(([a,v])=>a+(['a','e','et','go','ek','ea','tab','vb'].includes(a)?v:'')).join();if(/smaz|odNuly|reset|nula/.test(k)||s.has(k))return;s.add(k);R.push([i,k])});return R}""")
            for i,k in K:
                if nm.startswith('editor nové') and not any(x in k for x in('vb','data','e')):continue
                zac(js);pg.evaluate("i=>document.querySelectorAll('#a button')[i]?.click()",i);pg.wait_for_timeout(45);najdi(nm+' → '+k);n+=1
        print(w,h,'stavů',n,'chyby',er[:4]);pg.close()
    b.close()
for r,s in sorted(C.items(),key=lambda q:-len(q[1])):print(len(s),r,'|',' ; '.join(sorted(s,key=len)[:3])[:230])
print('NÁLEZŮ',len(C))
