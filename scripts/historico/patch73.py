# v72 -> v73: final 1: prédios da janela apoiados no peitoril (faixas do céu não passam da janela).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("for(let i=0;i<DW.length;i++)box(46,66+i*Math.round(158/DW.length),138,Math.ceil(158/DW.length)+1,DW[i]);","for(let i=0;i<DW.length;i++){const y0=66+Math.round(i*158/DW.length),y1=66+Math.round((i+1)*158/DW.length);box(46,y0,138,y1-y0,DW[i])}")
R("box(52+i*17,224-bh,12,bh,'#2a2c4a');if(i%3===0)box(55+i*17,224-bh+6,2,2,'#f6d890')}","box(52+i*17,224-bh,12,bh,'#2a2c4a');if(i%3===0)box(55+i*17,224-bh+6,2,2,'#f6d890')}\n box(46,216,138,8,'#2a2c4a');   // base contínua: prédios colados no peitoril")
s=s.replace('(v72)','(v73)')
open(dst,'w',encoding='utf-8').write(s)
