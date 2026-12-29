# půlky yoya zvlášť: ED.pr = druhá půlka, ED.ps = 1, když jsou hlavní pole pravá půlka
import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# data
r("c:h(q?.c,'#ffffff'),d:h(q?.d,null),...(q?.t==='obr'?","c:h(q?.c,'#ffffff'),d:h(q?.d,null),...(q?.t==='obr'?")
i=s.index("function cistN(o){");j=s.index("function texV(y)",i);A=s[i:j]
B=A.replace("function cistN(o){","function cistN(o,pul){",1)
assert "...cistX(o)}}" in B
B=B.replace("...cistX(o)}}","...cistX(o)};if(!pul&&o.pr&&typeof o.pr==='object'){const p=cistN({...o.pr,pr:0},1);R9.pr={a:p.a,b:p.b,L:p.L,dr:p.dr};R9.ps=o.ps?1:0}return R9}",1).replace(" return{n:cisT(o.n,18)"," const R9={n:cisT(o.n,18)",1)
s=s[:i]+B+s[j:]
r("pas:Object.hasOwn(PAS,o.pas)?o.pas:y.pas,p:n(o.p,10,99999,[300,1200,3500,9000,20000,45000][y.r])","...(o.pr&&typeof o.pr==='object'?{pr:{v:typeof o.pr.v==='string'&&/^[a-z0-9_]{2,16}$/.test(o.pr.v)?o.pr.v:y.v,pal:(Array.isArray(o.pr.pal)?o.pr.pal:P).slice(0,9).map((c,i)=>jeH(c)?c:P[i]||'#ffffff')},ps:o.ps?1:0}:{}),pas:Object.hasOwn(PAS,o.pas)?o.pas:y.pas,p:n(o.p,10,99999,[300,1200,3500,9000,20000,45000][y.r])")
r("y={...b,id,n:o.n||b.n,d:o.d||b.d,r:o.r,s:o.s,m:o.m,v:o.v,pal:o.pal,ab:o.ab,pas:o.pas};","y={...b,id,n:o.n||b.n,d:o.d||b.d,r:o.r,s:o.s,m:o.m,v:o.v,pal:o.pal,ab:o.ab,pas:o.pas,...(o.pr?{pul:o.pr,ps:o.ps}:{})};")
r("for(const q of o.L)if(q.o)dejObr(q.o);","for(const q of[...o.L,...(o.pr?.L||[])])if(q.o)dejObr(q.o);")
# síť: levá a pravá část za sebou, každá se svojí texturou
r("function build(y){const zr=!!y.nd?.L?.some(q=>q.t==='obr'),","/* textury obou půlek: [levá, pravá], druhá jen když je jiná */\nfunction texP(y){const o=y.nd?.pr?y.nd:null,k=o||y.pul?1:0;if(!k)return[tex(y)];const h=tex(o?{...y,nd:{...o,pr:null}}:{...y,pul:null}),d=tex(o?{...y,nd:{...o,...o.pr,pr:null}}:{...y,v:y.pul.v,pal:y.pul.pal,pul:null});return(o||y).ps?[d,h]:[h,d]}\nfunction build(y){const dve=!!(y.nd?.pr||y.pul),zr=dve||!!y.nd?.L?.some(q=>q.t==='obr'),vP=[],")
r("return[q[0]/l,q[1]/l]};\n  for(const s of[-1,1])for(let i=1;i<P.length;i++){const a=P[i-1]","return[q[0]/l,q[1]/l]};\n  for(const s of[-1,1])for(let i=1,vL=v,v9=s>0&&dve?vP:v;i<P.length;i++){const v=v9,a=P[i-1]")
r("if(EXT[y.s])for(const s of[-1,1])EXT[y.s](extra(v,s),s);","if(EXT[y.s])for(const s of[-1,1])EXT[y.s](extra(s>0&&dve?vP:v,s),s);")
r(" const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,tex(y));gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);"," const nL=v.length/8;for(const q of vP)v.push(q);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);const[t,t2]=texP(y).map(c=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return t});")
r("return{b,t,n:v.length/8,u:0}}","return{b,t,t2,nL,n:v.length/8,u:0}}")
r("gl.drawArrays(gl.TRIANGLES,0,m.n);gl.uniform1f(U.ti,0);","if(m.t2){gl.drawArrays(gl.TRIANGLES,0,m.nL);gl.bindTexture(gl.TEXTURE_2D,m.t2);gl.drawArrays(gl.TRIANGLES,m.nL,m.n-m.nL);gl.bindTexture(gl.TEXTURE_2D,m.t)}else gl.drawArrays(gl.TRIANGLES,0,m.n);gl.uniform1f(U.ti,0);")
s=s.replace("gl.deleteTexture(mesh[o].t);","gl.deleteTexture(mesh[o].t);mesh[o].t2&&gl.deleteTexture(mesh[o].t2);").replace("gl.deleteTexture(mesh._ed.t))","gl.deleteTexture(mesh._ed.t),mesh._ed.t2&&gl.deleteTexture(mesh._ed.t2))").replace("gl.deleteTexture(mesh[id].t))","gl.deleteTexture(mesh[id].t),mesh[id].t2&&gl.deleteTexture(mesh[id].t2))")
# editor: textura právě upravované půlky
r("function edTex(c){const m=mesh._ed;if(!m||!gl)return;gl.bindTexture(gl.TEXTURE_2D,m.t);","function edTex(c){const m=mesh._ed;if(!m||!gl)return;gl.bindTexture(gl.TEXTURE_2D,m.t2&&ED?.ps?m.t2:m.t);")
r("if(kr){const t=edV?0:Math.PI/2;","if(kr){const t=edV?0:ED.ps?-Math.PI/2:Math.PI/2;")
r("if(kr0){yaw=.62;pit=.15}","if(kr0){yaw=ED.ps?-.62:.62;pit=.15}")
r("const edSay=m=>","""/* která půlka se upravuje. Obě = stejné. Zvlášť = druhá půlka se uloží vedle a při přepnutí se prohodí */
const PUL9=()=>jeU(ED)?['v','pal']:['a','b','L','dr'],edPul=()=>ED.pr?ED.ps?2:1:0,edPulB=()=>volby('pul',[[0,ntx(['Obě','Both'])],[1,ntx(['Levá','Left'])],[2,ntx(['Pravá','Right'])]],edPul(),'pul9');let edPp=0;
function edPulN(v){const n=edPul();if(v===n)return;const kop=()=>JSON.parse(JSON.stringify(Object.fromEntries(PUL9().map(k=>[k,ED[k]]))));if(!v){if(performance.now()-edPp>4000&&JSON.stringify(kop())!==JSON.stringify(ED.pr)){edPp=performance.now();return edSay(ntx([`Druhá půlka se přepíše touhle. Klepni na Obě ještě jednou.`,`The other half will be replaced by this one. Tap Both again.`]))}delete ED.pr;delete ED.ps;edPp=0}else if(!n){ED.pr=kop();ED.ps=v===2?1:0}else{const d=ED.pr;ED.pr=kop();Object.assign(ED,d);ED.ps=v===2?1:0}edL=Math.min(edL,(ED.L?.length||0)-1);if(ED.pal)edPc=Math.min(edPc,ED.pal.length-1);edMsg='';yaw=ED.ps?-.62:.62;edZ=1;edZm(true)}
const edSay=m=>""")
r("function edNast(k,v){","function edNast(k,v){if(k==='pul')return edPulN(+v);")
r("if(edT==='v'&&jeU(ED))h=edVz();else if(edT==='v')h=`","if(edT==='v'&&jeU(ED))h=edPulB()+edVz();else if(edT==='v')h=edPulB()+`")
r("</button>${volby('V',[[0,tt('Plocha')]","</button>${edPulB()}${volby('V',[[0,tt('Plocha')]")
r("snd(500,.05);edUI();return true}if(d.e){edAkce(d.e);return true}return false}","snd(500,.05);{const m=edMsg;edUI();if(d.vb==='pul'&&edPp)edSay(m)}return true}if(d.e){edAkce(d.e);return true}return false}")
# kresleni zblizka
r("b('z0',ntx(['Plocha','Face']),!DKN.z)","b('pul',ntx([['Obě','Both'],['Levá','Left'],['Pravá','Right']][edPul()]))+b('z0',ntx(['Plocha','Face']),!DKN.z)")
r("function dkAk(a){","function dkAk(a){if(a==='pul'){const n=edPul();if(!n)edPulN(1);else edPulN(n===1?2:1);DK.r=[];dkPod();dkVse();dkUI();dkZa();return dkSay(ntx([`Kreslíš na ${edPul()===1?'levou':'pravou'} půlku. Zpátky na obě stejné jde v editoru.`,`You draw on the ${edPul()===1?'left':'right'} half. Making both the same again is in the editor.`]))}")
r("texV({s:ED.s,nd:{...y.nd,dr:[]}})","texV({s:ED.s,nd:{...y.nd,pr:null,dr:[]}})")
open(sys.argv[2],'w',encoding='utf8').write(s)
