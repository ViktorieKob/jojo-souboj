from playwright.sync_api import sync_playwright
import sys
SPL='([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,c=0,ci=[0,0];while(t<max&&!A.k){J.T(.016);t+=.016;c-=.016;if(c<=0){c=.25+Math.random()*.35;const Z=[...A.E.filter(e=>!(e.z>0)),...A.K,...A.P].map(e=>[Math.hypot(e.x-A.x,e.y-A.y),e]).sort((a,b)=>a[0]-b[0]).slice(0,5),e=Z[Math.random()*Z.length|0];if(e){const a=Math.atan2(e[1].y-A.y,e[1].x-A.x)+(Math.random()-.5);ci=[Math.cos(a),Math.sin(a)]}}const b=c*2.5;A.cil=[A.x+(ci[0]*Math.cos(b)-ci[1]*Math.sin(b))*15,A.y+(ci[0]*Math.sin(b)+ci[1]*Math.cos(b))*15];J.azKrok(.016)}return [A.kw?1:0,A.hit,t|0]}'
KRO="([i,max])=>{J.azStart(i,1);const A=J.AZ;let t=0,a=0,cx=A.x,cy=A.y;while(t<max&&!A.k){J.T(.016);t+=.016;a+=.016*5.5;const Z=[...A.E.filter(e=>!(e.z>0)),...A.LM.filter(l=>!l.on),...(A.L.uk[A.uk]?.[0]==='v'?A.P:[]),...(A.L.uk[A.uk]?.[0]==='k'?A.K:[])].map(e=>[Math.hypot(e.x-cx,e.y-cy),e]).sort((p,q)=>p[0]-q[0])[0];if(Z&&Z[0]>4){cx+=(Z[1].x-cx)/Z[0]*1.3;cy+=(Z[1].y-cy)/Z[0]*1.3}A.cil=[cx+Math.cos(a)*52,cy+Math.sin(a)*52];if(A.nab>=A.V.nb)J.azSpec();J.azKrok(.016)}return [A.kw?1:0,A.hit,t|0]}"
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("let lt=0;","window.J={azStart,azKrok,azSpec,T(v){T+=v},get AZ(){return AZ},get sv(){return sv}};let lt=0;",1)
n=sys.argv[3] if len(sys.argv)>3 else 'a'
open(D+f'sl{n}.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':393,'height':760});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}sl{n}.html');pg.wait_for_timeout(400);pg.evaluate("window.ST=1;J.sv.t.l=1")
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        o=[]
        for q,B in(('zbrklý',SPL),('kruh',KRO)):
            R=[pg.evaluate(B,[i,120]) for _ in range(10)];o.append(f"{q} {sum(x[0] for x in R)}/10 zásahů {sum(x[1] for x in R)/10} {sum(x[2] for x in R)/10:.0f}s")
        print(i+1,' | '.join(o),flush=True)
