// Pass 449: local arithmetic and block-footprint controls, not a graph proof.
let seed=4492026;
function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(x,m){if(!x)throw Error(m);}
let cycles=0, menus=0, trees=0, physical=0, twoConnected=0;
for(let j=2;j<=11;j++){
 for(let n=0;n<3**j;n++){
  let t=n,a=[];for(let i=0;i<j;i++){a.push(t%3);t=Math.floor(t/3);}
  if(a.some((x,i)=>x===1&&a[(i+1)%j]===1))continue;
  let g=a.filter(x=>x===0).length,s=a.filter(x=>x===2).length;
  ok(j<=2*g+2*s,"cycle count");
  for(let k=g;k<=g+5;k++){
    let K=4;if(k<K||3*k-j<3*K*K)ok(k<2*s+3*K*K,"guarded bound");
  }
  cycles++;
 }
}
// Artificial bounded menus containing a consecutive pair. No graph hypothesis here.
for(let z=0;z<1500;z++){
 let K=7+rng(10),k=K+rng(3*K),A=new Set([0]),lo=0,hi=0,designLo=0,designHi=0;
 for(let i=0;i<k;i++){
  let a=1+rng(Math.max(1,Math.floor((K-3)/2))),b=2*a+3+rng(K-2*a-2);
  let u=a+rng(b-a),B=[...new Set([a,b,u,u+1])];
  let next=new Set;for(let x of A)for(let y of B)next.add(x+y);
  A=next;lo+=a;hi+=b;designLo+=i<K?u:a;designHi+=i<K?u+1:b;
 }
 ok(designLo-lo<=K*K&&hi-designHi<=K*K,"endpoint losses");
 for(let t=designLo;t<=designHi;t++)ok(A.has(t),"constructive interval");
 for(let t=lo+K*K;t<=hi-K*K;t++)ok(A.has(t),"integer interval");
 menus++;
}
// Random bipartite block-cut trees with the stipulated degree/mark rules.
for(let z=0;z<9000;z++){
 let b=2+rng(35),T=Array.from({length:b},()=>[]);
 // Attach each new block to an existing cut node or create one on an existing block.
 for(let i=1;i<b;i++){
  let c;
  if(T.length>b&&rng(3)===0)c=b+rng(T.length-b);
  else{let p=rng(i);c=T.length;T.push([p]);T[p].push(c);}
  T[i].push(c);T[c].push(i);
 }
 let marked=new Set;
 for(let i=0;i<b;i++)if(T[i].length===1||rng(4)===0)marked.add(i);
 for(let c=b;c<T.length;c++)if(T[c].length===2){
   let [u,v]=T[c];
   if(T[u].length===2&&T[v].length===2&&!marked.has(u)&&!marked.has(v))marked.add(rng(2)?u:v);
 }
 let s=marked.size;
 ok(b<=4*s,"block-cut count");
 let exc=T.filter((a,i)=>a.length>=3||marked.has(i)).length;
 ok(exc<=2*s-2,"exception count");
 trees++;
}
// Physical controls: replace forest edges by K4-minus-terminal-edge bodies.
// These bodies are NOT dyadic-free; this only checks footprint coverage/degree bookkeeping.
function comps(n,edges,skip=-1){let adj=Array.from({length:n},()=>[]);for(let [u,v] of edges)if(u!==skip&&v!==skip){adj[u].push(v);adj[v].push(u);}
 let c=Array(n).fill(-1),cc=0;
 for(let i=0;i<n;i++)if(i!==skip&&c[i]<0){let q=[i];c[i]=cc;for(let j=0;j<q.length;j++)for(let v of adj[q[j]])if(c[v]<0){c[v]=cc;q.push(v);}cc++;}
 return {c,cc};}
function blocks(n,E){let adj=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [u,v]=E[i];adj[u].push([v,i]);adj[v].push([u,i]);}
 let num=Array(n).fill(0),low=Array(n).fill(0),seq=0,stack=[],out=[];
 function dfs(u,p){num[u]=low[u]=++seq;for(let [v,id] of adj[u]){if(id===p)continue;if(!num[v]){stack.push(id);dfs(v,id);low[u]=Math.min(low[u],low[v]);if(low[v]>=num[u]){let a=[],x;do{x=stack.pop();a.push(x)}while(x!==id);out.push(a);}}else if(num[v]<num[u]){stack.push(id);low[u]=Math.min(low[u],num[v]);}}}
 for(let u=0;u<n;u++)if(!num[u])dfs(u,-1);return out;}
for(let z=0;z<3200;z++){
 let n=5+rng(8),F=[],bare=[],H=[],N=n,existing=new Set;
 for(let v=1;v<n;v++)if(rng(3)!==0){let u=rng(v);F.push([u,v]);let a=N++,b=N++;H.push([u,a],[u,b],[v,a],[v,b],[a,b]);}
 let fc=comps(n,F);
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(fc.c[u]!==fc.c[v]&&rng(4)===0){bare.push([u,v]);H.push([u,v]);}
 physical++;
 if(comps(N,H).cc!==1||Array.from({length:N},(_,i)=>i).some(i=>comps(N,H,i).cc!==1))continue;
 // Restrict to faithful physical full leaves so singleton/footprint assertions apply.
 let deg=Array(N).fill(0);for(let [u,v] of H){deg[u]++;deg[v]++;}
 if(deg.some(d=>d<3))continue;
 twoConnected++;
 const Q=bare.map(([u,v])=>[fc.c[u],fc.c[v]]),Bs=blocks(fc.cc,Q),cover=new Set;
 for(let B of Bs){
  let ports=new Map,selected=new Set,raw=[];
  for(let id of B){let [u,v]=bare[id];raw.push([u,v]);for(let x of [u,v]){let c=fc.c[x];if(!ports.has(c))ports.set(c,new Set);ports.get(c).add(x);}}
  for(let i=0;i<F.length;i++){
   let [u,v]=F[i],P=ports.get(fc.c[u]);if(!P)continue;
   let split=comps(n,F.filter((_,k)=>k!==i)).c;
   if([...P].some(x=>split[x]===split[u])&&[...P].some(x=>split[x]===split[v])){
    selected.add(i);cover.add(i);
    let a=n+2*i,b=a+1;raw.push([u,a],[u,b],[v,a],[v,b],[a,b]);
   }
  }
  let ds=new Map;for(let [u,v] of raw){ds.set(u,(ds.get(u)||0)+1);ds.set(v,(ds.get(v)||0)+1);}
  let predicted=new Set;
  for(let P of ports.values())if(P.size===1){let x=[...P][0];let d=raw.filter(([u,v])=>u===x||v===x).length;if(d===2)predicted.add(x);}
  ok([...ds].every(([x,d])=>d>=2&&((d===2)===predicted.has(x))),"physical defect");
 }
 ok(cover.size===F.length,"footprint misses forest edge");
}
console.log(JSON.stringify({cyclicPatterns:cycles,artificialMenus:menus,blockCutTrees:trees,physicalTrials:physical,eligiblePhysicalControls:twoConnected,status:"passed"}));