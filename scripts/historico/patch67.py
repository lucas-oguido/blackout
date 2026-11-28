# v67: sala 2: o rosto da AURORA pisca no visor da cafeteira de tempos em tempos (até o jogador ler o registro dela), para chamar atenção.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
old="box(x+8,y+32,6,4,'#4a2a28');box(x+18,y+32,6,4,'#4a4228');box(x+28,y+32,6,4,'#28402e');label('CAFÉ',x+36,y+36,'#4a6a68',7);"
assert s.count(old)==1
new="""if(!S.coffeeOn&&S.room===1&&!S.scripted&&!(S.loreRead&&S.loreRead['1:0'])){const k=t%7;   // chamariz: a cada 7 s o rosto da AURORA pisca no visor por ~1 s
  if(k<1&&Math.floor(k*14)%3!==0){box(x+5,y+5,42,24,'#1a0612');drawFace(g,x+12,y+6,1.6,'#ff3fa4',2,.9,false);glow(x+26,y+17,60,'rgba(255,63,164,.4)',.7)}}
 """+old
s=s.replace(old,new)
s=s.replace('(v66)','(v67)')
open(dst,'w',encoding='utf-8').write(s)
