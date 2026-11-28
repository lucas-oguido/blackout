# BLACKOUT — Banco de Questões (v76)

**Disciplina:** Matemática Discreta · **Tema:** Análise Combinatória · **Projeto 2**  
**Autores:** Lucas Oguido e Luisa Lulu — Ciência de Dados e IA, UTFPR Londrina

## Como o banco funciona no jogo

- 5 fases, com **1-2-2-3-4 acertos** necessários (12 no total). Cada acerto retoma um aparelho e revela um dígito da senha da porta (o último algarismo da resposta).
- Cada fase tem um banco de **20 questões**. A questão é sorteada entre as ainda não usadas na fase; só há repetição depois que as 20 forem usadas.
- Ao errar, o jogador vê a resposta certa com a resolução e recebe outra questão; os acertos anteriores são mantidos. Cada erro soma +5% ao upload da AURORA (condição de derrota: upload 100%).
- As alternativas erradas foram construídas a partir de erros comuns (somar em vez de multiplicar, usar arranjo onde é combinação, esquecer a repetição etc.).
- Verificação (`scripts/verificar_banco.js`): as 100 resoluções fecham no mesmo valor da resposta gravada; 75 questões são ainda conferidas por enumeração completa dos casos (força bruta) e as 25 restantes são produtos diretos do PFC já explícitos na resolução.

| Fase | Setor | Nível | Conteúdo | Acertos |
|---|---|---|---|---|
| 1 | ESCRITÓRIO | FÁCIL | Princípio Fundamental da Contagem | 1 |
| 2 | RH E COPA | BÁSICO | Permutação simples e arranjo simples | 2 |
| 3 | SALA DE REUNIÕES | INTERMEDIÁRIO | Combinação simples e permutação com repetição | 2 |
| 4 | CENTRAL DE SEGURANÇA | AVANÇADO | Problemas com restrições | 3 |
| 5 | NÚCLEO AURORA | DIFÍCIL | Integração de conceitos | 4 |

## Fase 1 — ESCRITÓRIO — FÁCIL: Princípio Fundamental da Contagem

**1.01** *(aparelho: COMPUTADOR DA SUA MESA)*  
A AURORA trocou o PIN de bloqueio do seu computador: 3 dígitos de 0 a 9, que podem se repetir. Quantos PINs diferentes ela pode ter escolhido?

Alternativas: 30 · 720 · 999 · **1.000**  
**Resposta: 1.000** (dígito da senha: 0)  
Resolução: São 3 etapas (1º, 2º e 3º dígito), cada uma com 10 opções, porque os dígitos podem se repetir. PFC: 10 · 10 · 10 = 1000.

**1.02** *(aparelho: COMPUTADOR DA SUA MESA)*  
O login do seu computador agora usa 2 letras DIFERENTES escolhidas entre A, B, C, D, E e F, e a ordem importa (AB é diferente de BA). Quantos logins existem?

Alternativas: 12 · 15 · **30** · 36  
**Resposta: 30** (dígito da senha: 0)  
Resolução: 1ª letra: 6 opções. 2ª letra: 5 opções (não pode repetir a 1ª). PFC: 6 · 5 = 30.

**1.03** *(aparelho: COMPUTADOR DA SUA MESA)*  
Para restaurar o sistema, a tela pede que você escolha 1 de 3 pontos de restauração, 1 de 2 discos e 1 de 3 modos de inicialização. Quantas combinações de escolha existem?

Alternativas: 8 · 9 · 12 · **18**  
**Resposta: 18** (dígito da senha: 8)  
Resolução: Três escolhas independentes, feitas uma após a outra. PFC: 3 · 2 · 3 = 18.

**1.04** *(aparelho: sala em geral)*  
O mapa do andar aberto na sua tela mostra 3 corredores e, em cada corredor, 4 portas de serviço. Para fugir, você escolhe 1 corredor e depois 1 porta dele. Quantas rotas existem?

Alternativas: 7 · **12** · 16 · 24  
**Resposta: 12** (dígito da senha: 2)  
Resolução: Etapa 1: corredor (3 opções). Etapa 2: porta desse corredor (4 opções). PFC: 3 · 4 = 12. (Somar, 3 + 4 = 7, seria o erro comum.)

**1.05** *(aparelho: COMPUTADOR DA SUA MESA)*  
O sistema de crachás aberto no seu computador gera códigos com 1 letra (A, B, C ou D) seguida de 1 algarismo de 1 a 5. Quantos códigos diferentes existem?

Alternativas: 9 · 16 · **20** · 25  
**Resposta: 20** (dígito da senha: 0)  
Resolução: Letra: 4 opções. Algarismo: 5 opções. PFC: 4 · 5 = 20.

**1.06** *(aparelho: sala em geral)*  
Os ramais internos do escritório têm 2 algarismos e vão de 10 a 99. Quantos ramais diferentes a AURORA precisa bloquear?

Alternativas: 81 · **90** · 99 · 100  
**Resposta: 90** (dígito da senha: 0)  
Resolução: Dezena: 9 opções (1 a 9, não pode ser 0). Unidade: 10 opções (0 a 9). PFC: 9 · 10 = 90.

**1.07** *(aparelho: COMPUTADOR DA SUA MESA)*  
A AURORA travou o cofre digital da sua gaveta com um código de 4 posições. Cada posição só pode ser 0 ou 1. Quantos códigos ela pode ter usado?

Alternativas: 4 · 8 · **16** · 24  
**Resposta: 16** (dígito da senha: 6)  
Resolução: Cada uma das 4 posições tem 2 opções. PFC: 2 · 2 · 2 · 2 = 16.

**1.08** *(aparelho: sala em geral)*  
As etiquetas de patrimônio dos computadores têm 2 letras (entre as 26 do alfabeto, podendo repetir) seguidas de 1 algarismo de 0 a 9. Quantas etiquetas diferentes são possíveis?

Alternativas: 676 · 2.600 · 6.500 · **6.760**  
**Resposta: 6.760** (dígito da senha: 0)  
Resolução: Letra: 26 opções. Letra: 26 opções (pode repetir). Algarismo: 10 opções. PFC: 26 · 26 · 10 = 6760.

**1.09** *(aparelho: COMPUTADOR DA SUA MESA)*  
A AURORA bloqueou no seu computador todos os números de 3 algarismos formados só por algarismos ÍMPARES e sem repetição (como 135 ou 917). Quantos números ela bloqueou?

Alternativas: 15 · **60** · 120 · 125  
**Resposta: 60** (dígito da senha: 0)  
Resolução: Algarismos ímpares: 1, 3, 5, 7, 9. Centena: 5 opções. Dezena: 4 (não repete). Unidade: 3. PFC: 5 · 4 · 3 = 60.

**1.10** *(aparelho: sala em geral)*  
Do escritório até a copa existem 3 corredores. De quantas formas você pode ir até a copa e voltar, sem usar na volta o mesmo corredor da ida?

Alternativas: 3 · 5 · **6** · 9  
**Resposta: 6** (dígito da senha: 6)  
Resolução: Ida: 3 opções. Volta: 2 opções (qualquer corredor, menos o da ida). PFC: 3 · 2 = 6.

**1.11** *(aparelho: COMPUTADOR DA SUA MESA)*  
A nova senha do seu computador tem 3 caracteres: uma VOGAL (A, E, I, O ou U) seguida de 2 algarismos de 0 a 9, que podem se repetir. Quantas senhas são possíveis?

Alternativas: 50 · 450 · **500** · 2.600  
**Resposta: 500** (dígito da senha: 0)  
Resolução: Vogal: 5 opções. 1º algarismo: 10. 2º algarismo: 10 (pode repetir). PFC: 5 · 10 · 10 = 500.

**1.12** *(aparelho: sala em geral)*  
Os chamados de suporte do escritório são numerados com 3 algarismos, e o primeiro algarismo não pode ser 0 (de 100 a 999). Quantos números de chamado existem?

Alternativas: 729 · **900** · 999 · 1.000  
**Resposta: 900** (dígito da senha: 0)  
Resolução: Centena: 9 opções (1 a 9). Dezena: 10. Unidade: 10. PFC: 9 · 10 · 10 = 900.

**1.13** *(aparelho: sala em geral)*  
Os crachás de visitante do escritório têm 1 letra (A a Z) seguida de 2 algarismos (0 a 9). A AURORA só deixou válidos os que TERMINAM em 0. Quantos crachás continuam válidos?

Alternativas: 26 · **260** · 520 · 2.600  
**Resposta: 260** (dígito da senha: 0)  
Resolução: Comece pela casa restrita: o último algarismo é 0 (1 opção). Letra: 26 opções. Primeiro algarismo: 10. PFC: 26 · 10 · 1 = 260.

**1.14** *(aparelho: COMPUTADOR DA SUA MESA)*  
Para criar uma chave temporária, a AURORA lança uma moeda (cara ou coroa) e depois um dado comum de 6 faces. Quantos resultados diferentes são possíveis?

Alternativas: 6 · 8 · **12** · 36  
**Resposta: 12** (dígito da senha: 2)  
Resolução: Moeda: 2 resultados. Dado: 6 resultados. PFC: 2 · 6 = 12.

**1.15** *(aparelho: COMPUTADOR DA SUA MESA)*  
O PIN do seu e-mail tem 3 dígitos de 0 a 9, todos DIFERENTES entre si. Quantos PINs desse tipo existem?

Alternativas: 120 · 504 · **720** · 1.000  
**Resposta: 720** (dígito da senha: 0)  
Resolução: 1º dígito: 10 opções. 2º: 9 (não repete o 1º). 3º: 8. PFC: 10 · 9 · 8 = 720.

**1.16** *(aparelho: sala em geral)*  
A AURORA só deixou ativos os ramais de 2 algarismos (de 10 a 99) que terminam em algarismo PAR. Quantos ramais continuam ativos?

Alternativas: 40 · **45** · 50 · 90  
**Resposta: 45** (dígito da senha: 5)  
Resolução: Dezena: 9 opções (1 a 9). Unidade par: 5 opções (0, 2, 4, 6 ou 8). PFC: 9 · 5 = 45.

**1.17** *(aparelho: COMPUTADOR DA SUA MESA)*  
A AURORA vai trocar a aparência da sua tela: ela escolhe 1 de 6 papéis de parede e 1 de 4 protetores de tela. Quantas aparências diferentes são possíveis?

Alternativas: 10 · 12 · **24** · 36  
**Resposta: 24** (dígito da senha: 4)  
Resolução: Papel de parede: 6 opções. Protetor de tela: 4 opções. PFC: 6 · 4 = 24.

**1.18** *(aparelho: COMPUTADOR DA SUA MESA)*  
A senha da rede tem 4 caracteres: 2 letras escolhidas entre A, B e C, seguidas de 2 algarismos escolhidos entre 1, 2, 3 e 4. Letras e algarismos podem se repetir. Quantas senhas existem?

Alternativas: 24 · 49 · 72 · **144**  
**Resposta: 144** (dígito da senha: 4)  
Resolução: Letras: 3 · 3 = 9. Algarismos: 4 · 4 = 16. PFC: 9 · 16 = 144.

**1.19** *(aparelho: COMPUTADOR DA SUA MESA)*  
O teclado do seu computador tem 3 LEDs. A AURORA pode deixar cada LED verde, azul, vermelho ou apagado. Quantas combinações de LEDs ela pode exibir?

Alternativas: 12 · 24 · **64** · 81  
**Resposta: 64** (dígito da senha: 4)  
Resolução: Cada um dos 3 LEDs tem 4 estados possíveis. PFC: 4 · 4 · 4 = 64.

**1.20** *(aparelho: sala em geral)*  
Às 18h, Cláudia, Rafael e Júlia saíram do escritório. Cada um podia usar qualquer uma das 2 portas do andar. De quantas formas diferentes os três podem ter saído?

Alternativas: 5 · 6 · **8** · 9  
**Resposta: 8** (dígito da senha: 8)  
Resolução: Cada pessoa escolhe 1 de 2 portas, de forma independente. PFC: 2 · 2 · 2 = 8.

## Fase 2 — RH E COPA — BÁSICO: Permutação simples e arranjo simples

**2.01** *(aparelho: COMPUTADOR DO RH)*  
No sistema do RH, a AURORA criou usuários falsos reorganizando as letras da palavra PORTAL (todas diferentes). Quantos nomes (anagramas) ela pode gerar?

Alternativas: 120 · 360 · **720** · 5.040  
**Resposta: 720** (dígito da senha: 0)  
Resolução: PORTAL tem 6 letras distintas. Permutação simples: P₆ = 6! = 720.

**2.02** *(aparelho: COMPUTADOR DO RH)*  
O sistema do RH tem 8 candidatos para Coordenador e Vice-coordenador da segurança. Quantas chapas (Coordenador, Vice) são possíveis?

Alternativas: 16 · 28 · **56** · 64  
**Resposta: 56** (dígito da senha: 6)  
Resolução: Os cargos são diferentes, então a ordem importa: arranjo. A(8,2) = 8 · 7 = 56.

**2.03** *(aparelho: COMPUTADOR DO RH)*  
O RH precisa colocar 3 de 5 funcionários nos turnos da manhã, da tarde e da noite (um funcionário por turno). De quantas formas isso pode ser feito?

Alternativas: 10 · 15 · **60** · 125  
**Resposta: 60** (dígito da senha: 0)  
Resolução: Os turnos são diferentes, então a ordem importa: arranjo. A(5,3) = 5 · 4 · 3 = 60.

**2.04** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
O relógio de ponto agora exige um PIN de 4 dígitos DISTINTOS (de 0 a 9). Quantos PINs existem?

Alternativas: 210 · 3.024 · **5.040** · 10.000  
**Resposta: 5.040** (dígito da senha: 0)  
Resolução: Sem repetição e com ordem importando: arranjo. A(10,4) = 10 · 9 · 8 · 7 = 5040.

**2.05** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
A AURORA manda o relógio de ponto registrar a entrada de 3 dos 8 funcionários do RH, um após o outro. Quantas sequências de registro existem?

Alternativas: 24 · 56 · **336** · 512  
**Resposta: 336** (dígito da senha: 6)  
Resolução: A ordem dos registros importa e ninguém se repete: arranjo. A(8,3) = 8 · 7 · 6 = 336.

**2.06** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
Seis funcionários fazem fila para bater o ponto. De quantas maneiras diferentes essa fila pode ser formada?

Alternativas: 36 · 120 · 360 · **720**  
**Resposta: 720** (dígito da senha: 0)  
Resolução: Ordenar 6 pessoas distintas: permutação simples. P₆ = 6! = 720.

**2.07** *(aparelho: COMPUTADOR DO RH)*  
A senha do computador do RH virou um anagrama da palavra CHAVE. Quantos anagramas de CHAVE existem?

Alternativas: 24 · 25 · 60 · **120**  
**Resposta: 120** (dígito da senha: 0)  
Resolução: CHAVE tem 5 letras distintas. P₅ = 5! = 120.

**2.08** *(aparelho: COMPUTADOR DO RH)*  
A senha do RH é um anagrama de CHAVE que começa por CONSOANTE. Quantas senhas são possíveis?

Alternativas: 24 · 48 · **72** · 120  
**Resposta: 72** (dígito da senha: 2)  
Resolução: Consoantes de CHAVE: C, H e V (3 opções para a 1ª letra). As outras 4 letras ocupam as 4 posições restantes: 4! = 24. Total: 3 · 24 = 72.

**2.09** *(aparelho: sala em geral)*  
A pasta da copa foi renomeada com um anagrama da palavra COPA que começa por VOGAL. Quantos nomes são possíveis?

Alternativas: 6 · **12** · 18 · 24  
**Resposta: 12** (dígito da senha: 2)  
Resolução: Vogais de COPA: O e A (2 opções para a 1ª letra). As outras 3 letras se permutam: 3! = 6. Total: 2 · 6 = 12.

**2.10** *(aparelho: sala em geral)*  
Na máquina de lanches da copa, 7 produtos disputam as 3 vitrines de destaque (1ª, 2ª e 3ª posição). De quantas formas a AURORA pode ocupar essas vitrines?

Alternativas: 21 · 35 · **210** · 343  
**Resposta: 210** (dígito da senha: 0)  
Resolução: As posições são diferentes e um produto não ocupa duas vitrines: arranjo. A(7,3) = 7 · 6 · 5 = 210.

**2.11** *(aparelho: COMPUTADOR DO RH)*  
O mural do RH vai premiar ouro, prata e bronze entre 10 funcionários. De quantas formas o pódio pode ficar?

Alternativas: 30 · 120 · **720** · 1.000  
**Resposta: 720** (dígito da senha: 0)  
Resolução: Ouro, prata e bronze são posições diferentes: arranjo. A(10,3) = 10 · 9 · 8 = 720.

**2.12** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
As matrículas no relógio de ponto têm 3 algarismos distintos, e o primeiro não pode ser 0. Quantas matrículas existem?

Alternativas: 504 · **648** · 720 · 729  
**Resposta: 648** (dígito da senha: 8)  
Resolução: Centena: 9 opções (1 a 9). Dezena: 9 (0 a 9, menos o já usado). Unidade: 8. Total: 9 · 9 · 8 = 648.

**2.13** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
O relógio de ponto mostra códigos de 2 letras DISTINTAS, escolhidas entre as 26 do alfabeto (AB é diferente de BA). Quantos códigos existem?

Alternativas: 52 · 325 · **650** · 676  
**Resposta: 650** (dígito da senha: 0)  
Resolução: Sem repetição e a ordem importa: arranjo. A(26,2) = 26 · 25 = 650.

**2.14** *(aparelho: COMPUTADOR DO RH)*  
A AURORA embaralhou 4 pastas diferentes na gaveta do arquivo do RH. De quantas ordens diferentes elas podem ficar?

Alternativas: 10 · 12 · 16 · **24**  
**Resposta: 24** (dígito da senha: 4)  
Resolução: Ordenar 4 objetos distintos: P₄ = 4! = 4 · 3 · 2 · 1 = 24.

**2.15** *(aparelho: sala em geral)*  
Seis funcionários disputam as 2 vagas numeradas do estacionamento (vaga 1 e vaga 2). De quantas formas as vagas podem ser ocupadas?

Alternativas: 12 · 15 · **30** · 36  
**Resposta: 30** (dígito da senha: 0)  
Resolução: As vagas são diferentes e uma pessoa não ocupa as duas: arranjo. A(6,2) = 6 · 5 = 30.

**2.16** *(aparelho: COMPUTADOR DO RH)*  
A AURORA criou no computador do RH um PIN de 3 algarismos DISTINTOS usando só 1, 2, 3, 4 e 5, e ele termina em algarismo ÍMPAR. Quantos PINs assim existem?

Alternativas: 24 · **36** · 48 · 60  
**Resposta: 36** (dígito da senha: 6)  
Resolução: Comece pela casa restrita: o último algarismo é 1, 3 ou 5 (3 opções). Depois, sem repetir: 4 opções para o 1º e 3 para o 2º. Total: 3 · 4 · 3 = 36.

**2.17** *(aparelho: RELÓGIO DE PONTO ELETRÔNICO)*  
O relógio de ponto passou a aceitar códigos de 4 algarismos DISTINTOS usando apenas os algarismos de 1 a 9. Quantos códigos existem?

Alternativas: 126 · **3.024** · 5.040 · 6.561  
**Resposta: 3.024** (dígito da senha: 4)  
Resolução: Sem repetição e a ordem importa: arranjo. A(9,4) = 9 · 8 · 7 · 6 = 3024.

**2.18** *(aparelho: COMPUTADOR DO RH)*  
O RH precisa escolher presidente, vice e secretário da CIPA entre 6 candidatos. Quantas chapas são possíveis?

Alternativas: 18 · 20 · **120** · 216  
**Resposta: 120** (dígito da senha: 0)  
Resolução: Três cargos diferentes: arranjo. A(6,3) = 6 · 5 · 4 = 120.

**2.19** *(aparelho: sala em geral)*  
Cláudia, Rafael, Júlia, Bruno e Patrícia vão formar uma fila na máquina de café. Cláudia tem que ser a primeira e Bruno, o último. Quantas filas são possíveis?

Alternativas: **6** · 12 · 24 · 120  
**Resposta: 6** (dígito da senha: 6)  
Resolução: Cláudia e Bruno estão fixos nas pontas. Os outros 3 se permutam no meio: 3! = 6.

**2.20** *(aparelho: COMPUTADOR DO RH)*  
Na fila de impressão do RH há 5 documentos diferentes, e o contrato do Ali tem que sair primeiro. De quantas ordens a fila pode ficar?

Alternativas: 20 · **24** · 96 · 120  
**Resposta: 24** (dígito da senha: 4)  
Resolução: O contrato do Ali fica fixo na 1ª posição. Os outros 4 documentos se permutam: 4! = 24.

## Fase 3 — SALA DE REUNIÕES — INTERMEDIÁRIO: Combinação simples e permutação com repetição

**3.01** *(aparelho: TELÃO DA DIRETORIA)*  
O telão só destrava com a aprovação de uma comissão de 3 diretores, sem cargos, escolhidos entre 10. Quantas comissões distintas existem?

Alternativas: 30 · **120** · 210 · 720  
**Resposta: 120** (dígito da senha: 0)  
Resolução: Comissão sem cargos: a ordem não importa, então é combinação. C(10,3) = (10 · 9 · 8) / 3! = 720 / 6 = 120.

**3.02** *(aparelho: TELÃO DA DIRETORIA)*  
O telão lista 8 diretores, e 3 deles serão convocados para votar a desativação da AURORA. Quantos grupos diferentes podem ser convocados?

Alternativas: 24 · 28 · **56** · 336  
**Resposta: 56** (dígito da senha: 6)  
Resolução: Um grupo não tem ordem: combinação. C(8,3) = (8 · 7 · 6) / 3! = 336 / 6 = 56.

**3.03** *(aparelho: NOTEBOOK DO DIRETOR)*  
O plano de migração no notebook do diretor escolhe 4 de 8 módulos da AURORA para apagar ao mesmo tempo. De quantas maneiras isso pode ser feito?

Alternativas: 32 · 56 · **70** · 1.680  
**Resposta: 70** (dígito da senha: 0)  
Resolução: Os módulos são apagados juntos, sem ordem: combinação. C(8,4) = 8! / (4! · 4!) = 70.

**3.04** *(aparelho: NOTEBOOK DO DIRETOR)*  
O notebook lista 7 sistemas da AURORA, e o plano é desligar 3 deles primeiro, todos ao mesmo tempo. Quantas escolhas são possíveis?

Alternativas: 21 · **35** · 42 · 210  
**Resposta: 35** (dígito da senha: 5)  
Resolução: Escolha sem ordem: combinação. C(7,3) = (7 · 6 · 5) / 3! = 35.

**3.05** *(aparelho: NOTEBOOK DO DIRETOR)*  
O notebook do diretor pede um código de 6 dígitos formado por dois 1, dois 2 e dois 3, em qualquer ordem (por exemplo, 112233). Quantos códigos existem?

Alternativas: 15 · 30 · **90** · 720  
**Resposta: 90** (dígito da senha: 0)  
Resolução: Permutação com repetição: 6 posições, com o 1, o 2 e o 3 repetidos 2 vezes cada. 6! / (2! · 2! · 2!) = 720 / 8 = 90.

**3.06** *(aparelho: sala em geral)*  
A equipe da migração terá exatamente 2 de 4 engenheiros e 1 de 3 analistas. Quantas equipes diferentes podem ser formadas?

Alternativas: 12 · **18** · 21 · 35  
**Resposta: 18** (dígito da senha: 8)  
Resolução: Engenheiros: C(4,2) = 6. Analistas: C(3,1) = 3. As duas escolhas acontecem juntas, então multiplicamos: 6 · 3 = 18.

**3.07** *(aparelho: sala em geral)*  
A sala de reuniões tem 12 dispositivos conectados, e cada par de dispositivos troca dados por um único canal. Quantos canais existem?

Alternativas: 24 · **66** · 132 · 144  
**Resposta: 66** (dígito da senha: 6)  
Resolução: Cada canal liga um par, e o par {X, Y} é o mesmo que {Y, X}: combinação. C(12,2) = (12 · 11) / 2 = 66.

**3.08** *(aparelho: sala em geral)*  
Para o teste de áudio da videoconferência, a AURORA vai ligar 2 dos 6 microfones da mesa. Quantas escolhas diferentes existem?

Alternativas: 12 · **15** · 30 · 36  
**Resposta: 15** (dígito da senha: 5)  
Resolução: Ligar 2 microfones não tem ordem: combinação. C(6,2) = (6 · 5) / 2 = 15.

**3.09** *(aparelho: sala em geral)*  
A sala tem 7 luminárias, e a AURORA quer deixar exatamente 5 acesas. Quantas escolhas existem?

Alternativas: 7 · **21** · 35 · 42  
**Resposta: 21** (dígito da senha: 1)  
Resolução: Escolher quais 5 ficam acesas: combinação. C(7,5) = C(7,2) = (7 · 6) / 2 = 21.

**3.10** *(aparelho: TELÃO DA DIRETORIA)*  
No fim da reunião que decidiu o destino da AURORA, cada um dos 9 diretores apertou a mão de cada um dos outros uma única vez. Quantos apertos de mão aconteceram?

Alternativas: 18 · **36** · 72 · 81  
**Resposta: 36** (dígito da senha: 6)  
Resolução: Cada aperto de mão envolve um par de pessoas, sem ordem: C(9,2) = (9 · 8) / 2 = 36.

**3.11** *(aparelho: sala em geral)*  
A AURORA vai apagar 2 dos 5 e-mails sobre ela que ainda estão na caixa da diretoria. Quantas escolhas diferentes ela pode fazer?

Alternativas: 5 · **10** · 20 · 25  
**Resposta: 10** (dígito da senha: 0)  
Resolução: Apagar 2 e-mails não tem ordem: C(5,2) = (5 · 4) / 2 = 10.

**3.12** *(aparelho: NOTEBOOK DO DIRETOR)*  
Entre 5 diretores, 3 serão escolhidos. Na situação 1, eles são apenas membros. Na situação 2, recebem cargos distintos (presidente, secretário e tesoureiro). Quantas formas a mais existem na situação 2?

Alternativas: 6 · 10 · **50** · 60  
**Resposta: 50** (dígito da senha: 0)  
Resolução: Situação 1 (sem ordem): C(5,3) = 10. Situação 2 (com cargos, a ordem importa): A(5,3) = 60. Diferença: 60 − 10 = 50.

**3.13** *(aparelho: TELÃO DA DIRETORIA)*  
No telão, a AURORA embaralha as letras da palavra ARARA. Quantos anagramas diferentes de ARARA existem?

Alternativas: **10** · 20 · 60 · 120  
**Resposta: 10** (dígito da senha: 0)  
Resolução: Permutação com repetição: 5 letras, com A repetida 3 vezes e R repetida 2 vezes. 5! / (3! · 2!) = 120 / 12 = 10.

**3.14** *(aparelho: TELÃO DA DIRETORIA)*  
A AURORA projeta no telão os anagramas da palavra BANANA. Quantos anagramas diferentes existem?

Alternativas: 36 · **60** · 120 · 720  
**Resposta: 60** (dígito da senha: 0)  
Resolução: Permutação com repetição: 6 letras, com A repetida 3 vezes e N repetida 2 vezes. 6! / (3! · 2!) = 720 / 12 = 60.

**3.15** *(aparelho: NOTEBOOK DO DIRETOR)*  
A pasta secreta do notebook do diretor está protegida por um anagrama da palavra DIRETORIA. Quantos anagramas de DIRETORIA existem?

Alternativas: 45.360 · **90.720** · 181.440 · 362.880  
**Resposta: 90.720** (dígito da senha: 0)  
Resolução: DIRETORIA tem 9 letras, com I repetida 2 vezes e R repetida 2 vezes. Permutação com repetição: 9! / (2! · 2!) = 362880 / 4 = 90720.

**3.16** *(aparelho: NOTEBOOK DO DIRETOR)*  
A senha do notebook é um anagrama da palavra NOTEBOOK. Quantos anagramas diferentes de NOTEBOOK existem?

Alternativas: 1.680 · **6.720** · 13.440 · 40.320  
**Resposta: 6.720** (dígito da senha: 0)  
Resolução: NOTEBOOK tem 8 letras, com O repetida 3 vezes. Permutação com repetição: 8! / 3! = 40320 / 6 = 6720.

**3.17** *(aparelho: sala em geral)*  
O código de acesso da sala é uma sequência de 6 dígitos com exatamente três 0 e três 1 (por exemplo, 010011). Quantos códigos existem?

Alternativas: **20** · 36 · 64 · 720  
**Resposta: 20** (dígito da senha: 0)  
Resolução: Permutação com repetição: 6 posições, três 0 e três 1. 6! / (3! · 3!) = 720 / 36 = 20.

**3.18** *(aparelho: TELÃO DA DIRETORIA)*  
Na votação mostrada no telão, 7 diretores votaram em sequência: 4 votos SIM e 3 votos NÃO. Quantas sequências diferentes de votos podem ter acontecido?

Alternativas: 12 · **35** · 128 · 5.040  
**Resposta: 35** (dígito da senha: 5)  
Resolução: Permutação com repetição: 7 votos, 4 SIM iguais entre si e 3 NÃO iguais entre si. 7! / (4! · 3!) = 5040 / 144 = 35.

**3.19** *(aparelho: NOTEBOOK DO DIRETOR)*  
No notebook do diretor, o arquivo da AURORA foi renomeado com um anagrama da palavra MEMORIA. Quantos anagramas de MEMORIA existem?

Alternativas: 720 · 1.260 · **2.520** · 5.040  
**Resposta: 2.520** (dígito da senha: 0)  
Resolução: MEMORIA tem 7 letras, com M repetida 2 vezes. Permutação com repetição: 7! / 2! = 5040 / 2 = 2520.

**3.20** *(aparelho: sala em geral)*  
O piso da sala é quadriculado. Para ir da porta até a janela, você dá 4 passos para a direita e 2 passos para a frente, em qualquer ordem. Quantos caminhos diferentes existem?

Alternativas: 8 · **15** · 30 · 720  
**Resposta: 15** (dígito da senha: 5)  
Resolução: Cada caminho é uma sequência de 6 passos: 4 D (direita) e 2 F (frente). Permutação com repetição: 6! / (4! · 2!) = 720 / 48 = 15.

## Fase 4 — CENTRAL DE SEGURANÇA — AVANÇADO: Problemas com restrições

**4.01** *(aparelho: TELÃO DE CÂMERAS)*  
No telão de câmeras, 5 seguranças (entre eles Ana e Beto) aparecem em fila. De quantas maneiras a fila pode ser formada com Ana e Beto NÃO lado a lado?

Alternativas: 48 · **72** · 96 · 120  
**Resposta: 72** (dígito da senha: 2)  
Resolução: Total de filas: 5! = 120. Ana e Beto juntos: trate os dois como um bloco (4 elementos → 4!) e troque a ordem dentro do bloco (× 2!): 24 · 2 = 48. Não juntos: 120 − 48 = 72.

**4.02** *(aparelho: TELÃO DE CÂMERAS)*  
A AURORA embaralha a palavra TREVA em todas as telas. Quantos anagramas de TREVA têm as letras E e V sempre juntas?

Alternativas: 24 · **48** · 72 · 120  
**Resposta: 48** (dígito da senha: 8)  
Resolução: Trate "EV" como um bloco: T, R, A e o bloco formam 4 elementos → 4! = 24. O bloco pode ser EV ou VE (× 2). Total: 24 · 2 = 48.

**4.03** *(aparelho: CENTRAL DE ALARMES)*  
O código para silenciar a central de alarmes tem 4 dígitos distintos e termina obrigatoriamente em 0. Quantos códigos existem?

Alternativas: **504** · 720 · 729 · 5.040  
**Resposta: 504** (dígito da senha: 4)  
Resolução: Comece pela restrição: a última casa é 0 (1 opção). As outras 3 casas usam dígitos distintos de 1 a 9: 9 · 8 · 7 = 504.

**4.04** *(aparelho: CENTRAL DE ALARMES)*  
Cada zona de alarme é identificada por um número PAR de 3 algarismos distintos (de 100 a 999). Quantos identificadores existem?

Alternativas: 320 · **328** · 360 · 648  
**Resposta: 328** (dígito da senha: 8)  
Resolução: Separe em casos. Terminando em 0: centena 9 · dezena 8 = 72. Terminando em 2, 4, 6 ou 8: 4 opções de unidade × 8 de centena (sem 0 e sem o último) × 8 de dezena = 256. Total: 72 + 256 = 328.

**4.05** *(aparelho: CONSOLE DE COMANDO)*  
O console de comando exige uma equipe de 4 vigias, com exatamente 2 mulheres, escolhida entre 5 homens e 4 mulheres. Quantas equipes são possíveis?

Alternativas: 30 · **60** · 90 · 126  
**Resposta: 60** (dígito da senha: 0)  
Resolução: Mulheres: C(4,2) = 6. Homens (as 2 vagas restantes): C(5,2) = 10. Total: 6 · 10 = 60.

**4.06** *(aparelho: CONSOLE DE COMANDO)*  
Para retomar o console, uma equipe de 4 pessoas será escolhida entre 6 engenheiros e 4 analistas, com PELO MENOS 1 analista. Quantas equipes existem?

Alternativas: 15 · **195** · 210 · 336  
**Resposta: 195** (dígito da senha: 5)  
Resolução: Use o complementar. Total: C(10,4) = 210. Equipes sem nenhum analista: C(6,4) = 15. Com pelo menos 1 analista: 210 − 15 = 195.

**4.07** *(aparelho: CONSOLE DE COMANDO)*  
O console divide 10 vigias em 3 equipes com nomes: Alfa (4 pessoas), Beta (3) e Gama (3). Cada pessoa fica em uma só equipe. De quantas formas isso é possível?

Alternativas: 2.100 · **4.200** · 5.040 · 12.600  
**Resposta: 4.200** (dígito da senha: 0)  
Resolução: Escolha uma equipe de cada vez. Alfa: C(10,4) = 210. Beta entre os 6 restantes: C(6,3) = 20. Gama fica com os 3 últimos: C(3,3) = 1. Total: 210 · 20 · 1 = 4200.

**4.08** *(aparelho: TELÃO DE CÂMERAS)*  
As 6 câmeras do telão serão religadas uma de cada vez. A CAM 01 tem que ser a primeira e a CAM 06 tem que ser a última. Quantas ordens de religamento existem?

Alternativas: **24** · 48 · 120 · 720  
**Resposta: 24** (dígito da senha: 4)  
Resolução: A 1ª e a última posição estão fixas. As 4 câmeras restantes se permutam nas 4 posições do meio: 4! = 24.

**4.09** *(aparelho: CENTRAL DE ALARMES)*  
A senha da central é um anagrama da palavra ALARME que começa pela letra L. Quantas senhas são possíveis?

Alternativas: **60** · 72 · 120 · 360  
**Resposta: 60** (dígito da senha: 0)  
Resolução: Fixe o L na 1ª posição. Sobram A, A, R, M, E (5 letras, com A repetida 2 vezes): 5! / 2! = 120 / 2 = 60.

**4.10** *(aparelho: CENTRAL DE ALARMES)*  
As senhas da central de alarmes têm 4 algarismos de 0 a 9, que podem se repetir. Quantas senhas têm PELO MENOS um algarismo 7?

Alternativas: 1.000 · **3.439** · 4.000 · 6.561  
**Resposta: 3.439** (dígito da senha: 9)  
Resolução: Use o complementar. Total: 10⁴ = 10000. Sem nenhum 7: 9⁴ = 6561. Com pelo menos um 7: 10000 − 6561 = 3439.

**4.11** *(aparelho: CENTRAL DE ALARMES)*  
Cada porta do prédio tem um código de 4 algarismos distintos MAIOR que 5000. Quantos códigos a central aceita?

Alternativas: 2.500 · **2.520** · 3.024 · 4.536  
**Resposta: 2.520** (dígito da senha: 0)  
Resolução: Milhar: 5, 6, 7, 8 ou 9 (5 opções). Depois, sem repetir: 9 · 8 · 7 = 504. Total: 5 · 504 = 2520. (Nenhum código com algarismos distintos é igual a 5000.)

**4.12** *(aparelho: CONSOLE DE COMANDO)*  
O console exige uma comissão de 3 vigias entre 7. Carlos e Dora brigaram e não podem estar juntos na comissão. Quantas comissões são possíveis?

Alternativas: 20 · 25 · **30** · 35  
**Resposta: 30** (dígito da senha: 0)  
Resolução: Total: C(7,3) = 35. Comissões com Carlos e Dora juntos: falta escolher 1 entre os outros 5, ou seja, C(5,1) = 5. Resposta: 35 − 5 = 30.

**4.13** *(aparelho: CONSOLE DE COMANDO)*  
Uma equipe de 4 pessoas será escolhida entre 8 vigias para operar o console, e o chefe Marcos tem que estar nela. Quantas equipes são possíveis?

Alternativas: 21 · **35** · 56 · 70  
**Resposta: 35** (dígito da senha: 5)  
Resolução: Marcos já está na equipe. Faltam 3 vagas para os outros 7 vigias: C(7,3) = 35.

**4.14** *(aparelho: TELÃO DE CÂMERAS)*  
O telão mostra 7 câmeras em linha. As 3 câmeras dos corredores têm que ficar juntas, em qualquer ordem entre si. De quantas formas as 7 câmeras podem ser organizadas?

Alternativas: 120 · 144 · **720** · 5.040  
**Resposta: 720** (dígito da senha: 0)  
Resolução: Bloco com as 3 câmeras + 4 outras = 5 elementos: 5! = 120. Dentro do bloco: 3! = 6. Total: 120 · 6 = 720.

**4.15** *(aparelho: CENTRAL DE ALARMES)*  
As zonas de alarme recebem códigos de 3 letras distintas, escolhidas entre A, B, C, D, E e F, que começam com vogal (A ou E). Quantos códigos existem?

Alternativas: **40** · 60 · 72 · 120  
**Resposta: 40** (dígito da senha: 0)  
Resolução: Comece pela restrição. 1ª letra: 2 opções (A ou E). 2ª: 5 (as que sobraram). 3ª: 4. Total: 2 · 5 · 4 = 40.

**4.16** *(aparelho: TELÃO DE CÂMERAS)*  
Seis vigias aparecem em fila no telão de câmeras, e o chefe da segurança NÃO pode ficar em nenhuma das pontas. Quantas filas são possíveis?

Alternativas: 240 · **480** · 600 · 720  
**Resposta: 480** (dígito da senha: 0)  
Resolução: Comece pelo chefe: ele só pode ficar em uma das 4 posições do meio (4 opções). Os outros 5 se permutam: 5! = 120. Total: 4 · 120 = 480.

**4.17** *(aparelho: CONSOLE DE COMANDO)*  
O console vai montar uma equipe de 5 pessoas entre 6 homens e 4 mulheres, com NO MÁXIMO 1 mulher. Quantas equipes são possíveis?

Alternativas: 60 · **66** · 126 · 252  
**Resposta: 66** (dígito da senha: 6)  
Resolução: Separe em casos. Nenhuma mulher: C(6,5) = 6. Exatamente 1 mulher: C(4,1) · C(6,4) = 4 · 15 = 60. Total: 6 + 60 = 66.

**4.18** *(aparelho: CENTRAL DE ALARMES)*  
Quantos números de 3 algarismos distintos (de 100 a 999) a central de alarmes aceita, se o número tem que conter o algarismo 5?

Alternativas: **200** · 216 · 252 · 448  
**Resposta: 200** (dígito da senha: 0)  
Resolução: Use o complementar. Com algarismos distintos: 9 · 9 · 8 = 648. Sem o 5: centena 8 (1 a 9, sem o 5) · dezena 8 · unidade 7 = 448. Com o 5: 648 − 448 = 200.

**4.19** *(aparelho: TELÃO DE CÂMERAS)*  
Quantos anagramas de TREVA começam E terminam por consoante?

Alternativas: 18 · **36** · 72 · 120  
**Resposta: 36** (dígito da senha: 6)  
Resolução: Consoantes: T, R e V. 1ª posição: 3 opções. Última: 2 (as consoantes que sobraram). As 3 letras restantes ocupam o meio: 3! = 6. Total: 3 · 2 · 6 = 36.

**4.20** *(aparelho: CONSOLE DE COMANDO)*  
Quatro homens e três mulheres vão formar uma fila diante do console, alternando homem e mulher (H M H M H M H). Quantas filas são possíveis?

Alternativas: 72 · **144** · 288 · 5.040  
**Resposta: 144** (dígito da senha: 4)  
Resolução: O padrão H M H M H M H é o único possível. Homens nas 4 posições H: 4! = 24. Mulheres nas 3 posições M: 3! = 6. Total: 24 · 6 = 144.

## Fase 5 — NÚCLEO AURORA — DIFÍCIL: Integração de conceitos

**5.01** *(aparelho: FIREWALL A)*  
O firewall A é protegido por anagramas da palavra ACESSO. Quantos anagramas de ACESSO têm as duas letras S juntas?

Alternativas: 60 · **120** · 240 · 360  
**Resposta: 120** (dígito da senha: 0)  
Resolução: As duas letras S são iguais, então o bloco "SS" tem uma única ordem interna. Bloco + A, C, E, O = 5 elementos distintos: 5! = 120. (Multiplicar por 2 contaria duas vezes o mesmo anagrama.)

**5.02** *(aparelho: FIREWALL A)*  
Os logs do firewall A são anagramas da palavra PARALELO em que as 4 vogais aparecem juntas, em qualquer ordem. Quantos anagramas assim existem?

Alternativas: 360 · **720** · 1.440 · 2.880  
**Resposta: 720** (dígito da senha: 0)  
Resolução: As vogais A, A, E, O formam um bloco. Dentro do bloco: 4! / 2! = 12 ordens (o A se repete). Bloco + P, R, L, L = 5 elementos, com L repetida 2 vezes: 5! / 2! = 60. Total: 12 · 60 = 720.

**5.03** *(aparelho: FIREWALL B)*  
No rack do firewall B, 7 servidores serão alinhados. Alfa e Beta têm que ficar lado a lado, e Gama tem que ficar na ponta direita. De quantas formas o rack pode ser organizado?

Alternativas: 120 · **240** · 480 · 720  
**Resposta: 240** (dígito da senha: 0)  
Resolução: Gama fica fixo na ponta direita. Nas 6 posições restantes: bloco "Alfa-Beta" + 4 servidores = 5 elementos → 5! = 120. O bloco pode ser AB ou BA (× 2). Total: 120 · 2 = 240.

**5.04** *(aparelho: FIREWALL B)*  
Os 12 servidores do firewall B estão ligados em anel, cada um aos seus 2 vizinhos. A AURORA quer ligar por cabo todos os pares de servidores que NÃO são vizinhos. Quantos cabos novos serão necessários?

Alternativas: 42 · **54** · 66 · 120  
**Resposta: 54** (dígito da senha: 4)  
Resolução: Pares possíveis: C(12,2) = 66. Pares vizinhos (já ligados no anel): 12. Cabos novos: 66 − 12 = 54.

**5.05** *(aparelho: FIREWALL C)*  
As senhas do firewall C têm 5 dígitos de 0 a 9. Quantas delas têm PELO MENOS um dígito repetido?

Alternativas: 30.240 · 59.760 · **69.760** · 90.000  
**Resposta: 69.760** (dígito da senha: 0)  
Resolução: Use o complementar. Total: 10⁵ = 100000. Todas com dígitos distintos: A(10,5) = 10 · 9 · 8 · 7 · 6 = 30240. Com repetição: 100000 − 30240 = 69760.

**5.06** *(aparelho: FIREWALL C)*  
O firewall C só aceita números de 4 algarismos distintos que sejam divisíveis por 5. Quantos números são aceitos?

Alternativas: 504 · 896 · **952** · 1.008  
**Resposta: 952** (dígito da senha: 2)  
Resolução: Divisível por 5 termina em 0 ou 5. Terminando em 0: 9 · 8 · 7 = 504. Terminando em 5: milhar 8 (sem 0 e sem 5) · 8 · 7 = 448. Total: 504 + 448 = 952.

**5.07** *(aparelho: NÚCLEO DA AURORA)*  
Para desligar o núcleo, uma comissão de 5 pessoas será escolhida entre 5 homens e 4 mulheres, com PELO MENOS 2 mulheres. Quantas comissões são possíveis?

Alternativas: 80 · **105** · 106 · 126  
**Resposta: 105** (dígito da senha: 5)  
Resolução: Total: C(9,5) = 126. Com 0 mulher: C(5,5) = 1. Com 1 mulher: C(4,1) · C(5,4) = 4 · 5 = 20. Pelo menos 2 mulheres: 126 − 1 − 20 = 105.

**5.08** *(aparelho: NÚCLEO DA AURORA)*  
Quatro casais de engenheiros estão diante do núcleo. Uma comissão de 3 pessoas será formada sem que nenhum casal fique junto. Quantas comissões são possíveis?

Alternativas: 8 · 24 · **32** · 56  
**Resposta: 32** (dígito da senha: 2)  
Resolução: Escolha 3 dos 4 casais: C(4,3) = 4. De cada casal escolhido, 1 das 2 pessoas: 2 · 2 · 2 = 8. Total: 4 · 8 = 32. (Ou: C(8,3) − 4 · 6 = 56 − 24 = 32.)

**5.09** *(aparelho: NÚCLEO DA AURORA)*  
A equipe final do núcleo terá 4 pessoas, escolhidas entre 6 homens e 5 mulheres, com pelo menos uma pessoa de cada sexo. Quantas equipes são possíveis?

Alternativas: 150 · **310** · 325 · 330  
**Resposta: 310** (dígito da senha: 0)  
Resolução: Total: C(11,4) = 330. Só homens: C(6,4) = 15. Só mulheres: C(5,4) = 5. Resposta: 330 − 15 − 5 = 310.

**5.10** *(aparelho: FIREWALL A)*  
Para atacar o firewall A, será formada uma equipe de 4 pessoas entre 9 engenheiros: 1 líder e 3 membros comuns. Quantas equipes são possíveis?

Alternativas: 126 · 252 · **504** · 3.024  
**Resposta: 504** (dígito da senha: 4)  
Resolução: Líder: 9 opções. Membros comuns (sem ordem) entre os 8 restantes: C(8,3) = 56. Total: 9 · 56 = 504.

**5.11** *(aparelho: FIREWALL B)*  
De 8 técnicos, 3 vão formar a equipe de backup (sem cargos). Entre os 5 que sobrarem, serão escolhidos um chefe e um vice para o firewall B. De quantas formas isso pode ser feito?

Alternativas: 336 · 560 · **1.120** · 2.240  
**Resposta: 1.120** (dígito da senha: 0)  
Resolução: Equipe de backup (sem ordem): C(8,3) = 56. Chefe e vice entre os 5 restantes (com ordem): A(5,2) = 20. Total: 56 · 20 = 1120.

**5.12** *(aparelho: FIREWALL C)*  
Os 10 técnicos do firewall C serão divididos em 2 equipes de 5 pessoas. As equipes NÃO têm nome (trocar uma pela outra não muda a divisão). De quantas formas a divisão pode ser feita?

Alternativas: 63 · 120 · **126** · 252  
**Resposta: 126** (dígito da senha: 6)  
Resolução: Escolher uma equipe de 5 entre 10: C(10,5) = 252. Mas escolher a equipe X (e deixar Y com o resto) dá a mesma divisão que escolher Y, então cada divisão foi contada 2 vezes: 252 / 2 = 126.

**5.13** *(aparelho: NÚCLEO DA AURORA)*  
A chave mestra do núcleo é formada por 2 letras distintas (entre as 26) seguidas de 3 algarismos distintos (de 0 a 9). Quantas chaves existem?

Alternativas: 234.000 · **468.000** · 650.000 · 676.000  
**Resposta: 468.000** (dígito da senha: 0)  
Resolução: Letras distintas (a ordem importa): A(26,2) = 26 · 25 = 650. Algarismos distintos: A(10,3) = 10 · 9 · 8 = 720. Total: 650 · 720 = 468000.

**5.14** *(aparelho: FIREWALL A)*  
O firewall A aceita códigos de 4 algarismos DISTINTOS que sejam PARES e MAIORES que 5000. Quantos códigos são aceitos?

Alternativas: 1.120 · 1.260 · **1.288** · 2.520  
**Resposta: 1.288** (dígito da senha: 8)  
Resolução: Separe pela casa restrita (a última). Termina em 0: milhar 5 a 9 (5) · 8 · 7 = 280. Termina em 2 ou 4: milhar 5 a 9 (5 opções, sem conflito) · 8 · 7 = 280 cada, total 560. Termina em 6 ou 8: milhar tem 4 opções (o 6 ou o 8 já foi usado) · 8 · 7 = 224 cada, total 448. Soma: 280 + 560 + 448 = 1288.

**5.15** *(aparelho: FIREWALL B)*  
Cada servidor do firewall B recebe uma etiqueta: 3 letras escolhidas entre A, B, C, D e E (podendo repetir), com pelo menos uma vogal (A ou E), seguidas de 2 algarismos distintos (de 0 a 9). Quantas etiquetas existem?

Alternativas: 2.430 · **8.820** · 9.000 · 11.250  
**Resposta: 8.820** (dígito da senha: 0)  
Resolução: Letras: total 5³ = 125; sem vogal (só B, C, D): 3³ = 27; com pelo menos uma vogal: 125 − 27 = 98. Algarismos distintos: A(10,2) = 10 · 9 = 90. Total: 98 · 90 = 8820.

**5.16** *(aparelho: FIREWALL C)*  
Quatro casais de analistas vão se sentar em 8 cadeiras enfileiradas diante do firewall C, cada casal lado a lado (a ordem dentro do casal pode variar). De quantas formas isso pode ser feito?

Alternativas: 48 · 192 · **384** · 40.320  
**Resposta: 384** (dígito da senha: 4)  
Resolução: Cada casal vira um bloco: 4 blocos se permutam em 4! = 24 ordens. Dentro de cada bloco, 2 ordens possíveis: 2⁴ = 16. Total: 24 · 16 = 384.

**5.17** *(aparelho: NÚCLEO DA AURORA)*  
O núcleo transmite pacotes de 8 bits (cada bit é 0 ou 1). Quantos pacotes têm exatamente três bits 1, sem dois bits 1 consecutivos?

Alternativas: 15 · **20** · 30 · 56  
**Resposta: 20** (dígito da senha: 0)  
Resolução: Coloque os 5 bits 0 em linha: eles criam 6 espaços (um antes, quatro entre eles e um depois). Os três 1 ficam em espaços diferentes, para não ficarem juntos: C(6,3) = 20.

**5.18** *(aparelho: FIREWALL A)*  
A senha do firewall A tem 4 letras DISTINTAS escolhidas entre A, B, C, D, E e F, e precisa conter a letra A. Quantas senhas são possíveis?

Alternativas: 120 · **240** · 300 · 360  
**Resposta: 240** (dígito da senha: 0)  
Resolução: Use o complementar. Todas com letras distintas: A(6,4) = 6 · 5 · 4 · 3 = 360. Sem a letra A: A(5,4) = 5 · 4 · 3 · 2 = 120. Com A: 360 − 120 = 240.

**5.19** *(aparelho: FIREWALL B)*  
A senha do firewall B é um anagrama da palavra SERVIDOR em que as vogais E, I e O aparecem juntas (em qualquer ordem). Quantas senhas são possíveis?

Alternativas: 360 · **2.160** · 4.320 · 20.160  
**Resposta: 2.160** (dígito da senha: 0)  
Resolução: Bloco das vogais + S, R, V, D, R = 6 elementos, com R repetida 2 vezes: 6! / 2! = 360. Ordem das vogais dentro do bloco: 3! = 6. Total: 360 · 6 = 2160.

**5.20** *(aparelho: NÚCLEO DA AURORA)*  
O último código do núcleo tem 4 algarismos de 0 a 9 (podendo repetir), com EXATAMENTE dois algarismos 7. Quantos códigos existem?

Alternativas: 81 · **486** · 600 · 1.458  
**Resposta: 486** (dígito da senha: 6)  
Resolução: Escolha as 2 posições do 7: C(4,2) = 6. As outras 2 posições recebem qualquer algarismo, menos o 7: 9 · 9 = 81. Total: 6 · 81 = 486.
