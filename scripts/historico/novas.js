// confere por força bruta as 10 questões que substituem enunciados muito parecidos
const perms=a=>a.length<=1?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p]));
const uniq=a=>new Set(a.map(p=>p.join(''))).size;
const combos=(n,k)=>{const r=[];const go=(s,c)=>{if(c.length===k){r.push(c);return}for(let i=s;i<n;i++)go(i+1,[...c,i])};go(0,[]);return r};
const T={};
// F1 q09: números de 3 algarismos ímpares distintos
{let c=0;for(let n=100;n<1000;n++){const d=String(n);if([...d].every(x=>'13579'.includes(x))&&new Set(d).size===3)c++}T['F1q09']=[c,60]}
// F1 q13: 1 letra + 2 algarismos, terminando em 0
{let c=0;for(let l=0;l<26;l++)for(let a=0;a<10;a++)for(let b=0;b<10;b++)if(b===0)c++;T['F1q13']=[c,260]}
// F2 q09: anagramas de COPA começando por vogal
T['F2q09']=[perms([...'COPA']).filter(p=>'OA'.includes(p[0])).length,12];
// F2 q16: PIN 3 algarismos distintos de 1..5 terminando em ímpar
{let c=0;for(const p of perms([1,2,3,4,5]))c+=0;const s=new Set();for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let d=1;d<=5;d++)if(a!==b&&b!==d&&a!==d&&d%2===1)s.add(''+a+b+d);T['F2q16']=[s.size,36]}
// F2 q19: fila de 5 com Cláudia 1ª e Bruno último
T['F2q19']=[perms([...'CRJBP']).filter(p=>p[0]==='C'&&p[4]==='B').length,6];
// F3 q05: códigos de 6 dígitos com dois 1, dois 2, dois 3
T['F3q05']=[uniq(perms([1,1,2,2,3,3])),90];
// F3 q16: anagramas de NOTEBOOK
T['F3q16']=[uniq(perms([...'NOTEBOOK'])),6720];
// F5 q03: 7 servidores, Alfa e Beta juntos, Gama na ponta direita
{let c=0;for(const p of perms([...'ABGDEFH'])){const s=p.join('');if(s[6]==='G'&&(s.includes('AB')||s.includes('BA')))c++}T['F5q03']=[c,240]}
// F5 q14: anagramas de FIREWALL que começam por F e terminam por L
{const s=new Set();for(const p of perms([...'FIREWALL'])){const t=p.join('');if(t[0]==='F'&&t[7]==='L')s.add(t)}T['F5q14']=[s.size,720]}
// F5 q18: 4 letras distintas de A..F contendo A
{let c=0;for(const p of perms([...'ABCDEF']))c+=0;const s=new Set();for(const p of perms([...'ABCDEF'])){const t=p.slice(0,4).join('');if(t.includes('A'))s.add(t)}T['F5q18']=[s.size,240]}
let ok=true;for(const k in T){const [got,exp]=T[k];const m=got===exp;ok&=m;console.log(k,got,m?'✔':'✘ esperado '+exp)}
console.log(ok?'TODAS CONFEREM':'HÁ ERRO');
