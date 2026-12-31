# Okénko „Nové v obchodě" po dohraném levelu: ukáže, co se odemklo, a vede na detail (yoyo, provázek, stopa). Podruhé a při testování se neukáže.
import json
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1);open('/home/claude/jt/nov.html','w',encoding='utf8').write(t);ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':852,'height':393});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort())
    pg.add_init_script("localStorage.setItem('yoyo-dar','1');localStorage.setItem('jojo7','%s')"%json.dumps({'ver':4,'auk':1,'sk':{'v':2,'be':{'s901':1,'s902':1}}}));pg.goto('file:///home/claude/jt/nov.html');pg.wait_for_timeout(2000);E=lambda s:pg.evaluate("s=>J.G(s)",s)
    ok(E("Math.max(...[...Y,...STR].filter(y=>y.src==='k'&&y.lvl<9999).map(y=>y.lvl))")<=170,'nic v obchodě nechce level nad 170')
    # umělý postup: hotové levely 0..n-1, dohraje se n
    def hraj(n):E("sv.sk.l={};for(let q=0;q<%d;q++)sv.sk.l[skG(0,q)]=[1,3,1,50];skL=%d;skPr=1;go('sk');$('#skn').hidden=true;skKonec({i:%d,bo:9,vse:30,zl:3,pad:1,cas:70,co:1});0"%(n,n,n))
    E("KOS.st[3].lvl=5;0");hraj(3);n=E("sv.nov.slice()");print(n);ok('st|'+E("KOS.st[3].id") in n and any(q[:2] in('y|','s|') for q in n),'po levelu 4 se odemkne yoyo nebo provázek i stopa')
    pg.wait_for_selector('#dar .nvb',timeout=60000);ok(E("!$('#card').classList.contains('fin')"),'okénko přijde až po oslavě');pg.wait_for_timeout(900);pg.screenshot(path='/tmp/w9/nov1.png')
    pg.click('#dar [data-nov=ok]');pg.wait_for_timeout(3200);ok(E("$('#dar').hidden&&!$('#card').hidden"),'Pokračovat vrátí na tabuli a okénko už nepřijde')
    for z in n[:1]+[q for q in n if q[0]=='s' and q[1]=='|'][:1]+[q for q in n if q[:3]=='st|']:
        E("$('#card').hidden=true;go('menu');sv.nov=%s;0"%json.dumps(n));pg.wait_for_selector('#dar .nvb',timeout=9000);pg.click(f'#dar [data-nov="{n.index(z)}"]');pg.click('#dar [data-nov=ob]');pg.wait_for_timeout(500)
        k,i=z.split('|');ok(E("scr==='shop'&&!shopAll&&tab==='%s'&&(%s)==='%s'"%(k,{'y':'sel','s':'selS'}.get(k,"kosV['%s']"%k),i)) and pg.is_visible('#buy button'),'vede na detail',z)
    pg.screenshot(path='/tmp/w9/nov2.png')
    E("sv.tu.c=1;prep('c');sv.nov=[];0");hraj(5);ok(not E("sv.nov.length"),'při testování se nic nehlásí')
    for e in er:ok(False,e)
    b.close()
print('CHYB',ch)
