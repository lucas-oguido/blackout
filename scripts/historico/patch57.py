# v56 -> v57: materiais de estudo reescritos, bônus de estudo exibido na dica inicial, contorno do computador de estudo maior.
# Uso: python3 patch57.py origem.html destino.html   (lê os materiais de mat57.js, na mesma pasta)
import sys,os
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
mat=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mat57.js'),encoding='utf-8').read()
body=mat[mat.index('module.exports=')+len('module.exports='):].rstrip()
assert body.endswith(';'); body=body[:-1]
a=s.index('const MATERIAL=['); b=s.index('const MAT_N=')
s=s[:a]+'const MATERIAL='+body+';\n\n'+s[b:]
# 1) a dica inicial mostrava "${CFG.STUDY_BONUS}%" literal (string com aspas simples): passa a concatenar o valor
R("reduz o upload em ${CFG.STUDY_BONUS}%</b>.</p>');","reduz o upload em '+CFG.STUDY_BONUS+'%</b>.</p>');")
# 2) contorno do computador de estudo: um pouco maior que o monitor (mesma folga do monitor do terminal)
R("const w=o.kind==='pc'?42:(o.w||40),h=o.kind==='pc'?28:(o.h||30);","const w=o.kind==='pc'?46:(o.w||40),h=o.kind==='pc'?34:(o.h||30);")
s=s.replace('(v56)','(v57)')
open(dst,'w',encoding='utf-8').write(s)
