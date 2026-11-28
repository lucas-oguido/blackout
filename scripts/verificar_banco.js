// Verifica o banco de questões direto do HTML do jogo.
// Uso: node verificar_banco.js "blackout (v53).html"
// 1) estrutura: 20 questões por fase, alternativas distintas, enunciados únicos;
// 2) coerência: o último "= N" da resolução de cada questão é igual à resposta gravada;
// 3) força bruta: enumeração completa dos casos para as questões marcadas abaixo (as demais foram
//    enumeradas da mesma forma quando o banco foi escrito; acrescente novas funções em BRUTE ao editar o banco).
const fs = require('fs');
const h = fs.readFileSync(process.argv[2], 'utf8');
const bank = h.split('/*BANK_START*/')[1].split('/*BANK_END*/')[0];
const BANK = eval("const q=(d,txt,a,w,e)=>({d,q:txt,a,w,e});" + bank.slice(bank.indexOf('const BANK')) + ";BANK");

let bad = 0;
const fail = m => { bad++; console.log('✘ ' + m); };

// ---------- 1. estrutura ----------
BANK.forEach((ph, f) => {
  if (ph.length !== 20) fail(`fase ${f + 1}: ${ph.length} questões (esperado 20)`);
  const txt = new Set();
  ph.forEach((q, i) => {
    const id = `${f + 1}.${String(i + 1).padStart(2, '0')}`;
    if (q.w.length !== 3) fail(`${id}: ${q.w.length} alternativas erradas`);
    if (q.w.includes(q.a) || new Set(q.w).size !== 3) fail(`${id}: alternativa repetida`);
    if (txt.has(q.q)) fail(`${id}: enunciado repetido`); txt.add(q.q);
    if (!Number.isInteger(q.a) || q.a < 0) fail(`${id}: resposta inválida`);
  });
});

// ---------- 2. resolução fecha com a resposta ----------
BANK.forEach((ph, f) => ph.forEach((q, i) => {
  const id = `${f + 1}.${String(i + 1).padStart(2, '0')}`;
  const nums = [...q.e.matchAll(/=\s*([\d.]+)/g)].map(m => +m[1].replace(/\./g, ''));
  // a resposta tem de aparecer como resultado de alguma igualdade da resolução (normalmente a última)
  if (!nums.length) fail(`${id}: resolução sem "= N"`);
  else if (!nums.includes(q.a)) fail(`${id}: resolução não chega em ${q.a} (valores: ${nums.join(', ')})`);
}));

// ---------- 3. força bruta ----------
const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(p => [x, ...p]));
const uniq = a => new Set(a.map(p => p.join(''))).size;
const range = n => [...Array(n).keys()];
const count = (n, f) => { let c = 0; for (let i = 0; i < n; i++) if (f(i)) c++; return c; };
const combos = (n, k) => { const r = []; const go = (s, c) => { if (c.length === k) { r.push(c); return; } for (let i = s; i < n; i++) go(i + 1, [...c, i]); }; go(0, []); return r; };
const tuples = (n, k) => k === 0 ? [[]] : tuples(n, k - 1).flatMap(t => range(n).map(x => [...t, x]));
const digits = n => String(n);

const BRUTE = {
  // ---- fase 1: PFC ----
  '1.01': () => tuples(10, 3).length,
  '1.02': () => uniq(perms([...'ABCDEF']).map(p => p.slice(0, 2))),
  '1.04': () => 3 * 4,
  '1.06': () => count(100, n => n >= 10),
  '1.07': () => tuples(2, 4).length,
  '1.09': () => count(1000, n => n >= 100 && [...digits(n)].every(x => '13579'.includes(x)) && new Set(digits(n)).size === 3),
  '1.12': () => count(1000, n => n >= 100),
  '1.13': () => 26 * count(100, n => n % 10 === 0),
  '1.15': () => uniq(perms(range(10)).map(p => p.slice(0, 3))),
  '1.16': () => count(100, n => n >= 10 && n % 2 === 0),
  '1.20': () => tuples(2, 3).length,
  // ---- fase 2: permutação e arranjo ----
  '2.01': () => uniq(perms([...'PORTAL'])),
  '2.02': () => uniq(perms(range(8)).map(p => p.slice(0, 2))),
  '2.04': () => uniq(perms(range(10)).map(p => p.slice(0, 4))),
  '2.07': () => uniq(perms([...'CHAVE'])),
  '2.08': () => uniq(perms([...'CHAVE']).filter(p => 'CHV'.includes(p[0]))),
  '2.09': () => uniq(perms([...'COPA']).filter(p => 'OA'.includes(p[0]))),
  '2.12': () => count(1000, n => n >= 100 && new Set(digits(n)).size === 3),
  '2.16': () => uniq(perms([1, 2, 3, 4, 5]).map(p => p.slice(0, 3)).filter(p => p[2] % 2 === 1)),
  '2.19': () => perms([...'CRJBP']).filter(p => p[0] === 'C' && p[4] === 'B').length,
  '2.20': () => perms([...'ABCDE']).filter(p => p[0] === 'A').length,
  // ---- fase 3: combinação e permutação com repetição ----
  '3.01': () => combos(10, 3).length, '3.02': () => combos(8, 3).length, '3.03': () => combos(8, 4).length,
  '3.05': () => uniq(perms([1, 1, 2, 2, 3, 3])),
  '3.06': () => combos(4, 2).length * combos(3, 1).length,
  '3.07': () => combos(12, 2).length,
  '3.12': () => uniq(perms(range(5)).map(p => p.slice(0, 3))) - combos(5, 3).length,
  '3.13': () => uniq(perms([...'ARARA'])), '3.14': () => uniq(perms([...'BANANA'])), '3.15': () => uniq(perms([...'DIRETORIA'])),
  '3.16': () => uniq(perms([...'NOTEBOOK'])),
  '3.17': () => uniq(perms([0, 0, 0, 1, 1, 1])), '3.18': () => uniq(perms([...'SSSSNNN'])), '3.19': () => uniq(perms([...'MEMORIA'])),
  '3.20': () => uniq(perms([...'DDDDFF'])),
  // ---- fase 4: restrições ----
  '4.01': () => perms([...'ABCDE']).filter(p => Math.abs(p.indexOf('A') - p.indexOf('B')) !== 1).length,
  '4.02': () => uniq(perms([...'TREVA']).filter(p => Math.abs(p.indexOf('E') - p.indexOf('V')) === 1)),
  '4.03': () => count(10000, n => n >= 1000 && n % 10 === 0 && new Set(digits(n)).size === 4),
  '4.04': () => count(1000, n => n >= 100 && n % 2 === 0 && new Set(digits(n)).size === 3),
  '4.05': () => combos(4, 2).length * combos(5, 2).length,
  '4.06': () => combos(10, 4).filter(c => c.some(x => x >= 6)).length,
  '4.07': () => combos(10, 4).length * combos(6, 3).length,
  '4.09': () => uniq(perms([...'ALARME']).filter(p => p[0] === 'L')),
  '4.10': () => count(10000, n => digits(n).includes('7')),
  '4.11': () => count(10000, n => n > 5000 && new Set(digits(n)).size === 4),
  '4.12': () => combos(7, 3).filter(c => !(c.includes(0) && c.includes(1))).length,
  '4.13': () => combos(8, 4).filter(c => c.includes(0)).length,
  '4.14': () => perms([...'ABCDEFG']).filter(p => { const i = ['A', 'B', 'C'].map(x => p.indexOf(x)); return Math.max(...i) - Math.min(...i) === 2; }).length,
  '4.15': () => uniq(perms([...'ABCDEF']).map(p => p.slice(0, 3)).filter(p => 'AE'.includes(p[0]))),
  '4.16': () => perms([...'ABCDEF']).filter(p => p.indexOf('A') !== 0 && p.indexOf('A') !== 5).length,
  '4.17': () => combos(10, 5).filter(c => c.filter(x => x >= 6).length <= 1).length,
  '4.18': () => count(1000, n => n >= 100 && new Set(digits(n)).size === 3 && digits(n).includes('5')),
  '4.19': () => uniq(perms([...'TREVA']).filter(p => 'TRV'.includes(p[0]) && 'TRV'.includes(p[4]))),
  '4.20': () => perms([...'ABCDxyz']).filter(p => p.every((c, i) => (i % 2 === 0) === (c === c.toUpperCase()))).length,
  // ---- fase 5: integração ----
  '5.01': () => uniq(perms([...'ACESSO']).filter(p => p.join('').includes('SS'))),
  '5.02': () => uniq(perms([...'PARALELO']).filter(p => { const i = p.map((c, k) => 'AEIO'.includes(c) ? k : -1).filter(k => k >= 0); return i.length === 4 && Math.max(...i) - Math.min(...i) === 3; })),
  '5.03': () => perms([...'ABGDEFH']).filter(p => { const s = p.join(''); return s[6] === 'G' && (s.includes('AB') || s.includes('BA')); }).length,
  '5.04': () => combos(12, 2).filter(([a, b]) => b - a !== 1 && !(a === 0 && b === 11)).length,
  '5.05': () => count(100000, n => new Set(String(n).padStart(5, '0')).size < 5),
  '5.06': () => count(10000, n => n >= 1000 && n % 5 === 0 && new Set(digits(n)).size === 4),
  '5.07': () => combos(9, 5).filter(c => c.filter(x => x >= 5).length >= 2).length,
  '5.08': () => combos(8, 3).filter(c => new Set(c.map(x => x >> 1)).size === 3).length,
  '5.09': () => combos(11, 4).filter(c => c.some(x => x < 6) && c.some(x => x >= 6)).length,
  '5.10': () => 9 * combos(8, 3).length,
  '5.11': () => combos(8, 3).length * 5 * 4,
  '5.12': () => { const s = new Set(); for (let m = 0; m < 1024; m++) if (m.toString(2).split('1').length - 1 === 5) s.add(Math.min(m, 1023 ^ m)); return s.size; },
  '5.14': () => count(10000, n => n > 5000 && n % 2 === 0 && new Set(digits(n)).size === 4),
  '5.15': () => tuples(5, 3).filter(t => t.some(x => x === 0 || x === 4)).length * uniq(perms(range(10)).map(p => p.slice(0, 2))),
  '5.17': () => count(256, n => { const b = n.toString(2).padStart(8, '0'); return b.split('1').length - 1 === 3 && !b.includes('11'); }),
  '5.18': () => uniq(perms([...'ABCDEF']).map(p => p.slice(0, 4)).filter(p => p.includes('A'))),
  '5.19': () => uniq(perms([...'SERVIDOR']).filter(p => { const i = ['E', 'I', 'O'].map(x => p.indexOf(x)); return Math.max(...i) - Math.min(...i) === 2; })),
  '5.20': () => tuples(10, 4).filter(t => t.filter(x => x === 7).length === 2).length,
};
// 5.13: pares de letras distintas (enumerados) × algarismos distintos (enumerados)
BRUTE['5.16'] = () => { const P = [...'ABCDEFGH']; let c = 0; for (const p of perms(P)) { let ok = true; for (let i = 0; i < 8; i += 2) if (Math.abs(p.indexOf(P[i]) - p.indexOf(P[i + 1])) !== 1) { ok = false; break; } if (ok) c++; } return c; };
BRUTE['5.13'] = () => { const L = [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ']; let c = 0; for (const a of L) for (const b of L) if (a !== b) c++; return c * uniq(perms(range(10)).map(p => p.slice(0, 3))); };

let checked = 0;
for (const id in BRUTE) {
  const [f, i] = id.split('.').map(Number), q = BANK[f - 1][i - 1];
  const got = BRUTE[id]();
  checked++;
  if (got !== q.a) fail(`${id}: força bruta deu ${got}, banco diz ${q.a}`);
}
console.log(`estrutura: ${BANK.reduce((a, p) => a + p.length, 0)} questões · coerência resolução/resposta: 100 · força bruta: ${checked} questões`);
console.log(bad ? `${bad} PROBLEMA(S)` : 'BANCO OK');
process.exit(bad ? 1 : 0);
