# detail každého yoya a provázku v obchodě: tři věci (provázek jedna až dvě), čísla celá vidět, žádný text neuříznutý, žádné dva stejné názvy
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);t=open('/home/claude/jojo-souboj/index.html').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/det.html','w').write(t)
    for w,h in [(667,375),(740,360),(859,395),(1024,768)]:
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/det.html');pg.wait_for_timeout(1100)
        for la in['cs','en']:
            r=pg.evaluate("""async la=>{J.EV(`sv.t={l:1};setLang('${la}');go('shop');0`);const R=[],T=new Set;let n=0;for(const j of[0,1]){const L=J.EV(j?'STR.map(s=>s.id)':'Y.map(y=>y.id)');for(const id of L){J.EV(`${j?'selS':'sel'}='${id}';shopAll=false;tab='${j?'s':'y'}';shopView();0`);await 0;await 0;const k=document.querySelector('#pan .sk9');if(!k){R.push(id+' nic');continue}n++;T.add(k.innerText);const o=k.parentNode,x=[];if(k.offsetTop+k.offsetHeight>o.clientHeight+1)x.push('dole '+(k.offsetTop+k.offsetHeight-o.clientHeight));for(const e of k.querySelectorAll('.skh small,.skh span'))if(e.scrollWidth>e.clientWidth+1)x.push('text '+e.innerText);const m=[...k.querySelectorAll('.skd b')].map(e=>e.innerText);if(new Set(m).size<m.length)x.push('dvakrát '+m);if(!j&&m.length!=3)x.push('počet '+m.length);if(/undefined|NaN|null/.test(k.innerText))x.push('undefined');if(!j&&k.querySelectorAll('.ano').length!=1)x.push('zvýrazněné');if(x.length)R.push(id+': '+x.join(', '))}}J.EV("sel=sv.eq;selS=sv.es;tab='y';shopView();0");return[n,T.size,R.length,R.slice(0,12)]}""",la)
            print(w,la,r,er)
        pg.close()
    b.close()
