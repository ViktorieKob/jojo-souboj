# složí hudbu levelů do zvukového souboru a změří hlasitost: python3 hudba_levely.py [výstupní složka]
import sys,base64,subprocess,http.server,threading,functools,json,numpy as np
from playwright.sync_api import sync_playwright
D=sys.argv[1] if len(sys.argv)>1 else '/tmp/w9/hu';SV=int(sys.argv[2])-1 if len(sys.argv)>2 else 0 # svět
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;function loop(t)","window.J={EV:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jojo-souboj/_t.html','w').write(t)
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/jojo-souboj');H.log_message=lambda *a:None;s=http.server.ThreadingHTTPServer(('127.0.0.1',8765),H);threading.Thread(target=s.serve_forever,daemon=True).start()
JOB=[('l%d'%(i+1),[[dict(st=0,F=.1,fz=0,i=i+SV*10),4],[dict(st=0,F=.45,fz=0,i=i+SV*10),4],[dict(st=1,F=.7,fz=0,i=i+SV*10),8]]) for i in range(10)]+[('pas',[[dict(st=2,F=.6,fz=0,i=5+SV*10),16]]),('boss',[[dict(st=3,F=.6,fz=f,i=9+SV*10),8] for f in(1,2,3)])]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('http://127.0.0.1:8765/_t.html');pg.wait_for_timeout(800)
    for n,L in JOB:
        r=pg.evaluate("""async([L])=>{const E=J.EV;E("window.__L="+JSON.stringify(L));E("ac=new OfflineAudioContext(2,44100*75,44100);NAS9.g=null;NAS9.st=NAS9.B?2:0;NAS9.t=-99;naStah()");for(let i=0;i<100&&E("NAS9.st")!==2;i++)await new Promise(r=>setTimeout(r,100));if(L[0][0].i>19){E('naStah2()');for(let i=0;i<100&&!E('NAS9.B.sbo');i++)await new Promise(r=>setTimeout(r,100))}
         const T=E(`(()=>{naVyst();NAS9.g.gain.value=1;NAS9.k=NAS9.takt=0;NAS9.obeh=0;let c=.1;const M=[];let S;for(const[q,n]of __L){M.push(c);S=huSk[q.i/10|0];const U=S.L[q.i%10],b=q.st===3?S.bo.b+(q.fz-1)*13:U.b*(q.st===2?1.14:q.st===1?1.04:1),st=30/b;for(let i=0;i<n*8;i++){naKrok(S,q,c,st);c+=st;if(++NAS9.k>7){NAS9.k=0;NAS9.takt++}}}M.push(c);return M})()`);
         const B=await E("ac.startRendering()");const n=Math.min(B.length,Math.ceil((T[T.length-1]+1)*44100)),x=new Int16Array(n*2),a=B.getChannelData(0),b=B.getChannelData(1);for(let i=0;i<n;i++){x[2*i]=Math.max(-1,Math.min(1,a[i]))*32767;x[2*i+1]=Math.max(-1,Math.min(1,b[i]))*32767}const u=new Uint8Array(x.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return[T,btoa(s)]}""",[L])
        raw=base64.b64decode(r[1]);open(f'{D}/{n}.pcm','wb').write(raw);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','44100','-ac','2','-i',f'{D}/{n}.pcm','-b:a','128k',f'{D}/{n}.mp3']);x=np.frombuffer(raw,'<i2').reshape(-1,2).mean(1)/32768;T=r[0]
        print(n,'délka %.0f s'%T[-1],'hlasitost dB',[round(20*np.log10(np.sqrt(np.mean(x[int(a*44100):int(b*44100)]**2))+1e-9),1) for a,b in zip(T,T[1:])],'špička %.2f'%abs(x).max())
    print(er);b.close()
import os;os.remove('/home/claude/jojo-souboj/_t.html')
