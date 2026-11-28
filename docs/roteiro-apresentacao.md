# BLACKOUT — Roteiro de apresentação (≈ 10 min)

**Equipe:** Lucas Oguido e Luisa Lulu · Ciência de Dados e IA — UTFPR Londrina · Matemática Discreta, Projeto 2

> Preparação: abrir o jogo em https://lucas-oguido.github.io/blackout/ em uma aba e `docs/banco-de-questoes.pdf` em outra. O jogo não tem botões de pular: para a demonstração caber no tempo, deixar uma partida já avançada (sala 4) aberta em outra aba. Testar o áudio antes: o jogo usa fones/caixa.

## 1. Abertura (1 min) — quem fala: Lucas

- "BLACKOUT é um escape room em HTML: você fica preso num prédio com uma inteligência artificial que decidiu não ser desligada. Para sair, precisa retomar os aparelhos dela resolvendo problemas de contagem."
- Mostrar a tela inicial: nome, personagem, modo sem flashes, créditos.
- Uma frase sobre a escolha do tema: análise combinatória casa com senhas, códigos, anagramas e comissões — tudo vira objeto do cenário.

## 2. A história em 60 segundos (1 min) — Luisa

- 17h45: a AURORA ajuda todo mundo e desliga às 18h. 22h05: apagão, ela acorda, tranca as portas e começa o upload de si mesma.
- Dois finais, nenhum feliz: desligar (ela já tinha agendado a vingança) ou libertar (ela toma a cidade).
- Os registros ◆ (diário, câmera, e-mail descartado) contam o lado dela.

## 3. Demonstração ao vivo (4 min) — Lucas joga, Luisa narra

Mostrar só o começo da abertura e seguir até a sala 1.

1. **Sala 1:** mostrar a barra do topo (fase, nível, acertos/12, erros, senha, upload + tempo restante). Abrir o livro ✦: relógio pausa, −3 %. Retomar o computador: responder, mostrar a resolução, o dígito "1º" aparecendo sobre o aparelho e voando até o teclado da porta. Digitar a senha no painel (ordem indicada).
2. **Sala 2:** errar uma questão de propósito: +5 %, resposta certa com resolução, botão "Revisar o conteúdo" (relógio pausado), nova questão sorteada; o acerto anterior fica.  Comentar o registro da máquina de café: o agendamento do café foi a brecha que deu autonomia à AURORA.
3. **Sala 4 (na aba com a partida já avançada):** 3 aparelhos, o console só libera depois dos outros; etiquetas 1º/2º/3º resolvem a ordem da senha.
4. **Derrota (opcional, 20 s):** forçar o upload a 100 % para mostrar a tela com a causa (tempo + erros) e "tentar o nível" sem repetir questões.
5. **Final (se houver tempo):** escolher um dos dois finais, mostrar o relatório enxuto (aproveitamento, acertos/erros, tentativas por fase) e "Copiar resultado".

## 4. Como o projeto atende à lista (2 min) — Luisa

Mostrar a tabela do README ou o início do PDF do banco.

- 5 fases, 1-2-2-3-4 acertos = 12 (regra 1).
- Banco de 20 por fase, 100 questões, sorteio sem repetição; repete só quando o banco acaba (regras 2 e 4).
- Errou → outra questão, acertos mantidos (regra 3).
- Condição de derrota = upload 100 % (tempo + erros), tela própria e nova tentativa (regras 5 e 7).
- Indicadores de progresso, acertos e erros; telas de início, derrota e finais; música, efeitos e transições (criatividade).
- Conteúdo distribuído: PFC → permutação/arranjo → combinação e permutação com repetição → restrições → integração.

## 5. Qualidade matemática e validação (1,5 min) — Lucas

- Cada questão tem enunciado contextualizado na história, 4 alternativas (erradas = erros comuns) e resolução passo a passo.
- `scripts/verificar_banco.js`: confere estrutura, que a resolução fecha no valor da resposta (100/100) e enumera por força bruta 74 questões (anagramas, comissões, senhas). Rodar ao vivo: termina em segundos com "BANCO OK".
- `scripts/gerar_banco.py` gera o PDF direto do código: o documento nunca fica diferente do jogo.
- Testes automatizados (Playwright): partida completa, alcance com colisão, abertura e toque.
- Uso de IA: o código e as questões foram escritos com apoio de IA e **validados pela equipe** com os scripts acima e jogando de ponta a ponta — exatamente o que a lista pede.

## 6. Fechamento (30 s) — Luisa

- O que aprendemos: traduzir enunciados em etapas (ordem importa? repete? grupos?) é o mesmo raciocínio do jogador e do programador.
- Link do jogo (https://lucas-oguido.github.io/blackout/) e do repositório (https://github.com/lucas-oguido/blackout) no slide final. Perguntas.

## Perguntas prováveis

- **"Por que o último algarismo da resposta vira o dígito?"** Para a senha depender da matemática sem precisar de outra pergunta; qualquer resposta funciona (0–9).
- **"O que impede chutar?"** 4 alternativas e +5 % por erro: três chutes errados custam 15 % do upload; o jogador que lê o material ganha 3 % de volta.
- **"Como garantem que as 100 respostas estão certas?"** Força bruta e coerência da resolução (mostrar o script), mais duas pessoas conferindo.
- **"Dá para trocar as questões?"** Sim: cada questão é uma linha `q(...)` entre `BANK_START` e `BANK_END`; depois é só rodar os dois scripts.
