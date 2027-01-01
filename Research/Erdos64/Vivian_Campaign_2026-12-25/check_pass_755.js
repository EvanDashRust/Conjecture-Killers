// Pass 755: synthetic same-shift refinement, three-block comparisons,
// complete gap transversal arithmetic and independent unresolved residues.
"use strict";const ok=(p,m)=>{if(!p)throw Error(m)};
let seed=755;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
let transversals=0,repaired=0,periodic=0,shiftEdges=0,unresolved=0,triples=0,crossings=0,constant=0;
function complete(g){let z=0;for(const x of g.slice().sort((a,b)=>a-b)){if(x>z+1)return false;z+=x}return true}
function gaps(R,s){return R.map((x,i)=>(i+1<R.length?R[i+1]:R[0]+s)-x)}
function testWord(C){
 const s=C.length,first=new Map;for(let i=0;i<s;i++)if(!first.has(C[i]))first.set(C[i],i);
 const q=first.size;if(q<s/2)return;
 const R=[...first.values()].sort((a,b)=>a-b);if(complete(gaps(R,s))){transversals++;return}
 let fixed=false;
 for(let b=0;b<s;b++)if(!R.includes(b)){
   const V=R.map(x=>C[x]===C[b]?b:x).sort((a,b)=>a-b);
   if(complete(gaps(V,s))){fixed=true;break}
 }
 ok(fixed,"complete transversal by one swap");transversals++;repaired++;
}
function parts(n,visit,p=[0],m=0){if(p.length===n){visit(p.slice());return}for(let x=0;x<=m+1;x++){p.push(x);parts(n,visit,p,Math.max(m,x));p.pop()}}
parts(8,testWord);
for(let z=0;z<8000;z++){const s=1<<(3+rnd(4)),q=s/2+rnd(s/2+1),C=Array.from({length:q},(_,i)=>i);while(C.length<s)C.push(rnd(q));for(let i=s-1;i>0;i--){const j=rnd(i+1);[C[i],C[j]]=[C[j],C[i]]}testWord(C)}
for(let z=0;z<1300;z++){
 const h=1+rnd(18),s=1<<rnd(6),C=Array.from({length:s},()=>rnd(5));
 let D=s;while(D<=2*h)D*=2;const d=D-2*h,n=12*D+s,par=Array.from({length:n},(_,i)=>i);
 function root(i){return par[i]===i?i:par[i]=root(par[i])}
 function unite(a,b){const x=root(a),y=root(b);if(x!==y)par[x]=y}
 for(let i=0;i<n;i++)if(C[i%s]===C[(i+d)%s]){
   if(i+d<n){unite(i,i+d);shiftEdges++}
   if(i+d+D<n){unite(i,i+d+D);shiftEdges++}
 }
 const same=i=>C[i]===C[(i+d)%s]||C[i]===C[(i-d%s+s)%s];
 for(let i=d;i+D<n-d;i++)if(same(i%s)){ok(root(i)===root(i+D),"periodic lower label");periodic++}
 // Put a constant-endpoint mark at one randomly selected end of every mixed directed edge.
 // Propagate it over same-color runs, then check the unresolved slots.
 const marked=new Set;for(let i=0;i<s;i++){let j=(i+d)%s;if(C[i]!==C[j])marked.add(rnd(2)?i:j)}
 let repeat=true;while(repeat){repeat=false;for(let i=0;i<s;i++){let j=(i+d)%s;if(C[i]===C[j]&&marked.has(i)!==marked.has(j)){marked.add(i);marked.add(j);repeat=true}}}
 const U=Array.from({length:s},(_,i)=>i).filter(i=>!same(i)&&!marked.has(i));
 ok(U.length<=s/2&&U.every(i=>!U.includes((i+d)%s)),"independent unresolved slots");unresolved+=U.length;
}
// Three separated blocks: either a coordinate is constant in one block,
// or two records in different blocks differ in both coordinates.
for(let z=0;z<30000;z++){
 const L=2+rnd(6),F=Array.from({length:3},()=>Array.from({length:L},()=>[rnd(4),rnd(4)]));
 if(z%5===0)for(const p of F[1])p[0]=0;
 const c=F.some(E=>E.every(p=>p[0]===E[0][0])||E.every(p=>p[1]===E[0][1]));
 let cross=false;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(F[i].some(p=>F[j].some(q=>p[0]!==q[0]&&p[1]!==q[1])))cross=true;
 ok(c||cross,"three records");if(c)constant++;else crossings++;triples++;
}
console.log(JSON.stringify({transversals,repaired,periodic,shiftEdges,unresolved,triples,crossings,constant,scope:"synthetic finite partition and crossing controls, not a graph-order census"}));