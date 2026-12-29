// Pass 446: finite block census; the inequalities are combinatorial controls,
// not a replay of the cited compactness theorem.
"use strict";
function assert(x,m){if(!x)throw Error(m);}
function blocks(adj){
 let n=adj.length, tin=Array(n).fill(0),low=Array(n).fill(0), stack=[],out=[],tick=0;
 function dfs(v,p){
  tin[v]=low[v]=++tick;
  for(let u of adj[v]){
   if(!tin[u]){stack.push([v,u]);dfs(u,v);low[v]=Math.min(low[v],low[u]);
    if(low[u]>=tin[v]){let e=[],z;do{z=stack.pop();e.push(z);}while(z[0]!==v||z[1]!==u);out.push(e);}
   }else if(u!==p&&tin[u]<tin[v]){stack.push([v,u]);low[v]=Math.min(low[v],tin[u]);}
  }
 }
 for(let v=0;v<n;v++)if(!tin[v])dfs(v,-1);
 return out;
}
function test(adj){
 let n=adj.length,bs=blocks(adj),membership=Array(n).fill(0),maps=bs.map(es=>{let m=new Map();for(let [u,v] of es){m.set(u,1+(m.get(u)||0));m.set(v,1+(m.get(v)||0));}for(let v of m.keys())membership[v]++;return m;});
 let d=adj.filter(a=>a.length<3).length,cyc=maps.filter(m=>m.size>=3);
 if(cyc.some(m=>[...m.values()].filter(x=>x===2).length<2))return false;
 let artInc=0,lowInc=0,cov=new Set(),ordinary=0,nonordinary=0;
 for(let m of cyc){
  let art=[...m.keys()].filter(v=>membership[v]>1), missing=[...m.keys()].filter(v=>membership[v]===1&&adj[v].length<3);
  artInc+=art.length;lowInc+=[...m.values()].filter(x=>x===2).length;for(let v of m.keys())cov.add(v);
  if(art.length===2&&missing.length===0){ordinary++;assert(art.every(v=>m.get(v)===2),"not ordinary ports");}else nonordinary++;
 }
 assert(n-cov.size<=2*d,"outside cycle-block count");
 assert(artInc<=2*cyc.length+3*d,"articulation incidence sum");
 assert(lowInc<=2*cyc.length+4*d,"bivalent incidence sum");
 assert(nonordinary<=3*d,"ordinary block exception count");
 return true;
}
let total=0,eligible=0;
for(let n=1;n<=6;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let z=0;z<2**pairs.length;z++){
  const a=Array.from({length:n},()=>[]);
  for(let k=0;k<pairs.length;k++)if(z&(1<<k)){let [i,j]=pairs[k];a[i].push(j);a[j].push(i);}
  total++;if(test(a))eligible++;
 }
}
console.log(JSON.stringify({totalGraphs:total,eligibleGraphs:eligible},null,2));
