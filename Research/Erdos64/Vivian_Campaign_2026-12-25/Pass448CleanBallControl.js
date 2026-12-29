// Pass 448 finite controls: first-hit clean ball, boundary distance and mixed assembly budgets.
"use strict";
function assert(x,m){if(!x)throw Error(m);}
let seed=448123;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ball(adj,starts,r,allowed){
 const dist=Array(adj.length).fill(Infinity),q=[];
 for(let v of starts)if(allowed(v)&&dist[v]===Infinity){dist[v]=0;q.push(v);}
 for(let i=0;i<q.length;i++){let u=q[i];if(dist[u]===r)continue;for(let v of adj[u])if(allowed(v)&&dist[v]===Infinity){dist[v]=dist[u]+1;q.push(v);}}
 return dist;
}
let cleanCases=0,boundaryCases=0,graphs=0;
for(let t=0;t<3000;t++){
 let n=4+rnd(23),a=Array.from({length:n},()=>[]);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)===0){a[i].push(j);a[j].push(i);}
 let Y=new Set();for(let i=0;i<n;i++)if(rnd(7)===0)Y.add(i);
 const mark=new Set();for(let i=0;i<n;i++)if(!Y.has(i)&&a[i].some(j=>Y.has(j)))mark.add(i);
 for(let v=0;v<n;v++)if(!Y.has(v))for(let r=0;r<4;r++){
  const d=ball(a,[v],r,u=>!Y.has(u));
  if([...mark].some(w=>d[w]<=r))continue;
  const full=ball(a,[v],r+1,()=>true);
  assert(![...Y].some(w=>full[w]<=r+1),"first-hit clean ball");cleanCases++;
 }
 // For a finite part C, each route to a mark either stays there or hits its
 // real internal boundary before leaving; the abstract apex costs one edge.
 const C=new Set();for(let i=0;i<n;i++)if(!Y.has(i)&&rnd(3)!==0)C.add(i);
 const contacts=[...C].filter(v=>a[v].some(w=>!C.has(w)&&!Y.has(w)));
 const insideMarks=[...mark].filter(v=>C.has(v));
 const toMark=ball(a,[...mark],Infinity,v=>!Y.has(v));
 const toBoundary=ball(a,contacts,Infinity,v=>C.has(v));
 const toInnerMark=ball(a,insideMarks,Infinity,v=>C.has(v));
 for(let v of C)if(isFinite(toMark[v])){assert(Math.min(toBoundary[v],toInnerMark[v]+1)<=toMark[v]+1,"boundary distance");boundaryCases++;}
 graphs++;
}
let mixedBudgets=0;
for(let D=10;D<=2000;D+=19){
 const attempts=2400*D*D;
 for(let direct of [0,Math.floor(attempts/2),attempts]){
  if(direct>=attempts/2)assert(Math.floor(direct/2)>=600*D,"direct pieces shortage");
  else assert(Math.floor((attempts-direct)/D)>=600*D,"tree length pigeonhole");
  mixedBudgets++;
 }
}
console.log(JSON.stringify({graphs,cleanCases,boundaryCases,mixedBudgets},null,2));
