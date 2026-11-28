const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');
const cut=(a,b)=>h.slice(h.indexOf(a),h.indexOf(b,h.indexOf(a)));
const obstSrc=cut('function consoleRects()','const feetBox');
const nodesSrc=cut('const NODES=[','];')+'];';
const [OBST,NODES]=eval(obstSrc+nodesSrc+";[OBST,NODES]");
// pontos de estudo e registros de cada sala, lidos do ROOMS
const roomsSrc=cut('const ROOMS=[','const LORE_N');
const blocks=roomsSrc.split(/\{name:'/).slice(1);
const feet=(x,y)=>[x+4,y+26,18,13];
const SPAWN=[[503,262],[470,300],[470,390],[470,390],[470,390]];
let bad=0;
blocks.forEach((b,r)=>{
 const pts=[];
 NODES[r].forEach((n,i)=>pts.push({n:'aparelho '+n.name,x:n.x,y:n.y,r:80}));
 if(r<4)pts.push({n:'porta',x:930,y:270,r:110});
 for(const m of b.matchAll(/study:\[(.*?)\],\n/gs)){for(const s of m[1].matchAll(/x:(\d+),y:(\d+)/g))pts.push({n:'estudo',x:+s[1],y:+s[2],r:85})}
 for(const m of b.matchAll(/\{x:(\d+),y:(\d+),mx:/g))pts.push({n:'registro',x:+m[1],y:+m[2],r:62});
 const hits=(x,y)=>{const f=feet(x,y);return OBST[r].some(o=>f[0]<o[0]+o[2]&&f[0]+f[2]>o[0]&&f[1]<o[1]+o[3]&&f[1]+f[3]>o[1])};
 const ST=2,seen=new Set(),q=[];const key=(x,y)=>x+','+y;
 const starts=[SPAWN[r],[100,258]];
 for(const s0 of starts){if(!hits(s0[0],s0[1])){seen.add(key(s0[0],s0[1]));q.push(s0)}else console.log(`sala ${r+1}: ponto inicial ${s0} DENTRO de obstáculo`)}
 while(q.length){const [x,y]=q.pop();for(const [dx,dy] of [[ST,0],[-ST,0],[0,ST],[0,-ST]]){const nx=x+dx,ny=y+dy;if(nx<38||nx>905||ny<50||ny>480)continue;const k=key(nx,ny);if(seen.has(k)||hits(nx,ny))continue;seen.add(k);q.push([nx,ny])}}
 const cells=[...seen].map(k=>k.split(',').map(Number));
 const free=cells.length;
 pts.forEach(pt=>{let best=1e9;for(const [x,y] of cells){const d=Math.hypot(x+12-pt.x,y+12-pt.y);if(d<best)best=d}
  const ok=best<pt.r;if(!ok)bad++;console.log(`sala ${r+1} · ${pt.n} (${pt.x},${pt.y}) raio ${pt.r}: menor distância ${best.toFixed(0)} ${ok?'OK':'✘ INALCANÇÁVEL'}`)});
 console.log(`sala ${r+1}: ${free} posições alcançáveis\n`);
});
console.log(bad?`${bad} PROBLEMA(S)`:'TUDO ALCANÇÁVEL');
