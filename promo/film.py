import os,sys,json,base64,subprocess
from playwright.sync_api import sync_playwright
LG=os.environ.get('LG','cs')
src=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read()
t=src.replace("requestAnimationFrame(loop);const dt","if(window.ST)return;requestAnimationFrame(loop);const dt").replace("function azRana(){","function azRana(){if(window.NR)return;",1).replace("function azVazy(){","function azVazy(){if(window.NR)return;",1).replace("function azRaketa(){","function azRaketa(){if(window.NR)return;",1).replace("let lt=0;",open('/home/claude/jt/film.js',encoding='utf8').read()+"\nlet lt=0;",1).replace('max-width:520px;margin:auto','max-width:540px;margin:auto',1).replace('<style>',"<style>@font-face{font-family:Outfit;src:url(outfit.ttf);font-weight:100 900;size-adjust:100%}",1)
open(f'/home/claude/jt/film_{LG}.html','w',encoding='utf8').write(t)
def page(p):
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2);pg.on('pageerror',lambda e:print('CHYBA',str(e)[:400],flush=True));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto(f'file:///home/claude/jt/film_{LG}.html');pg.wait_for_timeout(700);pg.evaluate("document.fonts.load('300 40px Outfit')");pg.evaluate("window.ST=1;FILM.ini()");pg.wait_for_timeout(200);return b,pg
if __name__=='__main__':
    m=sys.argv[1]
    with sync_playwright() as p:
        b,pg=page(p)
        if m=='seznam':print(pg.evaluate("FILM.seznam()"))
        elif m=='zkus':
            from PIL import Image;import io
            I=[]
            for a in sys.argv[2:]:
                s,ts=a.split(':');
                L=[float(x) for x in ts.split(',')];pg.evaluate("s=>FILM.start(s,LG)".replace("LG",repr(LG)),s);f=0
                for x in L:
                    n=round(x*30)
                    while f<=n:
                        r=pg.evaluate("([f,o])=>FILM.krok(f,o)",[f,f==n]);f+=1
                    I.append(Image.open(io.BytesIO(base64.b64decode(r.split(',')[1]))).resize((360,640)))
            c=min(8,len(I));o=Image.new('RGB',(360*c,640*(-(-len(I)//c))));[o.paste(i,(k%c*360,k//c*640)) for k,i in enumerate(I)];o.save('/home/claude/jt/zkus.png')
        else:
            for s in sys.argv[2:]:
                d=pg.evaluate("s=>FILM.start(s,LG)".replace("LG",repr(LG)),s);n=round(d*30);tmp=f'/home/claude/jt/f_{LG}_{s}.tmp.mp4'
                q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r','30',tmp],stdin=subprocess.PIPE)
                for f in range(n):q.stdin.write(base64.b64decode(pg.evaluate("f=>FILM.krok(f,1)",f).split(',')[1]))
                q.stdin.close()
                if q.wait()==0:subprocess.run(['mv',tmp,f'/home/claude/jt/f_{LG}_{s}.mp4']);print(s,n,'snímků',flush=True)
        b.close()
