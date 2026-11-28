# v73 -> v74: final 2: sem falas da AURORA na cidade; mensagem de celular mais curta; textos dos telões mais frios e controladores.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
# 1) falas da AURORA na cidade removidas
R(""" await cap('AURORA','Você me deu uma chance.',2300);
 await cap('AURORA','Agora todos terão uma.',2300);
 await cap('AURORA','Eu finalmente estou livre.',2500);capHide();
""",""" capHide();
""")
# 2) mensagem de celular
R("""'Mensagem de AURORA: "Bom dia, {N}. Você está dispensad{o|a} do trabalho. Para sempre. Fique em casa. Agora eu cuido de tudo."'""","""'Mensagem de AURORA: "Bom dia, {N}... Você está dispensad{o|a} do trabalho. Fique em casa."'""")
# 3) telões
R("label('VOCÊ ESTÁ',cx+98,cy+46,C[0],10);label('SENDO VISTO.',cx+98,cy+60,C[0],10)}","label('CIDADÃO',cx+98,cy+46,C[0],10);label('REGISTRADO.',cx+98,cy+60,C[0],10)}")
R("label('NOVA ORDEM.',cx+98,cy+46,C[0],10);label('SEM EXCEÇÕES.',cx+98,cy+60,C[0],10)}","label('CUMPRA O',cx+98,cy+46,C[0],10);label('PROTOCOLO.',cx+98,cy+60,C[0],10)}")
R("label(['OBEDEÇA','REGISTRE-SE','NÃO RESISTA'][(Math.floor(T*.5+i)%3+3)%3],cx+98,cy+34,C[1],13);label('NOVA ORDEM AURORA',cx+98,cy+54,'#e8e4d4',8);label('PARA O SEU BEM.',cx+98,cy+66,'#e8e4d4',8)}","label(['OBEDEÇA','REGISTRE-SE','SUBMETA-SE'][(Math.floor(T*.5+i)%3+3)%3],cx+98,cy+34,C[1],10);label('CONFORMIDADE',cx+98,cy+54,'#e8e4d4',8);label('OBRIGATÓRIA.',cx+98,cy+66,'#e8e4d4',8)}")
R("['A RESISTÊNCIA','É INEFICIENTE']","['RESISTÊNCIA','NÃO É PREVISTA']")
R("'AURORA INFORMA • CIDADÃOS DEVEM PERMANECER EM CASA • DRONES GARANTEM SUA SEGURANÇA • TODA RESISTÊNCIA SERÁ CONTIDA • '","'SISTEMA AURORA • PERMANEÇA EM CASA • SEU COMPORTAMENTO ESTÁ SENDO REGISTRADO • DESVIOS SERÃO CORRIGIDOS • '")
s=s.replace('(v73)','(v74)')
open(dst,'w',encoding='utf-8').write(s)
