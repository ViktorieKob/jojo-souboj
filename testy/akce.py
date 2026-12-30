# akce a cena: přeškrtnutá a nová cena v obchodě, platí se nová, po skončení zase běžná; hlídání ceny; editor; start hry s akcí; záchrana zaseknutého načítání
import json,subprocess
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900}",1)
open('/home/claude/jt/akc.html','w').write(t.replace('env(safe-area-inset-top,0px)','62px').replace('env(safe-area-inset-bottom,0px)','34px'));CH=[]
def ch(k,x,i=''):
    if not x:CH.append(k);print('CHYBA',k,i)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);F=[]
    pg=b.new_page(viewport={'width':402,'height':874});pg.on('pageerror',lambda e:CH.append('js') or print(str(e.stack)[:400]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/akc.html');pg.wait_for_timeout(1500);E=lambda s:pg.evaluate("s=>J.EV(s)",s)
    def foto(n):pg.wait_for_timeout(800);f=f'/tmp/w9/ak{n}.png';pg.screenshot(path=f);subprocess.run(['mogrify','-rotate','-90',f]);F.append(f)
    K=lambda q:pg.evaluate("q=>{const e=document.querySelector(q);if(!e)throw Error('není '+q);e.click()}",q)
    r=json.loads(E("""(()=>{sv.t={};sv.tu.e=1;sv.coins=500;skS().l={};for(let i=1;i<=30;i++)skS().l[i]=[30,3,0,20];const O=[];const ul=(id,ak,p)=>{edEdit({id:uId(id),data:{...uZaklad(id),ob:1,p},stav:0},1);if(ak)ED.ak=ak;const d=cistO(OB());edZ=0;ED=null;upravY(id,d,1,0);return BY[id]};
const D=dnes(),a=ul('svestka',{p:150,od:D,do:akPlus(5)},300);O.push([a.p,a.akc,akBez(a)]);const b=ul('ruzenka',{p:100,od:akPlus(1),do:akPlus(5)},300);O.push([b.p,b.akc]);const c=ul('obloha',{p:100,od:'',do:akPlus(-1)},300);O.push([c.p,c.akc]);const e=ul('citronek',{p:400,od:D,do:akPlus(5)},300);O.push([e.p,e.akc]);const f=ul('trava',{p:9,od:D,do:D},300);O.push([f.p,f.akc]);
epEdit({id:'n_zkus99aa',data:{...sZaklad('nylon'),ob:1,p:100,ak:{p:60,od:D,do:akPlus(2)}},stav:0},1);const s=cistO(OB());edZ=0;EP=null;upravS(s,1,0);O.push([SBY.nylon.p,SBY.nylon.akc]);const k=KOS.st.find(q=>q.p);upravK({...kZaklad('st',k.id),ob:2,di:20,ak:{p:12,od:D,do:akPlus(2)}},1);const k2=KOS.st.find(q=>q.id===k.id);O.push([k2.dia,k2.akc,cenaT(k2).replace(/<[^>]*>/g,'').trim()]);return JSON.stringify(O)})()"""))
    print(r);ch('hodnoty akce',r==[[150,1,300],[300,0],[300,0],[300,0],[9,1],[60,1],[12,1,'12']],r)
    E("go('menu')");foto(0);ch('Akce v menu',pg.is_visible('#bga'))
    E("shopAll=true;tab='y';go('shop')");foto(1);tx=pg.inner_text('.aksek');print(tx.replace('\n',' | '));ch('sekce akce','−50 %' in tx and pg.locator('.aksek .t').count()==2)
    E("detail('y','svestka');shopView()");foto(2);print(pg.inner_text('#buy').replace('\n',' | '));K('[data-a=buy]');ch('zaplatí se akční cena',E("sv.coins")==350 and E("!!sv.own.svestka"),E("sv.coins"))
    ch('vylepšení podle běžné ceny',E("upCost(BY.svestka,1)")==E("Math.round((300*.45+150)*1/10)*10"))
    E("shopAll=true;tab='st';go('shop')");foto(3);ch('stopa v akci','−40 %' in pg.inner_text('.aksek'))
    E("BY.trava.ak.do=akPlus(-1);shopView()");ch('po skončení běžná cena',E("BY.trava.p")==300)
    # editor
    E("go('ed');edEdit({id:uId('mandarinka'),data:uZaklad('mandarinka'),stav:0});edT='a';uiO();0");foto(4);ch('původní cena sedí','sedí' in pg.inner_text('#cst'))
    K('[data-akc="1"]');foto(5);ch('akce v editoru',E("!!ED.ak&&ED.ak.p<ED.p") and 'Platí do' in pg.inner_text('#akst'),pg.inner_text('#edo'));ch('vejde se',pg.evaluate("(()=>{const e=document.querySelector('#edo');return e.scrollHeight<=e.clientHeight+1&&![...document.querySelectorAll('#ets button')].some(b=>b.scrollWidth>b.clientWidth+1)})()"),pg.evaluate("[document.querySelector('#edo').scrollHeight,document.querySelector('#edo').clientHeight].join()"))
    pg.evaluate("()=>{const e=document.querySelector('[data-ei=p]');e.value='5000';e.dispatchEvent(new Event('input',{bubbles:true}))}");pg.wait_for_timeout(60);ch('drahé hlásí','moc drahé' in pg.inner_text('#cst'));K('[data-akp="50"]');ch('sleva 50',E("ED.ak.p")==2500);ch('vykřičník','!' in pg.inner_text('[data-et=a]'));foto(6)
    pg.evaluate("()=>{const e=document.querySelector('[data-ei=akdo]');e.value='2020-01-01';e.dispatchEvent(new Event('input',{bubbles:true}))}");pg.wait_for_timeout(60);ch('špatné datum','dřív než začátek' in pg.inner_text('#akst'))
    K('[data-vb=au]');ch('počítat sama',E("ceMimo(ED)")==0);E("edZ=0;0")
    print(json.loads(E("""JSON.stringify((()=>{const N=[];for(const y of Y.filter(y=>!y.nd&&!UPR[y.id]&&(y.src==='k'||y.ar)&&!jeOdm(y)&&y.id!=='start')){edEdit({id:uId(y.id),data:uZaklad(y.id),stav:0},1);const m=ceMimo(OB()),c=cenaSama(OB()).p,[a,b]=ceRoz({...OB(),ob:1});if(m||c<a||c>b)N.push([y.id,m,c])}for(const s of STR.filter(s=>!s.nd&&!UPS[s.id]&&s.src==='k'&&s.id!=='bavlna')){epEdit({id:'n_zkus98aa',data:sZaklad(s.id),stav:0},1);if(ceMimo(OB()))N.push([s.id,ceMimo(OB())])}edZ=0;ED=EP=null;return N})())""")),'věcí ze hry mimo rozmezí')
    pg.close()
    # záchrana
    U='https://test.github.io/yoyo/';z=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read();bad=z.replace("const VER=","throw Error('zkouska');const VER=",1);n=[0]
    for druh in('opraveno','porad'):
        n[0]=0;c=b.new_context(viewport={'width':402,'height':874});q=c.new_page()
        def f(r):
            u=r.request.url
            if u.startswith(U) and u.split('?')[0]==U:
                n[0]+=1;return r.fulfill(body=bad if druh=='porad' or n[0]==1 else z,content_type='text/html')
            return r.abort()
        c.route('**/*',f);q.goto(U,wait_until='commit')
        for _ in range(60):
            q.wait_for_timeout(300)
            try:s=q.evaluate("document.querySelector('#uvb')?'tlačítko':document.querySelector('#a')&&!document.querySelector('#uv')?'hra':''")
            except Exception:s=''
            if s:break
        print('záchrana',druh,s,'stažení',n[0]);ch('záchrana '+druh,s==('hra' if druh=='opraveno' else 'tlačítko'))
        if druh=='porad':q.screenshot(path='/tmp/w9/ak7.png');subprocess.run(['mogrify','-rotate','-90','/tmp/w9/ak7.png']);F.append('/tmp/w9/ak7.png')
        c.close()
    b.close()
subprocess.run(['montage']+F+['-tile','2x','-geometry','+4+4','/tmp/w9/ak.png'])
print('CHYB',len(CH),CH)
