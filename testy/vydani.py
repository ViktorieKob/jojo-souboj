# co je venku: zámky světů a levelů, nápis Coming soon, správa, uložení na (napodobený) server, hráč to dostane, stará verze hry se nerozbije
import json,subprocess
from playwright.sync_api import sync_playwright
C='/home/claude/jojo-souboj/index.html';U='https://test.github.io/yoyo/'
def html(p):return p.replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1)
NOVA=html(open(C,encoding='utf8').read());STARA=html(subprocess.run(['git','-C','/home/claude/jojo-souboj','show','13be9e2:index.html'],capture_output=True,text=True).stdout)
VYDANO=lambda D:D[0]['data']['vy']['v'][5]==0
DB=[];CH=[]
K=lambda pg,q:pg.evaluate("q=>{const e=document.querySelector(q);if(!e)throw Error('není '+q);e.click()}",q)
def chyba(k,x):
    if not x:CH.append(k);print('CHYBA',k)
with sync_playwright() as p:
    def zavri(q):
        if q.er:CH.append('js');print(q.er[:3])
        q.context.browser.close()
    def hra(t,nesmi=0,w=402,h=874):
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':w,'height':h});pg=c.new_page();pg.er=[];pg.on('pageerror',lambda e:pg.er.append(str(e.stack)[:300]))
        def f(r):
            u=r.request.url
            if u.startswith(U):return r.fulfill(body=t,content_type='text/html') if u==U else r.fulfill(status=404,body='')
            if 'yoyo_vitrina' in u:return r.fulfill(json=DB)
            if 'yoyo_navrh_uloz' in u:
                d=r.request.post_data_json
                if nesmi:return r.fulfill(json={'chyba':'NESMI'})
                DB[:]=[q for q in DB if q['id']!=d['p_id']]+[{'id':d['p_id'],'data':d['p_data'],'stav':d['p_stav']}];return r.fulfill(json={'stav':1})
            if 'supabase' in u:return r.fulfill(json={'chyba':'RELACE'})
            return r.abort()
        c.route('**/*',f);pg.goto(U,wait_until='commit',timeout=90000);pg.wait_for_function('!!(window.J&&J.EV)',timeout=60000,polling=200);pg.wait_for_timeout(1300);pg.E=lambda s:pg.evaluate("s=>J.EV(s)",s)
        if DB and t is NOVA:pg.wait_for_function("J.EV('!!VYD')",timeout=20000,polling=200)
        return pg
    def foto(pg,n):pg.wait_for_timeout(700);pg.screenshot(path=f'/tmp/w9/vy{n}.png');subprocess.run(['mogrify','-rotate','-90',f'/tmp/w9/vy{n}.png'])
    a=hra(NOVA)
    chyba('bez nastavení je vše venku',a.E("Array.from({length:skVse()},(_,i)=>veL(i)).every(Boolean)"))
    a.E("sv.tu.e=1;save();testCard();0");K(a,'[data-vk=otevri]');foto(a,0);chyba('seznam od začátku a posouvá se',a.evaluate("(()=>{const l=document.querySelector('.vyl'),c=document.querySelector('#card');return l.offsetHeight<=c.clientHeight&&l.scrollHeight>l.clientHeight+50&&l.scrollWidth<=l.clientWidth&&c.scrollHeight<=c.clientHeight+1})()"))
    for w in range(5,17):K(a,f'[data-vw="{w}"]')
    K(a,'[data-vl="23"]');K(a,'[data-vl="49"]');foto(a,1)
    K(a,'[data-vk=vsem]');chyba('nepřihlášená neuloží',not DB and 'přihlášená' in a.inner_text('.vym'))
    a.E("acc={id:1,k:'t',m:'viktorka'};0");K(a,'[data-vk=vsem]');a.wait_for_timeout(400);foto(a,2);chyba('uloženo',len(DB)==1 and DB[0]['data']['vy']['v'][:7]==[1023,1023,1023-8,1023,511,0,0]);print(DB)
    a.E("acc=null;0")
    a.E("vyOtevri();0");K(a,'[data-vw="5"]');K(a,'[data-vk=ja]');chyba('zkouška jen u mě',a.E("veL(50)") and VYDANO(DB));K(a,'[data-vk=zrus]');chyba('zrušeno',not a.E("veL(50)"));K(a,'[data-vk=zpet]')
    zavri(a)
    x=hra(NOVA,1);x.E("sv.tu.e=1;acc={id:2,k:'t',m:'cizi'};vyOtevri();0");K(x,'[data-vk=vsem]');x.wait_for_timeout(300);chyba('cizí účet neuloží','nesmí' in x.inner_text('.vym'))
    zavri(x);h=hra(NOVA);h.wait_for_timeout(1200);V=lambda s:h.E(s);0
    chyba('hráč má 48 levelů',V("Array.from({length:skVse()},(_,i)=>veL(i)).filter(Boolean).length")==48)
    chyba('na začátku jen první',V("[skO(0,0),skO(0,1),skHot(),skDal()].join()")=='true,false,0,0')
    pr=lambda n,bez='':V(f"(()=>{{skS().l={{}};for(let i=1;i<={n};i++)if(![{bez}].includes(i))skS().l[i]=[30,3,0,20];save();return 0}})()")
    pr(23);chyba('zamčený 24 se přeskočí',V("[skHot(),skDal(),skO(2,3),skO(2,4),skO(2,5)].join()")=='24,24,false,true,false')
    chyba('další po 23 je 25',V("veDal(22)")==24)
    h.E("go('svs')");h.E("mW=2;mI=3;mP=2;mA=3;svUI();0");foto(h,3);chyba('level Coming soon','Coming soon' in h.inner_text('#svp') and h.is_disabled('#svp [data-skh="1"]'))
    h.E("mW=6;mP=6;mI=0;svUI();0");foto(h,4);chyba('svět Coming soon','Coming soon' in h.inner_text('#svp'))
    h.E("mW=3;mP=3;mI=0;svUI();0");chyba('předchozí svět','předchozí svět' in h.inner_text('#svp'))
    pr(49,'24');chyba('konec: nic dalšího',V("[veDal(48),skHot()>=49,veL(skDal()),skDal()].join()")=='-1,true,true,48')
    h.E("go('menu')");foto(h,5);print(h.inner_text('#menu')[:300].replace('\n',' | '))
    K(h,'#menu [data-go=sk],#menu .go');h.wait_for_timeout(500);h.E("0")
    h.E("skW=8;go('sb');skW=8;sbUI();0");foto(h,6);chyba('sbírka','Coming soon' in h.inner_text('#sbp'))
    for q in h.query_selector_all('#sbp button'):
        if q.is_visible() and q.is_enabled():q.click();h.wait_for_timeout(60)
    chyba('yoyo zamčeného světa',V("Y.filter(y=>y.sw>5).every(y=>!kup(y))"))
    chyba('obchod Coming soon',V("zaSv(Y.find(y=>y.sw===17))")=='Coming soon');h.E("shopAll=true;tab='y';go('shop')");foto(h,7)
    h.E("go('menu');sv.t={l:1};0");chyba('s Všechny levely hraje vše',V("skO(16,9)"))
    zavri(h);s=hra(STARA);chyba('stará verze',not s.er and s.E("KOS.st.filter(q=>q.id==='vydani').every(q=>!kosVid('st',q))"));s.E("shopAll=true;tab='st';go('shop')");chyba('stará verze obchod','Vydání' not in s.inner_text('#all'))
    zavri(s)
    m=hra(NOVA,0,320,568);m.E("sv.tu.e=1;setLang('en');vyOtevri();0");foto(m,8);zavri(m)
subprocess.run(['montage']+[f'/tmp/w9/vy{i}.png' for i in range(9)]+['-tile','2x','-geometry','874x+4+4','/tmp/w9/vy.png'])
print('CHYB',len(CH),CH)
