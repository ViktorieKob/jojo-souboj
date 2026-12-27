# Vypíše VYBAVA.md přímo z hry, aby seznam vždycky odpovídal skutečnosti
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={BY,SBY,azVl,azTyp,AZA,AZD,AZS,RAR};let lt=0;",1)
open('/home/claude/jt/vy.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page();pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/vy.html');pg.wait_for_timeout(500)
    q=pg.evaluate("""()=>{const c=x=>String(Math.round(x*10)/10).replace('.',','),T={vlna:'Houpačka',uskok:'Venčení psa',roj:'Hvězda',vybuch:'Cesta kolem světa',zkrat:'Blesk',stopky:'Spáč',odraz:'Prak',jed:'Spirála',ohen:'Kometa',strepy:'Květ',magnet:'Spáč',meteory:'Eiffelovka',laso:'Cesta kolem světa',lekarna:'Kolébka',zlato:'Osmička',ozvena:'Dvojité kolo',promena:'Zrcadlo',stit:'Výtah'},E={jedna:'základní',splet:'základní',prechod:'základní',stin:'nepřátelé ho nevidí',cire:'průhledný, nezamotá se',svit:'svítí ve tmě',neon:'svítí ve tmě',ocel:'nejde přestřihnout',rosa:'hasí oheň',perly:'víc korálků',mraz:'smyčka zmrazí',blesk:'smyčka přeskočí bleskem',trpyt:'víc coinů',zlato:'víc coinů',puls:'smyčka udeří dvakrát',noc:'silnější ve tmě',pena:'pluje na vodě',zar:'smyčka popálí',ohen:'smyčka zapálí',svato:'zahání stíny',polar:'smyčka zmrazí',prach:'smyčka oslepí'};
     const Y=Object.values(J.BY).filter(y=>!y.u&&y.src!=='u').sort((a,b)=>a.r-b.r||a.n.localeCompare(b.n,'cs')),S=Object.values(J.SBY).filter(s=>!s.u&&s.src!=='u').sort((a,b)=>a.r-b.r||a.n.localeCompare(b.n,'cs')),st=J.SBY.bavlna;
     return{Y:Y.map(y=>{const v=J.azVl(y,st);return`| ${y.n} | ${J.RAR[y.r][0]} | ${J.AZA[v.ab][0]} | ${c(v.yd)} | ${c(v.vy)} s | ${c(y.size/2)} cm | ×${c(y.fs)} | ${T[v.ab]||'Smyčka'} |`}),S:S.map(s=>`| ${s.n} | ${J.RAR[s.r][0]} | ${J.AZS[J.azTyp(s)][0][0]} | ${s.cm} cm | ${c(J.azVl(J.BY.start,s).sd)} | ×${c(s.pru)} | ${E[s.k]||'základní'} |`),A:Object.keys(J.AZA).map(k=>`| ${J.AZA[k][0]} | ${J.AZD[k][0]} | ${T[k]} |`),Z:Object.values(J.AZS).map(z=>`- **${z[0][0]}:** ${z[1][0]}`)}}""")
    open('/home/claude/jojo-souboj/VYBAVA.md','w',encoding='utf8').write(f"""# Výbava: co které yoyo a který provázek umí

Seznam se vypisuje přímo ze hry (`testy/vybava_seznam.py`), takže čísla sedí. Je součástí jednoho plánu v `PLAN.md`.
Sloupce **Oblíbený trik** a **Vlastnost materiálu** jsou zatím plán, ostatní už ve hře platí.

## Pět druhů smyčky

{chr(10).join(q['Z'])}

## 18 speciálů

| Speciál | Co udělá | Oblíbený trik (plán) |
|---|---|---|
{chr(10).join(q['A'])}

## Yoya ({len(q['Y'])})

| Yoyo | Vzácnost | Speciál | Síla | Výdrž otáček | Velikost | Švih | Oblíbený trik (plán) |
|---|---|---|---|---|---|---|---|
{chr(10).join(q['Y'])}

## Provázky ({len(q['S'])})

| Provázek | Vzácnost | Smyčka | Délka | Síla smyčky | Pružnost | Vlastnost materiálu (plán) |
|---|---|---|---|---|---|---|
{chr(10).join(q['S'])}
""");print(len(q['Y']),len(q['S']));b.close()
