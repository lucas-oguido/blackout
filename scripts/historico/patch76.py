# v75 -> v76: versão final: botões de teste/pular removidos; materiais de estudo reescritos (explicação breve + exemplo).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new,count=1):
    global s
    n=s.count(old); assert n==count,(n,old[:90])
    s=s.replace(old,new)
# 1) sem botões de pular (pergunta, abertura, outro final)
R("  DEBUG_SKIP:true,","  DEBUG_SKIP:false,")
R("si.style.display=(CFG.DEBUG_SKIP||played)?'inline-block':'none';si.textContent=CFG.DEBUG_SKIP?'PULAR ABERTURA (TESTE)':'PULAR ABERTURA';","si.style.display='none';   // botão de pular removido na versão final")
R("sf.style.display=(CFG.DEBUG_SKIP||Object.keys(seen).length)?'inline-block':'none';sf.textContent=CFG.DEBUG_SKIP?'IR PARA O FINAL (TESTE)':'VER O OUTRO FINAL';","sf.style.display='none';")
# 2) materiais de estudo
a=s.index("const MATERIAL=[");b=s.index("];\n\nconst MAT_N")+2
M=[
[('LIVRO — Princípio Fundamental da Contagem',
 "<p>Quando uma tarefa tem <b>etapas uma após a outra</b>, multiplique o número de opções de cada etapa.</p><p><code>n₁ · n₂ · ... · nₖ</code></p><h3>Exemplo</h3><p>Um cadeado tem 2 letras (A, B, C ou D, podendo repetir) e depois 1 dígito (0 a 9).</p><p>4 · 4 · 10 = <b>160</b> códigos.</p>"),
 ('COMPUTADOR — PFC na prática: senhas e números',
 "<p>Desenhe uma casa para cada etapa, escreva as opções de cada uma <b>começando pela que tem restrição</b> e multiplique. \"E\" multiplica; \"OU\" (casos separados) soma.</p><h3>Exemplo</h3><p>Números de 3 algarismos que terminam em 5:</p><ul><li>última casa: 1 opção (o 5);</li><li>1ª casa: 9 opções (não aceita o 0);</li><li>casa do meio: 10 opções.</li></ul><p>9 · 10 · 1 = <b>90</b>.</p>")],
[('FICHÁRIO DO RH — Fatorial e permutação simples',
 "<p>Fatorial: <code>n! = n · (n−1) · ... · 2 · 1</code> (3! = 6, 4! = 24, 5! = 120). A permutação simples é o número de formas de <b>ordenar n elementos diferentes</b>: <code>Pₙ = n!</code></p><h3>Exemplo</h3><p>Anagramas de FAROL (5 letras diferentes): 5! = <b>120</b>.</p><p>Com restrição, preencha primeiro a casa restrita. Anagramas de LIVRO começando por vogal (I ou O): 2 · 4! = <b>48</b>.</p>"),
 ('LIVRO DA MESA DO CHEFE — Arranjo simples',
 "<p>Escolher <b>p</b> entre <b>n</b> elementos e <b>ordená-los</b> (a ordem muda o resultado: pódio, cargos, senha sem repetir):</p><p><code>A(n,p) = n! / (n−p)!</code></p><h3>Exemplo</h3><p>Pódio (1º, 2º e 3º lugar) com 9 corredores: 3 fatores, começando em 9 e descendo.</p><p>A(9,3) = 9 · 8 · 7 = <b>504</b>.</p>")],
[('ATA DA REUNIÃO — Combinação simples',
 "<p>Escolher <b>p</b> entre <b>n</b> elementos <b>sem importar a ordem</b> (comissão, grupo, equipe sem cargos):</p><p><code>C(n,p) = n! / ( p! · (n−p)! )</code></p><h3>Exemplo</h3><p>Comissão de 3 pessoas entre 11: multiplique 3 fatores descendo de 11 e divida por 3!.</p><p>C(11,3) = (11 · 10 · 9) / 6 = <b>165</b>.</p><p>Atalho: C(n,p) = C(n, n−p).</p>"),
 ('ARQUIVO DO DIRETOR — Permutação com repetição e grupos',
 "<p>Ordenar n elementos em que alguns são <b>iguais</b>: <code>n! / (a! · b! · ...)</code>, em que a, b, ... são quantas vezes cada elemento se repete.</p><h3>Exemplo</h3><p>Anagramas de CASA (o A aparece 2 vezes): 4! / 2! = <b>12</b>.</p><p>Para \"2 de um grupo <b>e</b> 1 de outro\", multiplique as combinações: 5 homens e 4 mulheres, 2 homens e 1 mulher: C(5,2) · C(4,1) = 10 · 4 = <b>40</b>.</p>")],
[('CADERNO DO VIGIA — Exatamente, pelo menos e no máximo',
 "<ul><li><b>Exatamente k:</b> multiplique as combinações de cada grupo.</li><li><b>Pelo menos 1:</b> total − (nenhum).</li><li><b>No máximo k:</b> some os casos 0, 1, ..., k.</li></ul><h3>Exemplo</h3><p>7 pessoas (3 médicos e 4 enfermeiros), comissão de 3 com <b>pelo menos 1 médico</b>:</p><p>Total: C(7,3) = 35. Sem nenhum médico: C(4,3) = 4.</p><p>35 − 4 = <b>31</b>.</p>"),
 ('MANUAL DE EMERGÊNCIA — Restrições em números, filas e anagramas',
 "<ul><li><b>Juntos:</b> trate o grupo como um bloco e multiplique pelas trocas internas.</li><li><b>Não juntos:</b> total − juntos.</li><li><b>Números:</b> comece pela casa mais restrita.</li></ul><h3>Exemplo</h3><p>5 pessoas em fila, com Lia e Davi <b>sempre juntos</b>: bloco (Lia+Davi) com 4 elementos, 4! = 24, vezes 2 trocas dentro do bloco.</p><p>24 · 2 = <b>48</b>. Se não podem ficar juntos: 120 − 48 = <b>72</b>.</p>")],
[('UNIDADE DE BACKUP — Revisão: qual ferramenta usar?',
 "<ul><li><b>Etapas seguidas</b> → PFC: multiplique as opções.</li><li><b>Ordenar todos (distintos)</b> → <code>n!</code></li><li><b>Ordenar com repetidos</b> → <code>n! / (a! · b! · ...)</code></li><li><b>Escolher p de n, ordem importa</b> → arranjo <code>A(n,p)</code></li><li><b>Escolher p de n, ordem não importa</b> → combinação <code>C(n,p)</code></li></ul><h3>Exemplo</h3><p>Comissão de 3 entre 6 pessoas e, depois, escolher um presidente entre os 3: C(6,3) · 3 = 20 · 3 = <b>60</b>.</p>"),
 ('CONSOLE DE MANUTENÇÃO — Estratégia para problemas difíceis',
 "<ul><li>A ordem importa? Há repetição? Há grupos?</li><li>\"Pelo menos\" → tente o complementar.</li><li>Separe em casos que não se misturam e some.</li><li>Confira zeros à esquerda, repetições e itens \"juntos\".</li></ul><h3>Exemplo</h3><p>3 casais, comissão de 2 pessoas <b>sem nenhum casal</b>:</p><p>C(6,2) − 3 = 15 − 3 = <b>12</b>.</p>")]
]
lines=["const MATERIAL=["]
for i,ph in enumerate(M):
    lines.append("[ // Fase %d"%(i+1))
    for t,h in ph: lines.append(" {title:'%s',html:`%s`},"%(t,h))
    lines[-1]=lines[-1][:-1]
    lines.append("]"+("," if i<4 else ""))
lines.append("];")
s=s[:a]+"\n".join(lines)+s[b:]
s=s.replace('(v75)','(v76)')
open(dst,'w',encoding='utf-8').write(s)
