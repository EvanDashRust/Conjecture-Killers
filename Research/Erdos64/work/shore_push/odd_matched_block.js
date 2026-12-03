// Punctured odd blocks and their two possible intact neighbors. A template
// passing these local tests works at every odd number of blocks >= 3.
'use strict';
const fs = require('fs');
const path = require('path');
const g = Number(process.argv[2] || 11), mode = process.argv[3] || 'family';
const stages = Number(process.argv[4] || 200000);
const range = n => Array.from({length:n}, (_, i) => i);
const red = range(3*g);
const triple = block => range(3).flatMap(i => block.map(v => i*g+v));
function factor(order, hole) {
  const a = new Int16Array(order.length);
  const start = hole<0 ? 0 : order.indexOf(hole)+1;
  const n = order.length;
  for(let i=0; i<n-(hole>=0); i+=2) {
    const v=order[(start+i)%n], w=order[(start+i+1)%n]; a[v]=w; a[w]=v;
  }
  return a;
}
const tests = [{n:2*g, hole:-1}];
for(let h=0;h<g;h+=2) tests.push({n:g, hole:h});
for(let h=1;h<g;h+=2) tests.push({n:3*g, hole:g+h});
for(const t of tests) t.a=factor(red.slice(0,t.n),t.hole);
function outcomes(block, early, report=false) {
  const extended = triple(block);
  const data=[]; let count=0;
  for(const {n,hole,a} of tests) {
    const b=factor(extended.slice(0,n),hole), seen=new Uint8Array(n), out=[];
    if(hole>=0) seen[hole]=1;
    for(let v=0;v<n;v++) if(!seen[v]) {
      let k=0,i=v;
      do {seen[i]=seen[a[i]]=1; i=b[a[i]]; k++;} while(i!==v);
      out.push(k);
      if((k&(k-1))===0) {count++; if(early) return count;}
    }
    if(report) data.push({n,hole,orbits:out});
  }
  return report ? data : count;
}
function save(b) {
  const result={g,block:b,tests:outcomes(b,false,true)};
  fs.writeFileSync(path.join(__dirname,`odd_matched_block_${g}.json`),JSON.stringify(result));
  console.log(JSON.stringify(result));
  process.exit(0);
}
function permutations(a,fn,i=0) {
  if(i===a.length) {fn(a);return;}
  for(let j=i;j<a.length;j++) {
    [a[i],a[j]]=[a[j],a[i]];permutations(a,fn,i+1);[a[i],a[j]]=[a[j],a[i]];
  }
}
let seed=319101+g;
function rng(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(n*(seed/4294967296));}
const d=(g-1)/2;
if(mode==='family') {
  let count=0;
  const even=range(d+1), odd=range(d), block=range(g);
  permutations(even, E=>{
    if(E[0]===0 && E[d]===d) return;
    for(let i=0;i<=d;i++) block[2*i]=2*E[i];
    permutations(odd, O=>{
      count++;
      for(let j=0;j<d;j++) block[2*j+1]=2*O[j]+1;
      if(outcomes(block,true)===0)save(block);
    });
  });
  console.log({g,negative:count});
} else {
  const swap=(a,i,j)=>{[a[i],a[j]]=[a[j],a[i]]};
  let best=1e9, bestb, b, score;
  for(let step=0;step<stages;step++) {
    const phase=step%900;
    if(!phase) {
      b=bestb && rng(3) ? bestb.slice() : range(g);
      if(b[0]===0 && b[1]===1) for(let i=g-1;i>=2;i--) swap(b,i,2*rng(1+(i>>1))+i%2);
      score=outcomes(b,false);
    }
    const i=rng(g),j=2*rng(d+1-i%2)+i%2;
    swap(b,i,j);const now=outcomes(b,false);
    if(now===0)save(b);
    if(now<best) {best=now;bestb=b.slice();}
    if(now<=score || rng(1000000)/1000000<Math.exp((score-now)/(1.6*(1-phase/900)+0.05))) score=now;
    else swap(b,i,j);
  }
  console.log({g,best,bestb});
}
