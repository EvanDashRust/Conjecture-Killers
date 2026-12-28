// Independent arithmetic and low-path packing controls for Pass 366.
// Run: node Pass366Control.js. No repository dependencies.
"use strict";
function requireTruth(ok, msg) { if (!ok) throw Error(msg); }
function hits(l,u) { for(let p=4;p<=u;p*=2) if(p>=l)return true; return false; }
let shellCases=0, missed=0, parallelCases=0, parityRejects=0, equalResidueCycles=0;
for(let b=1;b<=128;b++){
  for(let l=Math.max(3,3*b);l<=20000;l++){
    const u=2*l-2*b, D=2**Math.floor(Math.log2(l));
    const actual=hits(l,u);
    const predicted=l===D || l-D>=b;
    requireTruth(actual===predicted,"shell equivalence");
    shellCases++;if(!actual)missed++;
  }
}
for(let a=3;a<=512;a++)for(let b=3;b<=512;b++){
  parallelCases++;
  if((a-b)%2===0){requireTruth(hits(a+b,2*(a+b)-4),"same parity parallel");parityRejects++;}
}
let state=366;
function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}
for(let q=4;q<=256;q*=2){
 for(let t=0;t<2000;t++){
  let residue=rng(q), l=0;
  for(let j=0;j<q;j++)l+=q*(1+rng(400))+residue;
  requireTruth(l%q===0 && hits(l,2*l-2*q),"same residue dyadic cycle");
  equalResidueCycles++;
 }
}
let overlapCases=0, overlapSurvivors=0, unequalSurvivors=0;
for(let d=8;d<=2048;d*=2)for(let e=d;e<=4096;e*=2){
 for(let t=3;t<=d-3;t++){
  let l=d+e+2-2*t;
  overlapCases++;
  if(hits(l,2*l-8))continue;
  overlapSurvivors++;
  if(d===e)requireTruth(t>=d/2,"equal-scale overlap");
  else {requireTruth(t===d/2,"unequal-scale overlap");unequalSurvivors++;}
 }
}
let chainCases=0, candidateCenters=0, packedTriples=0;
for(let n=1;n<=500;n++){
 for(let trial=0;trial<12;trial++){
  const cycle=trial%2===1 && n>=3;
  let S=Array.from({length:n},()=>rng(7)!==0);
  const adj=v=>[v-1,v+1].map(x=>cycle?(x+n)%n:x).filter(x=>x>=0&&x<n);
  let centers=[];
  for(let i=0;i<n;i++)if(S[i]&&adj(i).length===2&&adj(i).every(j=>S[j]))centers.push(i);
  let used=new Set(), picked=0;
  for(let i of centers){let triple=[i,...adj(i)];if(triple.some(x=>used.has(x)))continue;for(let x of triple)used.add(x);picked++;}
  requireTruth(centers.length<=5*picked,"degree-two triple packing");
  chainCases++;candidateCenters+=centers.length;packedTriples+=picked;
 }
}
let extremalConstants=0;
for(let h=2;h<=1e5;h++){
 let q=4;while(q<2*Math.log(h))q*=2;
 requireTruth(h**(2/q)<=Math.E*(1+1e-12),"logarithmic scale selection");extremalConstants++;
}
const out={shellCases,missed,parallelCases,parityRejects,equalResidueCycles,overlapCases,overlapSurvivors,unequalSurvivors,chainCases,candidateCenters,packedTriples,extremalConstants};
console.log(JSON.stringify(out,null,2));
