# Pozvánky, došlé návrhy, dárky a přehled hráčů celé dohromady: hra v prohlížeči proti MÍSTNÍ zkušební databázi (09 a 10 ze supabase/). python3 pozvanky.py SLOZKA_DB [složka na snímky|-] [část 1 = pozvánky a návrhy, 2 = kód a přehled]. Každá část má vlastní databázi poz1 a poz2
import sys,json,subprocess
from playwright.sync_api import sync_playwright
DB=sys.argv[1];SN=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else '';CA=sys.argv[3] if len(sys.argv)>3 else '1';ch=0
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
    if CA=='1':
        A,Ea=hrac('Anna');Ev("rpc('yoyo_kod_nastav',{token:acc.k,kod:'zkusebnikod77'}).then(dlNacti)");V.wait_for_timeout(800);Ev("dlSpr()");V.wait_for_timeout(1200)
        # pozvánka
        V.click('[data-dl=tab][data-id=z]');V.click('[data-dl=pn]');V.fill('#dlj','Anička');V.click('[data-dl=pl]');V.click('[data-dl=pv]');V.wait_for_timeout(1500);K=V.inner_text('.kd');ok(len(K)==16,'kód pozvánky',len(K));f(V,'pozvanka');V.click('#card [data-dl=zav]');f(V,'pozvanky')
        V.click('[data-dl=pn]');ok(V.locator('[data-dl=pv1]').count()==3 and V.locator('#dlj').is_visible(),'nová pozvánka nabízí ostatní hráče');f(V,'vyber0');V.locator('[data-dl=pv1]',has_text='Nova').click();ok(not V.locator('#dlj').is_visible() and V.inner_text('#dlg')=='Pozvat','po výběru se zve přímo');f(V,'vyber1');V.click('#dlg');V.wait_for_timeout(1800);ok(V.locator('.dlr>button').count()==2,'pozvánka je v seznamu')
        N,En=hrac('Nova');N.wait_for_timeout(1500);ok('pozvánku do editoru' in N.inner_text('#card') and En("!$('#ned').hidden"),'pozvaný dostane oznámení a editor bez kódu');N.click('#card [data-dl=zav]');N.wait_for_timeout(1800);ok(En("$('#card').hidden"),'oznámení jen jednou');S.pop()[1].context.close()
        kod(A,'YOYO-22222-22222');ok('neplatí' in A.inner_text('#cm'),'vymyšlená pozvánka neplatí');kod(A,K);f(A,'prijeti');ok(Ea("!$('#card').hidden&&!$('#ned').hidden"),'hráč dostal editor');A.click('[data-dl=ed]');A.wait_for_timeout(900);f(A,'prazdno')
        ok(A.locator('#edp [data-eo],#edp [data-en],#edp [data-ek]').count()==0,'cizí yoya ani jiné druhy nevidí')
        def navrh(j):
            A.click('[data-dl=novel]');A.wait_for_timeout(500);A.click('[data-et=u]');A.fill('#edn',j);return A
        navrh('Kometa');f(A,'editor');ok(A.locator('[data-e=moje]').count()==0,'nejde si ho vzít');A.click('[data-e=uloz]');A.wait_for_timeout(300);A.click('[data-e=hra]');f(A,'poslat');A.click('[data-dl=posli]');A.wait_for_timeout(2000);ok('1 z 2' in A.inner_text('.dlh'),'posláno 1 z 2')
        navrh('Rozdelane');A.click('[data-a=edb]');A.wait_for_timeout(500);f(A,'seznam');ok(A.locator('.t').count()==2 and 'Rozdělané' in A.inner_text('#edo'),'rozdělané zůstane v zařízení')
        ok(Ea("!Object.keys(sv.own).some(k=>k.startsWith('n_'))&&!Y.some(y=>/^(n_|_d)/.test(y.id))&&!JSON.stringify(lget('yoyo-navrhy')||[]).includes('Kometa')"),'návrh není ve sbírce ani v obchodě')
        A.reload(wait_until='commit');A.wait_for_function("window.J&&J.G(\"cloud==='ok'\")",timeout=20000);A.wait_for_timeout(1800);ok(Ea("!Object.keys(sv.own).some(k=>k.startsWith('n_'))&&!Object.keys(BY).some(k=>k.startsWith('n_'))&&!$('#ned').hidden"),'po načtení taky ne, editor zůstal')
        # posouzení
        def dosle():
            Ev("go('menu')");V.wait_for_timeout(300);V.click('#nspr');V.wait_for_timeout(1500);V.click('[data-dl=tab][data-id=n]');V.wait_for_timeout(500)
        Ev("go('menu')");f(V,'menu');dosle();f(V,'dosle');V.locator('.t',has_text='Kometa').click();V.wait_for_timeout(600);f(V,'posudek');V.click('[data-dl=vr]');V.fill('#dlo','Zkus jinou barvu');f(V,'vratit');V.click('[data-dl=vrat]');V.wait_for_timeout(1800)
        ok('Vrácené' in V.inner_text('#edo'),'vráceno')
        A.click('#ned');A.wait_for_timeout(1500);f(A,'vracene');A.locator('.t',has_text='Kometa').click();A.wait_for_timeout(400);ok('Zkus jinou barvu' in A.inner_text('#edm'),'hráč vidí vzkaz');A.click('[data-e=hra]');A.click('[data-dl=posli]');A.wait_for_timeout(1800);ok('1 z 2' in A.inner_text('.dlh'),'opravené se nepočítá znovu')
        dosle();V.locator('.t',has_text='Kometa').click();V.click('[data-et=u]');V.fill('#edn','Kometa II');V.click('[data-e=hra]');f(V,'vydat');V.click('[data-dl=vydej]');V.wait_for_timeout(3000);f(V,'darovat');ok(V.locator('[data-dl=hv]').count()==4 and V.locator('[data-dl=hv][aria-pressed=true]').count()==0,'nikdo není předem vybraný')
        V.locator('[data-dl=hv]',has_text='Borek').click();V.click('[data-dl=daruj]');V.wait_for_timeout(2000)
        ok(Ev("BY[Object.keys(BY).find(k=>k.startsWith('n_'))]?.nvr")=='Anna','ve hře je Design: Anna')
        B,Eb=hrac('Borek');B.wait_for_timeout(2500);f(B,'dar');ok(Eb("!$('#dar').hidden&&Object.keys(sv.own).some(k=>k.startsWith('n_'))"),'Borek dostal dárek');B.click('[data-dl=dhr]');B.wait_for_timeout(1200);ok(Eb("sv.eq.startsWith('n_')&&$('#dar').hidden"),'a hraje s ním');Eb("vOpen()");f(B,'vystavka')
        Ea("go('menu');dlT=-1e9;vitrina()");A.wait_for_timeout(3500);ok(Ea("$('#dar').hidden&&!Object.keys(sv.own).some(k=>k.startsWith('n_'))"),'autorka návrhu ho sama nedostala')
        # zrušení
        Ev("go('menu')");V.click('#nspr');V.wait_for_timeout(1500);V.click('[data-dl=tab][data-id=z]');V.locator('.dlr>button',has_text='Anna').click();V.click('[data-dl=pr]');V.wait_for_timeout(1800);Ea("dlT=-1e9");A.wait_for_timeout(2500);ok(Ea("$('#ned').hidden"),'po zrušení pozvánky editor zmizí')
    else:
        N,En=hrac('Nova');ok(not En("!$('#ned').hidden||!$('#nspr').hidden"),'běžný hráč nevidí editor ani přehled');ok(Ev("$('#nspr').hidden"),'tvůrkyně bez kódu přehled nevidí')
        # kód
        Ev("testCard()");V.click('[data-dl=kk]');f(V,'kod');V.fill('#dlo','kratky');V.click('#dlf .go');V.wait_for_timeout(300);ok('10' in V.inner_text('#dlm'),'krátký kód odmítne');V.fill('#dlo','Zkušební Kód 77');V.click('#dlf .go');V.wait_for_selector('.dlr>button',timeout=20000)
        ok(Ev("scr==='ed'&&edM==='s'") and V.locator('.dlr>button').count()==4,'po nastavení se otevře přehled se 4 hráči');f(V,'hraci');V.locator('.dlr>button',has_text='Anna').click();f(V,'hrac');V.click('#card [data-dl=zav]')
        # úplně nový účet s kódem
        kod(N,'Přehled');ok(N.get_attribute('#dlo','autocomplete')=='current-password' and N.get_attribute('#dlu','autocomplete')=='username','slovo přehled otevře okno pro Hesla');f(N,'zadat');N.fill('#dlo','Zkušební Kód 77');N.click('#dlf .go');N.wait_for_selector('.dlr>button',timeout=20000);ok(En("edM==='s'"),'a kód z Hesel pustí dovnitř');sql("delete from public.yoyo_spravci where hrac=(select id from public.yoyo_hraci where jmeno='Nova')");En("dlT=-1e9;go('menu')");N.wait_for_timeout(2500);kod(N,'spatnykod1234');ok('neplatí' in N.inner_text('#cm') and En("$('#nspr').hidden"),'špatný kód nepustí');kod(N,'Zkušební Kód 77');ok(En("scr==='ed'&&edM==='s'") and N.locator('.dlr>button').count()==4,'nový účet se kódem dostane do přehledu')
        # běžný editor tvůrkyně
        Ev("go('menu')");V.click('#ned');V.wait_for_timeout(1500);ok(Ev("edM===''") and V.locator('[data-ek]').count()==5,'běžný editor je jako dřív');V.click('[data-e=nove]');V.click('[data-et=u]');ok(V.locator('[data-e=moje]').count()==1 and 'Pustit všem' in V.inner_text('.ed3'),'i se svými tlačítky')
    for n,pg in S:
        for e in pg.er:ok(False,n,e)
    if CA=='2':
        # malý telefon
        for n,pg in S:pg.context.close()
        M,Em=hrac('Tvurkyne',",tu:{e:1,o:1}",667,375);M.click('#nspr');M.wait_for_timeout(1800);f(M,'maly_hraci');M.click('[data-dl=tab][data-id=z]');f(M,'maly_poz');M.click('[data-dl=pn]');f(M,'maly_nova')
    b.close()
print('CHYB',ch)
