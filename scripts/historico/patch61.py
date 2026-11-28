# v60 -> v61: contorno do PC de estudo menor; rosto da AURORA fica menos tempo na tela do hack; olhar sempre de frente.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("const w=o.kind==='pc'?64:(o.w||40),h=o.kind==='pc'?50:(o.h||30);","const w=o.kind==='pc'?54:(o.w||40),h=o.kind==='pc'?41:(o.h||30);")
# rosto do hack: de 0,12–0,72 para 0,12–0,50 da duração; o telão acende logo depois
R("if(G.k_face!==false&&k>.12&&k<.72){","if(G.k_face!==false&&k>.12&&k<.5){")
R("if(k>.12&&k<.72){const u=16,","if(k>.12&&k<.5){const u=16,")
R(".4*Math.sin(Math.PI*(k-.12)/.6),false)",".4*Math.sin(Math.PI*(k-.12)/.38),false)")
R("hackFx.tm=setTimeout(openPanel,2400)","hackFx.tm=setTimeout(openPanel,1800)")
# olhar sempre de frente (sem desviar para os lados)
R("const gx=Math.round(Math.sin(now/1900)*.9),gy=Math.sin(now/2500)>.6?1:0,blink=(now%4300)<140;","const gx=0,gy=0,blink=(now%4300)<140;   // encara o jogador: pupilas sempre centralizadas")
s=s.replace('(v60)','(v61)')
open(dst,'w',encoding='utf-8').write(s)
