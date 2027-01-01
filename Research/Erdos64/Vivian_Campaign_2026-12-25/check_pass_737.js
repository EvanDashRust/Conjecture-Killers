// Pass 737: actual short-cycle deletion and irregular Moore arithmetic controls.
// These graphs test deletion/accounting, not Erdős #64 counterexamples.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=737;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function graph(n){return Array.from({length:n},()=>new Set())}
function add(G,a,b){assert(a!==b&&!G[a].has(b),"bad edge");G[a].add(b);G[b].add(a)}
function edgeList(G){let out=[];for(let i=0;i<G.length;i++)for(let j of G[i])if(i<j)out.push([i,j]);return out}
function subgraph(G,V){let K=graph(G.length);for(const [a,b] of edgeList(G))if(V.has(a)&&V.has(b))add(K,a,b);return K}
function shortestCycle(G,V){
 let best=null;
 for(const [a,b] of edgeList(G)){
  if(!V.has(a)||!V.has(b))continue;
  let par=new Map([[a,-1]]),q=[a];
  for(let i=0;i<q.length&&!par.has(b);i++)for(const j of G[q[i]]){
   if((q[i]===a&&j===b)||(q[i]===b&&j===a)||!V.has(j)||par.has(j))continue;
   par.set(j,q[i]);q.push(j);
  }
  if(par.has(b)){let P=[];for(let v=b;v!==-1;v=par.get(v))P.push(v);if(!best||P.length<best.length)best=P}
 }
 return best;
}
function induced(G,C){
 let edges=0,S=new Set(C);for(const v of C)for(const x of G[v])if(S.has(x))edges++;
 return edges===2*C.length;
}
const Z=(G,V)=>[...V].reduce((s,v)=>s+Math.max(0,3-G[v].size),0);
function rcut(m){let r=0,a=1n,b=1n;while(a<BigInt(m+1)*b){a*=3n;b*=2n;r++}return r}
let cases=0,cycles=0,shared=0,moore=0,defectCases=0;
for(let i=0;i<180;i++){
 let base=12+2*rng(9),hubs=1+rng(3),G=graph(base+hubs);
 for(let v=0;v<base;v++)add(G,v,(v+1)%base);
 // Degree-three low cycle sites, independently assigned to nonadjacent high hubs.
 let defect=(i%3===0)?rng(base):-1;
 for(let v=0;v<base;v++)if(v!==defect)add(G,v,base+(v%hubs));
 if(G.some(x=>x.size<2)||G.filter(x=>x.size<3).length>1||edgeList(G).some(([a,b])=>G[a].size>3&&G[b].size>3))continue;
 if(defect>=0)defectCases++;
 let U=new Set(),start=rng(base),size=1+rng(base-1);
 for(let j=0;j<size;j++)U.add((start+j)%base);
 if(i%2===0)for(let v=base;v<G.length;v++)if(rng(2))U.add(v);
 let B=new Set();for(const v of U)for(const w of G[v])if(!U.has(w))B.add(w);
 if(!B.size)continue;
 let W=new Set([...U,...B]),u=U.size,b=B.size,m=W.size,d0=defect>=0?1:0;
 const X=[...U].reduce((z,v)=>z+Math.max(0,G[v].size-3),0);
 let r0=rcut(m);
 for(let r of [2,3,4,r0]){
  const g=2*r+1,J=subgraph(G,W),J0=subgraph(G,W),support=new Set(),seenHi=new Set();let count=0,deletions=0;
  assert(Z(J,W)<=3*b+d0,"one-step deficit");
  for(;;){
   let C=shortestCycle(J,W);if(!C||C.length>=g)break;
   assert(induced(J0,C),"retained chord claim");
   let lows=C.filter(v=>G[v].size<=3);
   assert(2*lows.length>=C.length,"low support");
   assert(lows.every(v=>!support.has(v)),"support reused");
   for(let v of lows)support.add(v);
   for(let v of C)if(G[v].size>3){if(seenHi.has(v))shared++;seenHi.add(v)}
   for(let j=0;j<C.length;j++){let a=C[j],b=C[(j+1)%C.length];assert(J[a].delete(b)&&J[b].delete(a),"edge removal");deletions++}
   assert(lows.every(v=>J[v].size<=1),"retired lows");
   count++;
  }
  let s=support.size,inside=[...support].filter(v=>U.has(v)).length,E=edgeList(J).length;
  assert(deletions<=2*s&&s<=inside+b,"support accounting");
  assert(Z(J,W)<=3*b+d0+4*s,"deficit deletion");
  assert(2*E>=3*u+X-d0-4*s,"degree mass");
  if(2*E>2*m){
   assert(BigInt(2*E-m)**BigInt(r)<=BigInt(m)**BigInt(r+1),"irregular Moore bound");moore++;
  }
  if(r===r0){
   assert(8*(b+s)>m,"strict Moore support");
   assert(8*inside+15*b>u+2*X,"weighted inner payment");
   if(32*b<=u)assert(256*inside>17*u+64*X,"slow region payment");
  }
  cases++;cycles+=count;
 }
}
console.log("Structured accounting controls: "+cases+" graph/region/cutoff cases; "+cycles+" selected cycles, "+shared+" repeated high-site occurrences, "+defectCases+" one-defect hosts, "+moore+" positive-average-excess Moore checks.");
let scales=0;
for(let m=2;m<=4000;m++){
 const r=rcut(m);assert(3n**BigInt(r)>BigInt(m)*2n**BigInt(r),"Moore cutoff strict");scales++;
}
let invert=0;
for(let R=1;R<=100000;R+=37){
 const T=R/401,y=T/(1+Math.log1p(T));
 assert(y*(1+Math.log1p(y))<=T+1e-10,"log inverse");
 invert++;
}
console.log("Exact cutoff arithmetic at "+scales+" orders; "+invert+" logarithmic inversion test points. All controls passed. Ma-dependent inequalities are deductions from the stated input, not a verification of the preprint.");
