#!/usr/bin/env python3
"""Gera o documento do banco de questões LENDO o banco direto do HTML do jogo (fonte única).
Uso: python3 gerar_banco.py "blackout (v53).html" saida/
Produz: banco-de-questoes.md, banco-de-questoes.html (e, se o Chrome existir, banco-de-questoes.pdf).
"""
import json, re, subprocess, sys, os, html, shutil

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
h = open(src, encoding='utf-8').read()
bank = h.split('/*BANK_START*/')[1].split('/*BANK_END*/')[0]
js = "const q=(d,txt,a,w,e)=>({d,q:txt,a,w,e});\n" + bank[bank.index('const BANK'):] + "\nconsole.log(JSON.stringify(BANK));"
BANK = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)

def lst(name):  # lê uma lista de strings do CFG
    m = re.search(name + r":\[(.*?)\]", h); return [x.strip().strip("'") for x in m.group(1).split(',')]
LEVELS, TOPICS = lst('LEVELS'), lst('TOPICS')
ROOMS = re.findall(r"\{name:'(\d\d — [^']+)'", h)[:5]
NODES = [re.findall(r"name:'([^']+)'", blk) for blk in re.findall(r"\[ \{name:.*?\} \]", h.split('const NODES=[')[1].split('];')[0], re.S)]
ver = re.search(r"\((v\d+)\)", os.path.basename(src)); ver = ver.group(1) if ver else ''

fmt = lambda n: f"{n:,}".replace(',', '.')
md = [f"# BLACKOUT — Banco de Questões ({ver})", "",
      "**Disciplina:** Matemática Discreta · **Tema:** Análise Combinatória · **Projeto 2**  ",
      "**Autores:** Lucas Oguido e Luisa Lulu — Ciência de Dados e IA, UTFPR Londrina", "",
      "## Como o banco funciona no jogo", "",
      "- 5 fases, com **1-2-2-3-4 acertos** necessários (12 no total). Cada acerto retoma um aparelho e revela um dígito da senha da porta (o último algarismo da resposta).",
      "- Cada fase tem um banco de **20 questões**. A questão é sorteada entre as ainda não usadas na fase; só há repetição depois que as 20 forem usadas.",
      "- Ao errar, o jogador vê a resposta certa com a resolução e recebe outra questão; os acertos anteriores são mantidos. Cada erro soma +5% ao upload da AURORA (condição de derrota: upload 100%).",
      "- As alternativas erradas foram construídas a partir de erros comuns (somar em vez de multiplicar, usar arranjo onde é combinação, esquecer a repetição etc.).",
      "- Verificação (`scripts/verificar_banco.js`): as 100 resoluções fecham no mesmo valor da resposta gravada; 75 questões são ainda conferidas por enumeração completa dos casos (força bruta) e as 25 restantes são produtos diretos do PFC já explícitos na resolução.", "",
      "| Fase | Setor | Nível | Conteúdo | Acertos |", "|---|---|---|---|---|"]
for i in range(5):
    md.append(f"| {i+1} | {ROOMS[i][5:]} | {LEVELS[i]} | {TOPICS[i]} | {len(NODES[i])} |")
md.append("")
for f, ph in enumerate(BANK):
    md += [f"## Fase {f+1} — {ROOMS[f][5:]} — {LEVELS[f]}: {TOPICS[f]}", ""]
    for i, q in enumerate(ph):
        dev = NODES[f][q['d']] if q['d'] is not None else 'sala em geral'
        opts = sorted([q['a']] + q['w'])
        md += [f"**{f+1}.{i+1:02d}** *(aparelho: {dev})*  ", q['q'], "",
               "Alternativas: " + " · ".join(f"**{fmt(o)}**" if o == q['a'] else fmt(o) for o in opts) + "  ",
               f"**Resposta: {fmt(q['a'])}** (dígito da senha: {q['a'] % 10})  ", f"Resolução: {q['e']}", ""]
open(os.path.join(out, 'banco-de-questoes.md'), 'w', encoding='utf-8').write("\n".join(md))

# HTML para impressão (PDF via Chrome headless)
def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t); t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t
body = []
for line in md:
    if line.startswith('# '): body.append(f"<h1>{html.escape(line[2:])}</h1>")
    elif line.startswith('## '): body.append(f"<h2>{html.escape(line[3:])}</h2>")
    elif line.startswith('|'):
        cells = [c.strip() for c in line.strip('|').split('|')]
        if set(cells[0]) <= set('-'): continue
        tag = 'th' if cells[0] == 'Fase' else 'td'
        body.append("<tr>" + "".join(f"<{tag}>{html.escape(c)}</{tag}>" for c in cells) + "</tr>")
    elif line.startswith('- '): body.append(f"<li>{inline(line[2:])}</li>")
    elif line.strip() == '': body.append("")
    else:
        body.append(f"<p>{inline(line.rstrip(' '))}</p>")
doc = "\n".join(body)
doc = re.sub(r"(<tr>.*?</tr>\n?)+", lambda m: "<table>" + m.group(0) + "</table>", doc, flags=re.S)
doc = re.sub(r"(<li>.*?</li>\n?)+", lambda m: "<ul>" + m.group(0) + "</ul>", doc, flags=re.S)
css = """body{font-family:Georgia,'DejaVu Serif',serif;font-size:11pt;line-height:1.45;color:#111;margin:0}
h1{font-size:22pt;margin:0 0 6pt;color:#3a1262}h2{font-size:14pt;margin:18pt 0 6pt;color:#3a1262;border-bottom:1px solid #c9b8e8;padding-bottom:3pt;page-break-after:avoid}
p{margin:3pt 0}p+p{margin-top:2pt}ul{margin:4pt 0 8pt 16pt;padding:0}li{margin:2pt 0}
table{border-collapse:collapse;margin:8pt 0;font-size:10pt}th,td{border:1px solid #bbb;padding:3pt 7pt;text-align:left}th{background:#ece4f8}
p b{color:#1a0630}@page{size:A4;margin:18mm 16mm}
.q{page-break-inside:avoid;margin:8pt 0 10pt;padding:6pt 8pt;border-left:3px solid #c9b8e8}"""
# agrupa cada questão num bloco que não quebra entre páginas
doc = re.sub(r"(<p><b>\d\.\d\d</b>.*?)(?=<p><b>\d\.\d\d</b>|<h2>|$)", r'<div class="q">\1</div>', doc, flags=re.S)
page = f"<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><title>BLACKOUT — Banco de Questões</title><style>{css}</style></head><body>{doc}</body></html>"
open(os.path.join(out, 'banco-de-questoes.html'), 'w', encoding='utf-8').write(page)

chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chrome')
if chrome:
    subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    f"--print-to-pdf={os.path.join(out, 'banco-de-questoes.pdf')}", os.path.abspath(os.path.join(out, 'banco-de-questoes.html'))],
                   capture_output=True)
    print('PDF gerado' if os.path.exists(os.path.join(out, 'banco-de-questoes.pdf')) else 'PDF não gerado')
print(f"banco: {sum(len(p) for p in BANK)} questões em {len(BANK)} fases → {out}")
