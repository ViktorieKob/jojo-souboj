from playwright.sync_api import sync_playwright
import sys,json
BOT="""(o)=>{const kit_=o.kit,rk=o.rk;let sd=o.sd||1;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;sv.y=kit_?4:0;sv.p=kit_?3:0;hraj();const log=[];let n=0,lx=0,lj=0,wait=0,ph=0,last=0;const D=[];
const press=k=>{if(!K[k]){K[k]=1;K[k+'t']=1}};let hold=0,re=[];
for(;n<120*300&&ST==='hra';n++){
 if(P.mr){if(!last){D.push([+P.x.toFixed(1),+P.y.toFixed(1)]);last=1}krok(1/120);K.j=K.p=0;hold=0;continue}last=0;
 if(n%Math.max(1,rk|0)===0||P.run){
 const x=P.x+(R()-.5)*(o.sum||0);K.x=1;K.y=0;
 const edge=(a,b)=>x>a&&x<b;
 if(hold>0){hold--}else K.j=0;
 const jump=h=>{if(!K.j){K.j=1;K.jt=1;hold=h}};
 // mezery a schody
 if(P.gr&&!P.la){
  if(edge(12.9,13.6)||edge(18.2,19.1)||edge(36.9,38.1)||edge(51.9,53.1)||edge(221.8,223.1))jump(40);
  for(const m of L.mr)if(!m.pr&&m.X-P.x>0&&m.X-P.x<2.6)jump(14);
  if(P.run){for(const s of L.st)if(s.x-x>1.6&&s.x-x<3.6)jump(8);if(edge(156,157.2)||edge(166.6,168))jump(30)}
  for(const m of L.me){if(P.x<m.x-3.6&&P.x>m.x-4.6){const a=T*2.1%TAU;if(!(a>.2&&a<1.0))K.x=0}}
 }
 if(P.run&&!P.gr){const ob=L.ob[0];if(!(ob.p>T)&&Math.hypot(ob.x-P.x,ob.y-P.y)<1.2){K.j=0;jump(20)}}
 // houpani
 const pit=(P.x>37&&P.x<47)||(P.x>52&&P.x<69)||(P.x>222&&P.x<239);
 if(pit&&!P.gr&&!P.la){if(P.cil?.t==='hk'&&P.cil.h.x>P.x&&P.vy<3){press('p')}}
 if(P.la?.t==='hk'){const h=P.la.h;if(P.x>h.x+1.6&&P.vx>2&&P.vy>1.5||(P.x>h.x+2.5&&P.vx<1.5)&&P.vy>-.5){K.p=0}else K.x=P.vx>=0?1:-1}
 // uloha s polevou
 const k=L.ko;if(!k.hot&&P.x>94&&P.x<108.6){if(k.y>3){if(P.x<97.2||Math.abs(P.x-97.35)>.2)K.x=cl((97.35-P.x)*2,-1,1);else{K.x=0}if(Math.abs(P.x-97.35)<.35&&P.cil?.t==='ko')press('p')}else{K.p=0;if(P.x<k.x-.9)K.x=1;else if(P.gr)jump(20),K.x=-1;else K.x=-1}}
 if(k.hot&&P.x<106.4&&P.gr&&k.x-P.x>0&&k.x-P.x<2)jump(24);
 if(k.hot&&P.x>104.2&&P.x<105.2&&L.fo[1].on<.8)K.x=0;
 // vosa
 for(const v of L.vo)if(!v.pr&&v.X-P.x<5&&v.X>P.x){if(v.X-P.x<3.2){K.x=v.X-P.x<2.6?-1:0;if(!(P.sv>0)){K.p=0;P.dir=1;press('p')}}}
 if(P.sv>0&&!P.la)K.p=0;
 // madlo
 if(P.x>205&&P.x<219&&Q.br<1&&!Q.brT){if(P.la?.t==='ma')K.x=-1;else if(P.x>213){K.x=0;if(P.cil?.t==='ma'){K.p=0;press('p')}}}
 }
 if((!P.la&&!(P.sv>0))&&K.p&&!K.pt)K.p=0;
 krok(1/120);
 if(n%120===0){log.push(P.x|0)}}
return{konec:ST,cas:+Q.cas.toFixed(1),pady:D.slice(0,9),bon:Q.bo,zl:Q.zl.join(''),x:P.x|0,log:log.slice(-14)}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:500]));pg.route('**fonts.g*/**',lambda r:r.abort())
    pg.goto('file:///home/claude/jojo-souboj/plosinovka/index.html');pg.wait_for_timeout(500);pg.evaluate("window.ST_=1")
    for o in json.loads(sys.argv[1]):print(o,pg.evaluate(BOT,o))
    print(er[:4]);b.close()
