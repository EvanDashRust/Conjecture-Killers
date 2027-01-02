// Pass 875: finite geometric and arithmetic controls. node check_pass875.js
const assert=(v,m)=>{if(!v)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const pop=n=>{let c=0;while(n){n&=n-1;c++}return c};
let seed=875;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let fixtures=0,systems=0,cuts=0,hits=0,highs=0,maxQ=0;
function test(adj,L){
 const n=adj.length,k=L.length,paths=[],seen=new Set();
 for(let x=0;x<k;x++)for(const i of L[x]){
  function dfs(v,m){
   for(let y=x+1;y<k;y++)if(L[y].includes(v)){
    const key=x+":"+y+":"+m;if(!seen.has(key)){seen.add(key);paths.push({x,y,m})}
   }
   for(const w of adj[v])if(!(m>>w&1))dfs(w,m|(1<<w));
  }dfs(i,1<<i);
 }
 const dp=Array(1<<n).fill(null);dp[0]=[];
 for(let m=0;m<dp.length;m++)if(dp[m]!==null)for(const p of paths)if(!(p.m&m)){
  const u=m|p.m;if(dp[u]===null||dp[u].length<dp[m].length+1)dp[u]=[...dp[m],p]
 }
 let packed=[];for(const p of dp)if(p&&p.length>packed.length)packed=p;
 const q=packed.length,used=packed.reduce((m,p)=>m|p.m,0),ends=new Set(packed.flatMap(p=>[p.x,p.y]));
 assert(q>=1,"connected with >=2 labels");maxQ=Math.max(maxQ,q);
 function comps(mask){
  const out=[],visited=new Set();
  for(let i=0;i<n;i++)if(!(mask>>i&1)&&!visited.has(i)){
   const a=[i];visited.add(i);for(let j=0;j<a.length;j++)for(const w of adj[a[j]])if(!(mask>>w&1)&&!visited.has(w)){visited.add(w);a.push(w)}
   out.push({a,labels:range(k).filter(x=>L[x].some(v=>a.includes(v)))});
  }return out;
 }
 const off=comps(used);let H=0,X=new Set(ends);
 for(const P of packed){
  const map=new Map();
  for(let x=0;x<k;x++)if(!ends.has(x)){
   const a=new Set(L[x].filter(v=>P.m>>v&1));
   for(const C of off)if(C.labels.includes(x))for(const v of C.a)for(const w of adj[v])if(P.m>>w&1)a.add(w);
   if(a.size)map.set(x,a);
  }
  if(map.size===1)X.add([...map.keys()][0]);
  if(map.size>=2){const all=new Set([...map.values()].flatMap(a=>[...a]));assert(all.size===1,"hub");H|=1<<[...all][0]}
 }
 assert(X.size<=3*q&&pop(H)<=q,"874 bounds");
 // Split exception labels using binary codes. Compute the actual ordinary
 // vertex cut by exhaustive hitting mask; this is a finite Menger control.
 const arr=[...X],bits=Math.ceil(Math.log2(Math.max(1,arr.length))),pos=new Map(arr.map((x,i)=>[x,i]));
 let S=H;
 for(let r=0;r<bits;r++){
  const cross=paths.filter(p=>pos.has(p.x)&&pos.has(p.y)&&(((pos.get(p.x)^pos.get(p.y))>>r)&1));
  let c=-1;for(let m=0;m<(1<<n);m++)if(pop(m)<=q&&cross.every(p=>p.m&m)){c=m;break}
  assert(c>=0,"cross cut <=q");S|=c;cuts++;
 }
 assert(pop(S)<=q*(1+Math.ceil(Math.log2(3*q))),"separator bound");
 assert(paths.every(p=>p.m&S),"universal proper excursion cut");hits+=paths.length;
 const C=comps(S);assert(C.every(c=>c.labels.length<=1),"one label per component");
 const D=Math.min(...paths.map(p=>pop(p.m)+1));const dist=range(n).map(()=>n+1);
 let queue=range(n).filter(i=>S>>i&1);for(const i of queue)dist[i]=0;
 for(let j=0;j<queue.length;j++)for(const w of adj[queue[j]])if(dist[w]>dist[queue[j]]+1){dist[w]=dist[queue[j]]+1;queue.push(w)}
 const dx=L.map(a=>1+Math.min(...a.map(v=>dist[v])));
 assert(dx.filter(v=>2*v<D).length<=pop(S),"cheap-label count");
 highs+=dx.filter(v=>2*v>=D).length;
 fixtures++;systems+=paths.length;
}
for(let t=0;t<1000;t++){
 const n=3+R(6),k=2+R(7),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,R(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(R(5)===0)edge(i,j);
 const L=range(k).map(()=>{const a=[R(n)];if(R(3)===0){const w=R(n);if(!a.includes(w))a.push(w)}return a});test(adj,L);
}
for(let t=0;t<60;t++){
 const k=4+R(5),n=k+1,adj=range(n).map(()=>[]);
 for(let i=1;i<n;i++){adj[0].push(i);adj[i].push(0)}test(adj,range(k).map(i=>[i+1]));
}
const dy=(a,b)=>{let p=4;while(p<a)p*=2;return p<=b};
let arith=0;
for(let t=0;t<20000;t++){
 const d=4+R(250),h=1+R(60),l1=d+R(100),l2=d+R(100);
 const F=R(40),e1=F+R(100),e2=F+R(100),u1=2*l1+e1,u2=2*l2+e2;
 // singleton exterior of length F (or zero direct same pair), or a true
 // full-bank interval with signed debt at most F and positive minimum.
 const a=R(2)===0?0:1+R(120),b=a===0?0:Math.max(a,2*a-F);
 assert(dy(l1+l2+a,u1+u2+b),"signed collision");arith++;
 // independent arms to same hub with one cheap (<D/2) implies their
 // summed path is small if both are cheap.
 const m=1+R(d),p=1+R(d);if(2*m<d&&2*p<d)assert(m+p<d,"cheap labels");
}
console.log("connected fixtures "+fixtures+", real endpoint/interior systems "+systems+", maximum packing "+maxQ);
console.log("binary-cut tests "+cuts+", verified excursion hits "+hits+", high labels "+highs);
console.log("signed collision arithmetic "+arith);
console.log("PASS: universal ordinary separator, one-label children, distance and interval collisions");
