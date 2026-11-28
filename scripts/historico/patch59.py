# v58 -> v59: sala 1: computador de estudo começa desligado e liga junto com o BLOQUEADO; rosto da AURORA mais transparente e maior; contorno do PC de estudo mais afastado.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
# 1) PC de estudo (mesa 4) só liga quando o painel/BLOQUEADO aparece
R("off:i!==2&&i!==4&&!(npc&&npc.state==='seated'),col:i===4&&!(npc&&npc.state==='seated')?'#ffd27a':undefined,","off:i!==2&&!(i===4&&S.evt.pcOn)&&!(npc&&npc.state==='seated'),col:i===4&&S.evt.pcOn&&!(npc&&npc.state==='seated')?'#ffd27a':undefined,")
R("function openPanel(){clearTimeout(hackFx.tm);","function openPanel(){clearTimeout(hackFx.tm);if(S.room===0)S.evt.pcOn=true;")
# 2) rosto: sem fundo, mais transparente e maior
R("const u=11+r*5,fw=18*u,fh=13*u,jx=(r-.6)*40,jy=((r*7)%1-.5)*24,col=['#ff3fa4','#3df0ff','#ff3355'][ph%3];\n   drawFace(g,Math.round(W/2-fw/2+jx),Math.round(H/2-fh/2+jy),u,col,3,.96,true)}",
  "const u=15+r*5,fw=18*u,fh=13*u,jx=(r-.6)*40,jy=((r*7)%1-.5)*24,col=['#ff3fa4','#3df0ff','#ff3355'][ph%3];\n   drawFace(g,Math.round(W/2-fw/2+jx),Math.round(H/2-fh/2+jy),u,col,3,.5,false)}")
R("const u=12,fw=18*u,fh=13*u;drawFace(g,Math.round(W/2-fw/2),Math.round(H/2-fh/2),u,'#d68bff',0,.6*Math.sin(Math.PI*(k-.12)/.6),true)",
  "const u=16,fw=18*u,fh=13*u;drawFace(g,Math.round(W/2-fw/2),Math.round(H/2-fh/2),u,'#d68bff',0,.4*Math.sin(Math.PI*(k-.12)/.6),false)")
# 3) contorno do PC de estudo mais afastado do monitor
R("const w=o.kind==='pc'?46:(o.w||40),h=o.kind==='pc'?34:(o.h||30);","const w=o.kind==='pc'?64:(o.w||40),h=o.kind==='pc'?50:(o.h||30);")
# 4) post-it do Ali: anotação pessoal (lembrete para ele mesmo investigar)
R("<span class=\"hand\">{N}, se o prédio der problema de novo à noite, me liga.<br><br>A AURORA anda estranha nos logs. Ela tem acordado de madrugada... e não tem ninguém usando.<br><br>Deve ser bobagem.<br>— Ali</span>","<span class=\"hand\">A AURORA vem apresentando linhas de código estranhas nos logs.<br><br>Investigar quem está fazendo essas alterações.</span>")
R("""react:[['{N}','"Ela tem acordado de madrugada"... O Ali percebeu antes de todo mundo.']]""","""react:[['{N}','O Ali também tinha notado algo estranho na AURORA... e anotou para investigar.']]""")
s=s.replace('(v58)','(v59)')
open(dst,'w',encoding='utf-8').write(s)
