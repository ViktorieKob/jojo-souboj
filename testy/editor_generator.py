# Kostka v editoru: level nejvýš poslední hotový, jména anglicky nebo česky podle přepínače, přepínač jde ovládat.
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/gen.html','w',encoding='utf8').write(t);ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/gen.html');pg.wait_for_timeout(2500);E=lambda s:pg.evaluate("s=>J.G(s)",s)
    m=E("lvMx()");ok(m==170,'nejvyšší level',m)
    r=E("[0,1,2,3,4,5].map(r=>{const a=[];for(let i=0;i<400;i++)a.push(cistN(losY(r,{typ:'y'})).lvl,losS(r,{}).lvl);return[Math.min(...a),Math.max(...a)]})");print(r);ok(all(1<=a<=c<=m for a,c in r) and r[5][1]>150,'yoya i provázky se vejdou, vzácnější později')
    ok(E("cistN({...losY(3,{typ:'y'}),lvl:488}).lvl")==m,'starý návrh s levelem 488 se srovná')
    E("sv.tu.e=1;go('ed');edKd='y';noveO(1);edT='u';edUI()");pg.wait_for_timeout(500);cz=set('ěščřžýáíéúůťďňó')
    def jm():
        a=[]
        for _ in range(12):pg.click('#edp [data-e=kostka], [data-e=kostka]');a.append(pg.input_value('#edn'))
        return a
    a=jm();print(a[:5]);A,B=E("[NAH.ea,NAH.a]");ok(pg.inner_text('[data-e=jmjaz]')=='EN' and all(x.split()[0] in A for x in a),'v české hře háže anglicky')
    pg.screenshot(path='/tmp/w9/gen.png');pg.click('[data-e=jmjaz]');ok(pg.input_value('#edn')==a[-1],'přepnutí jméno nezmění');a=jm();print(a[:5]);ok(pg.inner_text('[data-e=jmjaz]')=='CZ' and all(x.split()[0] in B for x in a),'po přepnutí česky')
    for e in er:ok(False,e)
    b.close()
print('CHYB',ch)
