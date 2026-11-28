# v74 -> v75: final 2: telão roxo "NOVA ORDEM - AURORA"; painel "NÃO TOLERAMOS RESISTÊNCIA".
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("label('CUMPRA O',cx+98,cy+46,C[0],10);label('PROTOCOLO.',cx+98,cy+60,C[0],10)}","label('NOVA ORDEM',cx+98,cy+46,C[0],10);label('- AURORA',cx+98,cy+60,C[0],10)}")
R("['RESISTÊNCIA','NÃO É PREVISTA']","['NÃO TOLERAMOS','RESISTÊNCIA']")
s=s.replace('(v74)','(v75)')
open(dst,'w',encoding='utf-8').write(s)
