# neotevřený balíček: číslo na ikoně Obchodu, po klepnutí je hned nahoře, svítí a jde otevřít; ikona Obchodu není uříznutá. python3 obchod_ceka.py [slozka]
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/oc.html','w').write(t);ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    for w,h in((852,393),(568,320)):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/oc.html');pg.wait_for_timeout(1200);E=lambda s:pg.evaluate("s=>J.G(s)",s)
        for k in('velka','zlato'):
            E(f"sv.t={{}};sv.tu.e=1;sv.pk={{{k}:1}};tab='y';go('menu')");pg.wait_for_timeout(500)
            if len(sys.argv)>1:pg.screenshot(path=f'{sys.argv[1]}/oc_menu{w}.png')
            ok(E("(()=>{const c=$('#n1'),d=c.getContext('2d').getImageData(0,0,160,120).data;for(let i=0;i<160;i++)for(const j of[0,119])if(d[(j*160+i)*4+3]>40)return false;for(let j=0;j<120;j++)for(const i of[0,159])if(d[(j*160+i)*4+3]>40)return false;return d.some(v=>v)})()"),w,'ikona Obchodu je celá');ok(E("!$('#bg').hidden&&$('#bg').textContent==='1'"),w,'číslo na ikoně')
            E("document.querySelector('.nav [data-go=shop]').click()");pg.wait_for_timeout(500);x=f"document.querySelector('.pk.cek [data-pk={k}]')"
            ok(E(f"(()=>{{const b={x};if(!b||b.disabled)return false;const r=b.closest('.pk').getBoundingClientRect(),a=$('#all').getBoundingClientRect();return r.top>=a.top-1&&r.top<a.top+a.height*.5&&document.querySelectorAll('.pk.cek').length===1&&document.querySelectorAll('[data-pk={k}]').length===1}})()"),w,k,'balíček je hned nahoře a jen jednou')
            ok(E("(()=>{const b=document.querySelector('#shop [data-tab=p]'),r=b.getBoundingClientRect();return b.dataset.n==='1'&&r.left>=0&&r.right<=innerWidth})()"),w,'číslo na záložce je vidět')
            if len(sys.argv)>1:pg.screenshot(path=f'{sys.argv[1]}/oc_ob{w}.png')
            E(x+".click()");pg.wait_for_timeout(200);ok(E("scr==='open'&&O.k")==k,w,k,'otevírá se');E("$('#oskip').click()");pg.wait_for_timeout(200);E("O=null;go('menu')");ok(E("$('#bg').hidden"),w,'po otevření číslo zmizí');E("go('shop')");ok(E("!document.querySelector('.pk.cek')&&!document.querySelector('#shop [data-tab=p]').dataset.n"),w,'v obchodě už nic nečeká')
        ch+=len(er);print(er[:2]);pg.close()
    b.close()
print('CHYB',ch)
