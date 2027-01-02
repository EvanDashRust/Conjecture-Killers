"use strict";
function ok(x){if(!x)throw Error("assert")}
let bounds=0,bins=0,repeats=0,fixtures=0;
let seed=772;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
// Exact rational scale comparison q >= max(eps*d,D-d), q <= R*D.
// eps=1/12, c0=1/36.
for(let i=0;i<50000;i++){let d=12+rnd(500),D=d+rnd(d*20),R=2+rnd(8),q=Math.max(Math.ceil(d/12),D-d)+rnd(Math.max(1,R*D-Math.max(Math.ceil(d/12),D-d)+1));ok(36*q>=D+d&&q<=R*(D+d));bounds++}
// Genuine simple P-to-old-label paths in synthetic fan fixtures, choose
// actual independent child open supports and concatenate with P.
for(let i=0;i<2500;i++){
 let d=12+rnd(80),A=Array.from({length:d+2},()=>new Set),z=d+1;
 function edge(x,y){A[x].add(y);A[y].add(x)}
 for(let j=0;j<d;j++)edge(j,j+1);
 let arms=[];
 for(let j=0;j<2+rnd(5);j++){let x=1+rnd(d-1),p=2+rnd(20),v=[x];for(let a=1;a<p;a++){v.push(A.length);A.push(new Set)}v.push(z);for(let a=1;a<v.length;a++)edge(v[a-1],v[a]);arms.push(v)}
 for(let j=0;j<arms.length;j++)for(let k=j+1;k<arms.length;k++){
  let p=[...arms[j]].reverse(),x=arms[j][0],y=arms[k][0];
  for(let v=x;v!==y;){v+=Math.sign(y-x);p.push(v)}
  p.push(...arms[k].slice(1,-1));ok(new Set(p).size===p.length);for(let a=0;a<p.length;a++)ok(A[p[a]].has(p[(a+1)%p.length]));ok(p.length===arms[j].length-1+arms[k].length-1+Math.abs(x-y));repeats++
 }
 fixtures++;
}
// Packing bound for deduplicated chosen coordinate bins.
for(let d=3;d<120;d++)for(let step=1;step<=d;step++){let a=[];for(let x=0;x<=d;x+=step+1)a.push(x);ok(a.length<=Math.floor(d/(step+1))+1);bins++}
console.log(JSON.stringify({bounds,bins,repeats,fixtures}));
