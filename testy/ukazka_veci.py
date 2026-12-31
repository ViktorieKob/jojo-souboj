# slavnostní ukázka schopnosti: každý speciál a každá vlastnost provázku musí na jevišti doopravdy zabrat, nic nesmí spadnout
# python3 ukazka_veci.py <složka|-> <y|s|u> [od] [do]   (y speciály, s provázky, u obrazovka: zpětné přehrání, přeskočit, znovu)
import sys,json
from playwright.sync_api import sync_playwright
KAM=sys.argv[1];CO=sys.argv[2];OD=int(sys.argv[3]) if len(sys.argv)>3 else 0;DO=int(sys.argv[4]) if len(sys.argv)>4 else 99
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read()
H="return{start:hraj,"
assert t.count(H)==1
t=t.replace(H,"window.J={x:s=>eval(s)};"+H)
E_="let SL9_=null,slvN=0;";assert t.count(E_)==1
t=t.replace(E_,E_+"window.G={x:s=>eval(s)};")
ch=0
def ok(p,co):
    global ch
    print('ok ' if p else 'CHYBA',co,flush=True)
    if not p:ch+=1
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':844,'height':390});er=[]
    pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and 'net::' not in m.text and er.append(m.text[:300]))
    pg.route('**/*',lambda r:r.fulfill(body=t,content_type='text/html') if r.request.url=='http://x.test/' else r.abort())
    pg.goto('http://x.test/',wait_until='commit',timeout=60000);pg.wait_for_function("window.G&&window.J",timeout=60000);pg.wait_for_timeout(1500)
    if CO in 'ys':
        pg.evaluate("window.requestAnimationFrame=()=>0")
        L=json.loads(pg.evaluate("""co=>{const o={};if(co==='y'){for(const y of G.x('Y')){const a=J.x('SPT')[y.ab]?y.ab:'?';if(a!=='?'&&!o[a])o[a]=y.id}}else for(const s of G.x('STR')){const f=s.fx||'nic_'+G.x('skTyp')(s);if(!o[f])o[f]=s.id}return JSON.stringify(Object.entries(o))}""",CO))
        for fx,vid in L[OD:DO]:
            try:r=pg.evaluate("""([co,id])=>{const X=G.x;X('slvKonec()');X('skS()').be={};X(`slvPust(['${co}_${id}'],{sam:1})`);clearTimeout(X('SL9_').h);let kon=0,tx=[0];
              const SK=X('SK_()');SK.slv(co,(c,i)=>{if(c==='konec')kon=1;else{tx.push(i);X('slvPis('+i+')')}});
              const E=s=>J.x(s),r={};window.S9=[];let ms0=E('[...L.mr,...L.vo].length'),mx=0,sr=0,zi0=0,nejd=0,im=0,b1=E('Q.bo'),fo=0,hx=0,nk=0;
              for(let i=0;i<1500&&!kon;i++){SK.krok(1/60);const Q=E('Q'),P=E('P');const m=E('[...L.mr,...L.vo].filter(o=>o.pr).length');mx=Math.max(mx,m);if(m<ms0)0;hx=Math.max(hx,P.hit||0);im=Math.max(im,P.im);nejd=Math.max(nejd,P.x);for(const m of E('L.mr'))if(m.nk>0||m.mz>0||m.ot9>0)nk=1;
                const t=E('SLV.b===null?-1:SLV.t-SLV.b');if(P.mr)r.mrtvy=1;
                for(const c of(co==='y'?[.4,1.3,2.2,3.2]:[.75,1.1,3.7,4.3]))if(t>=c&&!window.S9.includes(c)){window.S9.push(c);r['f'+c]=(SK.kresli(1/60),fo++,1);
                  if(window.FOT9){const a=document.createElement('canvas');a.width=422;a.height=195;const x=a.getContext('2d');for(const q of['#skc','#skd'])x.drawImage(document.querySelector(q),0,0,422,195);const w=document.querySelector('#c')||[...document.querySelectorAll('canvas')].find(q=>!q.id&&q.width>800);if(w)x.drawImage(w,0,0,422,195);(window.OB9??=[]).push(a.toDataURL('image/jpeg',.8))}}}
              const Q=E('Q');return JSON.stringify({kon,zab:mx,st:E('L.st.filter(o=>o.pr).length'),bo:Q.bo,bo0:E('L.bo.length'),zi:Q.zi,zc:Q.zc,hr:E('L.hr.filter(o=>o.pr).length'),zl:E('L.zl.filter(o=>o.pr).length'),x:+nejd.toFixed(1),tx,im:+im.toFixed(1),mrtvy:r.mrtvy||0,nz:document.querySelector('#slv .st b').textContent})}""",[CO,vid])
            except Exception as e:ok(0,fx+' '+str(e)[:260]);continue
            r=json.loads(r);
            ma={'stit':r['im']>0,'lekarna':r['im']>0,'uskok':r['zab']==0 and r['x']>11,'stopky':r['zab']>0,'magnet':r['bo']>=9,'zlato':r['zc']>4,'odraz':r['mrtvy']==0}.get(fx) if CO=='y' and fx in('stit','lekarna','uskok','stopky','magnet','zlato','odraz') else {'sbirka':r['bo']>=3 and r['hr'] and r['zl'],'odraz':r['st']>0,'coin':r['zc']>0,'treti':r['zab']>=5,'toc':r['zab']>0}.get(fx,r['zab']>=1)
            ok(r['kon'] and not r['mrtvy'] and ma and not er,f"{fx} ({vid}) {r}");
            if er:print(er[:2]);er.clear()
    else:
        def st():return pg.evaluate("[!document.querySelector('#slv').hidden,document.querySelector('#slv .sh')?.innerText,document.querySelector('#slv .st')?.innerText,G.x('scr')]")
        pg.evaluate("G.x(\"sv.tu.k=1;tut=null;sv.own={start:1};sv.str={bavlna:1};sv.nov=[];skS().be={};go('menu')\")");pg.wait_for_timeout(1600);ok(not st()[0],'se základní výbavou se nic nepouští')
        pg.evaluate("G.x(\"Y.filter(y=>y.id!=='start').slice(0,3).forEach(y=>sv.own[y.id]=1);STR.filter(s=>s.fx).slice(0,2).forEach(s=>sv.str[s.id]=1)\")")
        pg.wait_for_function("!document.querySelector('#slv').hidden",timeout=15000);pg.wait_for_timeout(700)
        if KAM!='-':pg.screenshot(path=KAM+'/uk_uvod.png')
        pg.wait_for_timeout(5000);s=st();print(s);ok('1 / 5' in s[1],'zpětné přehrání celé sbírky');ok(len(s[2])>10,'popis schopnosti')
        if KAM!='-':pg.screenshot(path=KAM+'/uk_scena.png')
        pg.click('[data-slb=d]');pg.wait_for_timeout(400);ok('2 / 5' in st()[1],'Další');pg.click('[data-slb=v]');pg.wait_for_timeout(1700);s=st();ok(not s[0] and s[3]=='menu','Přeskočit vše se vrátí do menu a znovu se nepustí');ok(pg.evaluate("G.x('slvNove().length')")==0,'všechno viděné')
        # úvod smí zmizet, až když je nové jeviště nakreslené, a nesmí zůstat úlomky z minula
        pg.evaluate("G.x(\"slvPust(['y_'+Y[1].id],{})\")");pg.wait_for_function("document.querySelector('#slv .si.pryc')",timeout=20000,polling=20)
        r=pg.evaluate("[J.x('SLV&&ST'),J.x('RO1.length'),document.querySelector('#skc').width/document.querySelector('#skc').height]");print(r);ok(r[0]=='hra' and not r[1] and abs(r[2]-844/390)<.06,'pod úvodem už stojí nová scéna')
        if KAM!='-':pg.screenshot(path=KAM+'/uk_prechod.png')
        pg.evaluate("G.x('slvKonec()')");pg.wait_for_timeout(300)
        # nákup v obchodě
        pg.evaluate("G.x(\"tab='s';go('shop');const s=STR.find(s=>s.fx&&!sv.str[s.id]);sv.str[s.id]=1;detail('s',s.id);shopView()\")");pg.wait_for_function("!document.querySelector('#slv').hidden",timeout=15000);pg.wait_for_timeout(500);s=st();print(s);ok(' / ' not in s[1],'jedna nová věc se oslaví sama')
        pg.click('[data-slb=d]');pg.wait_for_timeout(1500);s=st();ok(not s[0] and s[3]=='shop','zpátky v obchodě')
        n=pg.locator('#pan .slb');ok(n.count()==1 and n.is_visible(),'tlačítko v detailu obchodu')
        if KAM!='-':pg.screenshot(path=KAM+'/uk_obchod.png')
        n.click();pg.wait_for_timeout(600);ok(st()[0],'spustí se znovu');pg.click('[data-slb=z]');pg.wait_for_timeout(400);ok(st()[0],'Přehrát znovu');pg.click('[data-slb=d]');pg.wait_for_timeout(300)
        pg.evaluate("G.x(\"go('vys')\")");pg.wait_for_timeout(700);n=pg.locator('#vb .slb');ok(n.count()==1 and n.is_visible(),'tlačítko ve výstavce')
        if KAM!='-':pg.screenshot(path=KAM+'/uk_vystavka.png')
        n.click();pg.wait_for_timeout(500);ok(st()[0],'z výstavky');pg.click('[data-slb=d]');pg.wait_for_timeout(500);ok(st()[3]=='vys' and not st()[0],'zpátky ve výstavce')
        pg.evaluate("G.x(\"go('menu')\")");pg.wait_for_timeout(500);pg.evaluate("G.x('SK_()').start(0)");ok(pg.evaluate("J.x('SLV===null&&STAV_===0')"),'level po ukázce běží normálně')
        pg.evaluate("G.x(\"go('menu');sv.own[Y.find(y=>!sv.own[y.id]&&y.r>1).id]=1\")");pg.wait_for_function("!document.querySelector('#slv').hidden",timeout=15000);pg.wait_for_timeout(5500)
        if KAM!='-':pg.screenshot(path=KAM+'/uk_koupene.png')
        pg.click('[data-slb=k]');pg.wait_for_timeout(1300);r=pg.evaluate("[G.x('scr'),G.x('skZ&&skZ.y'),document.querySelector('#zkp').hidden,document.querySelector('#zkp h2')?.textContent,document.querySelector('#slv').hidden]");print(r);ok(r[0]=='sk' and r[1] and not r[2] and r[4],'Do zkušebny otevře přehled nové věci')
        if KAM!='-':pg.screenshot(path=KAM+'/uk_zkusebna.png')
        pg.click('#zkp [data-go]');pg.wait_for_timeout(900);ok(st()[3]=='shop' and not st()[0],'ze zkušebny zpátky do obchodu')
        ok(not er,'bez chyb '+str(er[:3]))
    b.close()
print('CHYB',ch)
