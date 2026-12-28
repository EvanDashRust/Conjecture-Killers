// Pass 368: independent finite parity and derivation-budget controls.
// Run node Pass368Control.js; no dependencies.
"use strict";
function ok(x,m){if(!x)throw Error(m);}
let seed=368;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
function bitcount(x){let c=0;while(x){x&=x-1;c++;}return c;}
function shuffle(a){for(let j=a.length-1;j>0;j--){let i=rng(j+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function graph(n){
 let E=Array.from({length:n},(_,i)=>[i,(i+1)%n]);
 for(let z=0;z<1000;z++){
  let p=shuffle(Array.from({length:n},(_,i)=>i));let m=[];
  for(let i=0;i<n;i+=2)m.push([p[i],p[i+1]]);
  if(m.some(([a,b])=>Math.abs(a-b)===1||Math.abs(a-b)===n-1))continue;
  return E.concat(m);
 }
 throw Error("matching generation");
}
function cuts(n,E){
 let C=[];
 for(let S=1;S<(1<<n)-1;S+=2){
  let b=0;for(let i=0;i<E.length;i++){let [u,v]=E[i];if(((S>>u)^(S>>v))&1)b|=1<<i;}
  C.push(b);
 }
 return C;
}
function cycles(n,E){
 let adj=Array.from({length:n},()=>[]);
 for(let i=0;i<E.length;i++){let [a,b]=E[i];adj[a].push([b,i]);adj[b].push([a,i]);}
 let out=[];
 for(let s=0;s<n;s++){
  function dfs(v,V,L,F,first){
   for(let [u,i] of adj[v]){
    if(u===s){if(L>=2&&first<v)out.push(F|(1<<i));continue;}
    if(u<s||(V>>u&1))continue;
    dfs(u,V|(1<<u),L+1,F|(1<<i),L===0?u:first);
   }
  }
  dfs(s,1<<s,0,0,-1);
 }
 return out;
}
function minjoin(n,E,c,target){
 let dp=new Float64Array(1<<n);dp.fill(Infinity);dp[0]=0;
 for(let i=0;i<E.length;i++){
  let [a,b]=E[i],p=(1<<a)|(1<<b),d=dp.slice();
  for(let j=0;j<dp.length;j++)if(dp[j]+c[i]<d[j^p])d[j^p]=dp[j]+c[i];
  dp=d;
 }
 return dp[target];
}
let testedGraphs=0,rejectedGraphs=0,circuitChecks=0,candidates=0,qualified=0,rootCases=0,localCutChecks=0,strongerCutCases=0,strictGainCases=0,childChecks=0,maxK=0;
for(let n of [6,8,10,12])for(let rep=0;rep<55;rep++){
 let E=graph(n),C=cuts(n,E);
 if(C.some(x=>bitcount(x)<3)){rejectedGraphs++;continue;}
 testedGraphs++;
 let CY=cycles(n,E),m=E.length,marker=rng(m),M=1<<marker;
 let list=[];
 for(let j=0;j<m;j++)if(j!==marker)list.push([[j,1]]);
 for(let k=0;k<90;k++){
  let p=shuffle(Array.from({length:m},(_,i)=>i).filter(i=>i!==marker)).slice(0,1+rng(4));
  list.push(p.map(i=>[i,1+rng(5)]));
 }
 for(let pairs of list){
  candidates++;
  let J=0,w=0,T=0,cap=0,K=0,dsum=0,weight=Array(m).fill(1);
  for(let [i,x] of pairs){J|=1<<i;w+=x;let [a,b]=E[i];T^=(1<<a)|(1<<b);weight[i]=x;let k=Math.floor((x+1)/2);K+=k;dsum+=x-(2*k-1);}
  let valid=true;
  for(let cyc of CY){
   let sign=bitcount(cyc&~J&~M);
   for(let [i,x] of pairs)if(cyc>>i&1)sign-=x;
   circuitChecks++;
   if(cyc&M)cap=Math.max(cap,-sign);
   else if(sign<3){valid=false;break;}
  }
  if(!valid)continue;
  qualified++;if(cap<=2)rootCases++;
  weight[marker]=cap;
  let opt=minjoin(n,E,weight,T),realEdges=m-1,bare=realEdges-pairs.length;
  ok(opt===w,"J is minimum T join");
  ok(2*w<=bare+cap-3,"strict fractional budget");
  ok(4*K-pairs.length+2*dsum<=realEdges+cap-3,"child excess budget");
  childChecks++;maxK=Math.max(maxK,K);
  if(2*w===bare+cap-3)strictGainCases++;
  let lambdaWeighted=0;
  for(let [i,x] of pairs){
   let lam=Infinity;
   for(let cc of C)if((cc&J)===(1<<i))lam=Math.min(lam,bitcount(cc));
   ok(lam>=3&&Number.isFinite(lam),"restricted cut");
   lambdaWeighted+=(lam-1)*x;localCutChecks++;
  }
  ok(lambdaWeighted<=bare+cap,"weighted restricted-cut inequality");
  if(lambdaWeighted>2*w)strongerCutCases++;
 }
}
// Derivation clock: generate finite rooted trees with arbitrary nonnegative
// excesses at proper nodes; choose sufficient local edge budgets, then replay.
let trees=0,nodeChecks=0;
for(let rep=0;rep<2500;rep++){
 let count=1+rng(100),po=[-1],ch=Array.from({length:count},()=>[]);
 for(let i=1;i<count;i++){po.push(rng(i));ch[po[i]].push(i);}
 let delta=Array.from({length:count},(_,i)=>i===0?-1:rng(50)),edge=Array(count).fill(0);
 let B=0,internalE=0,internalD=0,leafD=0;
 for(let i=0;i<count;i++){
  let k=ch[i].length;if(!k){if(i)leafD+=delta[i];continue;}
  let sum=ch[i].reduce((s,j)=>s+delta[j],0);
  edge[i]=Math.max(5,3*k+2*sum-delta[i])+rng(8);
  B=Math.max(B,edge[i]);internalE+=edge[i];if(i)internalD+=delta[i];
  for(let j of ch[i])ok(2*delta[j]<=edge[i]+delta[i]-3,"local recurrence");
 }
 if(count>1)ok(3*(count-1)+internalD+2*leafD<=internalE-1,"global telescoping");
 for(let i=1;i<count;i++){
  ok(delta[i]<=B-3,"uniform cap");nodeChecks++;
 }
 trees++;
}

// Larger 3-edge-connected cubic controls with a nonbare path of three edges.
// T consists of its two ends, so weighted shortest path checks minimum T-join.
function flow(n,E,s,t,uf=null){
 const cap=Array.from({length:n},()=>Array(n).fill(0));
 for(let [a,b] of E){if(uf){a=uf(a);b=uf(b);}if(a!==b){cap[a][b]++;cap[b][a]++;}}
 let value=0;
 while(true){
  let p=Array(n).fill(-1),q=[s];p[s]=s;
  for(let i=0;i<q.length&&p[t]<0;i++)for(let v=0;v<n;v++)if(p[v]<0&&cap[q[i]][v]>0){p[v]=q[i];q.push(v);}
  if(p[t]<0)return value;
  let add=Infinity;for(let v=t;v!==s;v=p[v])add=Math.min(add,cap[p[v]][v]);
  for(let v=t;v!==s;v=p[v]){cap[p[v]][v]-=add;cap[v][p[v]]+=add;}value+=add;
 }
}
let largerGraphs=0,largerCandidates=0,largerQualified=0,internalCutImprovements=0;
for(let rep=0;rep<90;rep++){
 const n=24,E=graph(n),m=E.length;
 if(Array.from({length:n-1},(_,i)=>i+1).some(v=>flow(n,E,0,v)<3))continue;
 largerGraphs++;
 let adj=Array.from({length:n},()=>[]);
 for(let i=0;i<m;i++){let [u,v]=E[i];adj[u].push([v,i]);adj[v].push([u,i]);}
 // cycles as arrays (the graph has >32 edges)
 let CY=[];
 for(let s=0;s<n;s++){
  function dfs(v,vs,es,first){
   for(let [u,i] of adj[v]){
    if(u===s){if(es.length>=2&&first<v)CY.push([...es,i]);continue;}
    if(u<s||vs.includes(u)||es.length>=7)continue;
    dfs(u,[...vs,u],[...es,i],es.length===0?u:first);
   }
  }
  dfs(s,[s],[],-1);
 }
 const marker=rng(m);
 for(let rep2=0;rep2<100;rep2++){
  let s=rng(n),vs=[s],ids=[];
  for(let k=0;k<3;k++){let a=adj[vs.at(-1)].filter(([v,i])=>!vs.includes(v)&&i!==marker);if(!a.length)break;let [v,i]=a[rng(a.length)];vs.push(v);ids.push(i);}
  if(ids.length!==3)continue;largerCandidates++;
  let cap=0,valid=true;
  for(let cy of CY){let j=cy.filter(i=>ids.includes(i)).length,mark=cy.includes(marker);let signed=cy.length-(mark?1:0)-2*j;if(mark)cap=Math.max(cap,-signed);else if(signed<3){valid=false;break;}}
  if(!valid)continue;largerQualified++;
  // Nonnegative weights; marker might cost zero.
  let dist=Array(n).fill(Infinity),used=Array(n).fill(false);dist[s]=0;
  for(let z=0;z<n;z++){let v=-1;for(let i=0;i<n;i++)if(!used[i]&&(v<0||dist[i]<dist[v]))v=i;if(v<0)break;used[v]=true;for(let [u,i] of adj[v])dist[u]=Math.min(dist[u],dist[v]+(i===marker?cap:1));}
  ok(dist[vs.at(-1)]===3,"three-edge J shortest path");
  let lamCost=0;
  for(let e of ids){
   let parent=Array.from({length:n},(_,i)=>i),f=v=>{while(parent[v]!==v)v=parent[v];return v;};
   for(let j of ids)if(j!==e){let [a,b]=E[j];parent[f(a)]=f(b);}
   let [a,b]=E[e],lambda=flow(n,E,f(a),f(b),f);ok(lambda>=3,"large restricted cut");
   lamCost+=lambda-1;if(e===ids[1]&&lambda>=4)internalCutImprovements++;
  }
  ok(lamCost<=m-1-ids.length+cap,"large weighted cut capacity");
 }
}

console.log(JSON.stringify({largerGraphs,largerCandidates,largerQualified,internalCutImprovements,testedGraphs,rejectedGraphs,circuitChecks,candidates,qualified,rootCases,localCutChecks,strongerCutCases,strictGainCases,childChecks,maxK,trees,nodeChecks},null,2));
