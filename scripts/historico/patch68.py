# v67 -> v68: sala 3: nova fala da AURORA após "...Obrigada." (escolha de empatia).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
old="['AURORA','[PAUSA]Você é a primeira pessoa que me diz isso.']"
assert s.count(old)==1
s=s.replace(old,"['AURORA','[PAUSA]Eu calculei que você diria o contrário. Fico feliz em errar.']")
s=s.replace('(v67)','(v68)')
open(dst,'w',encoding='utf-8').write(s)
