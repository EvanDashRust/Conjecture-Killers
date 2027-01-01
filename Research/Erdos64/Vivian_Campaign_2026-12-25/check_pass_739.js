// Pass 739: exact structural controls and elementary expansion arithmetic.
// Structured examples are not dyadic-free counterexample searches.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=739;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const graph=n=>Array.from({length:n},()=>new Set());
function add(G,a,b){if(a!==b){G[a].add(b);G[b].add(a)}}
function giant(G,deleted){
 const W=new Set(G.map((_,i)=>i).filter(i=>!deleted.has(i)));let comps=[];
 while(W.size){const v=W.values().next().value,q=[v];W.delete(v);
  for(let i=0;i<q.length;i++)for(const w of G[q[i]])if(W.delete(w))q.push(w);
  comps.push(q);
 }
 const g=comps.find(s=>2*s.length>G.length);return g?new Set(g):null;
}
const subset=(A,B)=>[...A].every(x=>B.has(x));
const disjoint=(A,B)=>[...A].every(x=>!B.has(x));
let pairs=0,nested=0,separate=0,bodies=0;
function test(G,cs){
 let rs=[];
 for(let C of cs){let V=giant(G,C);if(!V)continue;let R=new Set(G.map((_,i)=>i).filter(i=>!V.has(i)));rs.push([C,V,R]);bodies++;}
 for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){
  const [C,V,R]=rs[i],[D,W,S]=rs[j];assert(disjoint(C,D),"donors overlap");
  assert(subset(R,S)||subset(S,R)||disjoint(R,S),"laminar");
  if(subset(S,R)) {assert(disjoint(C,S),"strict body separation");nested++;}
  else if(subset(R,S)){assert(disjoint(D,R),"strict body separation");nested++;}
  else separate++;
  pairs++;
 }
 return rs;
}
for(let sample=0;sample<400;sample++){
 const n=20+rng(25),G=graph(n);
 for(let i=1;i<n;i++)add(G,i,rng(i));
 for(let i=0;i<n*2;i++)if(rng(4)===0)add(G,rng(n),rng(n));
 const used=new Set(),cs=[];
 for(let i=0;i<n;i++)if(!used.has(i)&&rng(3)===0){
  let q=[i],sz=1+rng(4);used.add(i);
  for(let v=0;v<q.length&&q.length<sz;v++)for(let w of G[q[v]])if(!used.has(w)&&q.length<sz){q.push(w);used.add(w)}
  cs.push(new Set(q));
 }
 test(G,cs);
}
let chainCases=0,arcChoices=0;
for(let k=2;k<=18;k++){
 const sizes=Array.from({length:k},(_,i)=>5+(i%3)),L=sizes.reduce((a,b)=>a+b,0),core=2*L+5,G=graph(L+core);
 for(let i=L;i<L+core;i++)add(G,i,L+(i-L+1)%core);
 let C=[],offset=0;
 for(let n of sizes){let q=Array.from({length:n},(_,i)=>offset+i);C.push(q);for(let i=0;i<n;i++)add(G,q[i],q[(i+1)%n]);offset+=n;}
 for(let i=0;i+1<k;i++)add(G,C[i][2],C[i+1][0]);add(G,L,C[0][0]);
 const rs=test(G,C.map(x=>new Set(x)));
 assert(rs.length===k,"all chain giants");
 for(let i=0;i+1<k;i++)assert(subset(rs[i+1][2],rs[i][2]),"nested chain");
 // Path from deepest donor to main region through arbitrary direction on each outer donor.
 for(let trial=0;trial<30;trial++){
  let path=[C[k-1][0]];
  for(let i=k-2;i>=0;i--){
   const a=C[i],n=a.length;path.push(a[2]);let dir=rng(2)?1:-1,cur=2;
   while(cur!==0){cur=(cur+n+dir)%n;path.push(a[cur]);}
   arcChoices++;
  }
  path.push(L);
  assert(new Set(path).size===path.length,"simple arc choices");
  for(let i=1;i<path.length;i++)assert(G[path[i]].has(path[i-1]),"actual path");
  chainCases++;
 }
}
console.log("Pocket geometry: "+bodies+" eligible connected donors, "+pairs+" disjoint-donor pairs; "+nested+" nested, "+separate+" separated. "+chainCases+" actual chain paths, "+arcChoices+" independently chosen arcs.");
const kappa=1/10000,f=t=>kappa/(1+Math.log(t)),alpha=u=>kappa*Math.log(4/3)/(6*(1+Math.log(u))**2);
let expansion=0,regeneration=0,inversion=0;
for(let j=2;j<=10000;j+=17){
 const u=j,al=alpha(u);
 assert(f(3*u/4)-f(u)+1e-16>=6*al,"overlap expansion slope");expansion++;
 const d=al*u/20000,loss=d+d/al;
 assert(loss<=u/10000&&3*u/10000+3*loss<=(u-loss)/1000,"regeneration cancellation");regeneration++;
 const A=(3+ j%37)/kappa,t=2*A*(1+Math.log(2*A));
 assert(t/(1+Math.log(t))>=A,"pocket inversion");inversion++;
}
console.log("Expansion slope "+expansion+", regeneration arithmetic "+regeneration+", closure inverse "+inversion+" checks passed.");
console.log("All deterministic controls passed; no graph census or end-to-end proof of the imported terminal theorem.");
