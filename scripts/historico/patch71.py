# v70 -> v71: final 1: a janela da sala de estar mostra o céu amanhecendo (06:40), não totalmente escuro.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
old="box(46,66,138,158,'#0d1530');box(113,66,4,158,'#10141d');box(46,142,138,4,'#10141d');\n for(let i=0;i<14;i++)box(52+(i*37)%126,72+(i*53)%60,2,2,'#bbccdd');for(let i=0;i<8;i++)box(52+i*17,196+(i%3)*4,8,28,'#142040');"
assert s.count(old)==1
new="""// céu de madrugada quase amanhecendo: azul-escuro no alto, degradê para rosa e laranja no horizonte
 const DW=['#16204a','#1e2c5a','#2c3a6c','#43467a','#5f5284','#8a5e88','#b8688a','#e08a78','#f0a878'];
 for(let i=0;i<DW.length;i++)box(46,66+i*Math.round(158/DW.length),138,Math.ceil(158/DW.length)+1,DW[i]);
 box(113,66,4,158,'#10141d');box(46,142,138,4,'#10141d');
 for(let i=0;i<6;i++)box(52+(i*37)%126,72+(i*53)%40,2,2,'#cfd8ee');
 for(let i=0;i<8;i++){const bh=22+((i*13)%26);box(52+i*17,224-bh,12,bh,'#2a2c4a');if(i%3===0)box(55+i*17,224-bh+6,2,2,'#f6d890')}
 glow(115,200,150,'rgba(255,160,110,.28)',.5);"""
s=s.replace(old,new)
s=s.replace('(v70)','(v71)')
open(dst,'w',encoding='utf-8').write(s)
