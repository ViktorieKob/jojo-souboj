# Vypíše VYBAVA.md přímo z hry, aby seznam vždycky odpovídal skutečnosti
from playwright.sync_api import sync_playwright
t=open('/home/claude/jojo-souboj/index.html',encoding='utf8').read().replace("let lt=0;","window.J={BY,SBY,azVl,azTyp,AZA,AZD,AZS,RAR,AZF,azMat,PAS,SFX,AZP9,AZF9,azPop};let lt=0;",1)
open('/home/claude/jt/vy.html','w',encoding='utf8').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page();pg.route('**fonts.g*/**',lambda r:r.abort());pg.goto('file:///home/claude/jt/vy.html');pg.wait_for_timeout(500)
    q=pg.evaluate("""()=>{const c=x=>String(Math.round(x*10)/10).replace('.',','),T={vlna:'Houpačka',uskok:'Venčení psa',roj:'Hvězda',vybuch:'Cesta kolem světa',zkrat:'Blesk',stopky:'Spáč',odraz:'Prak',jed:'Spirála',ohen:'Kometa',strepy:'Květ',magnet:'Spáč',meteory:'Eiffelovka',laso:'Cesta kolem světa',lekarna:'Kolébka',zlato:'Osmička',ozvena:'Dvojité kolo',promena:'Zrcadlo',stit:'Výtah'}; const mt=s=>{const m=J.azMat(s);return m?J.AZF[m].n[0]:'bez efektu'},fx=s=>s.fx?J.SFX[s.fx][0]:'';
     const Y=Object.values(J.BY).filter(y=>!y.u&&y.src!=='u').sort((a,b)=>a.r-b.r||a.n.localeCompare(b.n,'cs')),S=Object.values(J.SBY).filter(s=>!s.u&&s.src!=='u').sort((a,b)=>a.r-b.r||a.n.localeCompare(b.n,'cs')),st=J.SBY.bavlna;
     return{Y:Y.map(y=>{const v=J.azVl(y,st);return`| ${y.n} | ${J.RAR[y.r][0]} | ${J.AZA[v.ab][0]} | ${c(v.yd)} | ${c(v.vy)} s | ${c(y.size/2)} cm | ×${c(y.fs)} | ${J.PAS[y.pas]?.[0]||''} | ${T[v.ab]||'Smyčka'} |`}),S:S.map(s=>`| ${s.n} | ${J.RAR[s.r][0]} | ${J.AZS[J.azTyp(s)][0][0]} | ${s.cm} cm | ${c(J.azVl(J.BY.start,s).sd)} | ×${c(s.pru)} | ${mt(s)} | ${fx(s)} |`),A:Object.keys(J.AZA).map(k=>`| ${J.AZA[k][0]} | ${J.AZD[k][0]} | ${T[k]} |`),M:Object.values(J.AZF).map(z=>`- **${z.n[0]}:** ${z.d[0]}`),P:Object.keys(J.AZP9).map(k=>`- **${J.PAS[k][0]}:** ${J.AZP9[k][0]}`),F:Object.keys(J.AZF9).map(k=>`- **${J.SFX[k][0]}:** ${J.AZF9[k][0]}`),Z:Object.values(J.AZS).map(z=>`- **${z[0][0]}:** ${z[1][0]}`)}}""")
    open('/home/claude/jojo-souboj/VYBAVA.md','w',encoding='utf8').write(f"""# Výbava: co které yoyo a který provázek umí

Seznam se vypisuje přímo ze hry (`testy/vybava_seznam.py`), takže čísla sedí. Je součástí jednoho plánu v `PLAN.md`.
Sloupec **Oblíbený trik** je zatím plán, všechno ostatní ve hře platí a hlídá to `testy/arena_napoveda.py`.

## Pět druhů smyčky

{chr(10).join(q['Z'])}

## Co umí materiál provázku

{chr(10).join(q['M'])}

## Co umí yoyo pořád

{chr(10).join(q['P'])}

## Vlastnosti provázků

{chr(10).join(q['F'])}

## 18 speciálů

| Speciál | Co udělá | Oblíbený trik (plán) |
|---|---|---|
{chr(10).join(q['A'])}

## Yoya ({len(q['Y'])})

| Yoyo | Vzácnost | Speciál | Síla | Výdrž otáček | Velikost | Švih | Umí pořád | Oblíbený trik (plán) |
|---|---|---|---|---|---|---|---|---|
{chr(10).join(q['Y'])}

## Provázky ({len(q['S'])})

| Provázek | Vzácnost | Smyčka | Délka | Síla smyčky | Pružnost | Materiál | Vlastnost |
|---|---|---|---|---|---|---|---|
{chr(10).join(q['S'])}
""");print(len(q['Y']),len(q['S']));b.close()
