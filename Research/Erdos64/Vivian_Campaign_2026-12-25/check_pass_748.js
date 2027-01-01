// Pass 748: synthetic robustness nesting under actual vertex deletion,
// and clean two-pole leaf trimming. Not a verification of the deep input.
"use strict";const ok=(p,m)=>{if(!p)throw Error(m)};
let seed=748;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function components(n,E,D){
 const A=Array.from({length:n},()=>[]);for(const[a,b]of E){A[a].push(b);A[b].push(a)}
 const seen=new Set(D),C=[];for(let x=0;x<n;x++)if(!seen.has(x)){const p=[x];seen.add(x);for(let i=0;i<p.length;i++)for(const y of A[p[i]])if(!seen.has(y)){seen.add(y);p.push(y)}C.push(p)}return C;
}
function smallCuts(n,D){const V=Array.from({length:n},(_,i)=>i).filter(x=>!D.has(x)),S=[[]];for(const x of V)S.push([x]);for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)S.push([V[i],V[j]]);return S}
let nest=0,cutTests=0,robust=0,clean=0,collision=0;
for(let z=0;z<140;z++){
 const n=15+rnd(15),E=[],keys=new Set;function add(a,b){if(a===b)return;let key=[a,b].sort((a,b)=>a-b).join(",");if(!keys.has(key)){keys.add(key);E.push([a,b])}}
 for(let i=0;i<n;i++){add(i,(i+1)%n);if(z%3)add(i,(i+2)%n)}
 for(let i=0;i<n;i++)if(rnd(2)===0)add(0,i);
 const D=new Set([rnd(n)]),K=new Set(D);for(let i=0;i<z%4;i++)K.add(rnd(n));
 function R(X){
   let s=new Set(Array.from({length:n},(_,i)=>i).filter(v=>!X.has(v)));
   for(const T of smallCuts(n,X)){
     const cut=new Set([...X,...T]),C=components(n,E,cut),gi=C.find(p=>p.length>(n-X.size)/2);
     for(const v of [...s])if(!T.includes(v)&&(!gi||!gi.includes(v)))s.delete(v);
   }
   return s;
 }
 // If every child giant after <=2 cuts is larger than half old order, nesting follows.
 let strong=true;
 for(const T of smallCuts(n,K)){
   const C=components(n,E,new Set([...K,...T]));
   if(!C.some(p=>p.length>(n-D.size)/2)){strong=false;break}cutTests++;
 }
 if(strong){const A=R(D),B=R(K);ok([...B].every(v=>A.has(v)),"nested robust");robust+=B.size;nest++}
}
for(let z=0;z<6000;z++){
 const n=5+rnd(7),E=[];let deg=Array(n).fill(0);
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!(a===0&&b===1)&&rnd(10)<(a<2?3:8)){
   E.push([a,b]);deg[a]++;deg[b]++;
 }
 if(!deg[0]||!deg[1]||deg.slice(2).some(d=>d<3)||components(n,E,new Set([0,1])).length!==1)continue;
 let roots=[0,1],D=new Set;const nbr=v=>E.flatMap(([x,y])=>x===v&&!D.has(y)?[y]:y===v&&!D.has(x)?[x]:[]);
 for(let i=0;i<2;i++)if(nbr(roots[i]).length===1){const a=roots[i],b=nbr(a)[0];D.add(a);roots[i]=b}
 if(roots[0]===roots[1]){
   const a=roots[0];ok(nbr(a).length>=1,"common root ordinary original");if(nbr(a).length===1)D.add(a);
   const ds=Array.from({length:n},(_,i)=>i).filter(v=>!D.has(v)).map(v=>nbr(v).length);
   ok(ds.length&&ds.every(d=>d>=2)&&ds.filter(d=>d===2).length<=1,"smaller one-defect");collision++;
 }else{
   ok(roots.every(v=>nbr(v).length>=2),"trimmed poles");
   ok(Array.from({length:n},(_,i)=>i).filter(v=>!D.has(v)&&!roots.includes(v)).every(v=>nbr(v).length>=3),"full trimmed interior");clean++;
 }
}
console.log(JSON.stringify({nest,cutTests,robust,clean,collision,scope:"synthetic nesting and leaf trimming controls; no deep theorem replay"}));