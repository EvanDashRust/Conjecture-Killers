// Noncubic rank-four extension of AdjustablePatch203.js. All graph lengths physical.
// Run in same directory as the Pass 203 replay. Node.js, no external packages.
const {E,verify,W}=require("./AdjustablePatch203.js");
const gen=Function("function gen(k,r){let esn=k+r-1,a=Array.from({length:k},()=>Array(k).fill(0)),d=Array(k).fill(0),p=[],all=[],seen=new Map();const pairs=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)pairs.push([i,j]);function is2(){for(let cut=0;cut<k;cut++){let q=[cut?0:1],vis=new Set(q);for(let v of q)for(let w=0;w<k;w++)if(w!==cut&&a[v][w]&&!vis.has(w)){q.push(w);vis.add(w)}if(vis.size!==k-1)return false}return true}function canon(){let best=null,p=[],S=new Set;function dfs(){if(p.length===k){let c=\"\";for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)c+=a[p[i]][p[j]];if(best===null||c<best)best=c;return}for(let i=0;i<k;i++)if(!S.has(i)){S.add(i);p.push(i);dfs();p.pop();S.delete(i)}}dfs();return best}function rec(i,left){if(i===pairs.length){if(left||d.some(x=>x<3)||!is2())return;let code=p.join(\"\");all.push(code);if(seen.has(code))return;let c=canon();if(!seen.has(c))seen.set(c,pairs.flatMap(([u,v],j)=>Array(p[j]).fill([u,v])));return}let[u,v]=pairs[i];let cap=Math.min(left,esn-3*(k-2)/2);for(let x=0;x<=cap;x++){if(left-x<0)continue;d[u]+=x;d[v]+=x;p.push(x);a[u][v]=a[v][u]=x;let deficit=d.reduce((s,z)=>s+Math.max(3-z,0),0);if(deficit<=2*(left-x))rec(i+1,left-x);p.pop();d[u]-=x;d[v]-=x;a[u][v]=a[v][u]=0;}}\nrec(0,esn);return{k,r,raw:all.length,kernels:[...seen].map(([key,es])=>({key,es}))}}\nreturn gen")();
function tf(G){return !G.some((r,i)=>r.some(j=>G[j].some(k=>k!==i&&r.includes(k))))}
const kernels=[];for(let k=2;k<=5;k++)kernels.push(gen(k,4));
let records=[],extensions=[];
for(let row of kernels)for(let {key,es} of row.kernels){let cc=W.weighted(row.k,es);for(let n=row.k;n<=13;n++){let r={k:row.k,key,n,assignments:0,valid:0,good:0,bad:[]};E.compositions(n+3,es.length,ls=>{
  for(let i=1;i<es.length;i++)if(es[i][0]===es[i-1][0]&&es[i][1]===es[i-1][1]&&ls[i]<ls[i-1])return;r.assignments++;
  let G=E.graph(row.k,es,ls),g=E.valid(G)&&tf(G);if(W.ok(cc,ls)!==g)throw Error("cycle mismatch");if(!g)return;r.valid++;
  let m=E.menus(G),a=verify(G);if(a.good!==(m.good===true))throw Error("menu mismatch");if(a.good){r.good++;return}
  if(r.bad.length<2)r.bad.push({ls,...m});if(n>12)return;
  let x={n,key,ls,allowedChords:[],allowedEars:[]};for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!G[i].includes(j)){G[i].push(j);G[j].push(i);if(E.valid(G)&&tf(G))x.allowedChords.push([i,j]);G[i].pop();G[j].pop()}
  if(n===11)for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let H=G.map(x=>x.slice());H.push([i,j]);H[i].push(n);H[j].push(n);if(E.valid(H)&&tf(H))x.allowedEars.push([i,j])}
  extensions.push(x)
});records.push(r)}}console.log(JSON.stringify({kernels,records,extensions},null,2));