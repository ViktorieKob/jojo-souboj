/* bonbon v papírku: lesklé tělo se zatočenými pruhy a zlatou linkou, zlaté stažení a nařasené vějíře se zlatým lemem.
   Každá barva má vlastní model (bon0..4, obal0..4 půlka papírku, jad0..4 bonbon bez papírku), dr() si ho vybere podle barvy BB */
const bonV=(c,q)=>q<0?c.map(v=>v*(1+q)):c.map(v=>v+(1-v)*q),BKR=hx('#fff3e2'),BZL=hx('#ffc65c');
function bonT(g,c,x0,x1,r=.25){/* tělo kolem osy x; pruhy se stáčejí po hranách, proto jsou hladké */
 const D=bonV(c,-.12),ST=[[.0,.17,D],[.17,.34,c],[.34,.5,D],[.5,.56,BZL],[.56,.75,BKR],[.75,.94,BKR],[.94,1,BZL]],n=14,PR=5,p=(x,a)=>{const q=Math.sqrt(Math.max(0,1-Math.pow(Math.abs(x)/r,2.5))),w=a+x*4.6;return[[x*1.04,Math.cos(w)*q*r,Math.sin(w)*q*r],nrm([x*1.1,Math.cos(w)*q*r+1e-4,Math.sin(w)*q*r])]};
 for(let i=0;i<n;i++){const f=t=>r*Math.sin((x0+(x1-x0)*t/n)*Math.PI/2),a=f(i),b=f(i+1);for(let j=0;j<PR;j++)for(const[u,v,k]of ST){const A=(j+u)/PR*TAU,B=(j+v)/PR*TAU,P=p(a,A),Q=p(a,B),R=p(b,B),S=p(b,A);g.t(P[0],Q[0],R[0],P[1],Q[1],R[1],k,1,.03).t(P[0],R[0],S[0],P[1],R[1],S[1],k,1,.03)}}}
function bonO(g,c,s){/* stažení a vějíř na jedné straně */
 const N=22,L=bonV(c,.3),D=bonV(c,-.25),RR=[[.225,.115,0,0],[.262,.066,0,0],[.3,.095,.012,0],[.4,.185,.03,.012],[.485,.262,.04,.03],[.515,.285,.042,.036]],p=(o,j)=>{const w=j/N*TAU,z=j%2?1:-1,q=o[1]+o[2]*z;return[s*(o[0]+o[3]*z),Math.cos(w)*q,Math.sin(w)*q]};
 for(let i=0;i<RR.length-1;i++)for(let j=0;j<N;j++)g.q(p(RR[i],j),p(RR[i],j+1),p(RR[i+1],j+1),p(RR[i+1],j),i===4||i===1?BZL:i===0?c:(j%4<2?(j%2?L:c):(j%2?BKR:D)),1,i===4?.12:.05);
 g.tor(.074,.021,BZL,1,.08,M(mT(s*.264,0,0),mY(Math.PI/2)),16,6)}
BB.forEach((c,i)=>{mod('bon'+i,g=>{bonT(g,c,-1,1);bonO(g,c,1);bonO(g,c,-1)});mod('obal'+i,g=>{bonT(g,c,0,1);bonO(g,c,1)});mod('jad'+i,g=>bonT(g,c,-1,1,.21))});
const bonJ={bon:'bon',obal9:'obal',jad9:'jad'},bonD=(o,m,b,e,a,tk)=>{const i=BB.indexOf(b);FR.push([bonJ[o]+Math.max(0,i),m,i<0?b:BI,e,a,tk])};
