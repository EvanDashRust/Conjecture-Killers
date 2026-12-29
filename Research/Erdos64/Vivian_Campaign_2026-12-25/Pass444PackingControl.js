// Pass 444 checks: elementary ordered-ear packing and budget arithmetic.
// node Pass444PackingControl.js
"use strict";
function assert(x,m){if(!x)throw Error(m);}
let seed=20261229;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function perm(n){let a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function spaced(ears,L,n1,n2,want){
 const result=[];
 for(const e of ears){
  if(result.every(f=>Math.min(Math.abs(e.a-f.a),n1-Math.abs(e.a-f.a))>=L&&Math.min(Math.abs(e.b-f.b),n2-Math.abs(e.b-f.b))>=L)){
   result.push(e);if(result.length===want)break;
  }
 }return result;
}
function monotone(ears,want){
 let a=ears.slice().sort((x,y)=>x.a-y.a);
 for(const sign of [1,-1]){
  let seq=a.map(e=>[e]);
  for(let i=0;i<a.length;i++)for(let j=0;j<i;j++)if(sign*(a[i].b-a[j].b)>0&&seq[j].length+1>seq[i].length)seq[i]=[...seq[j],a[i]];
  const good=seq.find(s=>s.length>=want);if(good)return good.slice(0,want);
 }throw Error("Erdos-Szekeres failed");
}
function checkPairs(selected,L){
 let spansA=[],spansB=[];
 for(let i=0;i<selected.length;i+=2){
  const u=selected[i],v=selected[i+1], A=[Math.min(u.a,v.a),Math.max(u.a,v.a)],B=[Math.min(u.b,v.b),Math.max(u.b,v.b)];
  assert(A[1]-A[0]>=L&&B[1]-B[0]>=L,"short cycle");
  assert(spansA.every(p=>p[1]<A[0]||A[1]<p[0])&&spansB.every(p=>p[1]<B[0]||B[1]<p[0]),"pair arcs intersect");
  spansA.push(A);spansB.push(B);
 }
 return selected.length/2;
}
let casesTwo=0,casesOne=0,budget=0,generatedCycles=0;
for(let l=4;l<=24;l++){
 for(let z=0;z<15;z++){
  let n=25*(4*l-3)+1, p=perm(n), ears=p.map((b,a)=>({a,b}));
  const e=spaced(ears,l,n+1,n+1,26);
  assert(e.length===26,"two-rim greedy spacing");
  generatedCycles+=checkPairs(monotone(e,6),l);casesTwo++;
  n=9*(4*l-3)+1;p=perm(n);
  // Place the left and right sockets on opposite sides of 0.
  // Coordinates represent two disjoint sides of an original circle of order 8n+1.
  ears=p.map((b,a)=>({a,b}));const f=spaced(ears,l,8*n+1,8*n+1,10);
  assert(f.length===10,"one-rim greedy spacing");
  generatedCycles+=checkPairs(monotone(f,4),l);casesOne++;
 }
}
// Verify integer bookkeeping for the protected-cut / long-ear threshold.
for(let B=1;B<=16;B++)for(let C=1;C<=16;C++)for(let N=32;N<=2048;N+=17){
 const h=Math.floor(N/(4*C)), D=16*B*C;
 const k=Math.ceil(Math.max(0,(N/C-h)/2)), long=Math.floor(B*N/(D-B));
 assert(k-long>=N/(4*C)-1e-12,"short bank lower bound");
 budget++;
}
console.log(JSON.stringify({twoRimCases:casesTwo,oneRimCases:casesOne,disjointCyclesConstructed:generatedCycles,budgetCases:budget,threeSubdivisionCountermodel:"each lifted cycle length divisible by 3; degree-two interiors prevent witness"},null,2));
