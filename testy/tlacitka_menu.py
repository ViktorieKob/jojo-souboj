# Každé tlačítko v menu musí něco otevřít bez chyby (skutečné klepnutí), Honička před a po odemčení. A žádná funkce nesmí být ve hře dvakrát, druhá by první tiše přebila.
import re,collections
from playwright.sync_api import sync_playwright
z=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read();ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a)
c=collections.Counter(m for l in z.split('\n') for m in re.findall(r'^(?:async )?function (\w+)\(',l));ok(not [k for k,v in c.items() if v>1],'žádná funkce dvakrát',[k for k,v in c.items() if v>1])
open('/home/claude/jt/tlm.html','w',encoding='utf8').write(z.replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':852,'height':393});pg.set_default_timeout(8000);er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/tlm.html');pg.wait_for_timeout(1500);E=lambda s:pg.evaluate("s=>J.G(s)",s)
    def menu(n):E("$('#dar').hidden=true;sv.nov=[];sv.t={};sv.sk={v:2,po:{},pn:{},tr:{},l:{},um:{},re:{},be:{s901:1,s902:1}};for(let q=0;q<%d;q++)sv.sk.l[skG(0,q)]=[1,3,1,50];go('menu');$('#card').hidden=true;0"%n);pg.wait_for_timeout(300)
    T=['#play','#mapb']+["#menu [data-go=%s]"%g for g in E("[...document.querySelectorAll('#menu [data-go]')].filter(q=>q.offsetWidth).map(q=>q.dataset.go)") if g!='map']
    for q in T:
        menu(3);v=E("scr");pg.click(q);pg.wait_for_timeout(700);n=E("scr");ok(n!=v and not er,q,'→',n,er[:1]);er.clear()
    for n in(1,2,12):
        menu(n);pg.click('#menu [data-ak=open]');pg.wait_for_timeout(1500);t=pg.inner_text('#card');d=E("scr")=='sk' and 'Honička' in t and not er;z=pg.locator('#card button:not([disabled])').all_inner_texts();ok(d,'Honička po',n,'levelech',z,er[:1]);er.clear()
    B=pg.locator('#card button.go').first;B.click();pg.wait_for_timeout(2500);ok(E("SKO.st==='hra'") and E("$('#card').hidden") and not er,'Honička se rozjede',er[:1])
    menu(3);E("sv.tu={o:1};testCard()");pg.click('[data-vk=otevri]');pg.wait_for_timeout(400);ok(pg.locator('#card .vyl').count()==1 and not er,'Co je venku jde otevřít',er[:1]);b.close()
print('CHYB',ch)
