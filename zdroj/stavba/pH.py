import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("const honRych=x=>","/*HONIC*/\n/*/HONIC*/\nconst honRych=x=>")
r("(1.03+Math.min(.5,((H9?.m0||0)+Math.max(0,x))*.00045))","(1.03+Math.min(.5,((H9?.m0||0)+Math.max(0,x))*.00045)*(H9?.u?1:1))")
# svět jeviště
r("SW=typeof k==='number'?k/10|0:","SW=DE===4&&H9?H9.w||0:typeof k==='number'?k/10|0:")
r("v.f();L.sv2=SW>0;","v.f();L.sv2=SW>0&&DE!==4;")
r("const q of['tk','zr'","const q of['lz','tk','zr'")
r("const[b,b2]=DE===4&&H9?[HKUL[H9.u%7][1],HKUL[(H9.u+3)%7][1]]:jevB()","const[b,b2]=DE===4&&H9?[SKW[H9.w||0].c,SKW[H9.w||0].c]:jevB()")
r("s=DE===4?{w:HKUL[H9.u%7][0],c:HKUL[H9.u%7][1]}:SKW[skW]","s=DE===4?SKW[H9.w||0]:SKW[skW]")
r("i:DE===4?H9.u%10:","i:DE===4?(H9.w||0)*10+H9.u%9:")
# trať
r("k:['turbo','turbo','magnet','stit'][R()*4|0]})};let min=''","k:['turbo','turbo','magnet','stit',HOV[SW][2][0],HOV[SW][2][0]][R()*6|0]})},zl9=(x,y)=>L.pk.push({x,y,k:HOV[SW][1][0]}),lz9=(x,y=0)=>L.lz.push({x:x-1.25,X:x+1.25,y,c:honLc()});let min=''")
r("if(m()>220)V.push('kruh2','mra2','vos','kruh');","if(m()>150)V.push('louze','patra','ostr');if(m()>220)V.push('kruh2','mra2','vos','kruh');if(m()>400)V.push('louze','zla','patra','ostr');")
r("  else if(k==='vos'){const w=v*1.8;","""  else if(k==='louze'){const w=v*1.9;zem(x,x+w);lz9(x+w*.4);obl(x+w*.4-1.9,x+w*.4+1.9,4,1.7,1);if(R()<.35+.3*T9)lz9(x+w*.4+v*.8);x+=w}
  else if(k==='zla'){const w=v*2;zem(x,x+w);zl9(x+w*.45,R()<.5?1.05:2.7);rada(x+w*.1,x+w*.3,3);rada(x+w*.6,x+w*.9,4);x+=w}
  else if(k==='patra'){/* horní cesta s vylepšením, dolní s loužemi */const w=v*2.6;zem(x,x+w);pol(x+v*.75,x+v*1.15,1.9);pol(x+v*1.45,x+v*2.1,3.4);rada(x+v*1.5,x+v*2,4,4.2);if(pk>0){pi(x+v*1.98,4.5);pk=0}lz9(x+v*1.5);if(m()>400)zl9(x+v*1.95,1.05);x+=w}
  else if(k==='ostr'){zem(x,x+v*.6);x+=v*.6;const n=3+(R()*2|0);for(let i=0;i<n;i++){const g=v*(.38+.1*T9),h=[0,.7,1.3][R()*3|0];obl(x,x+g,3,1.8+h,.9);x+=g;zem(x,x+v*.62,h);x+=v*.62}zem(x,x+v*.7);x+=v*.7}
  else if(k==='vos'){const w=v*1.8;""")
r("function honUsek(){level(","function honUsek(){honSvet();level(")
r("sr:0,hl:0,re:honRek()};honUsek();rad(","sr:0,hl:0,re:honRek(),e:{},mi:0,vyd:0,w:-1};honEk='';honUsek();rad(")
# fyzika věcí
r("h.v=honRych(P.x)*(h.tu>0?1.32:1);","honVeci(dt);h.v=honRych(P.x)*(h.tu>0?1.32:honMa('med')?.87:1);")
r("h.D-=.2*(Q.bo-h.bo)","h.D-=(honMa('dvoj')?.4:.2)*(Q.bo-h.bo)")
r("const u=.62+h.n*.13+h.t*.0035-(V.v-7.6)*.16;h.D+=(h.tu>0?-4.6:Math.max(.25,u))*dt;","const u=.5+Math.min(.65,h.n*.07)+Math.min(.45,h.t*.0013)-(V.v-7.6)*.16+(honMa('med')?1.5:0);h.D+=(h.tu>0?-4.6:honMa('zpom')?-1.6:Math.max(.25,u))*dt;")
i=s.index("k.pr=1;jis(k.x,k.y,26,k.k==='turbo'");j=s.index("const naD=",i)
s=s[:i]+"k.pr=1;jis(k.x,k.y,26,hx(HOE[k.k].c),7);honDej(k.k,HOE[k.k].n||(HOE[k.k].z?HOV[SW][1][1]:HOV[SW][2][1]))}\n "+s[j:]
r("const naD=h.D<V.R*.97&&!P.la","const naD=h.D<V.R*(honMa('lano')?1.5:honMa('krat')?.6:.97)&&!P.la")
r("rad(ntx(['Další jeviště!','Next stage!']),1.6)","rad(ntx(SKW[h.w].n),1.8)")
r("function skok(v=vyb().j){","function skok(v=vyb().j){if(DE===4)v*=honMa('tez')?.9:honMa('pera')?1.22:1;")
r("honHk='';function honHud(){","honHk='';function honHud(){honIko();")
i=s.index(" for(const k of L.pk)if(!k.pr&&Math.abs(k.x-cam.x)<15){const y=k.y+Math.sin(T*2.6+k.x)*.12;if(k.k==='turbo')");j=s.index("\n",i)
s=s[:i]+" honKresV(x=>Math.abs(x-cam.x)<16);"+s[j:]
r("dr('mra',M(b,","dr(honModM(),M(b,");r("if(!m.pr)for(let i=0;i<6;i++)dr('noha',M(b,","if(!m.pr&&honModM()==='mra')for(let i=0;i<6;i++)dr('noha',M(b,")
r("dr('vosa',m);for(const s of[1,-1])dr('kri',","dr(honModV(),m);if(honModV()==='vosa')for(const s of[1,-1])dr('kri',")
r("dr('zele',M(mT(s.x,s.y||0,0),mS(1-q*.3,1+q,1-q*.3)))}","if(DE===4&&SW)dr('tkj'+SW,M(mT(s.x,(s.y||0)+.72+q*.3,0),mS(.62)));else dr('zele',M(mT(s.x,s.y||0,0),mS(1-q*.3,1+q,1-q*.3)))}")
r("aura(g,y,q.x,q.y,R*.86,T,.45);","aura(g,y,q.x,q.y,R*.86,T,.45);if(DE===4)honNad();")
r('<span id="hod" class="zb"></span></div>','<span id="hod" class="zb"></span></div><div id="hoe" aria-live="off"></div>')
r('function honPad(){H9.D+=6;','function honPad(){H9.D+=4.6;')
r('P.vx=v;h.D=D;h.bl=.7;','P.vx=v;h.D=Math.max(6,D-2.5);h.bl=.7;')
# konec: za co jsou diamanty a kolik chybí k další odměně
r("""<div class="kt"><span>${z?ntx(['Hraješ s půjčenými""","""<div class="kt"><span>${ntx(['Za chycení','For catches'])} <b>${h.d-(h.vyd||0)}</b></span><span>${ntx(['Za výdrž','For distance'])} <b>${h.vyd||0}</b></span><span>${ntx(['Další odměna na','Next reward at'])} <b>${kc(S.honCil(h.mi||0)[0])} yo</b></span></div><div class="kt"><span>${z?ntx(['Hraješ s půjčenými""")
r("return{start:hraj,stnT","return{start:hraj,honCil,stnT")
css="""#hoe{display:none}#sk.hon #hoe{position:absolute;left:50%;top:56px;transform:translateX(-50%);display:flex;gap:14px;pointer-events:none;z-index:3}#hoe span{display:grid;grid-template-columns:38px auto;column-gap:8px;align-items:center;text-shadow:0 1px 4px #000}#hoe i{grid-row:1/3;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,#141018 0 58%,#0000 60%),conic-gradient(var(--k) var(--u),#ffffff24 0)}#hoe svg{width:21px;height:21px;fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}#hoe b{font-size:17px;font-weight:500;line-height:1}#hoe em{font-style:normal;font-size:12px;line-height:1.1;color:#ffffffd0;white-space:nowrap}#hoe .z i{border-radius:0;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)}#hoe .z b{color:var(--k)}#hoe .ko i{animation:hok .3s steps(2) infinite}@keyframes hok{50%{opacity:.35}}#a #sk.hon #skr{top:106px!important}@media(max-height:340px){#sk.hon #hoe{top:50px;gap:9px}#hoe span{grid-template-columns:30px auto;column-gap:5px}#hoe i{width:30px;height:30px}#hoe svg{width:16px;height:16px}#hoe b{font-size:14px}#hoe em{font-size:10.5px}#a #sk.hon #skr{top:90px!important}}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(sys.argv[2],'w',encoding='utf8').write(s)
