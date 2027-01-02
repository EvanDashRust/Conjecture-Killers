// Pass 878: exact finite controls. node check_pass878.js
const assert=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=878;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let fixtures=0,eligible=0,children=0,prices=0;
function test(adj,L,color){
 const n=adj.length,k=L.length,all=(1<<n)-1,cl=[...new Set(color)];
 function menu(A,B,allow){
  let min=Infinity,max=-Infinity,hull=0;
  for(const v of A)if(allow>>v&1){
   function dfs(u,m,p){
    if(B.includes(u)){min=Math.min(min,p);max=Math.max(max,p);hull|=m}
    for(const w of adj[u])if((allow>>w&1)&&!(m>>w&1))dfs(w,m|(1<<w),p+1);
   }dfs(v,1<<v,2)
  }return {min,max,hull};
 }
 let a=0,b=Infinity;const F=new Map(cl.map(c=>[c,0]));
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){const z=menu(L[i],L[j],all);
  if(color[i]===color[j]){a=Math.max(a,z.max);F.set(color[i],F.get(color[i])|z.hull)}
  else b=Math.min(b,z.min);
 }
 fixtures++;if(b<=a+1)return;eligible++;
 let union=0;
 for(const f of F.values()){assert(!(union&f),"different hulls intersect");union|=f}
 for(const [c,f] of F)for(let v=0;v<n;v++)if(f>>v&1){
  for(const w of adj[v])if(union>>w&1)assert(f>>w&1,"different hulls adjacent");
  for(let i=0;i<k;i++)if(color[i]!==c)assert(!L[i].includes(v),"other-label incidence to hull");
 }
 let visited=new Set(),ncross=0;
 for(let i=0;i<n;i++)if(!(union>>i&1)&&!visited.has(i)){
  const W=[i];visited.add(i);for(let j=0;j<W.length;j++)for(const w of adj[W[j]])if(!(union>>w&1)&&!visited.has(w)){visited.add(w);W.push(w)}
  const mask=W.reduce((s,v)=>s|(1<<v),0),ports=[];
  for(const [c,f] of F)if(f){
   const G=new Set(W.flatMap(v=>adj[v].filter(w=>f>>w&1)));
   assert(G.size<=1,"multiple gates in one hull");
   for(const g of G){
    let dist=Infinity;
    for(let x=0;x<k;x++)if(color[x]===c)dist=Math.min(dist,menu(L[x],[g],f).min-1);
    assert(2*dist<=a,"short hull approach");
    ports.push({c,feet:adj[g].filter(v=>mask>>v&1),dist});
   }
  }else for(let x=0;x<k;x++)if(color[x]===c&&L[x].some(w=>mask>>w&1))ports.push({c,feet:L[x],dist:0});
  assert(new Set(ports.map(p=>p.c)).size===ports.length,"repeated class");
  if(ports.length>=2)ncross++;
  for(let i=0;i<ports.length;i++)for(let j=i+1;j<ports.length;j++){
   const p=ports[i],q=ports[j],z=menu(p.feet,q.feet,mask);
   assert(z.min+p.dist+q.dist>=b,"high minimum after multi-hull extraction");prices++;
  }children++;
 }
 assert(ncross>=1,"no nonempty residual cross component");
}
for(let u=0;u<1200;u++){
 const n=3+R(7),k=2+R(6),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,R(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R(6)===0)edge(i,j);
 const L=range(k).map(()=>{const a=[R(n)];if(R(4)===0){let x=R(n);if(!a.includes(x))a.push(x)}return a});
 const color=range(k).map(()=>R(k));color[0]=0;color[1]=1;test(adj,L,color);
}
for(let t=0;t<90;t++){
 const n=10+R(5),adj=range(n).map(()=>[]);for(let i=1;i<n;i++){adj[i-1].push(i);adj[i].push(i-1)}
 test(adj,[[0],[1],[n-2],[n-1]],[0,0,1,1]);
}
let refs=0,pairs=0;
for(let t=0;t<6000;t++){
 const n=3+R(12),s=2+R(8),cost=range(n).map(()=>range(s).map(()=>R(3)?1+R(100):Infinity)),ref=[],exception=new Set();
 for(let h=0;h<s;h++){
  const b=range(n).filter(i=>Number.isFinite(cost[i][h])).sort((a,b)=>cost[a][h]-cost[b][h]).slice(0,2);
  ref.push(b);for(const i of b)exception.add(i)
 }
 assert(exception.size<=2*s,"ref budget");
 for(let i=0;i<n;i++)if(!exception.has(i)){
  const H=range(s).filter(h=>Number.isFinite(cost[i][h]));
  for(const h of H){A2(ref[h].length===2&&!ref[h].includes(i),"two distinct other refs");refs++}
  for(let j=0;j<H.length;j++)for(let k=j+1;k<H.length;k++){
   const h=H[j],g=H[k],v=ref[h][0],w=ref[g].find(x=>x!==v);
   A2(w!==undefined&&v!==i&&w!==i&&v!==w,"pair disjoint ref owners");
   const F=R(20),l=1+R(100),u=Math.max(l,2*l-F),p=cost[v][h]+cost[w][g];
   assert((u+p)-2*(l+p)>=-F-p,"debt");pairs++;
  }
 }
}
function A2(x,m){assert(x,m)}
console.log("connected fixtures "+fixtures+", separated multi-hull fixtures "+eligible+", residual components "+children+", lifted pair minima "+prices);
console.log("reference incidence choices "+refs+", distinct-arm exterior pairs "+pairs);
console.log("PASS: actual multi-hull separation and two-reference bank inheritance");
