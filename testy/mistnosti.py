# místnosti cukrárny: level 1 až 10 i ukázka před ním mají stejnou místnost, další svět zatím starý vzhled. python3 mistnosti.py [snimek.png]
import sys
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("return{start:hraj,","window.EV=s=>eval(s);return{start:hraj,",1).replace("let lt=0;function loop(t)","window.J={G:s=>eval(s)};let lt=0;function loop(t)");open('/home/claude/jt/mist.html','w').write(t);ch=0;I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':874,'height':402});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/mist.html');pg.wait_for_timeout(900)
    G=lambda c:pg.evaluate("c=>J.G(c)",c);G("sv.t={l:1,k:1,e:1};SK_();for(let i=1;i<=30;i++)skS().l[i]=[1,0,0,9]")
    for l,um in [(q,int(q>5)) for q in range(11)]+[(5,1)]+[(20,0),(21,0)]:
        G(f"skUk=null;skZ=null;skPr=0;go('menu');skW=0;skS().um.dvoj={um};if({l}>9)for(const q of SKL9)skS().um[q[0]]=1;skW={l//10};skL={l%10};"+(f"skPred({l})" if l>9 else "go('sk')"));pg.wait_for_timeout(1500);u=pg.evaluate("EV('[DE,cis1(),KU1.length]')")
        if len(sys.argv)>1:pg.screenshot(path='/tmp/w9/mi.png');from PIL import Image;I.append(Image.open('/tmp/w9/mi.png').convert('RGB'))
        v=pg.evaluate(f"EV('hraj({l});[DE,cis1(),KU1.length]')");c=l if l<10 else 10 if l<20 else 20 if l==20 else -1;ok=v[1]==c and u[1]==c;ch+=not ok;print('ok   ' if ok else 'CHYBA','level',l+1,'ukázka',u,'level',v)
    print(er[:2]);b.close()
if I:
    o=Image.new('RGB',(1752,405*-(-len(I)//2)))
    for k,m in enumerate(I):o.paste(m,(k%2*878,k//2*405))
    o.save(sys.argv[1])
print('CHYB',ch+len(er))
