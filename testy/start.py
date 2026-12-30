# HRA SE MUSÍ VŽDYCKY NAČÍST: start s návrhy v paměti (všechny druhy, i s body, úpravami původních a s nastavením, co je venku), prázdná i rozehraná hra, na webu i v Claude
import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/jojo-souboj/index.html'
t=open(f,encoding='utf8').read();CH=0
A=['stit','uskok','magnet'];N=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    def zkus(jm,host,pam,vit):
        global CH
        c=b.new_context(viewport={'width':402,'height':874});pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:400]))
        c.route('**/*',lambda r:r.fulfill(body=t,content_type='text/html') if r.request.url==host else r.fulfill(json=vit) if 'vitrina' in r.request.url else r.fulfill(json={'chyba':'RELACE'}) if 'supabase' in r.request.url else r.abort())
        c.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;const o=%s;for(const k in o)localStorage.setItem(k,JSON.stringify(o[k]))}"%json.dumps(pam))
        for kolo in (1,2):
            pg.goto(host,wait_until='commit')
            for _ in range(60):
                pg.wait_for_timeout(250)
                if pg.evaluate("!!document.querySelector('#a')&&!document.querySelector('#uv')"):break
            else:er.append('NAČÍTÁNÍ VISÍ')
            pg.wait_for_timeout(300)
            if er:CH+=1;print('CHYBA',jm,host[8:14],'kolo',kolo,er[:2]);break
        c.close()
    # návrhy vyrobí sama hra
    pg=b.new_page();pg.route('**fonts.g*/**',lambda r:r.abort());open('/home/claude/jt/sta.html','w').write(t.replace("let lt=0;","window.J={EV:s=>eval(s)};let lt=0;",1));pg.goto('file:///home/claude/jt/sta.html');pg.wait_for_timeout(1500)
    V=json.loads(pg.evaluate("""J.EV(`(()=>{const O=[];sv.t={e:1};go('ed');for(let r=0;r<6;r++){edKd='y';edEdit(null,1);losuj(r);O.push({id:'n_zkusy'+r+'aa',data:cistO(OB()),stav:1});epEdit(null,1);losuj(r);O.push({id:'n_zkuss'+r+'aa',data:cistO(OB()),stav:1});for(const k of['st','sv','po']){keEdit(null,k,1);losuj(r);O.push({id:'n_zkus'+k+r+'aa',data:cistO(OB()),stav:1})}}
for(const id of['tresen','start','donut','popcorn17','faraon']){edEdit({id:uId(id),data:uZaklad(id),stav:0},1);if(!jeOdm(zakl(id)))boKlik(OB(),1,1);const d=cistO(OB());O.push({id:uId(id),data:d,stav:1})}edZ=0;ED=EP=KE=null;return JSON.stringify(O)})()`)"""));pg.close()
    V+=[{'id':'n_zzakce01','data':{**V[-5]['data'],'id':'svestka','ak':{'p':90,'od':'2026-01-01','do':'2036-12-31'}},'stav':1},{'id':'n_vydanilevelu','data':{'typ':'k','k':'st','id':'vydani','smz':1,'vy':{'v':[1023,1023,7]}},'stav':1}]
    print('návrhů',len(V));H={'sk':{'l':{str(i):[30,3,0,20] for i in range(1,25)}},'eq':'n_zkusy2aa','own':{'start':1,'n_zkusy2aa':1,'tresen':2},'tu':{'e':1,'l':1},'t':{'l':1},'lang':'en'}
    for host in('https://test.github.io/yoyo/','https://x.test/'):
        zkus('prázdná',host,{},V);zkus('návrhy v paměti',host,{'yoyo-vitrina':V},V);zkus('moje návrhy',host,{'yoyo-navrhy':[{**q,'data':{**q['data'],'jm':1},'stav':0} for q in V[:-1]],'jojo7':H},V);zkus('rozehraná',host,{'yoyo-vitrina':V,'yoyo-venku':[1023,3],'jojo7':H,'yoyo-editor':{'id':'n_zztresen','t':'h'}},V);zkus('nic na serveru',host,{'yoyo-vitrina':V,'jojo7':H},[])
    b.close()
print('CHYB',CH)
