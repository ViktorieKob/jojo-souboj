import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("v=Math.min(v,13.9);P.vy=v;","v=Math.min(v,13.9);P.vy=v;P.dl9=1;")
r("P.vy=Math.max(-24,P.vy-GR*dt);if(!P.gr&&!P.la&&!P.run&&K.j&&P.hv>0&&P.vy<-2.2)","P.vy=Math.max(-24,P.vy-GR*dt);vzK(dt,vis&&!vdc);if(!P.gr&&!P.la&&!P.run&&K.j&&P.hv>0&&!P.kri&&!(Q.vz9&&P.at>1)&&P.vy<-2.2)")
r("const vis=P.la?.t==='hk'&&!P.gr;","const vis=P.la?.t==='hk'&&!P.gr,vdc=P.la?.h?.dc;")
r("if(P.gr||P.la||P.run)P.dlz=0;if(P.gr||vis){P.dj=0;P.za=0}","if(P.gr||P.la&&!vdc||P.run)P.dlz=0;if(P.gr||vis&&!vdc){P.dj=0;P.za=0}")
r("else if(vis){P.la=null;K.p=0;skok(Math.max(P.vy+4,9))}","else if(vis){P.la=null;K.p=0;if(vdc){P.vy+=2;P.bu=0}else skok(Math.max(P.vy+4,9))}")
i=s.index("const skUmi=k=>(k==='dvoj'");j=s.index("||!!sv.t.l;",i)+len("||!!sv.t.l;")
s=s[:i]+"""/* co hráč v tuhle chvíli umí. Při testování se v levelu počítá, jako by k němu došel poctivě: umí přesně to, co by tam uměl běžný hráč */const skUmi=k=>{const p=SKL9.findIndex(q=>q[0]===k)*10+5,i=SKO?.i;return skHot()>=p||!!sv.t.l&&(!(scr==='sk'&&typeof i==='number'&&i>=0)||i>=p)};"""+s[j:]
r("Object.assign(sv,blankS());if(!vse)sv.ar=ar;if(vse){sv.mh=0;sv.zv={}}","Object.assign(sv,blankS());/* postup plošinovky je v sk, zkušební v skt */sv.skt=null;if(vse)sv.sk=null;if(!vse)sv.ar=ar;if(vse){sv.mh=0;sv.zv={}}")
r("sv.coins=Math.round(c);","for(const k in sv.sk?.l||{})c+=60+((k-1)/10|0)*20+(sv.sk.l[k][0]||0)+(sv.sk.l[k][1]||0)*20;SKW.forEach((w,j)=>{if(Array.from({length:10},(_,i)=>sv.sk?.l?.[j*10+i+1]).every(Boolean))sv.own[w.y]=1});sv.coins=Math.round(c);")
r("Object.assign(sv,blankS());sv.mh=0;sv.zv={};if(Object.keys(jine)","Object.assign(sv,blankS());sv.skt=null;sv.mh=0;sv.zv={};if(Object.keys(jine)")
r("ZRC=[.45,.95,.66,.55,.6,.8,.7];","ZRC=[.45,.95,.66,.55,.6,.8,.7,.6,.7,.6,.5,.65,.9,.75,.5,.95,.6,.7,.6,.6,.6,.6,.6,.6,.6];")
r("const s=BY[SV()[q.w].y].s;tma(","const s=BY[SV()[q.w].y]?.s||'misa';tma(")
r("{n:['Noční zahrada','Night Garden'],c:'#a5e06a',w:0,y:''}","{n:['Kavárna v kuchyni','Kitchen Café'],c:'#d09a66',w:0,y:''}")
open(sys.argv[2],'w',encoding='utf8').write(s)
