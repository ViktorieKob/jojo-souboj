'use strict';
const $=q=>document.querySelector(q),cl=(v,a,b)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,TAU=Math.PI*2,rs=(s=>()=>(s=Math.imul(s^s>>>15,s|1),s^=s+Math.imul(s^s>>>7,s|61),((s^s>>>14)>>>0)/4294967296))(77);
const hx=h=>[1,3,5].map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2));
/* ===== displej: na výšku otočíme celou scénu ===== */
const A=$('#a'),cv=$('#c');let W=800,H=400,OT=0;
function rozmer(){const w=innerWidth,h=innerHeight;OT=h>w;W=OT?h:w;H=OT?w:h;A.style.width=W+'px';A.style.height=H+'px';A.style.transform=OT?`translate(${w}px,0) rotate(90deg)`:'';A.classList.toggle('ot',!!OT);const d=Math.min(devicePixelRatio||1,2);cv.width=W*d|0;cv.height=H*d|0}
/* ===== matice ===== */
const mI=()=>[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],mm=(a,b)=>{const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o},
mT=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1],mS=(x,y=x,z=x)=>[x,0,0,0,0,y,0,0,0,0,z,0,0,0,0,1],mZ=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,s,0,0,-s,c,0,0,0,0,1,0,0,0,0,1]},mY=a=>{const c=Math.cos(a),s=Math.sin(a);return[c,0,-s,0,0,1,0,0,s,0,c,0,0,0,0,1]},mX=a=>{const c=Math.cos(a),s=Math.sin(a);return[1,0,0,0,0,c,s,0,0,-s,c,0,0,0,0,1]},M=(...a)=>a.reduce(mm),
persp=(f,a,n,k)=>{const t=1/Math.tan(f/2);return[t/a,0,0,0,0,t,0,0,0,0,(k+n)/(n-k),-1,0,0,2*k*n/(n-k),0]},orto=(w,h,n,k)=>[1/w,0,0,0,0,1/h,0,0,0,0,-2/(k-n),0,0,0,-(k+n)/(k-n),1];
const nrm=v=>{const l=Math.hypot(...v)||1;return v.map(q=>q/l)},krs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const oko=(e,c,u=[0,1,0])=>{const z=nrm([e[0]-c[0],e[1]-c[1],e[2]-c[2]]),x=nrm(krs(u,z)),y=krs(z,x),d=(a)=>-(a[0]*e[0]+a[1]*e[1]+a[2]*e[2]);return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,d(x),d(y),d(z),1]};
/* ===== modely: pole čísel pozice3 normála3 barva3 lesk svit ===== */
const tr=(m,p)=>[m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12],m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13],m[2]*p[0]+m[6]*p[1]+m[10]*p[2]+m[14]];
const trn=(m,n)=>{const a=[m[0],m[1],m[2]],b=[m[4],m[5],m[6]],c=[m[8],m[9],m[10]],A=krs(b,c),B=krs(c,a),C=krs(a,b);return nrm([A[0]*n[0]+B[0]*n[1]+C[0]*n[2],A[1]*n[0]+B[1]*n[1]+C[1]*n[2],A[2]*n[0]+B[2]*n[1]+C[2]*n[2]])};
class G3{constructor(){this.v=[]}
 t(a,b,c,na,nb,nc,k,l,e,m){for(const[p,n]of[[a,na],[b,nb],[c,nc]]){const P=m?tr(m,p):p,N=m?trn(m,n):n;this.v.push(P[0],P[1],P[2],N[0],N[1],N[2],k[0],k[1],k[2],l,e)}return this}
 q(a,b,c,d,k,l=.4,e=0,m){const n=nrm(krs([b[0]-a[0],b[1]-a[1],b[2]-a[2]],[c[0]-a[0],c[1]-a[1],c[2]-a[2]]));this.t(a,b,c,n,n,n,k,l,e,m);return this.t(a,c,d,n,n,n,k,l,e,m)}
 // kvádr se sraženými hranami
 box(x,y,z,X,Y,Z,r,k,l=.4,e=0,m){r=Math.min(r,(X-x)/2.1,(Y-y)/2.1,(Z-z)/2.1);const a=[x,y,z],b=[X,Y,Z],P=(s,f)=>[0,1,2].map(i=>{const v=s[i]?b[i]:a[i];return f===i?v:v+(s[i]?-r:r)}),Q=(...p)=>{const c=[(x+X)/2,(y+Y)/2,(z+Z)/2],n=krs([p[1][0]-p[0][0],p[1][1]-p[0][1],p[1][2]-p[0][2]],[p[2][0]-p[0][0],p[2][1]-p[0][1],p[2][2]-p[0][2]]),d=n[0]*(p[0][0]-c[0])+n[1]*(p[0][1]-c[1])+n[2]*(p[0][2]-c[2]);if(d<0)p.reverse();if(p.length===4)this.q(...p,k,l,e,m);else{const w=nrm(d<0?n.map(q=>-q):n);this.t(...p,w,w,w,k,l,e,m)}};
  for(let f=0;f<3;f++){const u=(f+1)%3,w=(f+2)%3;for(const s of[0,1]){const c=(i,j)=>{const t=[0,0,0];t[f]=s;t[u]=i;t[w]=j;return P(t,f)};Q(c(0,0),c(1,0),c(1,1),c(0,1))}for(const i of[0,1])for(const j of[0,1]){const c=(h,ff)=>{const t=[0,0,0];t[f]=h;t[u]=i;t[w]=j;return P(t,ff)};Q(c(0,u),c(1,u),c(1,w),c(0,w))}}
  for(let i=0;i<8;i++){const s=[i&1,i>>1&1,i>>2&1];Q(P(s,0),P(s,1),P(s,2))}return this}
 // rotační těleso kolem osy y, profil [r,y]
 lat(p,s,k,l=.5,e=0,m){const n=p.map((_,i)=>{const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)];return nrm([b[1]-a[1],-(b[0]-a[0]),0])});for(let i=0;i<p.length-1;i++)for(let j=0;j<s;j++){const a=j/s*TAU,b=(j+1)/s*TAU,R=(q,w)=>[Math.cos(w)*q[0],q[1],Math.sin(w)*q[0]],N=(q,w)=>[Math.cos(w)*q[0],q[1],Math.sin(w)*q[0]],K=typeof k==='function'?k(i,j):k;const A=R(p[i],a),B=R(p[i],b),C=R(p[i+1],b),D=R(p[i+1],a),na=N(n[i],a),nb=N(n[i],b),nc=N(n[i+1],b),nd=N(n[i+1],a);if(p[i+1][0]>1e-5)this.t(A,C,B,na,nc,nb,K,l,e,m).t(A,D,C,na,nd,nc,K,l,e,m);else this.t(A,D,B,na,nd,nb,K,l,e,m)}return this}
 kou(r,k,l=.6,e=0,m,s=14){return this.lat(Array.from({length:9},(_,i)=>[Math.max(0,Math.sin(i/8*Math.PI))*r,-Math.cos(i/8*Math.PI)*r]),s,k,l,e,m)}
 val(r,h,k,l=.4,e=0,m,s=10){return this.lat([[r,0],[r,h]],s,k,l,e,m)}
 tor(R,r,k,l=.8,e=0,m,s=24,q=8){for(let i=0;i<s;i++)for(let j=0;j<q;j++){const P=(a,b)=>{const u=a/s*TAU,v=b/q*TAU,c=R+r*Math.cos(v);return[[Math.cos(u)*c,Math.sin(u)*c,Math.sin(v)*r],[Math.cos(u)*Math.cos(v),Math.sin(u)*Math.cos(v),Math.sin(v)]]},a=P(i,j),b=P(i+1,j),c=P(i+1,j+1),d=P(i,j+1);this.t(a[0],b[0],c[0],a[1],b[1],c[1],k,l,e,m).t(a[0],c[0],d[0],a[1],c[1],d[1],k,l,e,m)}return this}}
/* ===== vykreslování ===== */
const gl=cv.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'});
const prg=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,'#version 300 es\nprecision highp float;\n'+s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}['p','n','k','l'].forEach((a,i)=>gl.bindAttribLocation(p,i,a));gl.linkProgram(p);const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const q=gl.getActiveUniform(p,i).name;u[q]=gl.getUniformLocation(p,q)}return{p,u}};
const P1=prg(`in vec3 p,n,k;in vec2 l;uniform mat4 VP,O,LM;uniform vec4 B;out vec3 q,w,c;out vec2 m;out vec3 s;void main(){vec4 W=O*vec4(p,1);w=W.xyz;q=normalize(mat3(O)*n);c=k*B.rgb;m=l;vec4 S=LM*W;s=S.xyz*.5+.5;gl_Position=VP*W;}`,
`in vec3 q,w,c;in vec2 m;in vec3 s;uniform vec3 E,SV;uniform vec4 B;uniform float e2,T,TK;uniform highp sampler2DShadow Z;out vec4 o;
vec3 env(vec3 r){float a=smoothstep(.45,.62,r.y)*smoothstep(-.9,-.5,r.x)*smoothstep(.35,.05,r.x);float b=smoothstep(.62,.72,r.x)*smoothstep(.92,.84,r.x)*smoothstep(-.35,.0,r.y)*smoothstep(.8,.5,r.y);return mix(vec3(.05,.022,.035),vec3(.17,.10,.13),r.y*.5+.5)+a*vec3(2.5,2.1,1.7)+b*vec3(1.0,.8,1.3);}
void main(){vec3 N=normalize(q),V=normalize(E-w);if(dot(N,V)<0.)N=-N;
if(TK>.5){N=normalize(N+vec3(sin(w.x*3.1+T*2.3)*.13+sin(w.x*7.-T*1.7)*.06,0.,sin(w.z*4.+T*1.9+w.x)*.13));}
float nl=max(dot(N,SV),0.),sh=0.;for(int i=0;i<4;i++){vec2 d=vec2(float(i&1)-.5,float(i>>1)-.5)*.0016;sh+=texture(Z,vec3(s.xy+d,s.z-.0022));}sh*=.25;if(s.x<.01||s.x>.99||s.y<.01||s.y>.99)sh=1.;
float hl=smoothstep(-14.,-1.,w.z);vec3 am=mix(vec3(.10,.055,.08),vec3(.42,.35,.40),N.y*.5+.5);
vec3 R=reflect(-V,N);float f=m.x*(.10+.9*pow(1.-max(dot(N,V),0.),4.));vec3 hv=normalize(SV+V);float sp=pow(max(dot(N,hv),0.),mix(12.,160.,m.x))*m.x*2.2*sh;
vec3 K=c*(am*1.15+vec3(1.75,1.5,1.28)*nl*(.12+.88*sh)+vec3(.55,.2,.5)*max(dot(N,normalize(vec3(.7,.1,-.6))),0.)*.6)+env(R)*f*(.45+.55*sh)*mix(vec3(1),c*2.,.35)+vec3(1.,.93,.82)*sp;
K=mix(K,c*1.9,clamp(m.y+e2,0.,1.));K=mix(vec3(.022,.010,.018),K,mix(.035,1.,hl));K=K*(2.51*K+.03)/(K*(2.43*K+.59)+.14);o=vec4(pow(K,vec3(.4545)),B.a);}`);
const P2=prg(`in vec3 p;uniform mat4 LM,O;void main(){gl_Position=LM*O*vec4(p,1);}`,`out vec4 o;void main(){o=vec4(1);}`);
const P3=prg(`in vec3 p;uniform mat4 VP;uniform vec4 X;uniform vec2 S;out vec2 u;void main(){u=p.xy;gl_Position=VP*vec4(X.xyz+vec3(p.xy*S,0),1);}`,`in vec2 u;uniform vec4 B;uniform float D;out vec4 o;void main(){float r=length(u),a=D<.5?pow(max(0.,1.-r),2.2):D<1.5?smoothstep(.10,.0,abs(r-.88)):pow(max(0.,1.-abs(u.x)/(.25+.75*(.5-u.y*.5))),1.5)*(.5+u.y*.5)*smoothstep(1.,.8,u.y);o=vec4(B.rgb*a*B.a,0);}`);
const VS=1536,zt_=gl.createTexture(),fb=gl.createFramebuffer();gl.bindTexture(gl.TEXTURE_2D,zt_);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,VS,VS,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])gl.texParameteri(gl.TEXTURE_2D,a,b);gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,zt_,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
const nahr=g=>{const v=gl.createVertexArray(),b=gl.createBuffer(),d=new Float32Array(g.v);gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,gl.STATIC_DRAW);[[3,0],[3,12],[3,24],[2,36]].forEach(([n,o],i)=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,44,o)});gl.bindVertexArray(null);const n=d.length/11;g.v=null;return{v,n}};
const TV=nahr(new G3().q([-1,-1,0],[1,-1,0],[1,1,0],[-1,1,0],[1,1,1]));
let FR=[],GW=[];const BI=[1,1,1],dr=(o,m,b=BI,e=0,a=1,tk=0)=>FR.push([o,m,b,e,a,tk]),zar=(x,y,z,r,c,a=1,D=0,ry=r)=>GW.push([x,y,z,r,ry,c,a,D]);
