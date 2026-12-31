# Dárky od tvůrkyně: hra v prohlížeči proti MÍSTNÍ zkušební databázi (poz3 = 09 až 12 ze supabase/). python3 posta.py SLOZKA_DB [složka na snímky|-]
import sys,json,subprocess
from playwright.sync_api import sync_playwright
DB=sys.argv[1];SN=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else '';CA='3';ch=0
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1)
def sql(q):
    r=subprocess.run(['psql','-h',DB,'-p','5544','-U','postgres','-d','poz'+CA,'-qAt','-v','ON_ERROR_STOP=1','-c',q],capture_output=True,text=True);assert r.returncode==0,r.stderr;return r.stdout.strip()
def lit(v):
    if v is None:return 'null'
    if isinstance(v,(bool,int)):return str(v).lower()
    if isinstance(v,list):v='{'+','.join(v)+'}'
    if isinstance(v,dict):v=json.dumps(v,ensure_ascii=False)
    return "'"+str(v).replace("'","''")+"'"
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
sql("truncate public.yoyo_hraci,public.yoyo_navrhy,public.yoyo_kod cascade")
U={n:json.loads(sql(f"select public.yoyo_registrace('{n}','heslo-zkouska')")) for n in('Tvurkyne','Anna','Borek','Nova')};sql("update public.yoyo_hraci set tvurce=true where jmeno='Tvurkyne'")
def most(r):
    u=r.request.url
    if 'supabase.co/rest/v1/rpc/' in u:
        f=u.split('/rpc/')[1].split('?')[0];b=json.loads(r.request.post_data or '{}')
        try:o=sql(f"set role anon;select public.{f}({','.join(k+'=>'+lit(v) for k,v in b.items())})")
        except AssertionError as e:print('SQL',f,str(e)[:300]);return r.fulfill(status=400,json={'code':'SQL'})
        return r.fulfill(body=o,content_type='application/json')
    if u.startswith('https://test.github.io/yoyo/'):
        return r.fulfill(body='2026.12.30.109' if 'verze.txt' in u else t,content_type='text/html')
    r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);S=[]
    def hrac(n,ex="",w=852,h=393):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5);pg=c.new_page();pg.set_default_timeout(9000);pg.er=[];pg.on('pageerror',lambda e:'audio data' in str(e.message) or pg.er.append((str(e.message)+' '+str(e.stack))[:400]));pg.on('console',lambda m:m.type=='error' and m.text and 'net::' not in m.text and pg.er.append(m.text[:300]));c.route('**/*',most)
        pg.add_init_script("if(!localStorage.jojo7){localStorage.setItem('yoyo-ucet',JSON.stringify(%s));localStorage.setItem('jojo7',JSON.stringify({ver:4,auk:1,aid:'%s',sk:{v:2,be:{s901:1,s902:1,s904:1},l:{1:[30,3,0,20],2:[20,2,0,20]}}%s}))}"%(json.dumps({'id':U[n]['id'],'k':U[n]['token'],'m':n}),U[n]['id'],ex))
        pg.goto('https://test.github.io/yoyo/',wait_until='commit');E=lambda s:pg.evaluate("s=>J.G(s)",s);pg.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=20000);pg.wait_for_timeout(1500);S.append((n,pg));return pg,E
    def f(pg,n):
        if SN:pg.wait_for_timeout(1300);pg.screenshot(path=f'{SN}/poz_{n}.png')
    def kod(pg,k):
        pg.evaluate("J.G('settings()')");pg.fill('#code',k);pg.click('#cf button');pg.wait_for_timeout(2600)
    V,Ev=hrac('Tvurkyne',",tu:{e:1,o:1}")
    pocet=lambda:int(sql("select count(*) from public.yoyo_posta"))
    # účet s právem tvůrce, ale bez kódu přehledu posílat nesmí
    r=Ev("rpc('yoyo_posta_posli',{token:acc.k,hraci:['%s'],druh:'c',vec:null,kolik:5,vzkaz:''}).then(()=>'ok',e=>e.code)"%U['Anna']['id']);ok(r=='NESMI' and pocet()==0,'bez kódu poslat nejde',r)
    Ev("rpc('yoyo_kod_nastav',{token:acc.k,kod:'zkusebnikod77'}).then(dlNacti)");V.wait_for_timeout(800);Ev("dlSpr()");V.wait_for_timeout(1500)
    V.click('[data-dl=tab][data-id=d]');V.wait_for_timeout(300);f(V,'darky0')
    def posli(druh,co,komu,vzkaz=''):
        V.click('[data-dl=pd]');V.click(f'[data-dl=pt][data-id={druh}]');V.wait_for_timeout(500)
        if druh in 'cz':V.fill('#pgk',str(co));f(V,'darky_castka');V.click('.dl1 [data-dl=px]')
        else:f(V,'darky_vyber_'+druh);V.click(f'[data-dl=px][data-id="{co}"]')
        V.wait_for_timeout(400)
        for k in komu:V.locator('[data-dl=hv]',has_text=k).click()
        if vzkaz:V.fill('#pgv',vzkaz)
        f(V,'darky_komu_'+druh);V.click('[data-dl=pp]');V.wait_for_selector('#dar .pgo');V.wait_for_timeout(700)
        if SN:V.screenshot(path=f'{SN}/poz_odesl_{druh}.png')
        V.wait_for_timeout(1100);V.click('[data-pst=ok]');V.wait_for_timeout(300)
    yo=Ev("Y.find(y=>y.r===3&&!y.ar&&!y.smz).id");po=Ev("KOS.po.find(q=>q.r===4).id")
    posli('y',yo,['Anna','Borek'],'Za skvělou hru <3');posli('c',750,['Anna']);posli('z',12,['Anna']);posli('po',po,['Anna'])
    ok(pocet()==5,'pět dárků odeslaných',pocet());f(V,'darky1')
    # meze částky
    V.click('[data-dl=pd]');V.click('[data-dl=pt][data-id=z]')
    for v in('0','99999','-3'):V.fill('#pgk',v);V.click('.dl1 [data-dl=px]');V.wait_for_timeout(200);ok(Ev("$('#card').hidden"),'částka mimo meze neprojde',v)
    V.click('[data-a=edb]')
    # stejná věc podruhé nejde
    V.click('[data-dl=pd]');V.click(f'[data-dl=px][data-id="{yo}"]');V.wait_for_timeout(300);ok(V.locator('[data-dl=hv][disabled]').count()==2,'komu už je na cestě, nejde vybrat');V.click('#card [data-dl=zav]');V.click('[data-a=edb]')
    # Borkův vezmu zpět
    V.locator('.dlr>button',has_text='Borek').click();V.click('[data-dl=pz0]');V.wait_for_timeout(1500);ok(pocet()==4,'dárek jde vzít zpět')
    B,Eb=hrac('Borek');B.wait_for_timeout(1500);ok(Eb("$('#dar').hidden"),'Borek nic nedostal');r=Eb("rpc('yoyo_posta_seznam',{token:acc.k}).then(()=>'ok',e=>e.code)");ok(r=='NESMI','hráč seznam nepřečte');ok(Eb("$('#nspr').hidden"),'a přehled nevidí');S.pop()[1].context.close()
    # Anna rozbaluje, na telefonu na výšku s lištou nahoře
    A,Ea=hrac('Anna',",sk:{v:2,be:{s901:1,s902:1,s904:1},l:{1:[30,3,0,20]}},coins:100",390,844);cd=A.context.new_cdp_session(A)
    try:cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':59,'bottom':34,'left':0,'right':0}});lista=1
    except Exception as e:lista=0;print('bez lišty',str(e)[:80])
    kraj=lambda sel:A.evaluate("s=>Math.min(...[...document.querySelectorAll(s)].filter(e=>e.offsetParent!==null||e.tagName==='svg').map(e=>e.getBoundingClientRect().top))",sel)
    A.wait_for_selector('#dar .pgo',timeout=20000);A.wait_for_timeout(1500);f(A,'krabice');c0=Ea("sv.coins");ok('Za skvělou hru ♥' in A.inner_text('#dar'),'vzkaz u dárku');ok(Ea(f"!sv.own['{yo}']"),'dokud nerozbalí, nemá ho')
    A.click('[data-pst=ot]');A.wait_for_timeout(900);f(A,'rozbaleni');ok(Ea(f"!!sv.own['{yo}']"),'yoyo je její');A.wait_for_function("!document.querySelector('#slv').hidden",timeout=20000);A.wait_for_function("document.querySelector('#slv .si.pryc')",timeout=30000);A.wait_for_timeout(1500);f(A,'ukazka')
    if lista:ok(kraj('#slv .st svg')>59 and kraj('#slv .st b')>59,'ikona ukázky je pod lištou celá vidět',kraj('#slv .st svg'));ok(A.evaluate("document.querySelector('#slv .sh').getBoundingClientRect().right")>375,'nadpis je u horního kraje')
    A.click('[data-slb=d]');A.wait_for_selector('#dar [data-pst=ot]',timeout=20000);A.wait_for_timeout(900);A.click('[data-pst=ot]');A.wait_for_timeout(1900)
    if SN:A.screenshot(path=f'{SN}/poz_coiny0.png')
    A.wait_for_selector('#dar [data-pst=ok]',timeout=20000);A.wait_for_timeout(2200);f(A,'coiny');ok(Ea("sv.coins")==c0+750,'750 coinů',Ea("sv.coins"),c0);ok('750' in A.inner_text('.pgn'),'počítadlo');z0=Ea("sv.ar.z");A.click('[data-pst=ok]')
    A.wait_for_selector('#dar [data-pst=ot]',timeout=20000);A.wait_for_timeout(700);A.click('[data-pst=ot]');A.wait_for_timeout(300);ok(Ea("sv.ar.z")==z0+12,'12 diamantů');
    # spadne hned po převzetí: po načtení se nic nepřipíše znovu
    A.wait_for_timeout(3500);A.reload(wait_until='commit');A.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=20000);A.wait_for_selector('#dar [data-pst=ot]',timeout=20000);ok(Ea("sv.ar.z")==z0+12 and Ea("sv.coins")==c0+750,'po načtení hry se nic nezdvojilo');A.wait_for_timeout(700);A.click('[data-pst=ot]');A.wait_for_function("!document.querySelector('#slv').hidden",timeout=20000);ok(Ea(f"!!sv.ar.k['po{po}']"),'zrcadlo');A.wait_for_timeout(5000);f(A,'zrcadlo');A.click('[data-slb=v],[data-slb=d]')
    A.wait_for_timeout(5000);ok(int(sql("select count(*) from public.yoyo_posta where prevzato is null"))==0,'databáze ví, že je vše převzaté');p9=json.loads(sql("select yoyo from public.yoyo_hraci where jmeno='Anna'"));ok(p9['coins']==c0+750 and p9['own'].get(yo) and p9['ar']['k'].get('po'+po),'uloženo na účtu')
    # nenahlášené převzetí se nepřipíše podruhé
    sql("update public.yoyo_posta set prevzato=null where druh='c'");Ea("go('menu');dlT=-1e9");A.wait_for_timeout(4500);ok(Ea("sv.coins")==c0+750 and Ea("$('#dar').hidden") and int(sql("select count(*) from public.yoyo_posta where prevzato is null"))==0,'stejný dárek podruhé nic nepřidá')
    # věc z editoru (jméno n_…) po uložení nezmizí
    ok(Ea("!!cistAr({k:{pon_abc123:1,yn_abc123:1},d:1}).k.pon_abc123"),'navržené zrcadlo zůstane ve sbírce')
    Ev("dlObnov()");V.wait_for_timeout(1500);ok('Převzato' in V.inner_text('#edo'),'tvůrkyně vidí převzato');f(V,'darky2');V.click('[data-dl=tab][data-id=p]');V.locator('.dlr>button',has_text='Borek').click();V.click('[data-dl=pdh]');V.wait_for_timeout(300);V.click('[data-dl=pt][data-id=c]');V.click('.dl1 [data-dl=px]');ok(V.locator('[data-dl=hv][aria-pressed=true]').count()==1,'z karty hráče je předvybraný')
    for n,pg in S:
        for e in pg.er:ok(False,n,e)
    b.close()
print('CHYB',ch)
