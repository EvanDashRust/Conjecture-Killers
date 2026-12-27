// Pass 299: ordinary residue consolidation, no signed physical repetitions.
"use strict";
const assert=(b,m)=>{if(!b)throw Error(m)};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const norm=(v,g)=>((v%g)+g)%g;
function plus(A,B){let out=new Set;for(let a of A)for(let b of B)out.add(a+b);return out}
let seed=7331;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let cases=0,points=0,good=0,odd=0,exceptions=0,maxd=0;
for(let z=0;z<3000;z++){
 let H=8+rng(19),g=1+rng(Math.min(8,H)),L=g*rng(5),U=L+Math.ceil((g+2)*H/g)*g;
 let seedSet=new Set;for(let v=L;v<=U;v+=g)seedSet.add(v);
 let sets=[],n=1+rng(16);
 for(let j=0;j<n;j++){let A=new Set([0]);let step=z%3===0?gcd(g,1+rng(g)):1;for(let t=0;t<2+rng(6);t++)A.add(step*rng(Math.floor(H/step)+1));sets.push([...A])}
 let residues=new Set([0]),chosen=[],rem=sets.map((_,i)=>i);
 while(true){
  let i=rem.find(j=>{let b=new Set;for(let x of residues)for(let y of sets[j])b.add(norm(x+y,g));return b.size>residues.size});
  if(i===undefined)break;let b=new Set;for(let x of residues)for(let y of sets[i])b.add(norm(x+y,g));residues=b;chosen.push(i);rem=rem.filter(j=>j!==i);
 }
 assert(chosen.length<=g-1,"reserve count");exceptions+=chosen.length;
 let d=g;for(let i of rem)for(let v of sets[i])d=gcd(d,v);
 for(let t=0;t<g;t+=d)assert(residues.has(t),"stable residue subgroup");
 let a=Math.ceil((L+(g-1)*H)/d)*d,b=Math.floor(U/d)*d;
 assert(b-a>=H,"extension width");
 let actual=seedSet;for(let A of sets)actual=plus(actual,A);
 for(let i of rem)b+=Math.max(...sets[i]);
 for(let v=a;v<=b;v+=d){assert(actual.has(v),"actual progression");points++}
 if(d===1)good++;if(d%2===1&&d>1)odd++;maxd=Math.max(maxd,d);cases++;
}
console.log({cases,points,good,odd,exceptions,maxd});
// Pigeonhole and order-of-magnitude inequalities on exact integer regimes.
let latticeChecks=0;
for(let r=1;r<=8;r++)for(let H=5;H<=30;H++)for(let z=0;z<40;z++){
 let A=new Set([0]);for(let j=0;j<4;j++)A.add(1+rng(H));let a=[...A],s=new Set([0]);for(let j=0;j<r;j++)s=plus(s,A);
 let signed=plus(s,[...s].map(x=>-x)),w=Math.max(...a),g=a.reduce(gcd,0);
 assert(signed.size<=2*r*w/g+1,"signed width/gcd");latticeChecks++;
}
console.log({latticeChecks});

let structured=0;
for(let g of [3,5,6,9,10,12])for(let d=1;d<=g;d++)if(g%d===0){
 let H=5*g,L=0,U=(g+2)*H;
 let sets=Array.from({length:g+3},(_,i)=>[0,d,2*d+(i%4)*d]);
 let residues=new Set([0]),rem=sets.map((_,i)=>i),res=[];
 while(true){
  let i=rem.find(j=>{let n=new Set;for(let x of residues)for(let y of sets[j])n.add(norm(x+y,g));return n.size>residues.size});if(i===undefined)break;
  let n=new Set;for(let x of residues)for(let y of sets[i])n.add(norm(x+y,g));residues=n;res.push(i);rem=rem.filter(j=>j!==i);
 }
 let step=g;for(let i of rem)for(let a of sets[i])step=gcd(step,a);assert(step===d,"prescribed odd/even divisor");
 let sum=new Set;for(let v=0;v<=U;v+=g)sum.add(v);for(let A of sets)sum=plus(sum,A);
 let a=Math.ceil((L+(g-1)*H)/d)*d,b=Math.floor(U/d)*d+rem.reduce((s,i)=>s+Math.max(...sets[i]),0);
 for(let v=a;v<=b;v+=d)assert(sum.has(v),"structured progression");structured++;
}
console.log({structured});
