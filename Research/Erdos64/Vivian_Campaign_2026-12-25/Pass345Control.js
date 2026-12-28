"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
function adj(n,E){let A=Array.from({length:n},()=>[]);E.forEach(([u,v],i)=>{A[u].push([v,i]);A[v].push([u,i])});return A}
function connected(n,E,omit=0){let a=adj(n,E),seen=omit,q=[];for(let v=0;v<n;v++)if(!(seen>>v&1)){q.push(v);seen|=1<<v;break}while(q.length){for(let [v] of a[q.pop()])if(!(seen>>v&1)){seen|=1<<v;q.push(v)}}return seen===(1<<n)-1;}
function three(n,E){for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!connected(n,E,(1<<i)|(1<<j)))return false;return true}
function blocks(n,E){let A=adj(n,E),disc=Array(n).fill(-1),low=Array(n),stack=[],out=[],t=0;function dfs(v,pa){disc[v]=low[v]=t++;for(let [w,i] of A[v])if(i!==pa){if(disc[w]<0){stack.push(i);dfs(w,i);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){let B=[],x;do{x=stack.pop();B.push(x)}while(x!==i);out.push(B)}}else if(disc[w]<disc[v]){stack.push(i);low[v]=Math.min(low[v],disc[w]);}}}for(let v=0;v<n;v++)if(disc[v]<0)dfs(v,-1);return out;}
let stats={rigid:0,topCases:0,topBlocks:0,openedCases:0,openedBlocks:0,markerActive:0,markerBlocks:0,cutChecks:0};
function cutpairs(n,E,s,t,top=false){
 let pairs=new Map();for(let V=1;V<(1<<n)-1;V+=2){let cross=[];for(let i=0;i<E.length;i++){let [a,b]=E[i];if(((V>>a)^(V>>b))&1)cross.push(i)}if(cross.length<=2){stats.cutChecks++;if(top){assert(cross.length===2&&cross.every(i=>E[i].includes(n-1)),"nontrivial top cut");}
 else {assert(cross.length===2&&(((V>>s)^(V>>t))&1),"opened cut");for(let i of cross){assert(!pairs.has(i),"two partners");pairs.set(i,cross.find(j=>j!==i));}}}}
}
function check(n,E,F,s,t,top){let L=E.filter((_,i)=>!(F>>i&1));let B=blocks(n,L),ports=new Set(E.flatMap((e,i)=>F>>i&1?e:[]));
 if(top)stats.topCases++;else{stats.openedCases++;if(ports.has(s)&&ports.has(t))stats.markerActive++;}
 for(let ids of B)if(ids.length>1){let V=[...new Set(ids.flatMap(i=>L[i]))],D=adj(n,L.filter((_,i)=>!ids.includes(i))),ex=[];
  for(let v of V){let S=new Set([v]),Q=[v];while(Q.length)for(let [w] of D[Q.pop()])if(!S.has(w)){S.add(w);Q.push(w)}
   if([...S].some(x=>ports.has(x)))ex.push(v);
  }
  if(top){stats.topBlocks++;assert(ex.length>=3,"top two-exit block")}
  else{stats.openedBlocks++;assert(ex.length>=2,"opened block exits");if(ex.length===2){stats.markerBlocks++;assert(V.some(v=>!ex.includes(v)&&(v===s||v===t)),"unmarked two exits");assert(!(ports.has(s)&&ports.has(t)),"active marker two exits");}}
 }
}
let seed=345064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
for(let n of [4,5,6]){const all=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)all.push([u,v]);for(let z=0;z<(n<6?1<<all.length:5000);z++){
 let mask=n<6?z:rnd(1<<all.length),E=all.filter((_,i)=>mask>>i&1);if(E.length<3*n/2||!three(n,E))continue;stats.rigid++;
 let indices=n<6?E.map((_,i)=>i):[rnd(E.length)];
 for(let mi of indices){let [s,t]=E[mi],X=E.filter((_,i)=>i!==mi),G=X.concat([[s,n],[t,n]]);
 cutpairs(n,X,s,t);cutpairs(n+1,G,s,t,true);
 for(let z=0;z<(n<6?1<<X.length:30);z++){let F=n<6?z:rnd(1<<X.length);if(pc(F)<2)continue;
 check(n,X,F,s,t,false);check(n+1,G,F,s,t,true);}
 }
}}
console.log(JSON.stringify(stats,null,2));