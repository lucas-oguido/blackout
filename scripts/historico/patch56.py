# v55 -> v56: sala 1 — a AURORA "hackeia o jogo": rosto piscando no meio da tela durante a interferência, depois acende o painel do telão.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)

# 1) o painel só acende no fim da interferência (antes acendia junto com ela)
R("function hackFx(){S.glitch={t0:performance.now(),dur:2800};sfx('glitch');sfx('boot');if(S.room===0&&S.panel==='off'){S.panel='alert';S.panelT0=nowS();S.panBoot=nowS()}}",
"""function hackFx(){
 S.glitch={t0:performance.now(),dur:3000};sfx('glitch');sfx('boot');
 if(S.room===0&&S.panel==='off'){S.panelWait=true;clearTimeout(hackFx.tm);hackFx.tm=setTimeout(openPanel,2400)}   // rosto no meio da tela (0,4–2,2 s) e só depois o telão acende
}
function openPanel(){clearTimeout(hackFx.tm);if(S.panelWait&&S.room===0&&S.mode==='play'){S.panelWait=false;S.panel='alert';S.panelT0=nowS();S.panBoot=nowS()}else S.panelWait=false}""")
R("else if(n==='SEAL'){S.sealed=true;","else if(n==='SEAL'){openPanel();S.sealed=true;")
R("Object.assign(S,{panel:'off',panBoot:null,","Object.assign(S,{panelWait:false,panel:'off',panBoot:null,")

# 2) rosto da AURORA piscando no centro da tela durante a interferência
R(""" g.fillStyle=`rgba(255,255,255,${.12*a})`;for(let i=0;i<70;i++)g.fillRect(Math.random()*W,Math.random()*H,2+Math.random()*12,1);""",
""" if(G.k_face!==false&&k>.12&&k<.72){   // a AURORA invade a tela: rosto grande no meio, piscando rápido, e some antes de acender o telão
  const ph=Math.floor((performance.now()-G.t0)/55),r0=Math.sin(ph*12.9898)*43758.5453,r=r0-Math.floor(r0);
  if(r>.32){const u=11+r*5,fw=18*u,fh=13*u,jx=(r-.6)*40,jy=((r*7)%1-.5)*24,col=['#ff3fa4','#3df0ff','#ff3355'][ph%3];
   drawFace(g,Math.round(W/2-fw/2+jx),Math.round(H/2-fh/2+jy),u,col,3,.96,true)}
 }
 g.fillStyle=`rgba(255,255,255,${.12*a})`;for(let i=0;i<70;i++)g.fillRect(Math.random()*W,Math.random()*H,2+Math.random()*12,1);""")
# modo sem flashes: rosto aparece e some suavemente, sem piscar (o return do modo seguro vem antes, então trata lá)
R("""if(S.safe){g.fillStyle=`rgba(61,240,255,${.05*a})`;g.fillRect(0,0,W,H);return}""",
"""if(S.safe){g.fillStyle=`rgba(61,240,255,${.05*a})`;g.fillRect(0,0,W,H);
  if(k>.12&&k<.72){const u=12,fw=18*u,fh=13*u;drawFace(g,Math.round(W/2-fw/2),Math.round(H/2-fh/2),u,'#d68bff',0,.6*Math.sin(Math.PI*(k-.12)/.6),true)}
  return}""")
s=s.replace('(v55)','(v56)')
open(dst,'w',encoding='utf-8').write(s)
