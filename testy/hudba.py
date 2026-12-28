# Hudba a zvuky: ladí každá struna, jak hlasitě hraje která skladba (cíl kolem -30 dB, ať je pod hrou), jestli se nic nepřebudí, jak dlouho se co počítá, a přepínání ve hře. WAV a obrázek spekter ukládá do /home/claude/jt/
from playwright.sync_api import sync_playwright
import base64,numpy as np,wave
D='/home/claude/jt/'
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("const HUDBA=0","const HUDBA=1").replace("let lt=0;","window.J={HUD,HUA,HUB,ZVB,ZVD,ZVV,huVz,zvVz,hu,huStart,huKrok,huTik,huCink,zvuk,azStart,azKonec,go,settings,get Z(){return huZ},set ac(v){ac=v;huZ=null},get ac(){return ac},get AZ(){return AZ},get sv(){return sv},set mW(v){mW=v},wake};let lt=0;",1)
open(D+'hu.html','w',encoding='utf8').write(t)
JM=['Zákulisí','Zrcadla','Led','Strojovna','Ohňostroj','Moře','Cukrárna','Papír','Hodiny','Nabídka']
B64="const b64=a=>{const o=new Int16Array(a.length);for(let i=0;i<a.length;i++)o[i]=Math.max(-1,Math.min(1,a[i]))*32767;let s='';const u=new Uint8Array(o.buffer);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)};"
dek=lambda s:np.frombuffer(base64.b64decode(s),'<i2')/32768
def uloz(n,x):
    f=wave.open(D+n,'wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(32000);f.writeframes((x*32767).astype('<i2').tobytes());f.close()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':393,'height':760});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file://{D}hu.html');pg.wait_for_timeout(500);pg.evaluate("J.wake()");pg.wait_for_timeout(200)
    print('zápis:',pg.evaluate("J.HUD.flatMap((S,i)=>[...S.ar.filter(a=>a.length*2!==S.d).map(a=>i+a),...S.ch.filter(c=>!J.HUA[c]),...(S.ch.length!==8||S.me.length!==8?[i]:[])])") or 'sedí')
    zl=[]
    for m in range(40,86,3):
        x=dek(pg.evaluate("m=>{"+B64+"return b64(J.huVz('k',m).getChannelData(0))}",m));y=x[3200:3200+32000];F=np.abs(np.fft.rfft(y*np.hanning(len(y)),1<<19));f0=440*2**((m-69)/12);fr=np.fft.rfftfreq(1<<19,1/32000);k=(fr>f0*.96)&(fr<f0*1.04);zl.append(1200*np.log2(fr[k][F[k].argmax()]/f0))
    print('ladění strun, největší odchylka',round(max(map(abs,zl)),1),'centů')
    for w in range(10):
        r=pg.evaluate("""async w=>{"""+B64+"""const S=J.HUD[w],takt=60/S.b/4*S.d,plan=w===9?[0,0,0,0,1,1,1,1]:[1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,4,4],N=Math.ceil((takt*plan.length+2)*32000),C=new OfflineAudioContext(2,N,32000),z=J.ac;J.HUB.clear();J.ac=C;J.huStart();J.Z.o.gain.value=.95;Object.assign(J.hu,{w,n:0});let t=.1;for(const i of plan){J.hu.i=i;for(let s=0;s<S.d;s++)t+=J.huKrok(t)}const B=await C.startRendering();J.ac=z;const a=B.getChannelData(0),c=B.getChannelData(1),o=new Float32Array(N);let pk=0;for(let i=0;i<N;i++){pk=Math.max(pk,Math.abs(a[i]),Math.abs(c[i]));o[i]=(a[i]+c[i])/2}return{b:b64(o),pk,takt,plan}}""",w)
        x=dek(r['b']);uloz(f'hu{w}.wav',x);out=[]
        for i in sorted(set(r['plan'])):
            q=[k for k,v in enumerate(r['plan']) if v==i];y=np.concatenate([x[int((.1+k*r['takt'])*32000):int((.1+(k+1)*r['takt'])*32000)] for k in q]);out.append(f"{i}: {20*np.log10(np.sqrt((y**2).mean())+1e-9):.0f} dB")
        F=np.abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/32000);print(f"{JM[w]:10} špička {r['pk']:.2f} | "+' | '.join(out)+f" | pod 150 Hz {F[fr<150].sum()/F.sum()*100:.0f} %, nad 3 kHz {F[fr>3000].sum()/F.sum()*100:.1f} %")
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    jm=pg.evaluate("Object.keys(J.ZVD)");fg,ax=plt.subplots(5,6,figsize=(18,13));ax=ax.ravel()
    for i,n in enumerate(jm):
        q=pg.evaluate("n=>{"+B64+"J.ZVB.clear();const t=performance.now(),b=J.zvVz(n,0),c=performance.now()-t;return[b64(b.getChannelData(0)),c]}",n);x=dek(q[0]);uloz(f'zv_{n}.wav',x);ax[i].specgram(x+1e-7,NFFT=256,noverlap=200,Fs=32000,vmin=-140,vmax=-40);ax[i].set_title(f"{n} {len(x)/32000:.2f}s {q[1]:.0f}ms rms {20*np.log10(np.sqrt((x**2).mean())):.0f}");ax[i].set_ylim(0,12000)
    plt.tight_layout();plt.savefig(D+'zvuky.png',dpi=55)
    pg.evaluate("J.sv.t.l=1;J.sv.hu=2");pg.wait_for_timeout(900)
    st=lambda:pg.evaluate("[J.hu.w,J.hu.i,J.hu.mf,J.hu.n,+J.Z?.o.gain.value.toFixed(2),J.ac.state,J.hu.er||'']")
    print('nabídka',st());pg.evaluate("J.go('map');J.mW=2");pg.wait_for_timeout(3000);print('mapa svět 3',st());pg.evaluate("J.mW=3");pg.wait_for_timeout(300);pg.evaluate("J.mW=2");pg.wait_for_timeout(1500);print('mapa tam a zpátky',st())
    pg.evaluate("J.azStart(3,1)");pg.wait_for_timeout(4000);print('level 4',st());pg.evaluate("J.AZ.ko=9");pg.wait_for_timeout(3000);print('kombo 9',st());pg.evaluate("J.azKonec(1)");pg.wait_for_timeout(700);print('výhra',st())
    pg.evaluate("J.sv.hu=0");pg.wait_for_timeout(2500);print('vypnuto',st());pg.evaluate("J.sv.hu=1");pg.wait_for_timeout(2500);print('tichá',st());print('zvuků připraveno',pg.evaluate("J.ZVB.size"))
    print('chyby',er);b.close()
