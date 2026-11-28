# v65 -> v66: removido o registro ◆ "Mural de aniversariantes" da sala 2.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
a=s.index("\n  {x:325,y:125,mx:262,my:48,kind:'mark',label:'MURAL DE ANIVERSARIANTES'")
e=s.index("\n ]},",a)
assert s[a-3:a]=="]},", repr(s[a-3:a])
s=s[:a-1]+s[e:]          # tira também a vírgula do registro anterior
s=s.replace('(v65)','(v66)')
open(dst,'w',encoding='utf-8').write(s)
