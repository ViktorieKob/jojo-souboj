/* jen pro stavbu: chybějící levely */
while(LVS.length<130)LVS.push({n:['Připravuje se','Coming soon'],p:['Dojeď do cíle','Reach the goal'],r:[],f(){zem(-14,80);rada(4,20,5);L.cil=30}});
mod('bark',g=>{g.box(-1,0,-.6,1,3.4,.6,.2,CK.med,1,.1);for(const s of[1,-1])ocik(g,s*.4,2.6,.62,.24)});
