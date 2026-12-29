// Pass 443: finite combinatorial controls, not a proof of the limiting law.
// node Pass443RecoveryControl.js
"use strict";
function assert(x,msg){if(!x)throw Error(msg);}
function blockList(adj) {
 const n=adj.length, num=Array(n).fill(0), low=Array(n).fill(0), stack=[], out=[];let idx=0;
 function visit(v,p){
  num[v]=low[v]=++idx;
  for(const w of adj[v]){
   if(!num[w]) {
    stack.push([v,w]); visit(w,v);low[v]=Math.min(low[v],low[w]);
    if(low[w]>=num[v]){
     const edges=[];while(stack.length){const e=stack.pop();edges.push(e);if(e[0]===v&&e[1]===w)break;}
     out.push(edges);
    }
   } else if(w!==p&&num[w]<num[v]){
    stack.push([v,w]);low[v]=Math.min(low[v],num[w]);
   }
  }
 }
 for(let i=0;i<n;i++)if(!num[i])visit(i,-1);
 assert(stack.length===0,"DFS residual");return out;
}
function check(adj) {
 const blocks=blockList(adj), covered=new Set();let b=0;
 let d=adj.filter(a=>a.length<3).length;
 for(const es of blocks)if(es.length>1){
  const deg=new Map();
  for(const [v,w] of es){deg.set(v,1+(deg.get(v)||0));deg.set(w,1+(deg.get(w)||0));}
  if([...deg.values()].filter(z=>z===2).length<3)return false;
  b++;for(const v of deg.keys())covered.add(v);
 }
 assert(b<=2*d,"nonbridge block count");
 assert(adj.length-covered.size<=2*d,"outside block count");
 return true;
}
let total=0, eligible=0;
for(let n=1;n<=6;n++){
 const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let m=0;m<2**pairs.length;m++){
  const a=Array.from({length:n},()=>[]);
  for(let k=0;k<pairs.length;k++)if(m&(1<<k)){const [i,j]=pairs[k];a[i].push(j);a[j].push(i);}
  total++;if(check(a))eligible++;
 }
}
// A large block-cut family with articulation branches and arbitrary-size cells.
let mixedTrees=0, seed=101577;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
for(let z=0;z<2000;z++){
 const adj=[[]]; function add(){adj.push([]);return adj.length-1;}
 function edge(u,v){adj[u].push(v);adj[v].push(u);}
 for(let i=0;i<1+z%50;i++){
  const u=rand(adj.length);
  if(rand(3)===0){edge(u,add());continue;}
  const len=3+rand(16);let v=u;for(let j=1;j<len;j++){const w=add();edge(v,w);v=w;}edge(v,u);
 }
 assert(check(adj),"synthetic block tree");mixedTrees++;
}
// All nonnegative-excess sums on a quotient circuit contain a power >= 4.
function hit(lo,hi){for(let p=4;p<=hi;p*=2)if(p>=lo)return true;return false;}
let intervalCases=0, mixedPriceCases=0;
for(let a=2;a<=30;a++)for(let b=2;b<=30;b++)for(let u=0;u<9;u++)for(let v=0;v<9;v++){
 assert(hit(a+b,2*a+u+2*b+v),"parallel interval forest");
 intervalCases++;
}
// Illustrate signed-cost threshold: C=20, c=1/2, k<=10,
// total p>2(2C+k+1), actual chosen intervals can be singleton or wider.
for(let k=0;k<=10;k++)for(let p=1;p<=250;p++)for(let q=1;q<=250;q++){
 const A=20-Math.floor(p/2), B=20-Math.floor(q/2);
 if(p+q>=2*(40+k+2)){assert(A+B+k<=0,"signed threshold");mixedPriceCases++;}
}
console.log(JSON.stringify({totalGraphs:total,eligibleGraphs:eligible,mixedTrees,intervalCases,mixedPriceCases},null,2));