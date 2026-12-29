// Finite independent checks of Pass 484; no imported repository code.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=4841229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
function gadget(n,edges,src,dst){
 const adj=Array.from({length:n},()=>[]);for(const [a,b] of edges){adj[a].push(b);adj[b].push(a)}
 const menu=new Set(),cycles=new Set();
 function path(v,used,l){if(v===dst){menu.add(l);return}for(const w of adj[v])if(!(used>>w&1))path(w,used|1<<w,l+1)}
 path(src,1<<src,0);
 for(let r=0;r<n;r++)(function cycle(v,used,l){for(const w of adj[v]){if(w===r&&l>=3)cycles.add(l);else if(w>r&&!(used>>w&1))cycle(w,used|1<<w,l+1)}})(r,1<<r,1);
 return {degrees:adj.map(a=>a.length),menu:[...menu].sort((a,b)=>a-b),cycles:[...cycles].sort((a,b)=>a-b)}
}
const tri=gadget(3,[[0,1],[1,2],[2,0]],0,1);
assert(JSON.stringify(tri.menu)==="[1,2]"&&JSON.stringify(tri.cycles)==="[3]","triangle");
const hept=gadget(7,[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,0],[0,2],[3,5]],1,4);
assert(JSON.stringify(hept.degrees)==="[3,2,3,3,2,3,2]","heptagon degrees");
assert(JSON.stringify(hept.menu)==="[3,4,5,6]"&&JSON.stringify(hept.cycles)==="[3,5,6,7]","heptagon spectrum");
let offsets=0,stars=0,safeColorings=0,neighbors=0,wrapper=0;
for(let i=0;i<100000;i++){
 const P=2**(3+rnd(20)),r=2+rnd(5),s=2+rnd(5);
 assert((P-r)+(P-s)+(r+s)===2*P,"negative pair");
 assert((P-r)+(P+r-2)+2===2*P,"mixed pair");
 assert((P-2)+4+(P-2)===2*P,"length four");
 offsets++;
 const l=1+rnd(100000),p=2**(1+Math.floor(Math.log2(l)));
 assert(p-1>=l&&p-1<=2*l-1,"adjacent wrapper V obstruction");
 wrapper++;
}
for(let i=0;i<15000;i++){
 const a=2+rnd(5),b=2+rnd(5),n=a+b,edges=[];
 for(let j=0;j<a;j++)for(let k=a;k<n;k++)if(rnd(100)<35)edges.push([j,k,rnd(5)]);
 let forbidden=false;const adjacent=(x,y)=>edges.some(([p,q])=>(p===x&&q===y)||(q===x&&p===y));
 for(let x=0;x<edges.length;x++)for(let y=x+1;y<edges.length;y++){
 const f=edges[x],g=edges[y];if(f[2]!==g[2])continue;
 if(f.slice(0,2).some(z=>g.slice(0,2).includes(z)))continue;
 if(f.slice(0,2).some(z=>g.slice(0,2).some(w=>adjacent(z,w))))forbidden=true;
 }
 if(!forbidden){
  safeColorings++;
  for(let c=0;c<5;c++){
   const ce=edges.filter(e=>e[2]===c),verts=new Set(ce.flatMap(e=>e.slice(0,2))),adj=Array.from({length:n},()=>[]);
   for(const [x,y] of ce){adj[x].push(y);adj[y].push(x)}
   for(const [x,y] of ce)assert(adj[x].length<=1||adj[y].length<=1,"star edges");
   for(const [x,y,c2] of edges)if(verts.has(x)&&verts.has(y))assert(c2===c,"induced star forest");
  }
 }
 stars++;
}
for(let i=0;i<10000;i++){
 const L=1+rnd(100),h=1+rnd(100),a=Array.from({length:h*L},(_,j)=>[Math.floor(j/L),j%L]);
 assert(new Set(a.map(x=>x.join(":"))).size===h*L,"neighbor palette injection");neighbors++;
}
console.log(JSON.stringify({tri,hept,offsets,wrapper,stars,safeColorings,neighbors,seed}));