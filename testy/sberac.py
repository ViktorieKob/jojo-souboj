# provázek Sběrač: švih chytí bonbony, srdíčko i zlatou odměnu a přitáhne je; tajné věci ne, přes zeď ne; nový pokus vše vrátí; dárek jen pro správce. python3 sberac.py [složka na snímky nebo -] [části s v d]
import sys
CA=sys.argv[2] if len(sys.argv)>2 else 'svd';FO=len(sys.argv)>1 and sys.argv[1]!='-'
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={G:s=>eval(s)};let lt=0;",1).replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1);open('/home/claude/jt/sberac'+CA+'.html','w',encoding='utf8').write(t);ch=0
def ok(d,*a):
    global ch;ch+=not d;print('ok   ' if d else 'CHYBA',*a,flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    def nova():
        c=b.new_context(viewport={'width':852,'height':393});pg=c.new_page();pg.er=[];pg.on('pageerror',lambda e:pg.er.append(str(e.stack)[:300]));pg.on('console',lambda m:m.type=='error' and 'net::' not in m.text and 'Fetch API' not in m.text and pg.er.append(m.text[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/sberac'+CA+'.html');pg.wait_for_timeout(900);return pg,(lambda s:pg.evaluate("s=>J.G(s)",s)),(lambda s:pg.evaluate("s=>EV(s)",s))
    pg,G,E=nova();pg.evaluate("()=>{ST_=1;J.G(\"SK_();for(let i=1;i<=170;i++)skS().l[i]=[1,0,0,9];go('sk')\");for(const e of document.querySelectorAll('#skn,#skz,#skr,#skh2'))e.style.display='none'}")
    PRI="""skW=%d;hraj(%d);sv.str['%s']=1;sv.es='%s';hraj(%d);novy();L.mr.length=L.vo.length=L.ku.length=L.ka.length=L.ry.length=L.st.length=0;na(20);P.y=RY;P.vx=P.vy=0;P.dir=1;L.bo.length=0;L.hr.length=0;L.zl.length=0;L.re.length=0;
     window.R0=vyb().sv;for(let i=0;i<4;i++)L.bo.push({x:20+R0*(.35+.15*i),y:RY,i,pr:0});L.hr.push({x:20+R0*.6,y:RY+.2,pr:0});L.zl.push({x:20+R0*.9,y:RY+.3,pr:0});L.re.push({x:20+R0*.7,y:RY,pr:0,rd:1});window.S0=L.so.length;"""
    KR="K.x=K.y=0;P.sv=0;P.la=null;K.p=K.pt=1;for(let i=0;i<%d;i++){T+=1/120;P.im=1;P.x=20;P.vx=0;krok(1/120);K.pt=0;if(P.sv>0){P.sa=P.s0=0;P.sm=1}}K.p=0;"
    if 's' in CA:
      for w,l in((0,0),(1,10),(2,20),(4,40)):
          for s in('svit','pastelka'):
              E(PRI%(w,l,s,s,l)+KR%150);r=E("[L.bo.filter(o=>o.pr).length,!!L.hr[0].pr,!!L.zl[0].pr,Q.zl[0],!!L.re[0].pr]");ok(r==[4,True,True,1,False],f'svět {w+1} {s}: 4 drobnosti, srdíčko a zlatá ano, tajná věc ne {r}')
    if 'v' in CA:
      E(PRI%(0,0,'bavlna','bavlna',0)+KR%150);r=E("[L.bo.filter(o=>o.pr).length,!!L.zl[0].pr]");ok(r==[0,False],f'obyčejný provázek nepřitahuje {r}')
      E(PRI%(0,0,'pastelka','pastelka',0)+"L.so.push({x:20+R0*.5,X:20+R0*.55,y:-1,Y:9,w:1});"+KR%150);r=E("[!!L.hr[0].pr,!!L.zl[0].pr]");E("L.so.length=S0");ok(r==[False,False],f'přes zeď srdíčko ani zlatou nevezme {r}')
      E(PRI%(0,0,'pastelka','pastelka',0)+"window.Z0=[L.zl[0].x,L.zl[0].y];"+KR%30);r=E("var a=[L.zl[0].ch9>0,L.zl[0].pr];var q=L.zl[0];novy();a.push(q.x===Z0[0]&&q.y===Z0[1],!!q.ch9,!!q.le9);a");ok(r==[True,0,True,False,False],f'nový pokus uprostřed švihu vrátí vše na místo {r}')
      E(PRI%(0,0,'pastelka','pastelka',0)+"window.Z0=[L.zl[0].x,L.zl[0].y];"+KR%30+"P.x=80;P.sv=0;sbDolet(1/120);sbDolet(1/120)");r=E("[L.zl[0].x===Z0[0]&&L.zl[0].y===Z0[1],!!L.zl[0].le9]");ok(r==[True,False],f'po návratu k vlajce neletí přes celý level {r}')
      if FO:
          from PIL import Image
          E(PRI%(1,10,'pastelka','pastelka',10));E("P.y=RY;cam.x=23");I=[]
          pg.evaluate("()=>{window.requestAnimationFrame=()=>0}");pg.wait_for_timeout(100);E("K.x=K.y=0;K.p=K.pt=1;0")
          for n in(7,8,8,8,10,14):
              E(f"for(let i=0;i<{n};i++){{T+=1/120;P.im=0;P.x=20;P.vx=0;krok(1/120);K.pt=0;if(i%2)sbKr(1/60)}}J.G('g.clearRect(0,0,W,H)');kresli(1/60)");pg.screenshot(path='/tmp/w9/sbx.png');I.append(Image.open('/tmp/w9/sbx.png').convert('RGB'))
          o=Image.new('RGB',(852*2,393*3))
          for k,m in enumerate(I):o.paste(m,(k%2*852,k//2*393))
          o.save(sys.argv[1]+'/sberac_svih.png')
      ok(not pg.er,'bez chyb',pg.er[:2])
    if 'd' in CA:
      # dárek
      for spr in(1,0):
          pg,G,E=nova();G("webSync=async()=>{};ACC=ACC||1;0") if False else G("webSync=async()=>{};sv.auk=1;$('#card').hidden=true;0")
          G(f"acc={{id:'zk',k:'x',n:'zk'}};cloud='ok';SK_();skS().be.s901=skS().be.s902=1;dlNacti=async()=>{{}};dlTik=()=>{{}};DLM={{id:'zk',pocet:0,prehled:{'true' if spr else 'false'},dary:[],navrhy:[]}};go('menu')");pg.wait_for_timeout(2600)
          v=G("[!$('#dar').hidden,!!sv.str.pastelka]");ok(v==[bool(spr)]*2,'správce dárek dostane' if spr else 'jiný účet dárek nedostane',v)
          if spr:
              ok(pg.evaluate("()=>[...document.querySelectorAll('#dar h1,#dar p,#dar button,#dar canvas')].every(e=>{const r=e.getBoundingClientRect();return r.top>=-1&&r.bottom<=innerHeight+1&&r.left>=-1&&r.right<=innerWidth+1&&e.scrollWidth<=e.clientWidth+1})"),'okno se vejde')
              ok(pg.evaluate("()=>{const d=document.querySelector('#dar .dy').getContext('2d').getImageData(0,0,380,380).data;let n=0;for(let i=3;i<d.length;i+=4)n+=d[i]>0;return n}")>5000,'cívka i odměny se v okně kreslí')
              if FO:[(pg.wait_for_timeout(350),pg.screenshot(path=f'{sys.argv[1]}/dar{i}.png')) for i in range(4)]
              pg.click('[data-dar=ph]');pg.wait_for_timeout(500);r=G("[scr,sv.es,skS().be.s904]");ok(r==['sk','pastelka',1],'tlačítko nasadí provázek a otevře level',r);G("go('menu')");pg.wait_for_timeout(1500);ok(G("$('#dar').hidden"),'podruhé se dárek neukáže')
          ok(not pg.er,'bez chyb',pg.er[:2])
    b.close()
print('CHYB',ch)
