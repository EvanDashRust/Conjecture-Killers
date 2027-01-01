// Pass 744 deterministic arithmetic/topology controls (not a graph census).
"use strict";
function ok(x,m){if(!x)throw Error(m)}
const gcd=(a,b)=>b?gcd(b,a%b):a;
const gc=A=>A.reduce(gcd,0);
let seed=744;const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let collections=0,selectionSteps=0,residues=0,intervals=0,phaseRestarts=0,theta=0,parityTriples=0,linkBills=0;
// A small-scale analogue of adaptive frequency selection.
for(let z=0;z<700;z++){
  const g0=1<<(2+rng(3)),cap=64,hit=3,counts=new Map;let steps=0;
  while(true){
    const V=[...counts].filter(x=>x[1]>=hit).map(x=>x[0]),h=gc(V);
    if(h&&g0%h===0)break;
    const d=1<<rng(1+Math.log2(g0)); // offered gcd divides g0
    const A=[d];for(let i=0;i<5;i++)A.push(d*(1+rng(cap/d)));
    const v=h?A.find(x=>x%h!==0):A[rng(A.length)];
    ok(v!==undefined&&(!h||v%h!==0),"available reducing value");
    ok((counts.get(v)||0)<hit,"nonfrequent");
    counts.set(v,(counts.get(v)||0)+1);steps++;
    ok(steps<=cap*hit,"frequency count");
  }
  const V=[...counts].filter(x=>x[1]>=hit).map(x=>x[0]),delta=gc(V);
  ok(delta&&g0%delta===0,"final divisor");collections++;selectionSteps+=steps;
  // Actual bounded residue reps via decreasing gcd.
  let h=V[0],d=h,reps=[0],used=0;
  for(const v of V.slice(1)){
    const e=gcd(d,v);if(e===d)continue;
    const copies=d/e-1;used+=copies;
    reps=reps.flatMap(x=>Array.from({length:copies+1},(_,i)=>x+i*v));d=e;
  }
  ok(d===delta&&used<=h-1&&Math.max(...reps)<=cap*cap,"residue price");
  const by=new Map;for(const a of reps){const r=a%h;if(!by.has(r)||a<by.get(r))by.set(r,a)}
  for(let r=0;r<h;r+=d){ok(by.has(r),"all subgroup residues");residues++}
  const low=cap*cap, high=low+4*g0;
  for(let x=Math.ceil(low/g0)*g0;x<=high;x+=g0){
    const a=by.get(x%h),k=(x-a)/h;
    ok(k>=0&&Number.isInteger(k)&&a+k*h===x,"attainable multiple");intervals++;
  }
}
// Monotonic phase restarts need only the strict increase, not monotone list gcds.
for(let z=0;z<500;z++){
  let g=4,rest=0,odd=false;
  for(let j=0;j<80;j++){
    const v=1<<rng(8),a=rng(100)<3?3*v:v;
    if((a&(a-1))!==0){odd=true;break}
    if(a>g){g=a;rest++}
  }
  ok(rest<=Math.log2(128/4)&&g<=128,"restart count");phaseRestarts+=rest;
}
// Three physical chains plus two trees, all edges used exactly twice.
// Treat each certified old-link traversal as a price of the form 0 or g/2 mod g.
for(let z=0;z<5000;z++){
  const g=1<<(2+rng(5)),d=g/2;
  const path=()=>Array.from({length:1+rng(12)},()=>d*(1+rng(20))).reduce((a,b)=>a+b,0);
  const ch=[path(),path(),path()],L=[path(),path(),path()],R=[path(),path(),path()];
  const v=[[0,1],[0,2],[1,2]].map(([i,j])=>ch[i]+ch[j]+L[i]+L[j]+R[i]+R[j]);
  ok(v.every(x=>x%d===0)&&v.reduce((a,b)=>a+b,0)%g===0&&v.some(x=>x%g===0),"three cycle divisor");
  theta++;
}
// Actual simple cycles of a small old-link skeleton with parallel route alternatives.
// Each link can be traversed at either price with the same residue modulo g.
// Stretch every route as a private path. Edge-xor zero in any triple implies
// even boundary traversal multiplicity for each link, hence the divisor parity.
const links=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
for(let z=0;z<80;z++){
  const g=1<<(2+rng(3)),d=g/2,p=links.map(()=>d*(1+rng(5)));
  const routes=links.flatMap(([a,b],i)=>[[a,b,i,p[i]],[a,b,i,p[i]+g]]);
  // Each route is edge-disjoint from all other routes; its mask is physical parity
  // (subdivision does not change this parity). Parallel alternatives can form a cycle.
  const C=new Map;
  function dfs(start,v,seen,mask,len){
    for(let i=0;i<routes.length;i++){
      if(mask&(1<<i))continue;
      const[a,b,j,w]=routes[i],next=a===v?b:b===v?a:-1;if(next<0)continue;
      if(next===start&&mask){const k=mask|(1<<i);C.set(k,len+w)}
      else if(next>start&&!seen.has(next)){seen.add(next);dfs(start,next,seen,mask|(1<<i),len+w);seen.delete(next)}
    }
  }
  for(let i=0;i<4;i++)dfs(i,i,new Set([i]),0,0);
  const M=[...C.keys()];
  for(let i=0;i<M.length;i++)for(let j=i+1;j<M.length;j++){
    const a=M[i],b=M[j],c=a^b;
    if(!C.has(c)||c<=b)continue;
    for(let k=0;k<links.length;k++){
      let n=0;for(const x of [a,b,c])for(let r=2*k;r<2*k+2;r++)n+=(x>>r)&1;
      ok(n%2===0,"boundary parity");linkBills++;
    }
    const v=[C.get(a),C.get(b),C.get(c)];
    ok(v.every(x=>x%d===0)&&v.reduce((x,y)=>x+y,0)%g===0&&v.some(x=>x%g===0),"actual route triple");parityTriples++;
  }
}
console.log(JSON.stringify({collections,selectionSteps,residues,intervals,phaseRestarts,theta,parityTriples,linkBills,scope:"finite controls of adaptive selection, bounded residue representations and old-link parity; not a proof of cited routing theorems"}));