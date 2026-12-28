# Mění provázek nástroj každého světa? Délka, síla, pružnost: co se změří ve hře s krátkým a dlouhým, slabým a silným, tuhým a pružným. A projeví se materiál a vlastnost při zásahu nástrojem?
from playwright.sync_api import sync_playwright
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={azStart,azKrok,azNep,azNit,azVl,azMer,azSkluz,azVir2,azOhn,azUder,azLed,azKlic,azLc,azRoz,azCara,AZVT,BY,SBY,AZL,T(v){T+=v},set(y,s){azY9=y;azS9=s;scr='are'},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
open(D+'pz.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}pz.html');pg.wait_for_timeout(400);pg.evaluate("window.ST=1;J.sv.t.l=1")
    print(pg.evaluate("""()=>{const B=J.SBY.bavlna,Y=J.BY.start,o=[],nov=(i,s,y={})=>{J.azStart(i,1);J.set({...Y,...y},{...B,...s});const A=J.AZ;A.V=J.azVl({...Y,...y},{...B,...s});A.mr=null;A.E=[];A.K=[];A.P=[];A.S=[];A.sn=1e9;A.im=1e9;A.L={...A.L,vl:0,uk:[['z',999]],m:0,ds:0};A.x=360;A.y=600;A.H=[[360,600],[360,601]];return A},nep=(A,t,x,y,q)=>{J.azNep(t,x,y);const e=A.E[A.E.length-1];Object.assign(e,{z:0,sta:1,nz:99},q);return e},kr=(A,n)=>{for(let i=0;i<n;i++){J.T(.016);J.azKrok(.016)}};
     const dlouhy={cm:320},silny={pev:9},pruzny={pru:2},Z=[{},dlouhy,silny,pruzny];
     const mer={
      'paprsek: délka':s=>{const A=nov(11,s);A.LM.forEach(l=>l.on=0);A.LM[0].on=1;A.LM[0].x=360;A.LM[0].y=700;A.LM.slice(1).forEach(l=>l.x=40);kr(A,1);return A.bm?A.bm.L|0:0},
      'paprsek: čas na lampu':s=>{const A=nov(11,s);A.LM.forEach((l,i)=>{l.on=i?0:1;l.x=i?40:360;l.y=i?40:700});A.LM[1].x=360;A.LM[1].y=420;let n=0;while(!A.LM[1].on&&n++<300)kr(A,1);return+(n*.016).toFixed(2)},
      'skluz: ujetá dráha':s=>{const A=nov(21,s);A.IC=[];A.L.ic=0;A.sl={x:600,y:80,t:0};let d=0,n=0;while(A.sl&&n++<900){const x=A.x,y=A.y;kr(A,1);d+=Math.hypot(A.x-x,A.y-y)}return d|0},
      'kostka: zásahů':s=>{const A=nov(21,s),c={x:1,y:1,r:23,hp:2,s:0,t:1};let n=0;while(c.hp>0){J.azLed(c);n++}return n},
      'kolečko: délka závěsu':s=>{const A=nov(31,s);A.kol={x:360,y:900,px:360,py:900,r:21,a:0,v:0,t:0};kr(A,2);return Math.hypot(A.kol.x-A.x,A.kol.y-A.y)|0},
      'kolečko: rána Lisu':s=>{const A=nov(31,s),e=nep(A,'li',360,300,{pod:0,c:9}),h=e.hp;J.azUder(e);return+(h-e.hp).toFixed(1)},
      'plamen: vteřin':s=>{const A=nov(41,s);A.PO=[{x:360,y:600}];kr(A,1);return+A.hor.toFixed(1)},
      'výbuch: dosah':s=>{const A=nov(41,s);for(let i=0;i<40;i++)nep(A,'uz',300+i*4,300);J.azOhn(300,300,80);return A.E.filter(e=>e.hp<=0).length},
      'čára: délka':s=>{const A=nov(61,s);A.mr=null;return J.azLc()|0},
      'čára: rozběh na pralinku':s=>{const A=nov(61,s);A.mr=null;return J.azRoz()|0},
      'čára: vteřin na 400':s=>{const A=nov(61,s);A.mr=null;A.x=100;A.y=500;A.im=99;A.BO=[];J.azCara([[100,500],[500,500]]);let n=0;while(A.bh&&n++<200)kr(A,1);return+(n*.016).toFixed(2)},
      'vír: do roztočení':s=>{const A=nov(51,s);let n=0;A.vx=A.vy=0;while(!(A.vi>1.15)&&n++<300){A.cil=[A.x,A.y];kr(A,1)}return+(n*.016).toFixed(2)},
      'vír: šířka':s=>{const A=nov(51,s);A.vi=1.3;for(let i=0;i<40;i++)nep(A,'uz',A.x+20+i*6,A.y);J.azVir2();return A.E.filter(e=>e.hz9>0||e.hp<=0).length}};
     for(const k in mer)o.push(k+': základ '+mer[k]({})+' | dlouhý '+mer[k](dlouhy)+' | silný '+mer[k](silny)+' | pružný '+mer[k](pruzny));return o.join('\\n')}"""))
    print(pg.evaluate("""()=>{const B=J.SBY.bavlna,Y=J.BY.start,S=Object.values(J.SBY),z=[];const nov=(i,s)=>{J.azStart(i,1);J.set(Y,s);const A=J.AZ;A.V=J.azVl(Y,s);A.mr=null;A.E=[];A.K=[];A.P=[];A.S=[];A.F=[];A.sn=1e9;A.im=1e9;A.x=360;A.y=800;A.H=[[360,800],[360,801]];A.L={...A.L,vl:0,uk:[['z',999]],m:0};return A};
     const stav=(s,i)=>{const A=nov(i,s),t=i===51?'me':i===31?'ro':i===41?'uz':i===11?'dv':'uz';const m=(x,y,q)=>{J.azNep(t,x,y);const e=A.E[A.E.length-1];Object.assign(e,{z:0,sta:1,nz:99,pod:0},q);return e};const a=m(360,300,{hp:0}),b=m(400,330,{hp:50,hm:50}),c=m(360,440,{hp:50,hm:50}),d=m(300,220,{hp:50,hm:50});A.K.push({x:360,y:420,b:0,t:1,vx:0,vy:0,s:0});A.s4=11;A.zi=1;A.e=0;const r=Math.random;Math.random=()=>.5;J.azNit([a,b],360,300);Math.random=r;return JSON.stringify([A.K.length,A.K[0].mg||0,b.w>0,b.sl||0,b.oh||0,b.po||0,(A.ps9||[]).length,A.F.length,A.e,A.zi,A.E.map(e=>e.hp.toFixed(1)),c.ts||0])};
     for(const i of[11,21,31,41,51]){const zak=stav(B,i),vid={};for(const s of S){const V=J.azVl(Y,s);if(V.mat||V.fx||V.typ==='odr'||V.typ==='smy'){const k=[V.mat,V.fx,V.typ==='odr'||V.typ==='smy'?V.typ:''].join('/');if(vid[k])continue;vid[k]=1;const ok=stav(s,i)!==zak;if(!ok&&!(V.fx==='treti')&&!['vlasec','svit','ocel'].includes(V.mat)&&!['sbirka','odraz','pali'].includes(V.fx))z.push('svět '+((i/10|0)+1)+': '+s.id+' '+k)}}}return z.length?z:'materiály a vlastnosti provázků se projeví ve všech světech'}"""))
    print('chyby',er);b.close()
