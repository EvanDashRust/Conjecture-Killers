// Pass 876 finite controls: node check_pass876.js
const assert=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const pop=n=>{let c=0;while(n){n&=n-1;c++}return c};
let S=876;function R(n){S=(Math.imul(S,1664525)+1013904223)>>>0;return (S>>>8)%n}
let fixtures=0,systems=0,cutSize=0,sharp=0,cheap=0,clusters=0;
function test(adj,L,colors){
 const n=adj.length,k=L.length,paths=[],seen=new Set();
 for(let x=0;x<k;x++)for(const v of L[x]){
  function dfs(u,m){
   for(let y=x+1;y<k;y++)if(colors[y]!==colors[x]&&L[y].includes(u)){
    const id=x+":"+y+":"+m;if(!seen.has(id)){seen.add(id);paths.push({x,y,m})}
   }
   for(const w of adj[u])if(!(m>>w&1))dfs(w,m|(1<<w));
  }dfs(v,1<<v);
 }
 if(!paths.length)return;
 const d=Array(1<<n).fill(-1);d[0]=0;for(let m=0;m<d.length;m++)if(d[m]>=0)for(const p of paths)if(!(m&p.m))d[m|p.m]=Math.max(d[m|p.m],d[m]+1);
 const q=Math.max(...d);
 let H=-1,c=n+1;for(let m=1;m<(1<<n);m++)if(pop(m)<c&&paths.every(p=>p.m&m)){H=m;c=pop(m)}
 assert(H>=0&&c<=2*q,"linear ordinary transversal");
 if(c===2*q)sharp++;
 const visited=new Set();
 for(let v=0;v<n;v++)if(!(H>>v&1)&&!visited.has(v)){
  const a=[v];visited.add(v);for(let i=0;i<a.length;i++)for(const w of adj[a[i]])if(!(H>>w&1)&&!visited.has(w)){visited.add(w);a.push(w)}
  const labels=range(k).filter(x=>L[x].some(u=>a.includes(u)));
  assert(new Set(labels.map(x=>colors[x])).size<=1,"component sees at most one old class");clusters++;
 }
 const D=Math.min(...paths.map(p=>pop(p.m)+1)),dist=range(n).map(()=>n+1);
 const Q=range(n).filter(i=>H>>i&1);for(const i of Q)dist[i]=0;
 for(let j=0;j<Q.length;j++)for(const w of adj[Q[j]])if(dist[w]>dist[Q[j]]+1){dist[w]=dist[Q[j]]+1;Q.push(w)}
 const min=new Map();
 for(let x=0;x<k;x++){const z=1+Math.min(...L[x].map(v=>dist[v]));min.set(colors[x],Math.min(min.get(colors[x])??Infinity,z))}
 const m=[...min.values()].filter(v=>2*v<D).length;
 assert(m<=c,"cheap class count");cheap+=m;fixtures++;systems+=paths.length;cutSize+=c;
}
for(let t=0;t<1600;t++){
 const n=3+R(6),k=2+R(8),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,R(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R(5)===0)edge(i,j);
 const L=range(k).map(()=>{const a=[R(n)];if(R(3)===0){const w=R(n);if(!a.includes(w))a.push(w)}return a});
 const z=2+R(k-1),colors=range(k).map(()=>R(z));colors[0]=0;colors[1]=1;test(adj,L,colors);
}
// Complete ordinary graph on five sites, each with its own old label:
// q=2, ordinary hitting number=4; verifies sharpness of factor two.
test(range(5).map(i=>range(5).filter(j=>i!==j)),range(5).map(i=>[i]),range(5));
console.log("connected colored fixtures "+fixtures+", crossing excursion systems "+systems);
console.log("minimum ordinary cut total "+cutSize+", tight 2q fixtures "+sharp+", residual components "+clusters+", cheap classes "+cheap);
console.log("PASS: color-respecting ordinary cut and actual component ownership");
