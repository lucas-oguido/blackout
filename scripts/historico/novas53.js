// confere por força bruta as 5 questões novas da fase 5 (v53)
const perms=a=>a.length<=1?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p]));
const T={};
// N1: anagramas de PARALELO com as vogais juntas
{const s=new Set();for(const p of perms([...'PARALELO'])){const t=p.join('');if(/^[^AEIOU]*[AEIOU]+[^AEIOU]*$/.test(t)&&[...t].filter(c=>'AEIOU'.includes(c)).length===4)s.add(t)}T['N1']=s.size}
// N2: dividir 10 em 2 equipes de 5 sem nome
{const seen=new Set();for(let m=0;m<1024;m++){if(m.toString(2).split('1').length-1!==5)continue;const a=m,b=1023^m;seen.add(Math.min(a,b)+'-'+Math.max(a,b))}T['N2']=seen.size}
// N3: 4 algarismos distintos, pares, maiores que 5000
{let c=0;for(let n=5001;n<10000;n++){const d=String(n);if(new Set(d).size===4&&n%2===0)c++}T['N3']=c}
// N4: 4 casais em fila, cada casal lado a lado
{const P=[...'ABCDEFGH'];let c=0;for(const p of perms(P)){let ok=true;for(let i=0;i<8;i+=2){const x=p.indexOf(P[i]),y=p.indexOf(P[i+1]);if(Math.abs(x-y)!==1){ok=false;break}}if(ok)c++}T['N4']=c}
// N5: 8 bits, exatamente 3 uns, sem dois uns consecutivos
{let c=0;for(let n=0;n<256;n++){const b=n.toString(2).padStart(8,'0');if(b.split('1').length-1===3&&!b.includes('11'))c++}T['N5']=c}
console.log(T)
