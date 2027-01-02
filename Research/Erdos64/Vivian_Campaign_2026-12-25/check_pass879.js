// Pass 879: finite block-path, max-migration, cutoff arithmetic controls.
// Run: node check_pass879.js
const assert=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=879;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
const key=(a,b)=>a<b?a+":"+b:b+":"+a;
function allPaths(adj,starts,ends,allowed,callback){
 for(const v of starts)if(allowed>>v&1){
  function dfs(u,m,p){
   if(ends.includes(u))callback(p,m);
   for(const w of adj[u])if((allowed>>w&1)&&!(m>>w&1))dfs(w,m|(1<<w),[...p,w]);
  }dfs(v,1<<v,[v]);
 }
}
function blocks(adj,F){
 const disc=Array(adj.length).fill(0),low=disc.slice(),stack=[],B=[],by=new Map();let t=0;
 function dfs(v,p){
  disc[v]=low[v]=++t;
  for(const w of adj[v])if(F>>w&1){
   if(!disc[w]){stack.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);
    if(low[w]>=disc[v]){
     const a=[];let e;do{e=stack.pop();a.push(e)}while(e[0]!==v||e[1]!==w);
     const id=B.length;B.push(new Set(a.flat()));for(const [x,y] of a)by.set(key(x,y),id);
    }
   }else if(w!==p&&disc[w]<disc[v]){stack.push([v,w]);low[v]=Math.min(low[v],disc[w])}
  }
 }
 for(let v=0;v<adj.length;v++)if((F>>v&1)&&!disc[v])dfs(v,-1);
 return {B,by};
}
let hullCases=0,blockPaths=0,multiBlockPaths=0,edgeCoverage=0;
function hullTest(adj,L){
 const n=adj.length,all=(1<<n)-1;let F=0,a=0;const coverage=new Set();
 for(let x=0;x<L.length;x++)for(let y=x+1;y<L.length;y++)allPaths(adj,L[x],L[y],all,(p,m)=>{
   a=Math.max(a,p.length+1);F|=m;for(let i=0;i+1<p.length;i++)coverage.add(key(p[i],p[i+1]));
 });
 assert(F!==0,"hull");
 const {B,by}=blocks(adj,F),memo=new Map();
 function maxIn(id,v,w){
  const z=id+":"+key(v,w);if(memo.has(z))return memo.get(z);
  const mask=[...B[id]].reduce((m,u)=>m|(1<<u),0);let mx=-1;
  allPaths(adj,[v],[w],mask,p=>{mx=Math.max(mx,p.length-1)});assert(mx>=0,"block route");memo.set(z,mx);return mx;
 }
 for(let i=0;i<n;i++)if(F>>i&1)for(const j of adj[i])if(i<j&&(F>>j&1)){
  assert(coverage.has(key(i,j)),"hull induced edge covered");edgeCoverage++;
 }
 for(let x=0;x<n;x++)if(F>>x&1)allPaths(adj,[x],range(n),F,p=>{
  blockPaths++;const route=[];
  for(let i=0;i+1<p.length;i++){
   const id=by.get(key(p[i],p[i+1]));assert(id!==undefined,"edge has block");
   if(!route.length||route.at(-1).id!==id)route.push({id,u:p[i],v:p[i+1]});else route.at(-1).v=p[i+1];
  }
  assert(new Set(route.map(r=>r.id)).size===route.length,"block path simple");
  if(route.length>=3){multiBlockPaths++;
   const m=route.slice(1,-1).map(r=>maxIn(r.id,r.u,r.v));
   assert(m.reduce((x,y)=>x+y,0)-Math.max(...m)<=2*a,"intermediate through maxima covered");
  }
  assert(p.length-1<=14*a*a,"hull max cap");
 });
 hullCases++;
}
for(let t=0;t<500;t++){
 const n=3+R(6),adj=range(n).map(()=>[]);const edge=(i,j)=>{if(!adj[i].includes(j)){adj[i].push(j);adj[j].push(i)}};
 for(let i=1;i<n;i++)edge(i,R(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R(7)===0)edge(i,j);
 const L=range(2+R(4)).map(()=>{const a=[R(n)];if(R(4)===0){const w=R(n);if(!a.includes(w))a.push(w)}return a});
 hullTest(adj,L);
}
// Exact long block chains with repeated outer labels.
for(let t=0;t<20;t++){
 const n=9+R(5),adj=range(n).map(()=>[]);
 for(let i=1;i<n;i++){adj[i-1].push(i);adj[i].push(i-1)}
 hullTest(adj,[[0,n-1],[Math.floor(n/2)]]);
}
let migration=0,cold=0,arith=0;
for(let t=0;t<20000;t++){
 const a=2+R(25),b=a*a*(2+R(20)),r=1+R(12),cap=14*a*a+2;
 const prices=range(r).map(()=>b-a+R(1000)),frags=range(r+1).map(()=>R(cap+1));
 const V=prices.reduce((s,p)=>s+p,0),P=V+frags.reduce((s,p)=>s+p,0);
 assert((P-V)*(b-a)<=2*cap*V,"migration");migration++;
 const mins=range(2+R(12)).map(()=>b+R(400)),maxs=mins.map(x=>x+R(100000));
 const tails=mins.map(()=>1+R(a)),hi=mins.map((_,i)=>tails[i]+R(cap-tails[i]+1));
 const D=Math.min(...mins.map((x,i)=>x+tails[i])),PP=Math.max(...maxs.map((x,i)=>x+hi[i]));
 assert(Math.max(...maxs)>=PP-cap&&Math.min(...mins)<=D&&mins.every(x=>x>=D-a),"cold hull extrema");
 cold++;
 const W=100+R(5000),K=Math.max(1,Math.floor(Math.cbrt(W+1))),L=Math.floor(K/20),aa=K+L-1;
 assert(aa*aa<=4*Math.pow(W+1,2/3),"subsquare cutoff");arith++;
}
console.log("hulls "+hullCases+", actual ordinary hull paths "+blockPaths+", multi-block paths "+multiBlockPaths+", induced edges covered "+edgeCoverage);
console.log("migration price controls "+migration+", cold-arm extrema "+cold+", cutoff arithmetic "+arith);
console.log("PASS: actual through-block coverage, hull path cap and price migration");
