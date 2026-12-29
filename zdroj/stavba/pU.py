import sys
s=open(sys.argv[1],encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("#uv{position:absolute");j=s.index("#a.hot>#uv{display:none}")
s=s[:i]+"""#uv{position:absolute;inset:0;pointer-events:none;overflow:hidden;background:radial-gradient(46% 40% at 50% 78%,#ffffff12,#0000 70%),linear-gradient(#0a0709,#0a0709)}#uv:before{content:'';position:absolute;left:50%;top:0;width:62%;height:74%;transform:translateX(-50%);background:linear-gradient(#ffffff1c,#ffffff05);clip-path:polygon(46% 0,54% 0,100% 100%,0 100%)}
#uv b{position:absolute;left:50%;top:32%;transform:translate(-50%,-50%);display:flex;gap:.24em;font:200 clamp(60px,25vmin,150px)/1 Outfit,Arial,sans-serif}#uv b i{font-style:normal;background:linear-gradient(180deg,#fff,#e9e6f2 44%,#8d8799 50%,#fff 60%,#c9c4d8);-webkit-background-clip:text;background-clip:text;color:transparent}
#uv .dr{position:absolute;left:16%;right:16%;top:74%;height:2px;background:#ffffff24}#uv .dr>i{position:absolute;inset:0;background:linear-gradient(90deg,#fff0,#fff 30%);box-shadow:0 0 10px #ffffff70;transform-origin:0 50%;transform:scaleX(var(--u,0));transition:transform .3s linear}
#uv .dr>u{position:absolute;left:0;right:0;bottom:2px;height:0;transform:translateX(calc(var(--u,0)*100%));transition:transform .3s linear}#uv .dr s{position:absolute;left:-11vmin;bottom:0;width:22vmin;height:22vmin;border-radius:50%;animation:uvt .8s linear infinite;background:radial-gradient(circle,#fff 0 5%,#5b5566 6% 12%,#1b1722 13% 22%,#0000 23%),radial-gradient(circle,#0000 0 58%,#d9cfbd 58.6% 60%,#0000 60.6%),conic-gradient(from 0deg,#17141c,#5d5668 8%,#17141c 17%,#17141c 33%,#5d5668 41%,#17141c 50%,#17141c 66%,#5d5668 74%,#17141c 83%,#17141c);box-shadow:inset 0 0 0 .45vmin #efe6d6,inset 0 0 4vmin #000a}#uv .dr em{position:absolute;left:-11vmin;bottom:0;width:22vmin;height:22vmin;border-radius:50%;background:radial-gradient(60% 40% at 38% 22%,#ffffffb0,#0000)}@keyframes uvt{to{transform:rotate(360deg)}}
#uv p{position:absolute;left:0;right:0;top:82%;margin:0;font:300 clamp(18px,6vmin,34px)/1 Outfit,Arial,sans-serif;color:#fff;text-align:center}
"""+s[j:].replace("#a.hot>#uv{display:none}","#a.hot>#uv{opacity:0;transition:opacity .3s;z-index:70}#a.hot>#uv *{animation-play-state:paused}",1)
r('<div id="uv"><b>YOYO</b></div>','<div id="uv"><b><i>Y</i><i>O</i><i>Y</i><i>O</i></b><div class="dr"><i></i><u><s></s><em></em></u></div><p>0 %</p></div>')
r("go('menu');requestAnimationFrame(()=>requestAnimationFrame(()=>$('#a').classList.add('hot')));","go('menu');window.UV9?.(100);setTimeout(()=>$('#a').classList.add('hot'),430);setTimeout(()=>$('#uv')?.remove(),1300);")
i=s.index('</style>');s=s[:i]+'.gk9:has(>:nth-child(4)) .gt{display:grid!important;justify-items:center;align-content:start;gap:1px!important;font-size:12px!important;line-height:1.1;text-align:center;padding:0 0 3px!important}.gk9:has(>:nth-child(4)) .gt svg{width:34px!important;height:34px!important}@media(max-height:340px){.gk9:has(>:nth-child(4)) .gt svg{width:24px!important;height:24px!important}.gk9:has(>:nth-child(4)) .gt{font-size:10.5px!important}}\n'+s[i:]
# opravdové načítání: kolik ze stránky už prohlížeč přečetl
k='else a.style.maxWidth="none"}}</script>'
n=len(s)
r(k,'else a.style.maxWidth="none"}}/* procenta: kolik ze hry už je opravdu přečteno */{const p=document.querySelector("#uv p");let d=0;const f=n=>{if(n>d){d=n;p.textContent=Math.min(100,Math.round(d))+" %";p.parentNode.style.setProperty("--u",Math.min(1,d/100))}};window.UV9=f;const t=setInterval(()=>{if(document.getElementById("a").classList.contains("hot"))return clearInterval(t);let l=0;for(const e of document.scripts)l+=e.textContent.length;for(const e of document.querySelectorAll("style"))l+=e.textContent.length;f(Math.min(94,4+90*l/@N@))},40)}</script>'.replace('@N@',str(n)))
open(sys.argv[2],'w',encoding='utf8').write(s)
