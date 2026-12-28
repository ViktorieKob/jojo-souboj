# Hudba: zahraje každou skladbu nanečisto (klid, vlna, naplno, boss), změří hlasitost, přebuzení, výšky a souzvuk, pak v živé hře zkusí přepínání světů, vrstev a vypínač. WAV ukládá do /home/claude/jt/hu*.wav
from playwright.sync_api import sync_playwright
import base64,numpy as np,wave
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={huVz,HUD,HUS,HUB,hu,huStart,huKrok,huTon,huC,huStav,huTik,huCink,azStart,azKonec,go,settings,AZL,save(){},get Z(){return huZ},set ac(v){ac=v;huZ=null},get ac(){return ac},get AZ(){return AZ},get sv(){return sv},set mW(v){mW=v},wake};let lt=0;",1)
open(D+'hu.html','w',encoding='utf8').write(t)
JM=['Zákulisí','Zrcadla','Led','Strojovna','Ohňostroj','Moře','Cukrárna','Papír','Hodiny','Nabídka']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}hu.html');pg.wait_for_timeout(500)
    print('sedí zápis:',pg.evaluate("J.HUD.flatMap((S,i)=>[...S.ar,...S.me,S.bs,...Object.values(S.bi)].filter(x=>x.length!==16).map(x=>i+':'+x+':'+x.length))") or 'ano')
    for w in range(10):
        r=pg.evaluate("""async w=>{const S=J.HUD[w],takt=240/S.b,plan=w===9?[0,0,0,0,1,1,1,1]:[1,1,2,2,2,2,3,3,4,4,4,4,1],N=Math.ceil((takt*plan.length+2)*32000),C=new OfflineAudioContext(2,N,32000),z=J.ac;J.HUB.clear();J.ac=C;J.huStart();J.Z.o.gain.value=.85;Object.assign(J.hu,{w,n:0,pi:undefined});let t=.1;const t0=performance.now();for(const i of plan){J.hu.i=i;for(let s=0;s<16;s++)t+=J.huKrok(t)}const t1=performance.now();const B=await C.startRendering(),t2=performance.now();J.ac=z;const a=B.getChannelData(0),c=B.getChannelData(1),o=new Int16Array(N*2);let pk=0;for(let i=0;i<N;i++){pk=Math.max(pk,Math.abs(a[i]),Math.abs(c[i]));o[2*i]=Math.max(-1,Math.min(1,a[i]))*32767;o[2*i+1]=Math.max(-1,Math.min(1,c[i]))*32767}let s='';const u=new Uint8Array(o.buffer);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return{b:btoa(s),pk,takt,plan,ms:[t1-t0|0,t2-t1|0]}}""",w)
        x=np.frombuffer(base64.b64decode(r['b']),'<i2').reshape(-1,2)/32768;f=wave.open(f'{D}hu{w}.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(32000);f.writeframes((x*32767).astype('<i2').tobytes());f.close()
        out=[]
        for i in sorted(set(r['plan'])):
            q=[k for k,v in enumerate(r['plan']) if v==i][0 if i!=1 or w==9 else 0:];y=np.concatenate([x[int((.1+k*r['takt'])*32000):int((.1+(k+1)*r['takt'])*32000)] for k in q]).mean(1);F=np.abs(np.fft.rfft(y))**2;fr=np.fft.rfftfreq(len(y),1/32000);out.append(f"{i}: {20*np.log10(np.sqrt((y**2).mean())+1e-9):.0f} dB, basy {F[fr<150].sum()/F.sum()*100:.0f} %, výšky {F[fr>4000].sum()/F.sum()*100:.1f} %")
        print(f"{JM[w]:10} špička {r['pk']:.2f} výpočet {r['ms'][0]} ms | "+' | '.join(out))
    # živě ve hře
    pg.evaluate("J.wake();J.sv.t.l=1;J.sv.hu=2");pg.wait_for_timeout(900)
    print('spočítat nástroj ms:',pg.evaluate("()=>{J.HUB.clear();const o={};for(const n of['klav','zvon','sklo','kov','saw','plk','mar','kal','cem','hra','bas','pad','br','ti']){const t=performance.now();J.huVz(n,60);o[n]=Math.round(performance.now()-t)}return JSON.stringify(o)}"))
    st=lambda:pg.evaluate("[J.hu.w,J.hu.i,J.hu.mf,J.hu.n,+J.Z?.o.gain.value.toFixed(2),J.ac.state,J.hu.er||'']")
    print('nabídka',st());pg.evaluate("J.go('map');J.mW=2");pg.wait_for_timeout(2600);print('mapa svět 3',st())
    pg.evaluate("J.azStart(3,1)");pg.wait_for_timeout(2500);print('level 4',st());pg.evaluate("J.AZ.ko=9");pg.wait_for_timeout(1500);print('kombo 9',st())
    pg.evaluate("J.AZ.zi=1");pg.wait_for_timeout(700);print('poslední život',st());pg.evaluate("J.azKonec(1)");pg.wait_for_timeout(700);print('výhra',st())
    pg.evaluate("J.sv.hu=0");pg.wait_for_timeout(1500);print('vypnuto',st());pg.evaluate("J.sv.hu=1");pg.wait_for_timeout(1200);print('tichá',st())
    print('tik ms',pg.evaluate("()=>{J.sv.hu=2;const a=[];for(let i=0;i<200;i++){const t=performance.now();J.huTik();a.push(performance.now()-t)}return[Math.max(...a).toFixed(1),(a.reduce((x,y)=>x+y)/200).toFixed(2)]}"))
    for i,(w,h) in enumerate([(395,859),(320,568)]):
        pg.set_viewport_size({'width':w,'height':h});pg.evaluate("J.go('menu');J.settings()");pg.wait_for_timeout(400);pg.screenshot(path=f'{D}hus{i}.png')
    print('chyby',er);b.close()
