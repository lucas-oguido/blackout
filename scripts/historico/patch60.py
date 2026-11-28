# v59 -> v60: marcador/contorno do computador do jogador só aparece depois da abertura (quando ele já pode se mover e interagir)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("  const locked=!gateOpen(i),col=locked?'255,120,120':'121,226,215';\n","  if(S.scripted||(S.room===0&&!S.evt.pcOn))return;   // abertura/diálogo inicial: sem destaque nenhum\n  const locked=!gateOpen(i),col=locked?'255,120,120':'121,226,215';\n")
s=s.replace('(v59)','(v60)')
open(dst,'w',encoding='utf-8').write(s)
