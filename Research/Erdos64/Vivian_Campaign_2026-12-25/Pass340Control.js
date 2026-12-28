"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const powers=x=>x>=4&&Number.isInteger(Math.log2(x));
const combos=(a,k)=>{if(k===0)return [[]];if(a.length<k)return [];return combos(a.slice(1),k-1).map(x=>[a[0],...x]).concat(combos(a.slice(1),k));};
const bits=x=>{let a=[];for(let i=0;x;i++,x>>>=1)if(x&1)a.push(i);return a};
function census(n,k){
 const g=Array(n).fill(0),deg=Array.from({length:n},(_,i)=>i<k?2:3),profiles=new Map();let nodes=0,full=0,bc=0;
 function hit(u,v){function dfs(x,seen,d){if(x===v)return d===3||d===7;if(d>=7)return false;let B=g[x]&~seen;for(const y of bits(B))if(dfs(y,seen|1<<y,d+1))return true;return false}return dfs(u,1<<u,0);}
 function connected(skip){let v=skip===0?1:0,m=1<<v,Q=[v];while(Q.length){let u=Q.pop();for(const y of bits(g[u]&~m&~(skip<0?0:1<<skip))){m|=1<<y;Q.push(y)}}return m===(((1<<n)-1)^(skip<0?0:1<<skip));}
 function menu(u,v){let s=new Set();function go(x,seen,d){if(x===v){s.add(d);return}for(const y of bits(g[x]&~seen))go(y,seen|1<<y,d+1)}go(u,1<<u,0);return [...s].sort((a,b)=>a-b)}
 function complete(){full++;if(!connected(-1)||Array.from({length:n},(_,i)=>i).some(i=>!connected(i)))return;bc++;let pairs=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)pairs.push(menu(i,j));let key=JSON.stringify(pairs);if(!profiles.has(key))profiles.set(key,{pairs,graph:g.slice()});}
 function go(u){nodes++;while(u<n&&!deg[u])u++;if(u===n){complete();return}let want=deg[u],c=[];for(let v=u+1;v<n;v++)if(deg[v]&&!(g[u]>>v&1))c.push(v);if(c.length<want)return;
  function rec(j,left){if(left===0){let old=deg[u];deg[u]=0;let feasible=true;for(let v=u+1;v<n&&feasible;v++)if(deg[v]){let avail=0;for(let w=u+1;w<n;w++)if(w!==v&&deg[w]&&!(g[v]>>w&1))avail++;if(avail<deg[v])feasible=false}if(feasible)go(u+1);deg[u]=old;return}
   for(let z=j;z<=c.length-left;z++){let v=c[z];if(!deg[v]||hit(u,v))continue;g[u]|=1<<v;g[v]|=1<<u;deg[v]--;rec(z+1,left-1);deg[v]++;g[u]^=1<<v;g[v]^=1<<u}
  }rec(0,want);
 }go(0);return {n,k,nodes,full,bc,profiles:[...profiles.values()]};
}

const pairList=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const reports=[];
for(const [n,k] of [[3,3],[7,3],[6,4],[8,4],[10,4]]){
 let c=census(n,k);if(n===10)for(const p of c.profiles){
   const bad=pairList.filter((_,i)=>!p.pairs[i].includes(7));
   assert(bad.length===2&&new Set(bad.flat()).size===4,"missing middle pairs");
   assert(p.pairs.every(m=>[5,6,8,9].every(v=>m.includes(v))),"common four prices");
 }
 reports.push({n,k,nodes:c.nodes,full:c.full,bc:c.bc,turnProfiles:c.profiles.length,matchingBandCertified:n===10?c.profiles.length:0});
}
let seed=340642;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
// Token states 0,1,2 are offsets 2.5,3.5,4.5; ordinary sum states=2, special sum=1.
function assign(n,C,M,special){
 const mate=Array(n),mm=Array(n),cost=Array(n).fill(2),a=Array(n).fill(-1),seen=new Set();let cc=0,odd=0,sp=0;
 for(let [u,v] of C){mate[u]=v;mate[v]=u;}
 for(let [u,v] of M){mm[u]=v;mm[v]=u;}
 if(special>=0){let [u,v]=C[special];cost[u]=cost[v]=1;}
 for(let u=0;u<n;u++)if(!seen.has(u)){
  let seq=[],x=u;do {seq.push(x);seen.add(x);seen.add(mate[x]);x=mm[mate[x]];}while(x!==u);
  cc++;const ix=seq.findIndex(v=>cost[v]===1);
  if(ix>=0){sp++;seq=seq.slice(ix).concat(seq.slice(0,ix)); // start special directed connector at 1 -> 0
    a[seq[0]]=1;a[mate[seq[0]]]=0;let next=0;
    for(let j=1;j<seq.length;j++){a[seq[j]]=next;a[mate[seq[j]]]=2-next;next=2-next;}
  }else if(seq.length%2){odd++;a[seq[0]]=a[mate[seq[0]]]=1;let next=0;for(let j=1;j<seq.length;j++){a[seq[j]]=next;a[mate[seq[j]]]=2-next;next=2-next;}}
  else {let next=0;for(let j=0;j<seq.length;j++){a[seq[j]]=next;a[mate[seq[j]]]=2-next;next=2-next;}}
 }
 assert(a.every(x=>x>=0),"missing token");
 for(let [u,v] of C)assert(a[u]+a[v]===cost[u],"connector price");
 for(let [u,v] of M)assert(a[u]+a[v]!==2,"missing middle turn");
 return {a,cc,odd,sp};
}
let tests={assemblies:0,components:0,odd:0,special:0,turnChecks:0,cycleChecks:0};
for(let z=0;z<10000;z++){let m=1+rnd(40),N=4*m,tokens=shuffle(Array.from({length:N},(_,i)=>i)),C=[],M=[];for(let i=0;i<N;i+=2)C.push([tokens[i],tokens[i+1]]);for(let i=0;i<m;i++){let p=shuffle([4*i,4*i+1,4*i+2,4*i+3]);M.push([p[0],p[1]],[p[2],p[3]])}let loops=C.map(([u,v],i)=>(u>>2)===(v>>2)?i:-1).filter(i=>i>=0);if(loops.length>1)continue;let spec=loops.length?loops[0]:(rnd(2)?rnd(C.length):-1);let {a,cc,odd,sp}=assign(N,C,M,spec);tests.assemblies++;tests.components+=cc;tests.odd+=odd;tests.special+=sp;
 const bad=new Set(M.flatMap(([x,y])=>[x*N+y,y*N+x]));
 for(let i=0;i<m;i++)for(let j=0;j<4;j++)for(let k=j+1;k<4;k++){let u=4*i+j,v=4*i+k,d=5+a[u]+a[v];assert([5,6,7,8,9].includes(d)&&(!bad.has(u*N+v)||d!==7),"turn menu");tests.turnChecks++}
 // Check exact price on closed walks in the abstract quotient, using each connector once.
 let adj=Array.from({length:m},()=>[]);for(let i=0;i<C.length;i++){let [u,v]=C[i];adj[u>>2].push([i,u,v]);adj[v>>2].push([i,v,u]);}
 for(let t=0;t<4;t++){let root=rnd(m),v=root,used=new Set(),walk=[];while(true){const opts=adj[v].filter(([i])=>!used.has(i));if(!opts.length)break;let [i,u,w]=opts[rnd(opts.length)];used.add(i);walk.push([i,u,w]);v=w>>2;if(v===root){let L=0;for(let j=0;j<walk.length;j++){const [i,u,w]=walk[j],q=walk[(j+1)%walk.length][1];L+=(i===spec?2:1)+5+a[w]+a[q]}assert(L===8*walk.length,"lift price");tests.cycleChecks++;break}}}
}
console.log(JSON.stringify({census:reports,tests},null,2));
