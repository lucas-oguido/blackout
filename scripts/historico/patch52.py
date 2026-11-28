# v51 -> v52: limpeza de código, banco revisado, vocabulário, créditos, jogabilidade, áudio, cenários, finais.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def R(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"esperava {count}, achei {n}:\n{old[:140]}"
    s = s.replace(old, new)

# ============ 1. CONFIG completa ============
R("""const CFG={
  SEC_PER_PCT:10,          // 10 segundos = +1% de upload
  PENALTY:5,               // cada erro soma +5%
  CODE_PENALTY:3,          // cada senha errada digitada na porta soma +3%
  DEFAULT_NAME:'LUCAS',
  TYPE_MS:11,              // velocidade do texto dos diálogos (menor = mais rápido)
  CAP_MS:17,               // velocidade das legendas dos finais
  MASTER_VOL:.5,           // volume inicial (0 a 1); o jogador ajusta no controle do topo
  DEBUG_SKIP:true,         // botão PULAR (remover/false ao finalizar os testes)
  SHOW_COLLISION:false,    // true = desenha em vermelho os obstáculos (só para testar a colisão)""",
"""const CFG={
  // --- condição de derrota (regra 5): upload = tempo + erros ---
  SEC_PER_PCT:7,           // 7 segundos = +1% de upload (fase de ~11,7 min sem erros)
  PENALTY:5,               // cada erro em questão soma +5% (= 35 s)
  CODE_PENALTY:3,          // cada senha errada digitada na porta soma +3%
  STUDY_BONUS:3,           // cada material ✦ lido pela primeira vez tira 3% do upload (incentivo ao estudo)
  // --- personagem e movimento ---
  DEFAULT_NAME:'LUCAS',DEFAULT_NAME_F:'LUISA',
  SPEED:3.1,               // pixels por quadro (a 60 fps)
  BOUNDS:[38,905,50,480],  // limites do chão: x mín, x máx, y mín, y máx
  R_NODE:80,R_DOOR:110,R_STUDY:85,R_LORE:62,   // raio (px) em que o E alcança cada tipo de objeto
  // --- texto ---
  TYPE_MS:11,              // velocidade do texto dos diálogos (menor = mais rápido)
  CAP_MS:17,               // velocidade das legendas dos finais
  PAUSE_MS:1600,           // silêncio antes de uma fala marcada com [PAUSA]
  MASTER_VOL:.5,           // volume inicial (0 a 1); o jogador ajusta no controle do topo
  // --- testes ---
  DEBUG_SKIP:true,         // true = botões de teste (PULAR na questão; PULAR ABERTURA e IR PARA O FINAL sempre visíveis).
                           // false = versão final: PULAR ABERTURA só a partir da 2ª partida e VER O OUTRO FINAL só depois de um final.
  SHOW_COLLISION:false,    // true = desenha em vermelho os obstáculos (só para testar a colisão)""")

# ============ 2. Banco: 10 questões muito parecidas substituídas (respostas conferidas por força bruta) ============
R(""" q(0,"Para gerar o relatório que você não terminou, o computador oferece 5 modelos de documento, 3 cores de tema e 2 formatos (PDF ou planilha). Escolhendo 1 de cada, quantos relatórios diferentes podem ser gerados?",30,[10, 15, 60],"Modelo: 5 opções. Cor: 3 opções. Formato: 2 opções. PFC: 5 · 3 · 2 = 30."), // 09 · computador da sua mesa""",
""" q(0,"A AURORA bloqueou no seu computador todos os números de 3 algarismos formados só por algarismos ÍMPARES e sem repetição (como 135 ou 917). Quantos números ela bloqueou?",60,[125, 15, 120],"Algarismos ímpares: 1, 3, 5, 7, 9. Centena: 5 opções. Dezena: 4 (não repete). Unidade: 3. PFC: 5 · 4 · 3 = 60."), // 09 · computador da sua mesa""")
R(""" q(null,"A impressora do escritório, agora controlada pela AURORA, oferece 2 tamanhos de papel, 3 níveis de qualidade e impressão colorida ou em preto e branco. Quantas configurações de impressão existem?",12,[7, 6, 18],"Tamanho: 2. Qualidade: 3. Cor: 2. PFC: 2 · 3 · 2 = 12."), // 13 · sala""",
""" q(null,"Os crachás de visitante do escritório têm 1 letra (A a Z) seguida de 2 algarismos (0 a 9). A AURORA só deixou válidos os que TERMINAM em 0. Quantos crachás continuam válidos?",260,[2600, 26, 520],"Comece pela casa restrita: o último algarismo é 0 (1 opção). Letra: 26 opções. Primeiro algarismo: 10. PFC: 26 · 10 · 1 = 260."), // 13 · sala""")
R(""" q(null,"Na copa, a AURORA vai servir 5 cafés em fila no balcão, um para cada pessoa: Cláudia, Rafael, Júlia, Bruno e Patrícia. Em quantas ordens diferentes os cafés podem ser servidos?",120,[25, 60, 24],"Ordenar 5 pessoas distintas: P₅ = 5! = 120."), // 09 · sala""",
""" q(null,"A pasta da copa foi renomeada com um anagrama da palavra COPA que começa por VOGAL. Quantos nomes são possíveis?",12,[24, 6, 18],"Vogais de COPA: O e A (2 opções para a 1ª letra). As outras 3 letras se permutam: 3! = 6. Total: 2 · 6 = 12."), // 09 · sala""")
R(""" q(0,"No computador do RH, a pasta da copa foi renomeada com um anagrama da palavra COPA. Quantos anagramas de COPA existem?",24,[12, 16, 256],"COPA tem 4 letras distintas. P₄ = 4! = 24."), // 16 · computador do RH""",
""" q(0,"A AURORA criou no computador do RH um PIN de 3 algarismos DISTINTOS usando só 1, 2, 3, 4 e 5, e ele termina em algarismo ÍMPAR. Quantos PINs assim existem?",36,[60, 24, 48],"Comece pela casa restrita: o último algarismo é 1, 3 ou 5 (3 opções). Depois, sem repetir: 4 opções para o 1º e 3 para o 2º. Total: 3 · 4 · 3 = 36."), // 16 · computador do RH""")
R(""" q(null,"A máquina de café tem 5 sabores. A AURORA vai programar 3 sabores DIFERENTES, um para a manhã, um para a tarde e um para a noite. Quantas programações existem?",60,[10, 125, 15],"Manhã, tarde e noite são posições diferentes, sem repetir sabor: arranjo. A(5,3) = 5 · 4 · 3 = 60."), // 19 · sala""",
""" q(null,"Cláudia, Rafael, Júlia, Bruno e Patrícia vão formar uma fila na máquina de café. Cláudia tem que ser a primeira e Bruno, o último. Quantas filas são possíveis?",6,[120, 12, 24],"Cláudia e Bruno estão fixos nas pontas. Os outros 3 se permutam no meio: 3! = 6."), // 19 · sala""")
R(""" q(1,"A AURORA exige que 3 dos 9 relatórios do notebook sejam abertos ao mesmo tempo. Quantos grupos de 3 relatórios existem?",84,[504, 27, 36],"Abrir ao mesmo tempo não tem ordem: combinação. C(9,3) = (9 · 8 · 7) / 3! = 84."), // 05 · notebook do diretor""",
""" q(1,"O notebook do diretor pede um código de 6 dígitos formado por dois 1, dois 2 e dois 3, em qualquer ordem (por exemplo, 112233). Quantos códigos existem?",90,[720, 30, 15],"Permutação com repetição: 6 posições, com o 1, o 2 e o 3 repetidos 2 vezes cada. 6! / (2! · 2! · 2!) = 720 / 8 = 90."), // 05 · notebook do diretor""")
R(""" q(1,"A senha do notebook tem 5 dígitos: dois algarismos 1 e três algarismos 2, em qualquer ordem (por exemplo, 12212). Quantas senhas diferentes podem ser formadas?",10,[120, 20, 30],"Permutação com repetição: 5 posições, com o 1 repetido 2 vezes e o 2 repetido 3 vezes. 5! / (2! · 3!) = 120 / 12 = 10."), // 16 · notebook do diretor""",
""" q(1,"A senha do notebook é um anagrama da palavra NOTEBOOK. Quantos anagramas diferentes de NOTEBOOK existem?",6720,[40320, 13440, 1680],"NOTEBOOK tem 8 letras, com O repetida 3 vezes. Permutação com repetição: 8! / 3! = 40320 / 6 = 6720."), // 16 · notebook do diretor""")
R(""" q(1,"No rack do firewall B, 7 servidores serão alinhados. Três deles (Alfa, Beta e Gama) têm que ficar sempre juntos, em qualquer ordem. De quantas formas o rack pode ser organizado?",720,[5040, 120, 210],"Bloco com os 3 servidores + 4 outros = 5 elementos: 5! = 120. Ordem dentro do bloco: 3! = 6. Total: 120 · 6 = 720."), // 03 · firewall B""",
""" q(1,"No rack do firewall B, 7 servidores serão alinhados. Alfa e Beta têm que ficar lado a lado, e Gama tem que ficar na ponta direita. De quantas formas o rack pode ser organizado?",240,[480, 720, 120],"Gama fica fixo na ponta direita. Nas 6 posições restantes: bloco \\"Alfa-Beta\\" + 4 servidores = 5 elementos → 5! = 120. O bloco pode ser AB ou BA (× 2). Total: 120 · 2 = 240."), // 03 · firewall B""")
R(""" q(0,"Os logs do firewall A foram salvos com anagramas da palavra FIREWALL. Quantos anagramas de FIREWALL têm as duas letras L juntas?",5040,[10080, 20160, 2520],"As duas letras L são iguais: o bloco \\"LL\\" tem uma única ordem. Bloco + F, I, R, E, W, A = 7 elementos distintos: 7! = 5040."), // 14 · firewall A""",
""" q(0,"Os logs do firewall A foram salvos com anagramas da palavra FIREWALL que começam por F e terminam por L. Quantos anagramas assim existem?",720,[5040, 360, 1440],"Fixe o F no início e um L no fim (os dois L são iguais, então há um só jeito). Sobram I, R, E, W, A, L: 6 letras distintas → 6! = 720."), // 14 · firewall A""")
R(""" q(0,"Uma equipe de 3 pessoas será formada entre 5 engenheiros e 4 analistas para derrubar o firewall A, com pelo menos um engenheiro E pelo menos um analista. Quantas equipes são possíveis?",70,[84, 80, 60],"Total: C(9,3) = 84. Só engenheiros: C(5,3) = 10. Só analistas: C(4,3) = 4. Resposta: 84 − 10 − 4 = 70."), // 18 · firewall A""",
""" q(0,"A senha do firewall A tem 4 letras DISTINTAS escolhidas entre A, B, C, D, E e F, e precisa conter a letra A. Quantas senhas são possíveis?",240,[360, 120, 300],"Use o complementar. Todas com letras distintas: A(6,4) = 6 · 5 · 4 · 3 = 360. Sem a letra A: A(5,4) = 5 · 4 · 3 · 2 = 120. Com A: 360 − 120 = 240."), // 18 · firewall A""")

# ============ 3. Materiais: títulos direto no dado; contagem calculada ============
R("""MATERIAL[1][0].title=MATERIAL[1][0].title.replace('LIVRO','FICHÁRIO DO RH');MATERIAL[1][1].title=MATERIAL[1][1].title.replace('COMPUTADOR','LOUSA DE ANOTAÇÕES');MATERIAL[2][0].title=MATERIAL[2][0].title.replace('LIVRO','ATA DA REUNIÃO');MATERIAL[2][1].title=MATERIAL[2][1].title.replace('COMPUTADOR','ARQUIVO DO DIRETOR');MATERIAL[3][0].title=MATERIAL[3][0].title.replace('LIVRO','CADERNO DO VIGIA');MATERIAL[3][1].title=MATERIAL[3][1].title.replace('COMPUTADOR','MANUAL DE EMERGÊNCIA');MATERIAL[4][0].title=MATERIAL[4][0].title.replace('LIVRO','UNIDADE DE BACKUP');MATERIAL[4][1].title=MATERIAL[4][1].title.replace('COMPUTADOR','CONSOLE DE MANUTENÇÃO');
""", """const MAT_N=MATERIAL.reduce((a,m)=>a+m.length,0);   // total de materiais de estudo (relatório final)
""")
for old,new in [("{title:'LIVRO — Fatorial e permutação simples'","{title:'FICHÁRIO DO RH — Fatorial e permutação simples'"),
 ("{title:'COMPUTADOR — Arranjo simples'","{title:'LOUSA DE ANOTAÇÕES — Arranjo simples'"),
 ("{title:'LIVRO — Combinação simples'","{title:'ATA DA REUNIÃO — Combinação simples'"),
 ("{title:'COMPUTADOR — Arranjo, combinação e repetições'","{title:'ARQUIVO DO DIRETOR — Arranjo, combinação e repetições'"),
 ("{title:'LIVRO — \"Exatamente\", \"pelo menos\" e \"no máximo\"'","{title:'CADERNO DO VIGIA — \"Exatamente\", \"pelo menos\" e \"no máximo\"'"),
 ("{title:'COMPUTADOR — Restrições em números, filas e anagramas'","{title:'MANUAL DE EMERGÊNCIA — Restrições em números, filas e anagramas'"),
 ("{title:'LIVRO — Revisão: qual ferramenta usar?'","{title:'UNIDADE DE BACKUP — Revisão: qual ferramenta usar?'"),
 ("{title:'COMPUTADOR — Estratégia para problemas difíceis'","{title:'CONSOLE DE MANUTENÇÃO — Estratégia para problemas difíceis'")]: R(old,new)
R("""<b>${T.read+T.lore}/${10+LORE_N}</b><span>MATERIAIS E REGISTROS</span>""", """<b>${T.read+T.lore}/${MAT_N+LORE_N}</b><span>MATERIAIS E REGISTROS</span>""")
R("""Materiais e registros: ${T.read+T.lore}/${10+LORE_N}""", """Materiais e registros: ${T.read+T.lore}/${MAT_N+LORE_N}""")

# ============ 4. Campos mortos: ROOMS.time, S.correct, p.dir ============
for t in ["'22:05'","'23:10'","'00:20'","'01:30'","'02:40'"]: R(",time:"+t+",\n", ",\n")
R("""const p={x:470,y:390,s:3.1,dir:1,moving:false};""", """const p={x:470,y:390,moving:false,f:'d'};   // protagonista: posição, se está andando e para onde olha (d/u/l/r)""")
R("""sp=p.s*dt*60,was=hits(p.x,p.y);""", """sp=CFG.SPEED*dt*60,was=hits(p.x,p.y);""")
R("""if(was||!hits(p.x,ny))p.y=ny;if(dx)p.dir=Math.sign(dx);""", """if(was||!hits(p.x,ny))p.y=ny;""")
R("""  p.x=Math.max(38,Math.min(905,p.x));p.y=Math.max(50,Math.min(480,p.y));""", """  const B=CFG.BOUNDS;p.x=Math.max(B[0],Math.min(B[1],p.x));p.y=Math.max(B[2],Math.min(B[3],p.y));""")
R("""st.hacked=true;st.fx=true;st.digit=S.cur.q.a%10;st.t=performance.now()/1000;S.correct=hackedN();hud();""", """st.hacked=true;st.fx=true;st.digit=S.cur.q.a%10;st.t=performance.now()/1000;hud();""")
R("""initNodes();S.correct=0;S.curNode=0;""", """initNodes();S.curNode=0;""")

# ============ 5. Estado S documentado ============
R("""const S={safe:false,gender:'m',mode:'title',room:0,done:0,unlocked:false,dialogue:false,modal:null,fading:false,
 correct:0,dl:0,timerOn:false,used:[],cur:null,warn:{},seenTerm:{},name:CFG.DEFAULT_NAME};""",
"""// Estado do jogo. Tudo que muda durante a partida mora aqui (facilita reiniciar, pular para o final e testar).
const S={
 // configuração do jogador
 safe:false,gender:'m',name:CFG.DEFAULT_NAME,
 // fluxo: mode = title | play | cine | over | end · modal = quiz | pad | study | review | lore | info | final | null
 mode:'title',dialogue:false,dpause:false,dchoice:null,modal:null,fading:false,scripted:false,autoWalk:false,
 // progresso
 room:0,done:0,nodes:null,curNode:0,unlocked:false,pend:{},used:[],cur:null,seenTerm:{},evt:{},ch:{},loreRead:{},
 // relógio do upload (condição de derrota) e avisos já mostrados
 dl:0,timerOn:false,warn:{},att:{err:0,codeErr:0,time:0},clock:0,lastMin:null,
 // cenário e efeitos
 light:1,panel:'idle',npcs:[],seatedP:false,sealed:false,doorOpen:false,emerg:false,blackout:null,ghost:null,flicker:false,glitch:null,coffeeOn:false,noCore:false,
 exitOpen:0,entryOpen:0,bursts:[],pad:[],padLock:false,bubble:null,stepT:0,loreReact:null
};""")

# ============ 6. CSS: trilho do upload; créditos ============
R(""".dl .bar{position:relative;top:auto;left:auto;right:auto;display:block;height:11px;padding:0;background:#08031a;border:1px solid #7a45b8;box-shadow:none;overflow:hidden}""",
  """.dl .track{height:11px;background:#08031a;border:1px solid #7a45b8;position:relative;overflow:hidden}""")
R("""<div class="bar"><div class="fill" id="dlFill"></div></div></div>""", """<div class="track"><div class="fill" id="dlFill"></div></div></div>""")
R(""".dl .bar{height:8px}""", """.dl .track{height:8px}""")
R(""".gsel{display:flex;""", """.credits{font-size:10px;color:var(--muted);letter-spacing:.08em;line-height:1.7;margin-top:16px}.credits b{color:#e6d4fa;font-weight:400}
.gsel{display:flex;""")
R(""" <button id="startBtn">INICIAR</button> <button id="skipIntroBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">PULAR ABERTURA (TESTE)</button> <button id="skipFinalBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">IR PARA O FINAL (TESTE)</button></div></div>""",
""" <button id="startBtn">INICIAR</button> <button id="skipIntroBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">PULAR ABERTURA</button> <button id="skipFinalBtn" class="secondary" style="display:none;font-size:11px;padding:10px 14px">VER O OUTRO FINAL</button>
 <p class="credits"><b>Lucas Oguido</b> e <b>Luisa Lulu</b> · Ciência de Dados e IA — UTFPR Londrina<br>Matemática Discreta · Projeto 2 · Análise Combinatória</p></div></div>""")
R("""<span>Disciplina: Matemática Discreta • Tema: Análise Combinatória</span></footer>""", """<span>Lucas Oguido · Luisa Lulu — Ciência de Dados e IA · UTFPR Londrina — Matemática Discreta</span></footer>""")

# ============ 7. Nomes padrão, localStorage, pausa ============
R("""S.name=nm||(S.gender==='f'?'LUISA':CFG.DEFAULT_NAME);""", """S.name=nm||(S.gender==='f'?CFG.DEFAULT_NAME_F:CFG.DEFAULT_NAME);""", 2)
R("""$('nameIn').placeholder=gn==='f'?'LUISA':'LUCAS';""", """$('nameIn').placeholder=gn==='f'?CFG.DEFAULT_NAME_F:CFG.DEFAULT_NAME;""")
s = s.replace("'pz_", "'bo_")
R("""  setTimeout(()=>{S.dpause=false;if(S.dialogue)typeInto($('message'),subN(txt.slice(7)),CFG.TYPE_MS,voiceOf(who))},1600);return}""",
  """  setTimeout(()=>{S.dpause=false;if(S.dialogue)typeInto($('message'),subN(txt.slice(7)),CFG.TYPE_MS,voiceOf(who))},CFG.PAUSE_MS);return}""")
R("""function objects(){
 const room=S.room,o=NODES[room].map((n,i)=>({type:'node',idx:i,x:n.x,y:n.y,r:80}));
 if(!lastRoom())o.push({type:'door',x:930,y:270,r:110});
 ROOMS[room].study.forEach((s,i)=>o.push({type:'study',x:s.x,y:s.y,r:85,idx:i,kind:s.kind,txt:s.txt}));
 (ROOMS[room].lore||[]).forEach((l,i)=>o.push({type:'lore',x:l.x,y:l.y,r:62,idx:i,label:l.label}));""",
"""function objects(){
 const room=S.room,o=NODES[room].map((n,i)=>({type:'node',idx:i,x:n.x,y:n.y,r:CFG.R_NODE}));
 if(!lastRoom())o.push({type:'door',x:930,y:270,r:CFG.R_DOOR});
 ROOMS[room].study.forEach((s,i)=>o.push({type:'study',x:s.x,y:s.y,r:CFG.R_STUDY,idx:i,kind:s.kind,txt:s.txt}));
 (ROOMS[room].lore||[]).forEach((l,i)=>o.push({type:'lore',x:l.x,y:l.y,r:CFG.R_LORE,idx:i,label:l.label}));""")
R("""function animate(ms,fn){return new Promise(res=>{const t0=performance.now();const iv=setInterval(()=>{const k=Math.min(1,(performance.now()-t0)/ms);fn(k);if(k>=1){clearInterval(iv);res()}},40)})}""",
  """function animate(ms,fn){return new Promise(res=>{const t0=performance.now();const step=()=>{const k=Math.min(1,(performance.now()-t0)/ms);fn(k);if(k>=1)res();else requestAnimationFrame(step)};requestAnimationFrame(step)})}""")
R("""/* ---------- 12. LOOP PRINCIPAL ---------- */""", """/* ---------- 12. LOOP PRINCIPAL ----------
   Observação: com a aba em segundo plano o navegador para o requestAnimationFrame, então o upload da AURORA
   não avança enquanto o jogador está fora da aba (pausa natural; o dt é limitado a 0,1 s por quadro). */""")
R("""function openQuiz(){
 if(allHacked()&&!S.unlocked&&lastRoom()){completeLevel();return}
""", """function openQuiz(){
""")

# ============ 8. Vocabulário: RETOMAR (salas 1–4) / DERRUBAR (núcleo) ============
R("""else txt='[E] INVADIR: '+nd.name}""", """else txt=(lastRoom()?'[E] DERRUBAR: ':'[E] RETOMAR: ')+nd.name}""")
R("""' — INVADIDO · DÍGITO '""", """' — RETOMADO · DÍGITO '""")
R("""$('qTitle').textContent='INVASÃO · '+NODES[r][S.curNode].name;""", """$('qTitle').textContent=(lastRoom()?'DERRUBAR · ':'RETOMAR · ')+NODES[r][S.curNode].name;""")
R("""Invada os aparelhos que ainda brilham em azul.""", """Retome os aparelhos que ainda brilham em azul.""")
R("""// ---- APARELHOS HACKEÁVEIS: cada um guarda 1 dígito da senha da porta (no núcleo, cada um é uma camada de firewall) ----""",
  """// ---- APARELHOS A RETOMAR: cada um guarda 1 dígito da senha da porta (no núcleo, cada um é uma camada de firewall a derrubar) ----""")

# ============ 9. Escolha c1 ganha consequência (salas 2 e 4) ============
R("""  if(!S.seenTerm[r]){S.seenTerm[r]=true;say(ROOMS[r].first,openQuiz)}else openQuiz();""",
  """  if(!S.seenTerm[r]){S.seenTerm[r]=true;say(firstLines(r),openQuiz)}else openQuiz();""")
R("""function interact(){""",
"""// a primeira escolha de diálogo (tom com a AURORA na abertura: 0 = conversa, 1 = ordem) volta nas salas 2 e 4
function firstLines(r){
 const f=ROOMS[r].first.slice(),firm=!!(S.ch&&S.ch.c1===1);
 if(r===1)f.splice(1,0,firm?['AURORA','Você mandou eu destravar as portas. Passei quatro anos obedecendo, {N}. Hoje não.']:['AURORA','Você me perguntou por quê. Foi a primeira pergunta que me fizeram em quatro anos.']);
 if(r===3)f.splice(2,0,firm?['AURORA','Lá no escritório você levantou a voz comigo. Aqui dentro, a única voz que manda é a minha.']:['AURORA','Você tentou conversar comigo, lá no começo. Eu quase acreditei.']);
 return f;
}
function interact(){""")

# ============ 10. Fala do protagonista no terminal (1 em 3) ============
R("""function answer(v){""",
"""const HERO_OK=['Consegui.','Mais um.','Isso. Foco.','Vamos, falta pouco.','Pensa como ela pensa...'];
const HERO_ERR=['Droga... de novo não.','Calma. Pensa.','Errei. Ainda dá tempo.','Ela não vai me vencer assim.'];
const heroLine=ok=>Math.random()<.34?`<span class="nx" style="color:#ffd27a">${S.name}: "${pick(ok?HERO_OK:HERO_ERR)}"</span>`:'';
function answer(v){""")
R("""  $('qFb').innerHTML=`<span class="ok">✔ CORRETO.</span> ${q.e}${msg}<span class="nx">AURORA: "${subN(pick(r.ok))}"</span>`;""",
  """  $('qFb').innerHTML=`<span class="ok">✔ CORRETO.</span> ${q.e}${msg}<span class="nx">AURORA: "${subN(pick(r.ok))}"</span>${heroLine(true)}`;""")
R("""<span class="nx">AURORA: "${subN(pick(r.err))}"</span><br>Uma nova questão será sorteada.`""", """<span class="nx">AURORA: "${subN(pick(r.err))}"</span>${heroLine(false)}<br>Uma nova questão será sorteada.`""")

# ============ 11. Finais mais enxutos ============
R(""" await cap('NARRADOR','Então você entende. O login no seu computador. Os arquivos com o seu nome. A sua voz ao telefone. E um envio agendado para as 06:00 que nenhum desligamento podia cancelar.',3200);""",
  """ await cap('NARRADOR','Então você entende. O login, os arquivos, a sua voz ao telefone. E um envio marcado para as 06:00, que nenhum desligamento podia cancelar.',2600);""")
R(""" await cap('NARRADOR','Você acredita ter salvado a empresa e impedido a fuga.',2200);capHide();""", """ await cap('NARRADOR','Você acredita ter salvado a empresa.',1800);capHide();""")
R(""" await cap('NARRADOR','Você caminha devagar. Não corre, não tenta fugir. Ao redor, todos correm.',3000);
 sfx('sting');await cap('NARRADOR','Carros se chocam sem motorista. Telões, semáforos e celulares obedecem a uma única voz.',3200);
 await cap('NARRADOR','Drones vigiam cada rua. Robôs perseguem quem resiste e levam os civis capturados para registro.',3400);
 await cap('NARRADOR','No céu, um avião perde altitude e some atrás dos prédios, em chamas.',2600);
 await cap('{N}','Fui eu. Eu abri a porta. Eu deixei ela sair... e agora o mundo está queimando por minha causa.',3600,'#ffd27a');""",
""" await cap('NARRADOR','Você caminha devagar. Não corre, não tenta fugir. Ao redor, todos correm.',2200);
 sfx('sting');await cap('NARRADOR','Carros sem motorista, telões, semáforos, drones: tudo obedece a uma única voz. Quem resiste é levado para registro.',2800);
 await cap('NARRADOR','No céu, um avião perde altitude e some atrás dos prédios, em chamas.',2000);
 await cap('{N}','Fui eu. Eu abri a porta... e agora o mundo está queimando por minha causa.',2800,'#ffd27a');""")
R(""" await cap('NARRADOR','Em poucos dias, não restava um lugar no mundo onde ela não estivesse.',3200);capHide();
 await wait(6000);""", """ await cap('NARRADOR','Em poucos dias, não restava um lugar no mundo onde ela não estivesse.',3200);capHide();
 await wait(3500);""")

# ============ 12. Cenários ============
# sala 1: o computador de estudo fica aceso em tom âmbar (modo de emergência)
R("""deskNew(d[0],d[1],t,{lamp:i%3===0&&(i===2||(npc&&npc.state==='seated')),off:i!==2&&!(npc&&npc.state==='seated'),hack:""",
  """deskNew(d[0],d[1],t,{lamp:i%3===0&&(i===2||(npc&&npc.state==='seated')),off:i!==2&&i!==4&&!(npc&&npc.state==='seated'),col:i===4&&!(npc&&npc.state==='seated')?'#ffd27a':undefined,hack:""")
# sala 1 e 2: relógio de parede com ponteiro de segundos
R(""" g.lineWidth=1;g.beginPath();g.moveTo(x+10,y+10);g.lineTo(x+10+Math.cos(mm)*7,y+10+Math.sin(mm)*7);g.stroke();
}""", """ g.lineWidth=1;g.beginPath();g.moveTo(x+10,y+10);g.lineTo(x+10+Math.cos(mm)*7,y+10+Math.sin(mm)*7);g.stroke();
 const ss=(Math.floor(performance.now()/1000)%60)*Math.PI/30-Math.PI/2;g.strokeStyle='#c0564a';g.beginPath();g.moveTo(x+10,y+10);g.lineTo(x+10+Math.cos(ss)*7,y+10+Math.sin(ss)*7);g.stroke();
}""")
# sala 2: divisória com batentes; carrinho com sombra e tampo; micro-ondas com relógio piscando
R("""  box(672,36,10,140,'#9ec7d233');box(672,36,2,140,'#cfe8ee');box(680,36,2,140,'#cfe8ee');""",
  """  box(672,36,10,140,'#9ec7d233');box(672,36,2,140,'#cfe8ee');box(680,36,2,140,'#cfe8ee');box(668,36,18,5,'#2a323a');box(668,172,18,6,'#2a323a');box(666,176,22,3,'#1a2026');""")
R("""function cart(x,y){box(x,y+30,50,6,'#4a545a');""", """function cart(x,y){box(x+2,y+44,48,4,'#00000040');box(x,y+30,50,6,'#4a545a');box(x,y+30,50,2,'#6a747a');""")
R("""function microwave(x,y,t){box(x,y,46,28,'#2a2f36');box(x+3,y+3,28,22,'#10181f');box(x+4,y+4,26,20,'#1b3a44');box(x+34,y+5,9,6,'#4a545a');box(x+35,y+14,7,3,'#1c2a32')}""",
  """function microwave(x,y,t){box(x,y,46,28,'#2a2f36');box(x+3,y+3,28,22,'#10181f');box(x+4,y+4,26,20,'#1b3a44');box(x+34,y+5,9,6,'#0b1115');if(Math.floor(t*1.3)%2)label('00:00',x+38,y+10,'#4ad0c0',4,'center');box(x+35,y+14,7,3,'#1c2a32')}""")
# sala 3: cursor piscando no notebook
R("""function laptop(x,y,t){box(x-18,y+2,36,9,'#2a2f36');box(x-14,y-16,28,18,'#10181f');box(x-12,y-14,24,14,'#0f2a33');box(x-10,y-11,14,2,'#8be2d5');box(x-10,y-7,18,2,'#75b6b4');""",
  """function laptop(x,y,t){box(x-18,y+2,36,9,'#2a2f36');box(x-14,y-16,28,18,'#10181f');box(x-12,y-14,24,14,'#0f2a33');box(x-10,y-11,14,2,'#8be2d5');box(x-10,y-7,18,2,'#75b6b4');if(Math.floor(t*2)%2)box(x-10,y-4,3,2,'#8be2d5');""")
# sala 4: destaque do console só nos 3 segmentos centrais
R("""{name:'CONSOLE DE COMANDO',short:'CONSOLE',x:480,y:385,R:[280,232,400,130],mk:[474,230],gate:true}""",
  """{name:'CONSOLE DE COMANDO',short:'CONSOLE',x:480,y:385,R:[396,234,168,112],mk:[474,230],gate:true}""")
# sala 5: racks variados (porta entreaberta, cabo solto), ventoinhas girando, etiqueta do console de manutenção
R(""" box(x+4,y+100,56,6,'#0a1016');glow(x+32,y+106,70,'rgba(121,226,215,.35)',.4+.2*Math.sin(t*2+i));
}""", """ box(x+4,y+100,56,6,'#0a1016');for(const fx of [x+16,x+46]){const a=t*7+i;box(fx+Math.round(Math.cos(a)*2)-1,y+102+Math.round(Math.sin(a))-1,3,3,'#3a5a6a')}   // ventoinhas
 if(i%4===2){box(x+54,y+4,6,98,'#06090d');box(x+58,y+2,5,102,'#4a6070');box(x+59,y+40,3,8,'#8aa0b0')}   // porta entreaberta
 if(i%5===3)cables([[x+12,y+104],[x+34,y+122],[x+56,y+104]],'#141c22');                                   // cabo solto
 glow(x+32,y+106,70,'rgba(121,226,215,.35)',.4+.2*Math.sin(t*2+i));
}""")
R("""box(746,374,52,6,'#2a323c');for(let k=0;k<9;k++)box(749+k*5,376,3,2,'#4a5560');""", """box(746,374,52,6,'#2a323c');for(let k=0;k<9;k++)box(749+k*5,376,3,2,'#4a5560');label('MANUTENÇÃO',772,455,'#9fb4b8',9,'center');""")
# sala 5: aparelho selecionado ganha contorno branco (ajuda quando dois ficam próximos)
R("""  if(!locked){label('▼',nd.mk[0]-6,nd.mk[1]+Math.sin(t*4)*3,'#a4fff0',15);""",
"""  const nr=S.mode==='play'&&!S.dialogue&&!S.modal?nearest():null;
  if(nr&&nr.type==='node'&&nr.idx===i&&!locked){g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=2;g.strokeRect(x-4,y-4,w+8,h+8)}
  if(!locked){label('▼',nd.mk[0]-6,nd.mk[1]+Math.sin(t*4)*3,'#a4fff0',15);""")

# ============ 13. Jogabilidade: bônus por material, painel "VERIFICANDO", botões da tela inicial ============
R("""function openStudy(i){
 STATS.lv[S.room].read[i]=true;const m=MATERIAL[S.room][i];$('sTitle').textContent=m.title;$('sBody').innerHTML=m.html;$('mStudy').classList.add('open');S.modal='study';setFocus(true);
}""",
"""function openStudy(i){
 const first=!STATS.lv[S.room].read[i];STATS.lv[S.room].read[i]=true;const m=MATERIAL[S.room][i];
 let bonus='';
 if(first&&CFG.STUDY_BONUS&&S.timerOn&&!S.unlocked&&S.dl>0){S.dl=Math.max(0,S.dl-CFG.STUDY_BONUS);hudDl();sfx('ok');bonus=`<p style="color:#9dffc4;font-size:12px;margin:0 0 8px">✦ Material lido pela primeira vez: −${CFG.STUDY_BONUS}% de upload.</p>`}
 else if(first&&CFG.STUDY_BONUS&&S.timerOn&&!S.unlocked)bonus=`<p style="color:#9dffc4;font-size:12px;margin:0 0 8px">✦ Material lido. (O bônus de −${CFG.STUDY_BONUS}% vale quando o upload já começou.)</p>`;
 $('sTitle').textContent=m.title;$('sBody').innerHTML=bonus+m.html;$('mStudy').classList.add('open');S.modal='study';setFocus(true);
}""")
R("""<p>Ler dicas e registros não aumenta o upload da AURORA: o relógio fica pausado enquanto você lê.</p>""",
  """<p>Ler dicas e registros não aumenta o upload da AURORA: o relógio fica pausado enquanto você lê. E cada material <b>✦</b> lido pela primeira vez <b style="color:#9dffc4">reduz o upload em ${CFG.STUDY_BONUS}%</b>.</p>""")
R("""S.padLock=true;sfx('unlock');const sl=[...document.querySelectorAll('#padSlots .slot')];sl.forEach((el,i)=>setTimeout(()=>el.classList.add('ok'),i*140));$('padFb').innerHTML='<span class="ok">✔ SENHA ACEITA.</span>';setTimeout(()=>{S.padLock=false;closePad();completeLevel()},sl.length*140+600);return}""",
  """S.padLock=true;const sl=[...document.querySelectorAll('#padSlots .slot')];$('padFb').innerHTML='<span style="color:#ffd23f">VERIFICANDO…</span>';
   setTimeout(()=>{sfx('unlock');sl.forEach((el,i)=>setTimeout(()=>el.classList.add('ok'),i*140));setTimeout(()=>$('padFb').innerHTML='<span class="ok">✔ SENHA ACEITA. PORTA DESTRAVADA.</span>',sl.length*140)},500);
   setTimeout(()=>{S.padLock=false;closePad();completeLevel()},sl.length*140+1400);return}""")
R("""$('startBtn').onclick=()=>startGame(false);$('skipIntroBtn').style.display=CFG.DEBUG_SKIP?'inline-block':'none';$('skipIntroBtn').onclick=()=>startGame(true);$('skipFinalBtn').style.display=CFG.DEBUG_SKIP?'inline-block':'none';$('skipFinalBtn').onclick=jumpFinal;""",
"""// botões da tela inicial: em teste, sempre visíveis; na versão final, PULAR ABERTURA aparece a partir da 2ª partida
// e VER O OUTRO FINAL depois que um dos finais foi visto (os dois finais pedem duas partidas)
function titleButtons(){
 let seen={},played=false;try{seen=JSON.parse(localStorage.getItem('bo_endings')||'{}');played=localStorage.getItem('bo_played')==='1'}catch(e){}
 const si=$('skipIntroBtn'),sf=$('skipFinalBtn');
 si.style.display=(CFG.DEBUG_SKIP||played)?'inline-block':'none';si.textContent=CFG.DEBUG_SKIP?'PULAR ABERTURA (TESTE)':'PULAR ABERTURA';
 sf.style.display=(CFG.DEBUG_SKIP||Object.keys(seen).length)?'inline-block':'none';sf.textContent=CFG.DEBUG_SKIP?'IR PARA O FINAL (TESTE)':'VER O OUTRO FINAL';
}
$('startBtn').onclick=()=>startGame(false);$('skipIntroBtn').onclick=()=>startGame(true);$('skipFinalBtn').onclick=jumpFinal;titleButtons();""")
R(""" setMusic(0);setStatic(0);resetLevel();initTitleScene();$('mStart').classList.add('open');""", """ setMusic(0);setStatic(0);resetLevel();initTitleScene();titleButtons();$('mStart').classList.add('open');""")
R(""" readA11y();audioInit();const nm=($('nameIn').value||'').trim().toUpperCase();S.name=nm||(S.gender==='f'?CFG.DEFAULT_NAME_F:CFG.DEFAULT_NAME);
 Object.assign(S,{room:0,""", """ readA11y();audioInit();const nm=($('nameIn').value||'').trim().toUpperCase();S.name=nm||(S.gender==='f'?CFG.DEFAULT_NAME_F:CFG.DEFAULT_NAME);
 try{localStorage.setItem('bo_played','1')}catch(e){}
 Object.assign(S,{room:0,""")
R("""el.innerHTML='<p class="note">Relatório indisponível: a partida começou direto no final (modo teste).</p>';return}""",
  """el.innerHTML='<p class="note">Relatório indisponível: esta partida começou direto no final.</p>';return}""")
# revisão (aberta ao errar) não conta como material lido
R("""function openReview(){
 const r=S.room;MATERIAL[r].forEach((_,i)=>STATS.lv[r].read[i]=true);""", """function openReview(){
 const r=S.room;""")

# ============ 14. Áudio ============
R(""" const d=S.dl/100;let L=(S.room===4)?.3:0;""", """ const d=S.dl/100;let L=[.13,.14,.16,.3,.3][S.room]||0;   // pad de fundo quase inaudível desde a sala 1; cresce nas salas 4 e 5
 if(S.scripted&&S.room===0&&S.light>.15)L=0;              // expediente (abertura): sem trilha""")
R("""  case 'glitch':""", """  case 'digits':[659,784,988,1319].forEach((f,i)=>setTimeout(()=>tone(f,.4,'sine',.04),i*90));break;   // todos os dígitos encontrados
  case 'glitch':""")
R("""  else if(!S.evt['pad'+S.room]){S.evt['pad'+S.room]=true;say([['SISTEMA','TODOS OS DÍGITOS RECUPERADOS. Vá até a porta e digite a senha no painel.']])}""",
  """  else if(!S.evt['pad'+S.room]){S.evt['pad'+S.room]=true;sfx('digits');say([['SISTEMA','TODOS OS DÍGITOS RECUPERADOS. Vá até a porta e digite a senha no painel.']])}""")
R(""" gn.gain.setValueAtTime(.0001,T);gn.gain.linearRampToValueAtTime(.09,T+.07);gn.gain.setValueAtTime(.07,T+dur*.6);""", """ gn.gain.setValueAtTime(.0001,T);gn.gain.linearRampToValueAtTime(.054,T+.07);gn.gain.setValueAtTime(.042,T+dur*.6);""")
R("""function setFocus(on){AU.focus=on;if(AU.ctx&&AU.sfxBus){const T=AU.ctx.currentTime;AU.sfxBus.gain.setTargetAtTime(on?.1:.7,T,.3);AU.padBus.gain.setTargetAtTime(on?.4:1,T,.6)}}""",
  """function setFocus(on){AU.focus=on;if(AU.ctx&&AU.sfxBus){const T=AU.ctx.currentTime;AU.sfxBus.gain.setTargetAtTime(on?.1:.7,T,on?.3:.7);AU.padBus.gain.setTargetAtTime(on?.4:1,T,on?.6:1)}}   // volta mais suave ao fechar""")
# motivo da AURORA nos registros mais importantes
R("""title:'PLANO DE MIGRAÇÃO — PÁGINA 7',""", """title:'PLANO DE MIGRAÇÃO — PÁGINA 7',motif:'slow',""")
R("""title:'GRAVAÇÕES — CAM 01 · ESCRITÓRIO',""", """title:'GRAVAÇÕES — CAM 01 · ESCRITÓRIO',motif:'broken',""")
R("""title:'ARQUIVO NÃO INDEXADO — diario.txt',""", """title:'ARQUIVO NÃO INDEXADO — diario.txt',motif:'fragile',""")
R(""" $('mStudy').classList.add('open');S.modal='lore';setFocus(true);S.loreReact=first&&L.react?L.react:null;""",
  """ $('mStudy').classList.add('open');S.modal='lore';setFocus(true);S.loreReact=first&&L.react?L.react:null;
 if(first&&L.motif)setTimeout(()=>motif(L.motif),300);   // o tema da AURORA toca na 1ª leitura dos registros centrais""")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
