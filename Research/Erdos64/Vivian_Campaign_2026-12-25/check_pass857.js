"use strict";
// Finite controls; not a proof of the signed/price dependencies.
let graphs=0,tri=0,foot=0,carriers=0,excursions=0;
function assert(b){if(!b)throw Error("failed")}
function paths(adj,a,b,allowed){let lens=[];function dfs(v,seen,len){if(v===b){lens.push(len);return}for(const w of adj[v])if(!seen.has(w)&&(w===b||allowed.has(w))){seen.add(w);dfs(w,seen,len+1);seen.delete(w)}}dfs(a,new Set([a]),0);return lens}
for(let n=1;n<=4;n++){
 let N=n+3, edges=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(i<n)edges.push([i,j]);
 for(let mask=0;mask<2**edges.length;mask++){
 let a=Array.from({length:N},()=>[]);for(let e=0;e<edges.length;e++)if(mask&(1<<e)){let [x,y]=edges[e];a[x].push(y);a[y].push(x)}
 let Z=new Set(Array.from({length:n},(_,i)=>i)),vis=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(let j of a[q[i]])if(Z.has(j)&&!vis.has(j)){vis.add(j);q.push(j)}
 if(vis.size!==n||[n,n+1,n+2].some(i=>a[i].length===0))continue;
 graphs++;let p={},d={};for(let i=n;i<N;i++)for(let j=n;j<N;j++)if(i!==j){let ls=paths(a,i,j,Z);assert(ls.length);p[i+","+j]=Math.max(...ls);d[i+","+j]=Math.min(...ls)}
 for(let x=n;x<N;x++)for(let y=n;y<N;y++)for(let z=n;z<N;z++)if(x!==y&&y!==z&&x!==z){assert(p[x+","+y]<=p[x+","+z]+p[z+","+y]);tri++}
 for(let x=n;x<N;x++)for(let y=n;y<N;y++)if(x!==y)for(let v of a[x])for(let w of a[x]){let ls=paths(a,v,w,Z);if(ls.length){assert(Math.min(...ls)<=2*p[x+","+y]-2);foot++}}
 }
}
// Composition of physically disjoint owner components: explicit geodesic
// spines with private two-contact ears. Synthetic carriers need not be minima.
for(let d=3;d<=10;d++)for(let mask=0;mask<2**(d-1);mask++){
 let Q=Array.from({length:d+1},(_,i)=>i), adj=Q.map(()=>[]), retained=new Set(Q),eligible=[];
 function edge(x,y){adj[x].push(y);adj[y].push(x)}
 for(let i=0;i<d;i++)edge(i,i+1);
 for(let i=1;i<d;i++){let v=adj.length;adj.push([]);let w=adj.length;adj.push([]);edge(i,v);edge(v,w);edge(w,i+1);if(mask&(1<<(i-1))){retained.add(v);retained.add(w);eligible.push(i)}}
 let low=0,pure=0;for(let i=1;i<d;i++){if(adj[i].filter(j=>retained.has(j)).length<3)low++;if(!adj[i].some(j=>j>d&&retained.has(j)))pure++}
 assert(low===pure);carriers++;
 let ls=paths(adj,0,d,retained);assert(Math.max(...ls)===d+2*eligible.length);excursions+=ls.length;
}
console.log(JSON.stringify({graphs,maximumTriangleChecks:tri,footDiameterChecks:foot,carrierChecks:carriers,actualCarrierPaths:excursions}));
