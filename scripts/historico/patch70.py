# v69 -> v70: sala 4: fala da AURORA antes da sala 4 (opção 2) e fundo da CAM 01 (estantes, janela e telão atrás do monitor).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
R("['AURORA','[PAUSA]Só não olhe com muita atenção para a próxima sala.']","['AURORA','[PAUSA]Daqui em diante eu não vou mais pedir, {N}. Vou impedir.']")
R(" box(fx,fy,fw,fh,'#0a1418');box(fx,fy+fh-16,fw,16,'#1a2228');\n const mx=",""" box(fx,fy,fw,fh,'#0a1418');
 // fundo da sala 1 atrás do monitor: parede, estantes de livros, janela da cidade à noite e o telão da AURORA
 const wh=fh-16;box(fx,fy,fw,wh,'#2c3646');box(fx,fy+wh-3,fw,3,'#1e2630');
 const bc=['#c0564a','#d8b43a','#4a8a62','#4a7aa8','#7a4a8a','#c98a4a'];
 box(fx+5,fy+4,46,wh-6,'#4a3326');
 for(let r=0;r<3;r++){const ry=fy+6+r*Math.floor((wh-10)/3);box(fx+7,ry+Math.floor((wh-10)/3)-3,42,2,'#2a1d15');for(let b=0;b<9;b++)box(fx+8+b*4.5,ry+2,3,Math.floor((wh-10)/3)-5,bc[(b+r*2)%6])}
 const wx=fx+fw-52;box(wx-1,fy+4,48,wh-8,'#5a4a3a');box(wx,fy+5,46,wh-10,'#101c34');
 for(let b=0;b<7;b++){const bh=6+((b*11)%12);box(wx+2+b*6,fy+wh-5-bh,5,bh,'#1a2c4c');if(b%2===0)box(wx+3+b*6,fy+wh-4-bh+2,1,1,'#ffd98a')}
 box(wx+22,fy+5,2,wh-10,'#5a4a3a');
 box(fx+fw/2-34,fy+2,68,14,'#1b3a44');box(fx+fw/2-32,fy+4,64,10,'#0b2028');box(fx+fw/2-6,fy+5,12,8,'#2f8f9a');glow(fx+fw/2,fy+9,40,'rgba(61,240,255,.5)',.5);
 box(fx,fy+fh-16,fw,16,'#1a2228');
 const mx=""")
s=s.replace('(v69)','(v70)')
open(dst,'w',encoding='utf-8').write(s)
