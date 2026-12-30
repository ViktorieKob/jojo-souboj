# koho hráč v levelu opravdu potká: porovná tabulku SKLV (obrazovka před levelem) se skutečností. python3 kdo_v_levelu.py
import json
from playwright.sync_api import sync_playwright
exec(open('/home/claude/jojo-souboj/testy/planovac.py').read().split('P="""')[0].replace('import json,sys,time',''))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page(viewport={'width':859,'height':395});pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/pl.html');pg.wait_for_timeout(700);pg.evaluate("window.ST_=1;J.go('menu')")
    R=json.loads(pg.evaluate("""()=>EV(`(()=>{const O=[],PK=new Set(PO.map(q=>q.k));for(let i=0;i<LVS.length;i++){DE=0;STAV_=-1;level(i);novy();const S={},ad=k=>{if(k&&PK.has(k))S[k]=(S[k]||0)+1};for(const m of nep()){const k=m.dr||(L.mr.includes(m)?'mra':L.vo.includes(m)?'vos':L.ku?.includes(m)?'kus':L.ry?.includes(m)?'ryt':'?'+Object.keys(m).slice(0,7).join());S[k]=(S[k]||0)+1}for(const q of['ku','ka','ry','me','mr','vo'])if(L[q]?.length)S['#'+q]=L[q].length;for(const f of Object.keys(L))if(Array.isArray(L[f]))for(const o of L[f])if(o&&o.dr)ad(o.dr);if(L.w1.some(w=>w.t==='met'))ad('met');if(L.bs)ad(L.bs.typ||'bos');O.push([i,SKLV[i][2],Object.keys(S).filter(k=>PK.has(k))])}return JSON.stringify(O)})()`)"""))
    import sys
    N=[];zle=0
    for i,t,S in R:
        k=[q for q in t if q in S]+[q for q in S if q not in t]
        N.append(k)
        if set(t)!=set(S):zle+=1;print('level',i+1,'tabulka',t,'skutečnost',S)
    B9={'bos','far','dir','mis','ska','pul','kra','vyp','jag','dvo','kob','oli'};N=[sorted(k,key=lambda q:q not in B9) for k in N];json.dump(N,open('/home/claude/jojo-souboj/zdroj/stavba/kdo.json','w'))
    print('HOTOVO, nesedí',zle);b.close()
