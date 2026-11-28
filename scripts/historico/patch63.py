# v62 -> v63: sala 2: micro-ondas sem display piscando; quadro de anotações trocado pela mesa do chefe (livros + livro deitado com a dica); mural de avisos na parede vazia.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
# 1) luz piscando (display do micro-ondas)
R("if(Math.floor(t*1.3)%2)label('00:00',x+38,y+10,'#4ad0c0',4,'center');","label('00:00',x+38,y+10,'#2f8f84',4,'center');")
# 2) mesa do chefe no lugar do quadro; mural de avisos no lugar do relógio vazio
R("  lousa(60,372,152,72,t,false);\n","  bossDesk(70,392,t);\n")
R("wallClock(470,52,23*60+10);","avisos(410,40,152,72);")
R("[56,368,160,104],","[66,366,218,98],")
R("{x:136,y:408,kind:'board',w:152,h:72,txt:'[E] LER A LOUSA DE ANOTAÇÕES'}","{x:212,y:399,kind:'bookflat',txt:'[E] LER O LIVRO SOBRE A MESA DO CHEFE'}")
R("{title:'LOUSA DE ANOTAÇÕES — Arranjo simples'","{title:'LIVRO DA MESA DO CHEFE — Arranjo simples'")
R("function lousa(x,y,w,h,t,wall){","""// mesa do chefe (sala 2): mesa grande com computador, pilhas de livros e um livro deitado (material de estudo)
function bossDesk(x,y,t){
 const w=210;
 box(x+6,y+62,w-8,6,'#00000044');
 box(x+6,y+14,w-12,50,'#3a2418');
 for(const dx of [12,w-66]){box(x+dx,y+18,54,42,'#4a2e20');for(let k=0;k<3;k++){box(x+dx+3,y+21+k*13,48,11,'#5a3a28');box(x+dx+22,y+25+k*13,10,2,'#c8b27a')}}
 box(x+70,y+18,w-140,46,'#1c120c');box(x+72,y+20,w-144,3,'#00000066');
 box(x,y,w,16,'#a8683a');box(x+2,y+2,w-4,3,'#d08e58');box(x,y+13,w,3,'#6a3e1e');
 box(x+4,y+60,10,6,'#2a1d15');box(x+w-14,y+60,10,6,'#2a1d15');
 box(x+60,y+4,90,8,'#243428');
 const mx=x+86;
 box(mx,y-24,38,24,'#1a1f26');box(mx+2,y-22,34,20,'#0b1115');box(mx+4,y-20,10,2,'#ffffff10');box(mx+16,y,6,4,'#2a3038');box(mx+8,y+4,22,2,'#2a3038');box(mx+2,y+6,34,4,'#2b3139');
 box(x+14,y-6,32,7,'#4a7aa8');box(x+14,y-1,32,1,'#e8e2cc');box(x+16,y-12,28,6,'#c0564a');box(x+16,y-7,28,1,'#e8e2cc');box(x+19,y-17,22,5,'#4a8a62');
 box(x+160,y-8,30,8,'#d8b43a');box(x+160,y-3,30,1,'#e8e2cc');box(x+163,y-14,24,6,'#7a4a8a');
 box(x+196,y-6,8,8,'#f2efe4');box(x+198,y-4,4,2,'#c24a4a');
 // livro deitado (a dica de estudo)
 box(x+130,y+4,24,9,'#00000044');box(x+130,y+3,24,8,'#e0b84a');box(x+130,y+3,24,2,'#fff1b8');box(x+131,y+9,22,1,'#8a6a1a');
}
// mural de avisos da parede (sala 2)
function avisos(x,y,w,h){
 box(x-4,y-4,w+8,h+8,'#5a3e28');box(x,y,w,h,'#b8864f');
 for(let i=0;i<40;i++)box(x+((i*37)%w),y+((i*53)%h),2,1,'#9a6f3c');
 const N=[[8,8,40,26,'#f4f1e8','FÉRIAS'],[56,6,36,30,'#ffe27a','COPA'],[100,10,44,24,'#f4f1e8','RAMAL'],[10,42,34,24,'#ffb3c1','FESTA'],[54,44,50,22,'#f4f1e8','ESCALA'],[112,40,32,26,'#a8d8ff','TI']];
 for(const [dx,dy,nw,nh,c,tt] of N){
  box(x+dx+2,y+dy+2,nw,nh,'#00000033');box(x+dx,y+dy,nw,nh,c);
  label(tt,x+dx+4,y+dy+13,'#7a2020',6);
  for(let k=0;k<2;k++)box(x+dx+4,y+dy+nh-11+k*5,nw-12-k*8,1,'#8a8a8a');
  box(x+dx+nw/2-1,y+dy+1,3,3,'#d84a4a');
 }
}
function lousa(x,y,w,h,t,wall){""")
# 3) destaque do livro deitado
R(" if(o.kind==='book'){"," if(o.kind==='bookflat'){\n  glow(o.x,o.y,100,'rgba(255,220,120,.9)',.22+.2*pu);glow(o.x,o.y,56,'rgba(255,208,100,.9)',.6+.35*pu);\n  box(o.x-13,o.y-5,26,10,'#00000044');box(o.x-12,o.y-4,24,8,'#e0b84a');box(o.x-12,o.y-4,24,2,'#fff1b8');box(o.x-11,o.y+2,22,1,'#8a6a1a');\n  label('✦',o.x-6,o.y-12-Math.sin(t*3)*3,'#fff2b8',13);\n }else if(o.kind==='book'){")
s=s.replace('(v62)','(v63)')
open(dst,'w',encoding='utf-8').write(s)
