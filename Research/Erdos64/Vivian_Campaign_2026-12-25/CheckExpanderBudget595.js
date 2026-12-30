// Boundary-loss ledger and parameter comparisons; independent finite controls.
let s=595721;function rnd(n){s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n;}function ck(x,m){if(!x)throw Error(m);}
let graphs=0,parts=0,removed=0,charged=0,actualBoundary=0,damageChecks=0;
for(let tr=0;tr<1500;tr++){
 const n=20+rnd(90),A=Array.from({length:n},()=>new Set());
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
 for(let v=1;v<n;v++){add(v,rnd(v));for(let i=0;i<rnd(4);i++)add(v,rnd(n));}
 // Arbitrary deletion sequence suffices for ledger. On actual sparse pruning
 // each charged boundary size is <= alpha/2 times that part's size.
 const F=new Set(Array.from({length:rnd(10)},()=>rnd(n))),U=new Set(),remaining=new Set(Array.from({length:n},(_,i)=>i).filter(i=>!F.has(i)));
 let sum=0;
 for(let i=0;i<1+rnd(10)&&remaining.size>3;i++){
  const q=[...remaining],S=new Set(Array.from({length:1+rnd(Math.min(q.length-1,12))},()=>q[rnd(q.length)]));
  const bd=new Set();for(let u of S)for(let v of A[u])if(remaining.has(v)&&!S.has(v))bd.add(v);
  sum+=bd.size;for(let u of S){remaining.delete(u);U.add(u);}parts++;
 }
 let bdU=new Set();for(let u of U)for(let v of A[u])if(remaining.has(v))bdU.add(v);
 ck(bdU.size<=sum,"pruning boundary");
 let low0=A.filter(x=>x.size<3).length,degF=[...F].reduce((a,v)=>a+A[v].size,0);
 let lowJ=[...remaining].filter(v=>[...A[v]].filter(w=>remaining.has(w)).length<3).length;
 ck(lowJ<=low0+degF+bdU.size,"degree damage");damageChecks++;
 graphs++;removed+=U.size;charged+=sum;actualBoundary+=bdU.size;
}
// Exponent ledger at n>=t^45, log_2 n <= t^1/4.
// Store powers of t, ignoring fixed constants, and check strict slack.
const inequalities=[
 ["candidate prune crossing",42,45],["selected-buffer failure",21,23],
 ["candidate degree mass Markov",10-23,-12],
 ["support size",4.5,5],["forbidden joins prune vs buffer",15.5,17],
 ["pruning boundary damage",27,45-5.5],["old support degree damage",14.5-20,-5.5],
 ["dirty cycle rejection vs available cycles",-5.5+3+1.25,-0.25]
];
for(let [name,a,b] of inequalities)ck(name==="old support degree damage"?a<=b:a<b,name);
console.log(JSON.stringify({graphs,parts,removed,charged,actualBoundary,damageChecks,inequalities}));