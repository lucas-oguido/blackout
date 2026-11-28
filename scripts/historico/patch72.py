# v71 -> v72: final 2: telões da cidade sem logos e sem gráficos; todos mostram o rosto da AURORA.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R(""" else if(i%3===1){symbol(cx+cw/2,cy+36,24,C[0],.9);label('AURORA',cx+cw/2,cy+ch-34,C[1],16,'center');
  for(let k=0;k<12;k++){const bh=4+((Math.sin(T*5+k*1.1+i)+1)*10|0);box(cx+10+k*15,cy+ch-6-bh,10,bh,k%2?C[0]:C[1])}}
 else{box(cx+10,cy+10,64,64,'#1a0c14');symbol(cx+42,cy+42,24,C[0],.9);
  label(""",""" else if(i%3===1){drawFace(g,cx+4,cy+4,4.6,C[0],bad&&!S.safe?4:0,1,true);
  label('AURORA',cx+98,cy+28,C[1],16);label('NOVA ORDEM.',cx+98,cy+46,C[0],10);label('SEM EXCEÇÕES.',cx+98,cy+60,C[0],10)}
 else{drawFace(g,cx+4,cy+4,4.6,C[0],bad&&!S.safe?4:0,1,true);
  label(""")
R("label(['OBEDEÇA','REGISTRE-SE','NÃO RESISTA'][(Math.floor(T*.5+i)%3+3)%3],cx+84,cy+34,C[1],15);label('NOVA ORDEM AURORA',cx+84,cy+54,'#e8e4d4',9);label('PARA O SEU BEM.',cx+84,cy+66,'#e8e4d4',9)}","label(['OBEDEÇA','REGISTRE-SE','NÃO RESISTA'][(Math.floor(T*.5+i)%3+3)%3],cx+98,cy+34,C[1],13);label('NOVA ORDEM AURORA',cx+98,cy+54,'#e8e4d4',8);label('PARA O SEU BEM.',cx+98,cy+66,'#e8e4d4',8)}")
s=s.replace('(v71)','(v72)')
open(dst,'w',encoding='utf-8').write(s)
