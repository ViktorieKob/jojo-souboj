# štítky yoyí: každé yoyo má štítek, štítek sedí se skutečnou hodnotou a výběr ukáže přesně ta správná. Česky i anglicky, vejde se to
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);t=open('/home/claude/jojo-souboj/index.html').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)").replace("kup=y=>vHre(y)&&(","kup=y=>1||(",1);open('/home/claude/jt/st.html','w').write(t);ch=0
    for w,h in [(568,320),(667,375),(859,395),(1024,768)]:
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/st.html');pg.wait_for_timeout(1100);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
        for la in['cs','en']:
            E(f"lset('yoyo-ikonky',{{y:1,s:1}});setLang('{la}');sv.t={{l:1}};shopAll=true;tab='y';stF=-1;go('shop');0")
            r=E("""(()=>{const S=SK_(),q=SBY.bavlna,own=sv.own;sv.own={};const V={};for(const y of Y)V[y.id]=S.vyb(y,q);sv.own=own;const bez=Y.filter(y=>stI(y)<0).map(y=>y.n),spat=Y.filter(y=>{const i=stI(y),k=STI[i]?.[0],A=Y.filter(z=>z.r===y.r).map(z=>V[z.id][k]);return !(V[y.id][k]>A.reduce((a,b)=>a+b,0)/A.length)}).map(y=>y.n);return JSON.stringify([bez,spat])})()""")
            pr=pg.evaluate("[...document.querySelectorAll('.stf button,.sti,#all .t')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,30))")
            F=[]
            for i in range(6):
                pg.evaluate(f"document.querySelector('[data-stf=\"{i}\"]').click()");F.append(E(f"JSON.stringify([document.querySelectorAll('#all .t').length,Y.filter(y=>stI(y)==={i}).length,new Set([...document.querySelectorAll('#all .sti')].map(e=>e.innerText)).size,document.querySelector('.stf').getBoundingClientRect().right<=innerWidth+1?0:1])"))
            pg.evaluate("document.querySelector('[data-stf=\"-1\"]').click()");n=pg.evaluate("document.querySelectorAll('#all .t').length")
            print(w,la,r,'přetéká',len(pr),pr[:4],F if w==859 else '',n,er)
        pg.close()
    b.close()
