# vloží aktuální zdroje mezi značky: python3 vloz.py základ výstup
import sys
s=open(sys.argv[1],encoding='utf8').read();D='/home/claude/jojo-souboj/zdroj/'
B={'REKV':['rekvizity.js','kulisyveci.js'],'DOVED':['dovednosti.js'],'TECHN':['techniky.js'],'STETCE':['stetce.js'],'HONIC':['honicka.js'],'PODL':['podlahy.js'],'IKONKY':['ikonky.js','vydani.js','akce.js']}
for n in range(1,40):B['SVET%d'%n]=['svet%d.js'%n]
B['SVET3']=['svet3.js','svet3n.js','svet3p.js']
B['SVET1']=['svet1.js','metla.js','nepratele1.js','rekv1.js','rekv2.js','kulisy2v.js']
B['SVET2']=['svet2.js','svet2n.js','svet2p.js','svet2q.js']
B['SVET4']=['svet4.js','svet4n.js','svet4p.js']
B['SVET6']=['svet6.js','svet6n.js','svet6p.js']
B['SVET7']=['svet7.js','svet7n.js','svet7p.js']
B['SVET8']=['svet8.js','svet8n.js','svet8p.js']
B['SVET9']=['svet9.js','svet9n.js','svet9p.js']
B['SVET10']=['svet10.js','svet10n.js','svet10p.js']
B['SVET11']=['svet11.js','svet11n.js','svet11p.js']
B['SVET12']=['svet12.js','svet12n.js','svet12p.js']
B['SVET13']=['svet13.js','svet13n.js','svet13p.js','svet13u.js']
B['SVET14']=['svet14.js','svet14n.js','svet14p.js','svet14u.js']
B['SVET15']=['svet15.js','svet15n.js','svet15p.js','svet15u.js']
B['SVET16']=['svet16.js','svet16n.js','svet16p.js','svet16u.js']
B['SVET17']=['svet17.js','svet17n.js','svet17p.js','svet17u.js']
B['SVET5']=['svet5.js','svet5n.js','svet5p.js']
B['TOCENI']=['toceni.js','tajne_texty.js','tajne.js','darky.js','dilna.js','novinky.js','prilety.js','ukazkaveci.js','posta.js'];B['KULISY1']=['kulisy1.js','kulisy1b.js','kulisy1c.js','kulisy2.js','kulisy3.js'];B['PROVAZ']=['provaz.js'];B['SBER']=['bonbon.js','sber.js','tajne_level.js','schopnost.js'];B['CIL']=['cil.js'];B['FINALE']=['finale.js']
for k,F in B.items():
    a='/*'+k+'*/\n';e='/*/'+k+'*/\n'
    if a not in s:continue
    i=s.index(a);j=s.index(e,i);s=s[:i]+a+''.join(open(D+f,encoding='utf8').read() for f in F)+s[j:]
open(sys.argv[2],'w',encoding='utf8').write(s)
