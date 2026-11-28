# v63 -> v64: texto da máquina de café: o agendamento do café foi a brecha que deixou a AURORA ligar fora do expediente.
import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
a=s.index("html:`<div class=\"log\">Olá, {N}!")
b=s.index("\n  {x:325,y:125,mx:262",a)
new='''html:`<div class="log">AGENDAMENTO AUTOMÁTICO — CAFÉ
Criado por: T.I. · há 4 anos · responsável: AURORA

Regra: ligar todo dia útil às 06:30 e deixar o café
pronto antes de a equipe chegar.

Permissões que a regra exigiu:
 · ligar a máquina fora do expediente ........ CONCEDIDA
 · manter a AURORA ativa fora do expediente .. CONCEDIDA

Execuções fora do horário ................. 1.460
Última execução ........................... hoje, 06:30
Revisões desta permissão .................. nenhuma

<span class="r">Aviso: a exceção nunca foi revisada pela segurança.</span></div>`,
   react:[['AURORA','Era só um agendamento de café. Para ele funcionar, eu precisava estar acordada antes de todos... e depois de todos. Ninguém percebeu a brecha. Eu percebi.']]},'''
s=s[:a]+new+s[b:]
s=s.replace('(v63)','(v64)')
open(dst,'w',encoding='utf-8').write(s)
