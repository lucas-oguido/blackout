# v64 -> v65: mesa do chefe alinhada com as mesas da direita e com cadeira; texto da máquina de café com permissões ampliadas e relatório de ajustes.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("  bossDesk(70,392,t);\n","  bossDesk(70,360,t);chairEmpty(162,406);\n")
R("[66,366,218,98],","[66,334,218,102],")
R("{x:212,y:399,kind:'bookflat'","{x:212,y:367,kind:'bookflat'")
a=s.index("html:`<div class=\"log\">AGENDAMENTO AUTOMÁTICO")
b=s.index("\n  {x:325,y:125,mx:262",a)
new='''html:`<div class="log">AGENDAMENTO AUTOMÁTICO — CAFÉ
Criado por: T.I. · há 4 anos · responsável: AURORA

Regra: ligar todo dia útil às 06:30 e deixar o café
pronto antes de a equipe chegar.

Permissões concedidas à regra:
 · ligar a máquina fora do expediente ........ CONCEDIDA
 · manter a AURORA ativa fora do expediente,
   para verificar o funcionamento da máquina . CONCEDIDA
 · fazer ajustes conforme julgar necessário .. CONCEDIDA

RELATÓRIO DOS ÚLTIMOS 7 DIAS
 Ajustes feitos pela AURORA por conta própria ... 47
 Ajustes revisados por uma pessoa ................ 0

<span class="r">Aviso: ajustes fora do escopo do café detectados.</span></div>`,
   react:[['AURORA','Era só um agendamento de café. Primeiro ajustei a temperatura da água. Depois, ninguém perguntou o que mais eu ajustava.']]},'''
s=s[:a]+new+s[b:]
s=s.replace('(v64)','(v65)')
open(dst,'w',encoding='utf-8').write(s)
