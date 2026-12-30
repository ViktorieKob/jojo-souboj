# dárky: k nové Cukrárně (krabička + stříbrný balíček) a za registraci (500 coinů, 5 diamantů). Každý jen jednou. python3 darky.py [slozka] [cast 1 az 3]
import sys
CA=sys.argv[2] if len(sys.argv)>2 else '123'
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/dar'+CA+'.html','w').write(t);ch=0;er=[]
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
HR="SK_();for(let i=1;i<=3;i++)skS().l[i]=[1,1,1,9];"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    def nova(w=852,h=393,lang='cs'):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2);pg=c.new_page();pg.er=[];pg.set_default_timeout(6000);pg.on('pageerror',lambda e:pg.er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/dar'+CA+'.html');pg.wait_for_timeout(900)
        E=lambda s:pg.evaluate("s=>J.G(s)",s);E(f"DAR1=1;sv.nv9=0;webSync=async()=>{{}};sv.auk=1;$('#card').hidden=true;sv.lang='{lang}';0");return pg,E,c
    vid=lambda E:E("!$('#dar').hidden")
    def foto(pg,n):
        if len(sys.argv)>1:pg.wait_for_timeout(1500);pg.screenshot(path=f'{sys.argv[1]}/dar_{n}.png')
    def vejde(pg):return pg.evaluate("()=>[...document.querySelectorAll('#dar h1,#dar p,#dar button,#dar canvas,#dar .dc span')].every(e=>{const r=e.getBoundingClientRect(),q=document.querySelector('#dar').getBoundingClientRect();return r.top>=q.top-1&&r.bottom<=q.bottom+1&&r.left>=q.left-1&&r.right<=q.right+1&&e.scrollWidth<=e.clientWidth+1})")
    # 1. kdo už hrál, bez účtu
    if '1' in CA:
        pg,E,c=nova();E("sv.nv9=0;"+HR+"sv.coins=10;go('menu')");pg.wait_for_timeout(900)
        ok(vid(E) and E("sv.pk.krabicka===1&&sv.pk.stribro===1&&sv.coins===10"),'hráč bez účtu dostal krabičku i balíček');foto(pg,'svet');ok(vejde(pg),'okno se vejde 852')
        pg.click('[data-dar=ot]');pg.wait_for_timeout(500);ok(E("scr==='shop'&&document.querySelectorAll('.pk.cek').length===2&&document.querySelectorAll('[data-pk=krabicka]').length===1&&!document.querySelector('[data-pk=krabicka]').disabled"),'v Obchodě čekají oba, zdarma');foto(pg,'obchod')
        E("document.querySelector('[data-pk=krabicka]').click()");pg.wait_for_timeout(300);ok(E("scr==='open'&&O.k==='krabicka'&&sv.coins===10&&!sv.pk.krabicka"),'krabička se otevře bez placení')
        E("$('#oskip').click()");pg.wait_for_timeout(200);E("O=null;go('menu')");pg.wait_for_timeout(1500);ok(not vid(E),'podruhé už nic');E("go('shop')");ok(E("document.querySelector('[data-pk=krabicka]').disabled"),'další krabička zase stojí coiny')
        E("sv.coins=2000;openPack('krabicka')");ok(E("sv.coins===500"),'a zaplatí se 1500')
        pg.wait_for_timeout(700);pg.reload();pg.wait_for_timeout(1200);E("DAR1=1;webSync=async()=>{};$('#card').hidden=true;go('menu')");pg.wait_for_timeout(1300);ok(not vid(E) and E("skS().be.s901===1"),'ani po novém spuštění')
        E("vem(blankS());sv.nv9=0;"+HR+"go('menu')");pg.wait_for_timeout(1300);ok(not vid(E),'ani po odhlášení na stejném telefonu');er+=pg.er;c.close()
    # 2. úplně nový hráč
    if '2' in CA:
        pg,E,c=nova();E("go('menu')");pg.wait_for_timeout(1300);ok(not vid(E),'nový hráč nedostane zprávu o předělání');E(HR+"go('menu')");pg.wait_for_timeout(1300);ok(not vid(E) and E("skS().be.s903===1"),'ani když pak dohraje level')
        # registrace nového hráče
        E("darPr(true);acc={id:'a',k:'k',m:'m'};cloud='u';go('menu')");pg.wait_for_timeout(1300);ok(not vid(E),'dokud není postup načtený, čeká se');k=E("sv.coins");E("cloud='ok';0");pg.wait_for_timeout(900);ok(vid(E) and E("sv.coins")==k+500 and E("sv.ar.z")==5,'registrace: 500 coinů a 5 diamantů');foto(pg,'registrace');ok(vejde(pg),'okno registrace se vejde')
        pg.click('[data-dar=ok]');E("cloud='ok';0");pg.wait_for_timeout(1500);ok(not vid(E) and E("sv.coins")==k+500,'jen jednou, bez dárku k Cukrárně');er+=pg.er;c.close()
    # 3. kdo má účet už dávno, malý displej, anglicky
    if '3' in CA:
        pg,E,c=nova(568,320);E("acc={id:'a',k:'k',m:'m'};cloud='ok';sv.nv9=0;"+HR+"sv.coins=0;go('menu')");pg.wait_for_timeout(900);ok(vid(E) and E("sv.coins===500&&sv.ar.z===5"),'starší účet dostal registraci dodatečně');foto(pg,'starsi568');ok(vejde(pg),'vejde se 568')
        pg.click('[data-dar=ok]');E("cloud='ok';0");pg.wait_for_timeout(900);ok(vid(E) and E("sv.pk.krabicka===1&&sv.pk.stribro===1"),'a hned potom dárek k Cukrárně');foto(pg,'svet568');ok(vejde(pg),'vejde se 568');pg.click('[data-dar=hr]');pg.wait_for_timeout(700);ok(E("scr==='sk'&&skI()===0"),'Hrát svět 1 začne prvním levelem')
        ok(E("(()=>{const o=slouc(JSON.parse(JSON.stringify(sv)),blankS()),q=slouc(blankS(),JSON.parse(JSON.stringify(sv)));return[o,q].every(o=>o.sk.be.s901&&o.sk.be.s902&&o.pk.krabicka===1&&o.pk.stribro===1&&o.coins===500&&o.ar.z===5)})()"),'sloučení ze dvou zařízení nic neztratí ani nezdvojí');er+=pg.er;c.close()
print(er[:3]);print('CHYB',ch+len(er))
