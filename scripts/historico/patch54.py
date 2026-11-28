# v53 -> v54: tela inicial mais enxuta (sem dicas de teclas e sem créditos, que já aparecem abaixo do jogo).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(old,new):
    global s
    assert s.count(old)==1,old[:80]
    s=s.replace(old,new)
R(''' <p style="color:#aab8b6;font-size:11px">WASD / SETAS — mover · E — interagir · ENTER — avançar texto · M — silenciar<br>Use fones. Livros e computadores espalhados pelos setores trazem material de estudo.</p>\n''','')
R('''\n <p class="credits"><b>Lucas Oguido</b> e <b>Luisa Lulu</b> · Ciência de Dados e IA — UTFPR Londrina<br>Matemática Discreta · Projeto 2 · Análise Combinatória</p></div></div>''','</div></div>')
# no celular a moldura do jogo é baixa (16:9): a tela inicial passa a usar a janela inteira, sem rolagem
R('.screen>.box{margin:auto}','.screen>.box{margin:auto}\n@media(max-width:700px){#mStart{position:fixed;padding:10px}#mStart h4{margin:4px 0 12px;letter-spacing:.2em}#mStart p{margin:6px 0}#mStart input:not([type=checkbox]){margin:4px 0 10px}}')
s=s.replace('(v53)','(v54)')
open(dst,'w',encoding='utf-8').write(s)
