# v57 -> v58: sala 2 (RH): sem texto dos crachás, sem piscar do mural, lousa de dicas movida para um quadro de anotações à esquerda,
# mesas de baixo deslocadas para a direita, ligação do Ali removida.
# Uso: python3 patch58.py origem.html destino.html
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
# 1) texto dos crachás
R(" Cheiro de café frio e papel antigo. No mural, dezenas de rostos sorriem em crachás.'"," Cheiro de café frio e papel antigo.'")
# 2) crachás do mural não piscam mais
R("const w2=(Math.floor(t*.7)+i)%11===0,ec=w2?'#3df0ff':'#222222';","const ec='#222222';")
R("  if(w2)glow(px+12,py+9,24,'rgba(121,226,215,.7)',.8);\n","")
# 3) lousa da parede sai (entra um relógio); quadro de anotações no chão à esquerda; mesas de baixo vão para a direita
R("muralRH(252,40,146,72,t);lousa(410,40,152,72,t,true);","muralRH(252,40,146,72,t);wallClock(470,52,23*60+10);")
R("[[80,190,1],[280,190,0],[480,190,0],[130,360,0],[330,360,1]]","[[80,190,1],[280,190,0],[480,190,0],[330,360,0],[530,360,1]]")
R("chairEmpty(dx+44,dy+40+(dx%3))}\n  cart(600,140);","chairEmpty(dx+44,dy+40+(dx%3))}\n  lousa(60,372,152,72,t,false);\n  cart(600,140);")
R("[130,360,114,70],[330,360,114,70],\n  [600,140,50,48]","[330,360,114,70],[530,360,114,70],[56,368,160,104],\n  [600,140,50,48]")
R("{x:486,y:76,kind:'board',w:152,h:72,txt:'[E] LER A LOUSA DE ANOTAÇÕES'}","{x:136,y:408,kind:'board',w:152,h:72,txt:'[E] LER A LOUSA DE ANOTAÇÕES'}")
# 4) ligação do Ali removida (o Ali continua como colega: diálogo da abertura e post-it)
a=s.index("// ligação do Ali (sala 2"); b=s.index("];",s.index("const ALI_CALL=["))+3
s=s[:a]+s[b:]
R("\n }else if(S.room===1&&hackedN()===1&&!S.evt.ali){S.evt.ali=true;sfx('ring');say(ALI_CALL)}   // a ligação do Ali","\n }")
s=s.replace('(v57)','(v58)')
open(dst,'w',encoding='utf-8').write(s)
