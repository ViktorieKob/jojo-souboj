# ukázky před levelem: kroky se vejdou do tabule, nepřekrývají se a ovladač nezakrývá yoyo stojící na zemi. python3 ukazky_vejdou.py [012 = které displeje] ; 187 ukázek, 3 displeje, česky i anglicky
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={go,SK_,setLang,set(i){skW=i/11|0;skP={i:Math.min(169,(i/11|0)*10+Math.min(9,i%11)),s:1,j:i,dv:0,z:1};skPUI()}};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)")
CH=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for w,h in[((402,874),(375,667),(1024,768))[int(k)] for k in(sys.argv[1] if len(sys.argv)>1 else '012')]:
        open('/home/claude/jt/uv'+str(w)+'.html','w').write(t.replace('env(safe-area-inset-top,0px)','62px').replace('env(safe-area-inset-bottom,0px)','34px') if w==402 else t)
        pg=b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/uv'+str(w)+'.html');pg.wait_for_timeout(700)
        pg.evaluate("()=>{ST_=1;J.SK_();EV('sv.t={l:1};sv.eq=\"donut\";sv.own.donut=1;sv.es=\"vata\";sv.str.vata=1');J.go('sk')}")
        for en in(0,1):
            if en:pg.evaluate("J.setLang('en')")
            # souřadnice jsou už otočené na šířku (hra si je přepočítává sama)
            r=pg.evaluate("""()=>{const o=[];for(let i=0;i<187;i++){J.set(i);const u=document.querySelector('.unp'),bs=[...u.querySelectorAll('[data-kr]')],R=e=>e.getBoundingClientRect(),z=new Set;for(const x of bs){bs.forEach(b=>b.classList.toggle('on',b===x));const l=u.querySelector('.unl'),v=[...u.children].filter(e=>e.offsetHeight);if(R(v[0]).top<R(u).top+4)z.add('nahoře ven');if(l.scrollHeight>l.clientHeight+1)z.add('seznam přetéká');for(let q=1;q<bs.length;q++)if(R(bs[q]).top<R(bs[q-1]).bottom-1)z.add('přes sebe');for(const c of bs)if(c.querySelector('span').offsetHeight>c.offsetHeight)z.add('řádek je nízký')}if(z.size)o.push([i,...z])}return o}""")
            CH+=len(r);print(w,h,'EN' if en else 'CZ','špatně',len(r),r[:12],flush=True)
        # poloha yoya na zemi proti hornímu okraji ovladače, ve všech ukázkách
        r=pg.evaluate("""()=>{J.set(0);const H9=Math.min(innerWidth,innerHeight),q=document.querySelector('.uok').getBoundingClientRect(),y=q.top;return JSON.parse(EV(`(()=>{const o=[];let n=0;for(let i=0;i<187;i++){skW=i/11|0;uvStart(i);for(let w=0;w<UK[i].kr.length;w++){uvSpust(w);let c=0;while(c++<4){T+=1/60;uvKrok(1/60);krok(1/60)}const v=mm(persp(.545,W/H,.5,60),oko([cam.x,cam.y+4.6,16.5],[cam.x,cam.y+.02,0])),m=(x,y)=>{const a=v[1]*x+v[5]*y+v[13],b=v[3]*x+v[7]*y+v[15];return(1-a/b)/2*${H9}};n++;const s=m(P.x,P.y-.75);if(P.gr&&!(s<${y}+2))o.push([i,w,Math.round(s-${y})])}}return JSON.stringify([n,o])})()`))}""")
        CH+=len(r[1]);print(w,h,'kroků',r[0],'yoyo pod ovladačem',len(r[1]),r[1][:12],er[:2],flush=True);CH+=len(er)
    b.close()
print('CHYB',CH)
