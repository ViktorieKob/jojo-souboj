# vlastnosti provázků: každá se po švihu opravdu projeví
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1);open('/home/claude/jt/vl.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e.stack)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/vl.html');pg.wait_for_timeout(900);E=lambda s:pg.evaluate("s=>EV(s)",s)
    pg.evaluate("document.querySelector('[data-go=lab]').click()");pg.wait_for_timeout(500)
    for f in(None,'jiskra','coin','mraz','oprava','toc','pali','blesk','treti','odraz','sbirka'):
        print(str(f).ljust(8),E("""(()=>{sv.t={l:1};skL=6;skPr=1;skZ=null;go('sk');const s=curS(),f0=s.fx;s.fx=%s;let o=[];try{na(20);P.y=RY;P.vy=0;const A=L.mr.concat(L.vo).slice(0,4);A.forEach((e,i)=>{e.pr=0;e.X=e.x=22+i*1.3;if(e.Y!==undefined){e.Y=e.y=.6}});L.st.splice(0,99,{x:23,y:.3,pr:0});L.bo.splice(0,99,{x:22.5,y:.6,pr:0,i:0});
          Q.op9=5;Q.zi=1;Q.nb=0;const zc=Q.zc;P.y=%s;P.gr=0;P.kr=2;P.dir=1;K.y=0;K.p=K.pt=1;let vy=-9;for(let i=0;i<60;i++){T+=1/120;for(const e of A)if(!e.pr){e.X=e.x}krok(1/120);K.pt=0;vy=Math.max(vy,P.vy)}K.p=0;
          return 'sraženo '+[...L.mr,...L.vo].filter(e=>e.pr).length+', bonbony '+Q.bo+' nabití '+Q.nb+', coiny +'+(Q.zc-zc)+', srdíčka '+Q.zi+', zpomalení '+pomal(23)+', nadnesení '+vy.toFixed(1)+', střep '+(L.st[0].pr?'rozbitý':'celý')}finally{s.fx=f0}})()"""%(repr(f) if f else 'undefined','1.0')))
    print(er[:3]);b.close()
