"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=766;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function con(n,E,skip=new Set){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++)if(!skip.has(i)){let [x,y]=E[i];A[x].push(y);A[y].push(x)}let V=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)){V.add(v);q.push(v)}return V.size===n}
function bridgeless(n,E,skip=new Set){if(!con(n,E,skip))return false;for(let i=0;i<E.length;i++)if(!skip.has(i)&&!con(n,E,new Set([...skip,i])))return false;return true}
let graphs=0,seriesPairs=0,deletions=0,monotone=0;
for(let it=0;it<1600;it++){let n=4+rnd(6),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(3)!==0)E.push([i,j]);if(!bridgeless(n,E))continue;graphs++;let pairs=[];for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(!con(n,E,new Set([i,j])))pairs.push([i,j]);seriesPairs+=pairs.length;let skip=new Set;for(let i=0;i<E.length;i++)if(rnd(3)!==0){let S=new Set([...skip,i]);if(bridgeless(n,E,S)){ok(!pairs.some(p=>p.includes(i)));skip=S;deletions++;for(let p of pairs){ok(!con(n,E,new Set([...skip,...p])));monotone++}}}}
let runChecks=0,powerCycles=0;
for(let d=3;d<=16;d++)for(let mask=0;mask<1<<Math.min(d,12);mask++){let q=Array.from({length:d+1},(_,i)=>i),deg=Array(d+1).fill(2);deg[0]=deg[d]=1;for(let h=0;h<d;h++)if(mask&(1<<h)){deg[h]++;deg[h+1]++}if(deg.some((v,i)=>i<d&&v>=4&&deg[i+1]>=4))continue;for(let i=0;i+2<d;i++)ok(((mask>>i)&7)!==7);runChecks++}
// Double triangle run: actual power path through the two private tips and
// the alternative cycle through their shared Q middle has identical length.
for(let p=4;p<=256;p*=2){let x=0,y=1,z=2,a=3,b=4,A=Array.from({length:p+2},()=>new Set);function edge(i,j){A[i].add(j);A[j].add(i)}for(let [i,j] of [[x,y],[y,z],[x,a],[y,a],[y,b],[z,b]])edge(i,j);let R=[x,a];for(let v=5;v<5+p-3;v++)R.push(v);R.push(b,z);for(let i=1;i<R.length;i++)edge(R[i-1],R[i]);ok(R.length-1===p);let C=[...R.slice(1,-1),y];ok(C.length===p&&new Set(C).size===p);for(let i=0;i<C.length;i++)ok(A[C[i]].has(C[(i+1)%C.length]));powerCycles++}
console.log(JSON.stringify({graphs,seriesPairs,deletions,monotone,runChecks,powerCycles}));
