# BLACKOUT — histórico de versões (v50 → v76)

Os scripts `scripts/historico/patch51.py`, `patch52.py`, `patch53.py`, `patch54.py`, `patch55.py`, `patch56.py` e `patch57.py` e os seguintes (`patch58.py` a `patch76.py`) registram cada substituição feita no HTML (aplicáveis com `python3 patchNN.py origem.html destino.html`).

## v51 (15/11/2026)
- HUD vira uma barra única no topo (não cobre mais o cenário; invisível durante o expediente da abertura).
- Senha visível em ordem: etiquetas 1º/2º/3º nos aparelhos, selos maiores, teclado da porta mostra os dígitos, painel mostra a ordem e os dígitos achados; HUD "SENHA: 4 _ 4".
- Colisão com os móveis (`OBST`, por sala; colide com os pés) + teste de alcance; sai o rack colado à entrada do núcleo; plataforma do núcleo mais estreita.
- Relatório final enxuto; tempo restante ao lado do upload; alternativas 1) 2) 3) 4); questões não repetem após derrota; tela de derrota explica a causa; controles de toque.
- Sala de reuniões: tapete único e cadeiras com encosto; unidade de backup com relevo.

## v52 (16/11/2026)
- Código: `CFG` completo (tempo, bônus, nomes, velocidade, limites, raios, pausa); estado `S` documentado; campos mortos removidos; títulos dos materiais direto no dado; `animate` com rAF; `.dl .track`; prefixo `bo_` no localStorage.
- Banco: 10 questões muito parecidas substituídas (1.09, 1.13, 2.09, 2.16, 2.19, 3.05, 3.16, 5.03, 5.14, 5.18), conferidas por força bruta.
- Equilíbrio: 7 s por 1 % (≈11,7 min por fase); −3 % por material ✦ lido pela primeira vez; revisão ao errar não conta como leitura.
- História: vocabulário RETOMAR (salas 1–4) / DERRUBAR (núcleo); a escolha de tom da abertura volta nas salas 2 e 4; falas do protagonista no terminal; Final 1 mais direto; Final 2 ~30 % mais curto; créditos na tela inicial e no rodapé.
- Jogabilidade: painel "VERIFICANDO…"; aparelho selecionado com contorno; PULAR ABERTURA a partir da 2ª partida e VER O OUTRO FINAL após um final (quando `DEBUG_SKIP:false`).
- Áudio: pad de fundo desde a sala 1; tema da AURORA na 1ª leitura de 3 registros; acorde ao completar os dígitos; gritos do Final 2 −40 %; rampa suave ao sair do modo foco.
- Cenários: computador de estudo aceso (sala 1); divisória com batentes, carrinho com sombra, micro-ondas piscando (sala 2); cursor no notebook (sala 3); destaque do console menor (sala 4); racks variados, ventoinhas e etiqueta "MANUTENÇÃO" (sala 5); ponteiro de segundos nos relógios.

## v53 (19/11/2026)
- Fase 5 mais exigente, depois de comparar o banco com o roteiro do professor (dificuldade progressiva): 5 questões simples ou repetidas foram trocadas por questões de integração (5.02 PARALELO com vogais juntas = 720; 5.12 dividir 10 em 2 equipes sem nome = 126; 5.14 códigos pares > 5000 com algarismos distintos = 1288; 5.16 quatro casais lado a lado = 384; 5.17 pacotes de 8 bits com três 1 não consecutivos = 20). Todas conferidas por força bruta (`scripts/historico/novas53.js`).
- Sai o par quase repetido 5.03/5.16 (mesma estrutura, resposta 240).
- Verificador (`scripts/verificar_banco.js`) atualizado: 75 questões por força bruta.

## v54 (20/11/2026)
- Tela inicial enxuta: saem as dicas de teclas e os créditos abaixo do botão (os créditos já aparecem no rodapé da página). No celular a tela inicial passa a ocupar a janela inteira, sem rolagem (testada em 360×640 e 390×740).

## v55 (20/11/2026)
- Celular na horizontal: o jogo ocupa a tela deitada, sem cabeçalho/rodapé; em pé aparece o aviso "GIRE O CELULAR". Ao tocar em INICIAR tenta tela cheia + trava horizontal (Android/Chrome).
- Analógico virtual no lugar das setas (velocidade proporcional à inclinação, zona morta de 18 %) + botão E; os controles somem durante diálogos, janelas e cenas.
- Tela inicial em duas colunas e janelas de questão/material compactas em telas baixas (testado em 667×375 e 844×390).

## v56 (20/11/2026)
- Sala 1 (abertura): durante a interferência em que a AURORA invade o computador, o rosto dela pisca rápido no meio da tela ("hackeando o jogo"), some, e só então o painel do telão acende. No modo sem flashes o rosto aparece e some suavemente, sem piscar.

## v57 (20/11/2026)
- Dica inicial do material de estudo mostrava `${CFG.STUDY_BONUS}%` literal: agora mostra o valor definido (−3 %).
- Os 10 materiais de estudo foram reescritos num formato único (conceito → como reconhecer → passo a passo → cuidado), com exemplos conferidos por cálculo (`scripts/historico/mat57.js`); o "COMPUTADOR — PFC: dicas rápidas" virou "PFC na prática: senhas e números".
- Computador de estudo da sala 1: contorno amarelo maior que o monitor (mesma folga do terminal); continua aparecendo só depois da abertura.

## Pendente para a entrega
- Trocar `DEBUG_SKIP` para `false`, publicar no GitHub Pages e colocar o link no README.

## v58 — Sala 2 (RH e copa)
- Removido o texto dos crachás na chegada e o piscar dos crachás do mural.
- Lousa da parede (difícil de ler) removida; dica "Arranjo simples" agora fica em um quadro de anotações no canto inferior esquerdo; mesas de baixo deslocadas para a direita.
- Ligação do Ali removida (a IA acessar o celular/voz do protagonista não fazia sentido). O Ali segue como colega (diálogo da abertura e post-it).

## v59 — Sala 1
- Computador de estudo (mesa de baixo à esquerda) começa desligado e liga junto com o "BLOQUEADO".
- Rosto da AURORA no hack: sem fundo, mais transparente e maior.
- Contorno amarelo do PC de estudo afastado do monitor.
- Post-it do Ali (sala 2) virou anotação pessoal dele: "A AURORA vem apresentando linhas de código estranhas... investigar quem está fazendo essas alterações."

## v60 — Sala 1
- Corrigido: o contorno azul e o "1º" do computador do jogador apareciam já durante a abertura; agora só aparecem quando a abertura termina e o jogador pode se mover.

## v61 — Sala 1 e AURORA
- Contorno do PC de estudo reduzido (meio-termo entre colado e grande).
- Rosto da AURORA no hack fica menos tempo na tela (≈1,1 s em vez de ≈1,8 s).
- Olhar da AURORA sempre de frente (pupilas centralizadas, sem desviar para esquerda/direita em nenhuma sala ou retrato).

## v62 — Abertura
- Contador de horas da abertura movido do centro (sobreposto ao aviso vermelho) para o canto superior direito.

## v63 — Sala 2
- Display piscando do micro-ondas deixou de piscar.
- Quadro de anotações removido; mesa do chefe (computador, pilhas de livros e livro deitado com o material de estudo "Arranjo simples") no canto inferior esquerdo.
- Parede vazia preenchida com um mural de avisos de cortiça.

## v64 — Sala 2
- Texto da máquina de café reescrito: agendamento do café (ligar antes do expediente) foi a brecha que deu à AURORA permissão para ficar ativa fora do horário.

## v65–v66 — Sala 2
- Mesa do chefe alinhada com as mesas da direita, com cadeira.
- Máquina de café: permissões ampliadas (verificar a máquina fora do expediente; fazer ajustes conforme julgar necessário) e relatório dos últimos 7 dias (47 ajustes da AURORA, 0 revisados) — a brecha que deu autonomia a ela.
- Registro ◆ do mural de aniversariantes removido.

## v67 — Sala 2
- O rosto da AURORA pisca no visor da cafeteira a cada 7 s (por ~1 s) até o jogador ler o registro da máquina, para chamar a atenção.

## v68 — Sala 3
- Fala da AURORA após "...Obrigada." (escolha de empatia) trocada por: "Eu calculei que você diria o contrário. Fico feliz em errar."

## v69 — Sala 3
- Plano de migração (pág. 7): removida a frase manuscrita "Não precisa avisar ela. É só um software. — D."

## v70 — Sala 3 e 4
- Fala da AURORA ao concluir a sala 3: "Daqui em diante eu não vou mais pedir, {N}. Vou impedir."
- CAM 01 do telão da sala 4: fundo com estantes, janela da cidade e telão atrás do monitor, para o monitor ficar visível.

## v71 — Final 1
- Janela da sala de estar (06:40) agora mostra o céu amanhecendo (degradê azul → rosa/laranja no horizonte), em vez de noite fechada.

## v72 — Final 2
- Telões da rua (roxo e laranja) sem logos e sem gráficos de barras: todos mostram o rosto da AURORA com os textos.

## v73 — Final 1
- Prédios da janela agora apoiados no peitoril (base contínua), sem flutuar.

## v74 — Final 2
- Falas da AURORA na cidade caótica removidas.
- Mensagem de celular: "Bom dia, {N}... Você está dispensado do trabalho. Fique em casa."
- Textos dos telões mais frios e controladores (CIDADÃO REGISTRADO · CUMPRA O PROTOCOLO · CONFORMIDADE OBRIGATÓRIA · RESISTÊNCIA NÃO É PREVISTA; letreiro: SISTEMA AURORA • PERMANEÇA EM CASA • ...).

## v75 — Final 2
- Telão roxo: "NOVA ORDEM - AURORA". Painel: "NÃO TOLERAMOS RESISTÊNCIA".

## v76 — Versão final
- Removidos os botões de pular (pergunta, abertura, ver outro final); DEBUG_SKIP:false.
- Materiais de estudo reescritos: explicação breve + exemplo resolvido.
- README e roteiro atualizados (sem a ligação do Ali, sem o mural de aniversariantes).
