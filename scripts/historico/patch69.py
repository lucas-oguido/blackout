# v68 -> v69: sala 3: plano de migração sem a frase manuscrita final.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
old='<br><br><span class="hand">Não precisa avisar ela. É só um software. — D.</span></div>`'
assert s.count(old)==1
s=s.replace(old,'</div>`')
s=s.replace('(v68)','(v69)')
open(dst,'w',encoding='utf-8').write(s)
