# v52 -> v53: fase 5 mais exigente (5 questões simples/repetidas trocadas por questões de integração).
import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
NEW={
 'q(0,"A chave do firewall A é um anagrama da palavra PROTOCOL':
 ' q(0,"Os logs do firewall A são anagramas da palavra PARALELO em que as 4 vogais aparecem juntas, em qualquer ordem. Quantos anagramas assim existem?",720,[2880, 1440, 360],"As vogais A, A, E, O formam um bloco. Dentro do bloco: 4! / 2! = 12 ordens (o A se repete). Bloco + P, R, L, L = 5 elementos, com L repetida 2 vezes: 5! / 2! = 60. Total: 12 · 60 = 720."), // 02 · firewall A',
 'q(2,"A última senha do firewall C é um anagrama da palavra AURORA':
 ' q(2,"Os 10 técnicos do firewall C serão divididos em 2 equipes de 5 pessoas. As equipes NÃO têm nome (trocar uma pela outra não muda a divisão). De quantas formas a divisão pode ser feita?",126,[252, 63, 120],"Escolher uma equipe de 5 entre 10: C(10,5) = 252. Mas escolher a equipe X (e deixar Y com o resto) dá a mesma divisão que escolher Y, então cada divisão foi contada 2 vezes: 252 / 2 = 126."), // 12 · firewall C',
 'q(0,"Os logs do firewall A foram salvos com anagramas da palavra FIREWALL':
 ' q(0,"O firewall A aceita códigos de 4 algarismos DISTINTOS que sejam PARES e MAIORES que 5000. Quantos códigos são aceitos?",1288,[1260, 1120, 2520],"Separe pela casa restrita (a última). Termina em 0: milhar 5 a 9 (5) · 8 · 7 = 280. Termina em 2 ou 4: milhar 5 a 9 (5 opções, sem conflito) · 8 · 7 = 280 cada, total 560. Termina em 6 ou 8: milhar tem 4 opções (o 6 ou o 8 já foi usado) · 8 · 7 = 224 cada, total 448. Soma: 280 + 560 + 448 = 1288."), // 14 · firewall A',
 'q(2,"Sete pessoas vão se sentar em 7 cadeiras enfileiradas diante do firewall C.':
 ' q(2,"Quatro casais de analistas vão se sentar em 8 cadeiras enfileiradas diante do firewall C, cada casal lado a lado (a ordem dentro do casal pode variar). De quantas formas isso pode ser feito?",384,[48, 192, 40320],"Cada casal vira um bloco: 4 blocos se permutam em 4! = 24 ordens. Dentro de cada bloco, 2 ordens possíveis: 2⁴ = 16. Total: 24 · 16 = 384."), // 16 · firewall C',
 'q(3,"O núcleo transmite pacotes de 8 bits':
 ' q(3,"O núcleo transmite pacotes de 8 bits (cada bit é 0 ou 1). Quantos pacotes têm exatamente três bits 1, sem dois bits 1 consecutivos?",20,[56, 30, 15],"Coloque os 5 bits 0 em linha: eles criam 6 espaços (um antes, quatro entre eles e um depois). Os três 1 ficam em espaços diferentes, para não ficarem juntos: C(6,3) = 20."), // 17 · núcleo',
}
lines=s.split('\n')
for key,new in NEW.items():
    idx=[i for i,l in enumerate(lines) if l.lstrip().startswith(key)]
    assert len(idx)==1,(key,len(idx))
    lines[idx[0]]=new
s='\n'.join(lines)
s=s.replace('(v52)','(v53)')
open(dst,'w',encoding='utf-8').write(s)
