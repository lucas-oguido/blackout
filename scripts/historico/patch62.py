# v61 -> v62: contador de horas da abertura sai do centro (onde o aviso vermelho se sobrepunha) e vai para o canto superior direito.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
old="label(hh+':'+mm,W/2,70,'#ffe9b0',22,'center')"
assert s.count(old)==1
s=s.replace(old,"label(hh+':'+mm,W-64,74,'#ffe9b0',22,'center')")
s=s.replace('(v61)','(v62)')
open(dst,'w',encoding='utf-8').write(s)
