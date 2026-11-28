# Gera blackout (v51).html a partir do v50 com substituições exatas (cada uma precisa existir uma única vez).
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def R(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"esperava {count} ocorrência(s), achei {n}:\n{old[:120]}"
    s = s.replace(old, new)

# ===================== 1. HUD: barra única no topo (não cobre mais o cenário) =====================
R(""".hud{position:absolute;top:12px;left:12px;background:#10062ae8;border:1px solid #9a52e0;padding:8px 11px;font-size:11px;line-height:1.55;box-shadow:0 4px 12px #0008;pointer-events:none}
.hud b{color:var(--acc)}#progress{color:var(--amber)}#qprog{color:#9ff8ff}#score{color:#9dffc4}
.status{position:absolute;right:12px;top:12px;padding:8px 10px;background:#10062ae8;border:1px solid #9a52e0;font-size:10px;color:#e6d4fa;pointer-events:none}
.dl{position:absolute;top:12px;left:50%;transform:translateX(-50%);width:min(310px,32%);background:#10062ae8;border:1px solid #9a52e0;padding:6px 9px;font-size:10px;pointer-events:none;box-shadow:0 4px 12px #0008}""",
""".bar{position:absolute;top:0;left:0;right:0;height:44px;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0 10px;background:#10062aee;border-bottom:1px solid #9a52e0;box-shadow:0 4px 12px #0008;pointer-events:none;z-index:3;transition:opacity .8s}
.hud{font-size:10.5px;line-height:1.5;white-space:nowrap;color:#e6d4fa}
.hud b{color:var(--acc)}#progress{color:var(--amber)}#qprog{color:#9ff8ff;letter-spacing:.04em}#score{color:#9dffc4}
.status{font-size:10px;color:#e6d4fa;text-align:right;white-space:nowrap}
.dl{width:min(300px,30%);font-size:10px}""")
R(""".toast{position:absolute;top:132px;""", """.toast{position:absolute;top:56px;""")
R(""".cine .hud,.cine .status,.cine .dl{display:none}""", """.cine .bar{display:none}""")
R("""@media(max-width:700px){body{padding:6px}.hud,.status{font-size:8px;padding:5px 7px;top:6px}.hud{left:6px}.status{right:6px}.dl{top:auto;bottom:auto;top:64px;width:62%;font-size:8px}.toast{top:150px}""",
  """@media(max-width:700px){body{padding:6px}.bar{height:40px;padding:0 6px;gap:6px}.hud{font-size:7.5px}.status{font-size:7px}.dl{width:32%;font-size:7.5px}.dl .bar{height:8px}.toast{top:48px}""")
R("""<div class="hud"><b id="room">01 — ESCRITÓRIO</b><br><span id="sub">Área inicial</span><br><span id="progress">ÁREAS CONCLUÍDAS: 0/5</span><br><span id="qprog">DÍGITOS: 0/1</span><br><span id="score">ACERTOS: 0/12 · ERROS: 0</span></div>
<div class="dl" id="dlBox"><div class="t"><span id="dlTxt">UPLOAD DA AURORA</span><span id="dlPct">0%</span></div><div class="bar"><div class="fill" id="dlFill"></div></div></div>
<div class="status" id="status">23:47 · ACESSO RESTRITO</div>""",
"""<div class="bar" id="bar"><div class="hud"><b id="room">01 — ESCRITÓRIO</b> <span id="sub">Área inicial</span><br><span id="progress">ÁREAS: 0/5</span> · <span id="score">ACERTOS: 0/12 · ERROS: 0</span> · <span id="qprog">SENHA: _</span></div>
<div class="dl" id="dlBox"><div class="t"><span id="dlTxt">UPLOAD DA AURORA</span><span id="dlPct">0%</span></div><div class="bar"><div class="fill" id="dlFill"></div></div></div>
<div class="status" id="status">23:47 · ACESSO RESTRITO</div></div>""")
# .dl .bar (barra do upload) não pode herdar o estilo da barra do topo
R(""".dl .bar{height:11px;background:#08031a;border:1px solid #7a45b8;position:relative;overflow:hidden}""",
  """.dl .bar{position:relative;top:auto;left:auto;right:auto;display:block;height:11px;padding:0;background:#08031a;border:1px solid #7a45b8;box-shadow:none;overflow:hidden}""")

# ===================== 2. Controles de toque (celular/tablet) =====================
R("""<footer><span>WASD / SETAS — MOVER""",
"""<div id="touch"><div class="dpad"><button data-k="ArrowUp">▲</button><button data-k="ArrowLeft">◀</button><button data-k="ArrowDown">▼</button><button data-k="ArrowRight">▶</button></div><div class="tbtn"><button data-k="e">E<small>interagir</small></button><button data-k="Enter">⏎<small>avançar</small></button></div></div>
<footer><span>WASD / SETAS — MOVER""")
R("""/* controle de volume */""",
"""/* controles de toque (só aparecem em telas de toque) */
#touch{display:none;justify-content:space-between;align-items:center;margin-top:8px;touch-action:none;user-select:none;-webkit-user-select:none}
body.touch #touch{display:flex}
#touch button{background:#32185a;color:var(--ink);border:1px solid #a97be0;font-size:20px;width:58px;height:58px;padding:0;border-radius:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
#touch button:active{background:var(--acc);color:#1a0630}
#touch small{font-size:8px;letter-spacing:.08em;margin-top:2px}
.dpad{display:grid;grid-template-columns:repeat(3,58px);grid-template-rows:repeat(2,58px);gap:4px}
.dpad button:nth-child(1){grid-column:2}.dpad button:nth-child(2){grid-column:1;grid-row:2}.dpad button:nth-child(3){grid-column:2;grid-row:2}.dpad button:nth-child(4){grid-column:3;grid-row:2}
.tbtn{display:flex;gap:10px}.tbtn button{width:66px;height:66px}
/* controle de volume */""")

# ===================== 3. CONFIG =====================
R("""  DEBUG_SKIP:true,         // botão PULAR (remover/false ao finalizar os testes)""",
"""  DEBUG_SKIP:true,         // botão PULAR (remover/false ao finalizar os testes)
  SHOW_COLLISION:false,    // true = desenha em vermelho os obstáculos (só para testar a colisão)""")

# ===================== 4. Colisão: obstáculos por sala =====================
R("""const lastRoom=()=>S.room===NODES.length-1;""",
"""const lastRoom=()=>S.room===NODES.length-1;
// ---- COLISÃO: retângulos [x,y,w,h] dos móveis de cada sala. O jogador colide só com os pés (base do sprite),
// então pode "encostar" visualmente nos objetos por baixo, como em jogos top-down. ----
function consoleRects(){const n=7,sw=56,x0=480-n*sw/2,y0=262,r=[];for(let i=0;i<n;i++){const off=(i-3)*(i-3)*6,top=(i>=2&&i<=4)?y0+off-28:y0+off;r.push([x0+i*sw,top,sw,y0+off+48-top])}r.push([467,334,26,26]);return r}
const OBST=[
 /* 01 escritório: estantes, painel, copiadora, bebedouro, 7 mesas (com cadeira), vasos */
 [[50,34,180,80],[250,34,140,80],[400,36,270,76],[680,34,180,80],[34,122,48,44],[870,96,26,78],
  ...[[85,195],[280,195],[475,195],[670,195],[180,350],[390,350],[600,350]].map(d=>[d[0],d[1],114,70]),[35,416,32,44],[900,436,32,44],[30,451,32,44]],
 /* 02 RH e copa: arquivos, mural, lousa, divisória de vidro, bancada da copa, mesas, carrinho, ponto, bebedouro, mesa de almoço, máquina */
 [[48,36,182,76],[249,36,152,80],[406,36,160,80],[576,36,74,76],[672,36,10,140],[684,36,248,154],
  [80,190,114,70],[280,190,114,70],[480,190,114,70],[130,360,114,70],[330,360,114,70],
  [600,140,50,48],[615,230,32,66],[688,182,26,78],[695,352,164,88],[872,350,48,96],[30,451,32,44],[895,451,32,44]],
 /* 03 reuniões: janelas, telão+aparador, quadro de metas+aparador, mesa com cadeiras, vasos */
 [[44,36,298,126],[356,36,248,144],[618,36,134,126],[759,36,156,144],[222,224,516,142],[30,451,32,44],[895,451,32,44]],
 /* 04 segurança: telão, rack de travas, central de alarmes, console (por segmento), estante, impressora, monitor, vaso */
 [[224,56,512,140],[66,100,100,150],[790,50,112,116],...consoleRects(),[62,392,120,48],[700,410,40,42],[274,412,32,38],[895,451,32,44]],
 /* 05 núcleo: 3 fileiras de racks, gabinete do núcleo, plataforma (estreita, para dar passagem), backup, vaso */
 [...[0,1,2,5,6,7].map(k=>[48+k*112,75,64,106]),...[170,280,630,740,850].map(x=>[x,200,64,106]),
  [424,164,112,156],[380,320,200,26],[52,350,100,80],...[170,280,630,740,850].map(x=>[x,335,64,106]),[895,451,32,44]]
];
// pés do jogador (área que colide) e ponto de renascimento seguro de cada sala (usado ao tentar a fase de novo)
const feetBox=(x,y)=>[x+4,y+26,18,13];
const SPAWN=[[503,262],[470,300],[470,390],[470,390],[470,390]];
function hits(x,y){const b=feetBox(x,y);for(const o of OBST[S.room]||[])if(b[0]<o[0]+o[2]&&b[0]+b[2]>o[0]&&b[1]<o[1]+o[3]&&b[1]+b[3]>o[1])return true;return false}
function drawObst(){if(!CFG.SHOW_COLLISION)return;g.save();g.globalAlpha=.35;(OBST[S.room]||[]).forEach(o=>box(o[0],o[1],o[2],o[3],'#ff2040'));const f=feetBox(p.x,p.y);box(f[0],f[1],f[2],f[3],'#40ff80');g.restore()}""")
R("""  if(dx||dy){const n=Math.hypot(dx,dy),sp=p.s*dt*60;p.x+=dx/n*sp;p.y+=dy/n*sp;if(dx)p.dir=Math.sign(dx);""",
"""  if(dx||dy){const n=Math.hypot(dx,dy),sp=p.s*dt*60,was=hits(p.x,p.y);   // colisão por eixo (desliza ao longo dos móveis); se já nasceu dentro de algo, pode sair
   const nx=p.x+dx/n*sp,ny=p.y+dy/n*sp;if(was||!hits(nx,p.y))p.x=nx;if(was||!hits(p.x,ny))p.y=ny;if(dx)p.dir=Math.sign(dx);""")
R(""" drawAvatar(t);lighting(t);drawBursts(t);drawBubble();""", """ drawAvatar(t);drawObst();lighting(t);drawBursts(t);drawBubble();""")
# núcleo: sai o rack colado na porta de entrada (o jogador nascia dentro dele) e o chão fica livre na entrada
R("""  for(const x of [60,170,280])rack(x,200,t,x/10|0);for(const x of [630,740,850])rack(x,200,t,x/10|0);""",
  """  for(const x of [170,280])rack(x,200,t,x/10|0);for(const x of [630,740,850])rack(x,200,t,x/10|0);""")
# renascer em ponto seguro da sala
R(""" $('mOver').classList.remove('open');S.mode='play';resetLevel();p.x=470;p.y=390;setMusic(.3+S.room*.12);""",
  """ $('mOver').classList.remove('open');S.mode='play';resetLevel(true);[p.x,p.y]=SPAWN[S.room];p.f='d';setMusic(.3+S.room*.12);""")

# ===================== 5. Questões não se repetem após derrota =====================
R("""function resetLevel(){S.pend={};S.exitOpen=0;S.entryOpen=0;S.bursts=[];S.padLock=false;if(S.evt)delete S.evt['pad'+S.room];S.coffeeOn=false;initNodes();S.correct=0;S.curNode=0;S.unlocked=false;S.dl=0;S.used=[];S.cur=null;S.warn={};S.timerOn=false;hudDl();hud()}""",
"""// keepUsed: ao tentar a fase de novo, as questões já vistas continuam marcadas (só repetem quando o banco acabar)
function resetLevel(keepUsed){S.pend={};S.exitOpen=0;S.entryOpen=0;S.bursts=[];S.padLock=false;if(S.evt)delete S.evt['pad'+S.room];S.coffeeOn=false;initNodes();S.correct=0;S.curNode=0;S.unlocked=false;S.dl=0;if(!keepUsed)S.used=[];S.cur=null;S.warn={};S.timerOn=false;S.att={err:0,codeErr:0,time:0};hudDl();hud()}""")

# ===================== 6. Alternativas 1) 2) 3) 4) =====================
R("""b.textContent=`${'ABCD'[i]}) ${fmt(v)}`;""", """b.textContent=`${i+1}) ${fmt(v)}`;""")

# ===================== 7. Tempo restante visível =====================
R("""function hudDl(){
 const v=Math.min(100,S.dl);$('dlFill').style.width=v+'%';$('dlPct').textContent=Math.floor(v)+'%';""",
"""// tempo que falta para o upload chegar a 100% no ritmo normal (cada erro ainda desconta 50 s)
const leftStr=()=>{const sec=Math.max(0,Math.round((100-Math.min(100,S.dl))*CFG.SEC_PER_PCT));return String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0')};
function hudDl(){
 const v=Math.min(100,S.dl);$('dlFill').style.width=v+'%';$('dlPct').textContent=Math.floor(v)+'% · '+(S.unlocked?'—':leftStr());""")
R("""$('qDl').textContent=`UPLOAD: ${Math.floor(Math.min(100,S.dl))}%`;""", """$('qDl').textContent=`UPLOAD: ${Math.floor(Math.min(100,S.dl))}% · RESTAM ${leftStr()}`;""")
R("""  S.dl+=dt/CFG.SEC_PER_PCT;STATS.lv[S.room].time+=dt;""", """  S.dl+=dt/CFG.SEC_PER_PCT;STATS.lv[S.room].time+=dt;if(S.att)S.att.time+=dt;""")
R("""  S.dl=Math.min(100,S.dl+CFG.PENALTY);sfx('bad');hudDl();hud();""", """  S.dl=Math.min(100,S.dl+CFG.PENALTY);if(S.att)S.att.err++;sfx('bad');hudDl();hud();""")
R(""" S.dl=Math.min(100,S.dl+CFG.CODE_PENALTY);STATS.lv[S.room].codeErr++;hudDl();sfx('deny');""", """ S.dl=Math.min(100,S.dl+CFG.CODE_PENALTY);STATS.lv[S.room].codeErr++;if(S.att)S.att.codeErr++;hudDl();sfx('deny');""")

# ===================== 8. HUD: textos (senha em ordem) e barra escondida durante o expediente =====================
R(""" $('progress').textContent=`ÁREAS CONCLUÍDAS: ${S.done}/5`;
 $('qprog').textContent=S.nodes?(lastRoom()?`CAMADAS DERRUBADAS: ${hackedN()}/${S.nodes.length}`:(S.unlocked?`SENHA ${codeStr('')} ✔`:`DÍGITOS: ${hackedN()}/${S.nodes.length}`+(allHacked()?' · VÁ ATÉ A PORTA':''))):'';
 $('status').textContent=S.scripted&&S.room===0&&S.light>.15?clockStr()+' · EXPEDIENTE':clockStr()+(S.room===4?' · NÚCLEO EXPOSTO':' · ACESSO RESTRITO');""",
""" $('progress').textContent=`ÁREAS: ${S.done}/5`;
 $('qprog').textContent=S.nodes?(lastRoom()?`CAMADAS: ${hackedN()}/${S.nodes.length}`:(S.unlocked?`SENHA ${codeStr('')} ✔`:`SENHA: ${codeStr(' ')}`+(allHacked()?' · VÁ ATÉ A PORTA':''))):'';
 const exp=S.scripted&&S.room===0&&S.light>.15;$('status').textContent=exp?clockStr()+' · EXPEDIENTE':clockStr()+(S.room===4?' · NÚCLEO EXPOSTO':' · ACESSO RESTRITO');
 $('bar').style.opacity=exp?0:1;   // a interface só "acende" quando o apagão acontece""")

# ===================== 9. Senha mais visível: selos com ordem, teclado da porta com dígitos, painel com a ordem =====================
R("""   if(!lastRoom()){const bc=nd.b?nd.b[0]:cx,by=nd.b?nd.b[1]:y-26,bx=bc-11;box(bx,by,22,20,'#06180f');box(bx+1,by+1,20,18,'#0d3a24');label(String(st.digit),bc,by+15,'#9dffc4',14,'center');if(k<1)glow(bc,by+10,60,'rgba(120,255,180,.9)',1-k)}
   return;""",
"""   if(!lastRoom()){ // selo do dígito: maior, com a posição dele na senha (1º, 2º, 3º)
    const bc=nd.b?nd.b[0]:cx,by=nd.b?nd.b[1]-4:y-30,bx=bc-16;box(bx-1,by-1,34,28,'#9dffc4');box(bx,by,32,26,'#06180f');box(bx+1,by+1,30,24,'#0d3a24');
    label(String(st.digit),bc+4,by+20,'#9dffc4',18,'center');box(bx+1,by+1,12,10,'#ffd23f');label(String(i+1)+'º',bx+7,by+9,'#1a0630',7,'center');if(k<1)glow(bc,by+12,70,'rgba(120,255,180,.9)',1-k)}
   return;""")
R("""  if(!locked)label('▼',nd.mk[0]-6,nd.mk[1]+Math.sin(t*4)*3,'#a4fff0',15);""",
"""  if(!locked){label('▼',nd.mk[0]-6,nd.mk[1]+Math.sin(t*4)*3,'#a4fff0',15);
   if(!lastRoom()){box(nd.mk[0]+8,nd.mk[1]-11,16,11,'#ffd23f');label(String(i+1)+'º',nd.mk[0]+16,nd.mk[1]-2,'#1a0630',8,'center')}}   // posição do dígito na senha""")
R(""" if(S.nodes){const n=S.nodes.length,pw=n*14+8,px=906-pw,py=214;
  box(px-2,py-2,pw+4,26,'#0a1016');box(px,py,pw,22,un?'#0b2a1e':'#140a0c');
  S.nodes.forEach((nd,i)=>{const cx=px+4+i*14;box(cx,py+3,12,16,nd.hacked?'#103a26':'#24141a');label(un?String(nd.digit):(nd.hacked?'•':'_'),cx+6,py+16,nd.hacked?'#9dffc4':'#ff8a8a',12,'center')});
  label('SENHA',px+pw/2,py+34,'#9fb4b8',8,'center');}""",
""" if(S.nodes){const n=S.nodes.length,pw=n*18+8,px=906-pw,py=214;   // teclado ao lado da porta: mostra os dígitos já descobertos, na ordem
  box(px-2,py-2,pw+4,28,'#0a1016');box(px,py,pw,24,un?'#0b2a1e':'#140a0c');
  S.nodes.forEach((nd,i)=>{const cx=px+4+i*18;box(cx,py+3,16,18,nd.hacked?'#103a26':'#24141a');label(nd.hacked?String(nd.digit):'_',cx+8,py+17,nd.hacked?'#9dffc4':'#ff8a8a',13,'center')});
  label('SENHA',px+pw/2,py+36,'#9fb4b8',8,'center');}""")
R("""function startBurst(i){
 const nd=NODES[S.room][i],[x,y,w,h]=nd.R,st=S.nodes[i],cx=x+w/2,cy=y+h/2;
 const bx=nd.b?nd.b[0]:cx,by=nd.b?nd.b[1]+10:y-16;
 const n=S.nodes.length,pw=n*14+8,px=906-pw;
 (S.bursts||(S.bursts=[])).push({x:cx,y:cy,bx,by,tx:px+10+i*14,ty:225,""",
"""function startBurst(i){
 const nd=NODES[S.room][i],[x,y,w,h]=nd.R,st=S.nodes[i],cx=x+w/2,cy=y+h/2;
 const bx=nd.b?nd.b[0]:cx,by=nd.b?nd.b[1]+10:y-16;
 const n=S.nodes.length,pw=n*18+8,px=906-pw;
 (S.bursts||(S.bursts=[])).push({x:cx,y:cy,bx,by,tx:px+12+i*18,ty:226,""")
R(""" $('padInfo').textContent=`A senha tem ${N} dígito${N>1?'s':''}, na ordem dos aparelhos abaixo. O dígito de cada aparelho aparece acima dele no cenário.`;
 $('padSlots').innerHTML=names.map((nm,i)=>`<div class="slot${i===S.pad.length?' cur':''}"><b>${S.pad[i]!=null?S.pad[i]:''}</b><small>${nm}</small></div>`).join('');""",
""" const found=S.nodes.map((n,i)=>`<b style="color:#9dffc4">${n.hacked?n.digit:'_'}</b>`).join(' ');
 $('padInfo').innerHTML=`A senha tem ${N} dígito${N>1?'s':''}, na ordem dos aparelhos: ${names.map((nm,i)=>`<b>${i+1}º ${nm}</b>`).join(' → ')}.<br>Dígitos encontrados, nessa ordem: ${found}`;
 $('padSlots').innerHTML=names.map((nm,i)=>`<div class="slot${i===S.pad.length?' cur':''}"><b>${S.pad[i]!=null?S.pad[i]:''}</b><small>${i+1}º ${nm}</small></div>`).join('');""")

# ===================== 10. Tela de derrota: explica a causa =====================
R(""" $('overTxt').textContent=`A AURORA completou o upload no setor "${ROOMS[S.room].name.slice(5)}" antes que você a detivesse. Ela está livre. Você pode tentar este nível novamente.`;""",
""" const a=S.att||{err:0,codeErr:0,time:0},pen=a.err*CFG.PENALTY+a.codeErr*CFG.CODE_PENALTY;
 $('overTxt').innerHTML=`A AURORA completou o upload no setor "${ROOMS[S.room].name.slice(5)}" antes que você a detivesse.<br><br>Nesta tentativa: <b>${fmtT(a.time)}</b> de relógio correndo (${Math.round(100-pen)}% do upload) + <b>${a.err} erro${a.err===1?'':'s'}</b> nas questões`+(a.codeErr?` + <b>${a.codeErr}</b> senha${a.codeErr===1?'':'s'} errada${a.codeErr===1?'':'s'} na porta`:'')+` (${pen}% do upload).<br>Os acertos das fases anteriores estão guardados, e as questões que você já viu não voltam a cair.`;""")

# ===================== 11. Relatório final enxuto =====================
R("""function renderReport(){
 const {rows,T}=reportData(),el=$('endReport');
 if(STATS.fromFinal){el.innerHTML='<p class="note">Relatório indisponível: a partida começou direto no final (modo teste).</p>';return}
 let h=`<div class="win">✔ VITÓRIA — VOCÊ ESCAPOU DO PRÉDIO<span>5/5 fases concluídas · ${NEED_TOTAL}/${NEED_TOTAL} acertos necessários · a escolha final decidiu o destino da AURORA</span></div><div class="sum"><div><b>${pct(T.ok,T.ok+T.err)}</b><span>APROVEITAMENTO</span></div><div><b>${T.ok}/${T.ok+T.err}</b><span>ACERTOS / RESPOSTAS</span></div><div><b>${fmtT(T.time)}</b><span>TEMPO DE RESOLUÇÃO</span></div><div><b>${T.read}/10</b><span>MATERIAIS LIDOS</span></div><div><b>${T.lore}/${LORE_N}</b><span>REGISTROS ◆</span></div></div>`;
 h+='<table><tr><th>SETOR · TEMA</th><th class="n">ACERTOS</th><th class="n">ERROS</th><th class="n">APROV.</th><th class="n">TEMPO</th><th class="n">UPLOAD</th></tr>';
 rows.forEach(r=>{h+=`<tr><td>${r.nome}<br><span style="color:#8aa;font-size:10px">${r.tema}</span></td><td class="n">${r.ok}</td><td class="n">${r.err}</td><td class="n">${pct(r.ok,r.tent)}</td><td class="n">${fmtT(r.time)}</td><td class="n">${r.dl==null?'—':Math.floor(r.dl)+'%'}</td></tr>`});
 h+=`<tr class="tot"><td>TOTAL</td><td class="n">${T.ok}</td><td class="n">${T.err}</td><td class="n">${pct(T.ok,T.ok+T.err)}</td><td class="n">${fmtT(T.time)}</td><td class="n"></td></tr></table>`;
 h+='<p class="note">Tempo de resolução = tempo com o relógio do upload correndo (não conta diálogos nem leitura de material). Upload = porcentagem em que a AURORA estava quando o setor foi liberado.'+(T.codeErr?` Senhas erradas na porta: ${T.codeErr}.`:'')+(T.skip?` Questões puladas no modo teste: ${T.skip} (não contam como acerto).`:'')+'</p>';
 el.innerHTML=h;
}""",
"""function renderReport(){
 const {rows,T}=reportData(),el=$('endReport');
 if(STATS.fromFinal){el.innerHTML='<p class="note">Relatório indisponível: a partida começou direto no final (modo teste).</p>';return}
 let h=`<div class="win">✔ VOCÊ ESCAPOU DO PRÉDIO<span>${NEED_TOTAL} acertos · 5 fases · ${fmtT(T.time)} de jogo</span></div><div class="sum"><div><b>${pct(T.ok,T.ok+T.err)}</b><span>APROVEITAMENTO</span></div><div><b>${T.ok} · ${T.err}</b><span>ACERTOS · ERROS</span></div><div><b>${T.read+T.lore}/${10+LORE_N}</b><span>MATERIAIS E REGISTROS</span></div></div>`;
 h+='<table><tr><th>FASE</th><th class="n">ACERTOS</th><th class="n">ERROS</th><th class="n">TENTATIVAS</th></tr>';
 rows.forEach((r,i)=>{h+=`<tr><td>${i+1}. ${r.nome} <span style="color:#8aa;font-size:10px">· ${CFG.LEVELS[i]}</span></td><td class="n">${r.ok}</td><td class="n">${r.err}</td><td class="n">${r.fails+1}</td></tr>`});
 h+='</table>';
 if(T.codeErr||T.skip)h+='<p class="note">'+(T.codeErr?`Senhas erradas na porta: ${T.codeErr}. `:'')+(T.skip?`Questões puladas no modo teste: ${T.skip} (não contam como acerto).`:'')+'</p>';
 el.innerHTML=h;
}""")
R(""" const L=[`BLACKOUT — RELATÓRIO DE DESEMPENHO`,`Jogador(a): ${S.name}`,`Resultado: VITÓRIA — escapou do prédio (5/5 fases, ${NEED_TOTAL}/${NEED_TOTAL} acertos)`,`Final escolhido: ${$('endTitle').textContent}`,`Aproveitamento: ${pct(T.ok,T.ok+T.err)} (${T.ok} acertos, ${T.err} erros)`,`Tempo de resolução: ${fmtT(T.time)} · Materiais lidos: ${T.read}/10 · Registros: ${T.lore}/${LORE_N} · Senhas erradas: ${T.codeErr}`,``];
 rows.forEach((r,i)=>L.push(`${i+1}. ${r.nome} (${r.tema}): ${r.ok} acertos, ${r.err} erros, ${pct(r.ok,r.tent)}, ${fmtT(r.time)}, upload ${r.dl==null?'—':Math.floor(r.dl)+'%'}`));""",
""" const L=[`BLACKOUT — RESULTADO`,`Jogador(a): ${S.name} · Final: ${$('endTitle').textContent}`,`Aproveitamento: ${pct(T.ok,T.ok+T.err)} (${T.ok} acertos, ${T.err} erros) · Tempo: ${fmtT(T.time)} · Materiais e registros: ${T.read+T.lore}/${10+LORE_N}`+(T.codeErr?` · Senhas erradas: ${T.codeErr}`:''),``];
 rows.forEach((r,i)=>L.push(`${i+1}. ${r.nome} (${CFG.LEVELS[i]} — ${r.tema}): ${r.ok} acertos, ${r.err} erros, ${r.fails+1} tentativa${r.fails?'s':''}`));""")

# ===================== 12. Visual: sala de reuniões (tapete único, cadeiras com encosto) e backup com relevo =====================
R("""  box(176,206,608,200,'#1b1626');box(180,210,600,192,'#2a2038');box(186,216,588,180,'#241a30');
  for(let x=190;x<770;x+=14)box(x,216,6,2,'#4a3a60');for(let x=190;x<770;x+=14)box(x,394,6,2,'#4a3a60');""",
"""  // tapete da diretoria: um só, com borda, trama e franjas (antes havia dois retângulos sobrepostos)
  box(206,200,548,194,'#120d1c');box(210,204,540,186,'#2a2038');box(216,210,528,174,'#241a30');box(222,216,516,162,'#2a2038');
  for(let y=222;y<372;y+=12)for(let x=228+((y/12|0)%2)*6;x<730;x+=12)box(x,y,3,3,'#1e1528');
  for(let x=210;x<750;x+=6){box(x,197,2,3,'#4a3f66');box(x,394,2,3,'#4a3f66')}""")
R("""function meetChair(x,y){box(x,y,26,24,'#1c1a22');box(x+2,y+2,22,16,'#2c2936');box(x+10,y+24,6,6,'#0e0d12')}
function meetTable(x,y,w,h,t){
 box(x-40,y-48,w+80,h+110,'#1f2433');box(x-36,y-44,w+72,h+102,'#262d40');box(x-36,y-44,w+72,2,'#3a4560');box(x-36,y+h+56,w+72,2,'#3a4560');
 for(let i=0;i<5;i++){meetChair(x+24+i*80,y-26);meetChair(x+24+i*80,y+h+4)}
 meetChair(x-28,y+h/2-12);meetChair(x+w+2,y+h/2-12);""",
"""// cadeira executiva vista de cima: encosto do lado oposto à mesa (side: 'n' encosto em cima, 's' embaixo, 'w'/'e' nas laterais)
function meetChair(x,y,side='n'){
 box(x+2,y+22,24,4,'#0a121866');box(x+3,y+4,22,18,'#1c1a22');box(x+5,y+6,18,14,'#2c2936');box(x+7,y+8,14,4,'#363344');
 if(side==='n'){box(x+2,y-2,24,8,'#15131b');box(x+4,y-1,20,5,'#3a3748');box(x+6,y,16,1,'#55506a')}
 else if(side==='s'){box(x+2,y+18,24,8,'#15131b');box(x+4,y+19,20,5,'#3a3748');box(x+6,y+20,16,1,'#55506a')}
 else if(side==='w'){box(x-2,y+2,8,22,'#15131b');box(x-1,y+4,5,18,'#3a3748')}
 else{box(x+22,y+2,8,22,'#15131b');box(x+24,y+4,5,18,'#3a3748')}
}
function meetTable(x,y,w,h,t){
 for(let i=0;i<5;i++){meetChair(x+24+i*80,y-26,'n');meetChair(x+24+i*80,y+h+4,'s')}
 meetChair(x-28,y+h/2-12,'w');meetChair(x+w+2,y+h/2-12,'e');""")
R("""function backupUnit(x,y,t){box(x,y,100,78,'#10181f');box(x+4,y+4,92,70,'#2a3a44');""",
  """function backupUnit(x,y,t){box(x+3,y+78,98,5,'#00000055');box(x,y,100,78,'#10181f');box(x+4,y+4,92,70,'#2a3a44');box(x+4,y+4,92,3,'#4a6a7a');box(x+4,y+4,3,70,'#3a5262');box(x+93,y+4,3,70,'#16242c');""")

# ===================== 13. Controles de toque: comportamento =====================
R("""volUI();
function toTitle(){""",
"""volUI();
// controles de toque: setas seguram a tecla; E e ⏎ disparam o mesmo evento do teclado
if(('ontouchstart' in window)||(matchMedia&&matchMedia('(pointer:coarse)').matches))document.body.classList.add('touch');
document.querySelectorAll('#touch button').forEach(b=>{
 const k=b.dataset.k,hold=k.startsWith('Arrow');
 const down=e=>{e.preventDefault();if(hold)keys[k]=true;else document.dispatchEvent(new KeyboardEvent('keydown',{key:k}))};
 const up=e=>{e.preventDefault();if(hold)keys[k]=false};
 b.addEventListener('pointerdown',down);['pointerup','pointerleave','pointercancel'].forEach(ev=>b.addEventListener(ev,up));b.addEventListener('contextmenu',e=>e.preventDefault());
});
function toTitle(){""")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
