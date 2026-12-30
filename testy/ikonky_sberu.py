# ikonky sbíraných věcí v liště levelu a na mapě ve všech světech, vzhled bonbonu. python3 ikonky_sberu.py [složka na snímky]
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)").replace("requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)","if(window.ST_)return;requestAnimationFrame(loop);const dt=Math.min(.03,(t-lt)/1000||0)");open('/home/claude/jt/iks.html','w').write(t);ch=0;I=[];M=[]
D=sys.argv[1] if len(sys.argv)>1 else ''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':874,'height':402},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/iks.html');pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ST_=1;J.G(\"sv.t={l:1};sv.eq='donut';sv.own.donut=1;SK_();go('sk')\");document.querySelector('#skn').hidden=true}")
    im="[...document.querySelectorAll('%s')].map(e=>[e.naturalWidth,Math.round(e.getBoundingClientRect().width)])"
    for w in range(17):
        r=pg.evaluate("w=>{EV(`(()=>{skW=${w};hraj(${w*10});Q.zl[0]=1;Q.bo=3;hu();cam.x=P.x+3;kresli(1/60)})()`);for(const q of['#skz','#skn'])document.querySelector(q).style.display='none';document.querySelector('#skh2').hidden=false;document.querySelector('#sk').className='p';document.querySelector('#skh2').style.cssText='opacity:1!important;display:flex!important;z-index:9';return[document.querySelector('#skb').textContent,document.querySelector('#skb img')?.src.length,document.querySelector('#skb img')?.alt,getComputedStyle(document.querySelector('#skl')).getPropertyValue('--zi').length,document.querySelectorAll('#skl .y').length,document.querySelector('#skh').getBoundingClientRect().right<innerWidth]}",w)
        ok=r[0].strip().startswith('3 / ') and (r[1] or 0)>1500 and r[2] and r[3]>1500 and r[4]==1 and r[5];ch+=not ok
        if not ok:print('CHYBA svět',w+1,r)
        if D:
            pg.wait_for_timeout(560);pg.screenshot(path=D+'/x.png',clip={'x':60,'y':0,'width':480,'height':62});I.append(Image.open(D+'/x.png').convert('RGB'))
    if D:
        pg.evaluate("()=>{const c=document.createElement('canvas');c.width=1500;c.height=600;c.id='zk9';c.style='position:fixed;left:0;top:0;z-index:99999;width:750px;height:300px;background:#2a1626';document.body.append(c);const x=c.getContext('2d');J.G(\"window.kC=(i,a)=>kusC('bon',i,300,1,a,2.2)\");for(let i=0;i<5;i++)for(let j=0;j<2;j++)x.drawImage(kC(i,j?.9:.15),i*300,j*300)}");pg.locator('#zk9').screenshot(path=D+'/bonbon.png');pg.evaluate("document.querySelector('#zk9').remove()")
    for w in(0,1):
        r=pg.evaluate("w=>{ST_=0;J.G(\"sv.t={l:1};go('svs');requestAnimationFrame(loop)\");return 1}",w) if w==0 else pg.evaluate("()=>{document.querySelector('[data-svk=\"1\"]').click();return 1}")
        pg.wait_for_timeout(700);r=pg.evaluate(im%'#svp .ikv');print('mapa',w+1,r)
        if not r and w==0:ch+=1;print('CHYBA mapa')
        if D:pg.screenshot(path=D+'/mapa%d.png'%w)
    print(er[:3]);b.close()
if I:
    W,H=I[0].size;o=Image.new('RGB',(W*2,H*9))
    for k,m in enumerate(I):o.paste(m,(k%2*W,k//2*H))
    o.save(D+'/listy.png')
print('CHYB',ch+len(er))
