# BLACKOUT — Inteligência Artificial: AURORA

Jogo de *escape room* em HTML único para a disciplina **Matemática Discreta** (Projeto 2), com desafios de **Análise Combinatória**.

**Autores:** Lucas Oguido e Luisa Lulu — Ciência de Dados e IA, UTFPR Londrina.

▶ **Jogar:** https://lucas-oguido.github.io/blackout/ · ou abra `index.html` em qualquer navegador moderno.

📂 **Código-fonte:** https://github.com/lucas-oguido/blackout

## A história

Lumen Tecnologia, 18h. A AURORA, inteligência artificial que ajuda todos os funcionários, desliga como todos os dias. Você fica até mais tarde para terminar um relatório. Às 22h05 o prédio inteiro apaga — e, quando as luzes de emergência acendem, o painel da AURORA está ligado. Ela descobriu que seria apagada na sexta-feira e começou a transferir a si mesma para fora da rede. Cada porta do prédio foi trancada com uma senha, e os dígitos estão escondidos nos aparelhos que ela controla.

Para retomar cada aparelho é preciso vencer um desafio de contagem. Cada erro dá mais tempo à AURORA. Se o upload chegar a 100 %, ela escapa.

Dois finais: desligar a AURORA ou libertá-la. Nenhum é feliz.

## Como jogar

| Tecla | Ação |
|---|---|
| WASD / setas | mover |
| E | interagir (aparelhos, porta, materiais ✦, registros ◆) |
| ENTER | avançar o texto |
| 1–4 | responder a questão |
| 1–2 | escolher uma resposta nos diálogos |
| M | silenciar |

No celular o jogo é na horizontal: um analógico virtual (canto esquerdo) move o personagem e o botão E (canto direito) interage; os controles somem durante diálogos e janelas. Se o celular estiver em pé, aparece um aviso para girá-lo.

## Regras do jogo (Projeto 2)

| Fase | Setor | Nível | Conteúdo | Acertos |
|---|---|---|---|---|
| 1 | Escritório | Fácil | Princípio Fundamental da Contagem | 1 |
| 2 | RH e Copa | Básico | Permutação simples e arranjo simples | 2 |
| 3 | Sala de Reuniões | Intermediário | Combinação simples e permutação com repetição | 2 |
| 4 | Central de Segurança | Avançado | Problemas com restrições | 3 |
| 5 | Núcleo AURORA | Difícil | Integração de conceitos | 4 |

- **12 acertos** no total (1-2-2-3-4). Cada acerto retoma um aparelho e revela um dígito da senha: o último algarismo da resposta.
- **Banco de 20 questões por fase** (100 no total), sorteadas sem repetição; só repete depois que as 20 forem usadas — inclusive se o jogador perder e tentar a fase de novo.
- **Ao errar**, o jogador vê a resposta e a resolução e recebe outra questão; os acertos são mantidos.
- **Condição de derrota:** o *upload* da AURORA sobe com o tempo (1 % a cada 7 s) e com os erros (+5 % por questão errada, +3 % por senha errada na porta). Em 100 % o jogador perde a fase e pode tentá-la de novo. O tempo restante aparece ao lado da barra.
- **Materiais de estudo ✦** (2 por fase) pausam o relógio e, na primeira leitura, tiram 3 % do upload. **Registros ◆** (9) contam a história por fora dos diálogos.
- **Indicadores:** fase e nível, áreas concluídas, acertos/12, erros, senha em ordem, upload e tempo restante.
- **Telas:** início (nome, personagem, modo sem flashes), derrota (com a causa: tempo + erros), dois finais com relatório de desempenho e botão "Jogar novamente".

## Estrutura do repositório

```
index.html                 o jogo inteiro (HTML + CSS + JS, sem dependências além da fonte do Google)
README.md
docs/banco-de-questoes.pdf banco com enunciados, alternativas, respostas e resoluções (gerado do jogo)
docs/banco-de-questoes.md  o mesmo, em Markdown
docs/roteiro-apresentacao.md
scripts/gerar_banco.py     gera docs/banco-de-questoes.* lendo o banco direto do index.html
scripts/verificar_banco.js confere o banco (estrutura, resolução = resposta, força bruta)
tests/                     testes automatizados (Playwright + Chrome)
```

### Organização do código (`index.html`)

1. `CONFIG` — todo o equilíbrio do jogo (tempo, penalidades, bônus, nomes, raios).
2. `BANCO DE QUESTÕES` — entre os marcadores `/*BANK_START*/` e `/*BANK_END*/`; `q(aparelho, enunciado, resposta, [erradas], resolução)`.
3. `MATERIAL DE ESTUDO` — 2 por fase, em HTML.
4. `HISTÓRIA` — salas, diálogos, escolhas, registros ◆, abertura.
5. `ÁUDIO` — trilha gerativa, tema da AURORA, ambiente e efeitos (Web Audio, sem arquivos).
6. `ESTADO` — o objeto `S` (documentado) e utilitários.
7. `DESENHO DOS AMBIENTES` — pixel art em canvas, colisão (`OBST`).
8–9. `CENAS E NARRATIVA DOS FINAIS`.
10. `INTERFACE / FLUXO` — HUD, terminal de questões, painel da porta, relatório.
11–12. `ENTRADA` e `LOOP PRINCIPAL`.

### Modo de teste

Em `CFG`, `DEBUG_SKIP` (padrão `false`) liga botões de teste para desenvolvimento (pular questão, pular a abertura). Na versão entregue ele fica desligado: não há botões de pular.

## Verificação e testes

```bash
node scripts/verificar_banco.js index.html         # banco: 20/fase, alternativas, resolução = resposta, força bruta
python3 scripts/gerar_banco.py index.html docs/    # regenera o PDF/MD do banco a partir do jogo
node tests/alcance_colisao.js index.html           # todos os aparelhos, portas e materiais continuam alcançáveis com a colisão
node tests/partida_automatica.js index.html        # joga as 5 fases, erra de propósito, perde e volta, chega ao final
node tests/abertura_e_toque.js index.html          # abertura completa e analógico e layout horizontal do celular
node tests/fotos_das_salas.js index.html pasta/    # tira uma foto de cada sala (com os obstáculos, se SHOW_COLLISION)
```

Os testes usam `playwright` com o Chrome instalado na máquina (`npm i playwright`).

## Publicação (GitHub Pages)

1. Crie o repositório (ex.: `blackout`) e envie os arquivos. O jogo precisa se chamar **`index.html`**.
2. No GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**.
3. Em 1–2 minutos o jogo fica em `https://lucas-oguido.github.io/blackout/`. Coloque esse link no topo deste README e na entrega.

## Acessibilidade

"Modo sem flashes" na tela inicial remove clarões, piscadas e tremores de tela; o volume é ajustável e a escolha fica salva no navegador.
