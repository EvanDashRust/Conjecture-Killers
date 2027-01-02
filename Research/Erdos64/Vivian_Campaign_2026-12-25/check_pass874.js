// Pass 874 deterministic finite controls: node check_pass874.js
const assert=(v,m)=>{if(!v)throw Error(m)};
let seed=874;const R=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const range=n=>Array.from({length:n},(_,i)=>i);
function test(adj,L){
 const n=adj.length,k=L.length,paths=[], uniq=new Set();
 for(let x=0;x<k;x++)for(const v of L[x]){
  function dfs(u,m,p){
   for(let y=x+1;y<k;y++)if(L[y].includes(u)){
    const id=x+":"+y+":"+m;
    if(!uniq.has(id)){uniq.add(id);paths.push({x,y,m,p:[...p]})}
   }
   for(const w of adj[u])if(!(m>>w&1))dfs(w,m|(1<<w),[...p,w]);
  }
  dfs(v,1<<v,[v]);
 }
 const dp=Array(1<<n).fill(null);dp[0]=[];
 for(let m=0;m<dp.length;m++)if(dp[m]!==null){
  for(const p of paths)if(!(p.m&m)){
   const j=m|p.m;if(dp[j]===null||dp[j].length<dp[m].length+1)dp[j]=[...dp[m],p];
  }
 }
 let pack=[];for(const p of dp)if(p&&p.length>pack.length)pack=p;
 const q=pack.length, used=pack.reduce((m,p)=>m|p.m,0), ends=new Set(pack.flatMap(p=>[p.x,p.y]));
 const comps=[],seen=new Set();
 for(let v=0;v<n;v++)if(!(used>>v&1)&&!seen.has(v)){
  const a=[v];seen.add(v);for(let i=0;i<a.length;i++)for(const w of adj[a[i]])if(!(used>>w&1)&&!seen.has(w)){a.push(w);seen.add(w)}
  const labels=range(k).filter(x=>L[x].some(w=>a.includes(w)));
  assert(labels.length<=1,"augment via off-pack component");comps.push({a,labels});
 }
 let H=0,exception=new Set(ends);
 for(const P of pack){
  const contacts=new Map();
  for(let x=0;x<k;x++)if(!ends.has(x)){
   const a=new Set(L[x].filter(w=>P.m>>w&1));
   for(const C of comps)if(C.labels.includes(x))for(const v of C.a)for(const w of adj[v])if(P.m>>w&1)a.add(w);
   if(a.size)contacts.set(x,a);
  }
  if(contacts.size===1)exception.add([...contacts.keys()][0]);
  if(contacts.size>=2){
   const all=new Set([...contacts.values()].flatMap(s=>[...s]));
   assert(all.size===1,"two distinct unused-label contacts augment");H|=1<<[...all][0];
  }
 }
 assert(exception.size<=3*q,"exception cap");
 for(const p of paths)if(!exception.has(p.x)||!exception.has(p.y))assert(p.m&H,"good label separator");
 if(q===1&&k>=4){assert(H&&!(H&(H-1)),"single hub");for(const p of paths)assert(p.m&H,"universal hub")}
 return {q,paths:paths.length};
}
let cases=0,paths=0,q1=0,q1large=0;
function fixture(adj,L){const r=test(adj,L);cases++;paths+=r.paths;if(r.q===1){q1++;if(L.length>=4)q1large++}}
for(let t=0;t<1200;t++){
 const n=3+R(6),k=2+R(6),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,R(i));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R(5)===0)edge(i,j);
 const L=range(k).map(()=>{const a=[R(n)];if(R(3)===0){const w=R(n);if(!a.includes(w))a.push(w)}return a});
 fixture(adj,L);
}
for(let t=0;t<120;t++){
 const k=4+R(5),n=k+1,adj=range(n).map(()=>[]);
 for(let i=1;i<n;i++){adj[0].push(i);adj[i].push(0)}
 fixture(adj,range(k).map(i=>[i+1]));
}
// k=3 exception: the three feet in an ordinary triangle have pairwise
// intersecting proper excursions but no universal ordinary site.
const triangle=[[1,2],[0,2],[0,1]];
assert(test(triangle,[[0],[1],[2]]).q===1,"three-label exception");
console.log("connected fixtures "+cases+", true excursion endpoint/mask systems "+paths);
console.log("packing-one fixtures "+q1+", packing-one with at least four labels "+q1large);
console.log("three-label triangle exception checked");
console.log("PASS: maximum packing, concentrated contacts, exceptional labels and universal hub");
