// Pass 785 exhaustive labelled five-jump geodesic interval types; not graph-order census.
const assert=(x,m)=>{if(!x)throw Error(m)};
let candidates=0,valid=0,types=[0,0,0],branches=0;
for(let xa=1;xa<=2;xa++)for(let xb=1;xb<=2;xb++)for(let y0=1;y0<=2;y0++)for(let y1=1;y1<=2;y1++)for(let y2=1;y2<=2;y2++){
 const X=[...Array(xa).fill(0),...Array(xb).fill(1)],Y=[...Array(y0).fill(0),...Array(y1).fill(1),...Array(y2).fill(2)];
 let choices=[];for(let i=0;i<Y.length;i++){choices.push([i]);for(let j=i+1;j<Y.length;j++)choices.push([i,j]);}
 let ydeg=Array(Y.length).fill(0),edges=[];
 function enumerate(i){
   if(i<X.length){
     for(let a of choices){if(a.some(j=>ydeg[j]>=2))continue;
       for(let j of a)ydeg[j]++;edges.push(a);
       enumerate(i+1);edges.pop();for(let j of a)ydeg[j]--;}
     return;
   }
   if(ydeg.some(d=>d===0))return;
   candidates++;
   const nx=X.length,ny=Y.length;
   let a=0,U=[1,2],xs=3,ys=xs+nx,ws=ys+ny,v=ws+3,n=v+1;
   let adj=Array.from({length:n},()=>[]);
   const add=(u,z)=>{adj[u].push(z);adj[z].push(u)};
   for(let u of U)add(a,u);
   for(let i=0;i<nx;i++){add(U[X[i]],xs+i);for(let j of edges[i])add(xs+i,ys+j)}
   for(let j=0;j<ny;j++)add(ys+j,ws+Y[j]);for(let w=0;w<3;w++)add(ws+w,v);
   function cycle(D){
     for(let start=0;start<n;start++){
       function dfs(u,depth,seen){if(depth===D-1)return adj[u].includes(start);
         for(let w of adj[u])if(w>start&&!seen.has(w)){seen.add(w);if(dfs(w,depth+1,seen))return true;seen.delete(w)}
         return false}
       if(dfs(start,0,new Set([start])))return true;
     }
     return false;
   }
   if(cycle(4)||cycle(8))return;
   valid++;
   let Wsets=[new Set(),new Set()];
   for(let i=0;i<nx;i++)for(let j of edges[i])Wsets[X[i]].add(Y[j]);
   assert(Wsets[0].size+Wsets[1].size===3,"disjoint partition");
   let dbl=Wsets[0].size===2?0:1,sgl=1-dbl;
   assert(Wsets[dbl].size===2&&Wsets[sgl].size===1,"two plus one");
   let xds=X.map((x,i)=>x===dbl?i:-1).filter(i=>i>=0);
   assert(xds.length===1,"unique double X");
   let yy=edges[xds[0]];assert(yy.length===2&&Y[yy[0]]!==Y[yy[1]],"distinct double W");
   for(let j of yy)assert(ydeg[j]===1&&Y.filter(w=>w===Y[j]).length===1,"double-side unique parents");
   let numX=X.filter(x=>x===sgl).length,numY=Y.filter(y=>y===[...Wsets[sgl]][0]).length;
   assert(numX===numY&&(numX===1||numX===2),"singleton branch matching");
   types[numX]++;branches++;
 }
 enumerate(0);
}
assert(valid===18&&types[1]===6&&types[2]===12,"complete labelled classification");
console.log("Complete bounded geodesic-interval adjacency candidates:",candidates);
console.log("C4/C8-free physical intervals:",valid,"single:",types[1],"double single-side:",types[2]);
console.log("Classified all intervals:",branches);
// Exact arithmetic of the terminal ticket count.
let cases=0;
for(let f5=0;f5<=96;f5++)for(let pairs=0;2*pairs<=f5;pairs++)for(let bd=0;bd<=f5;bd++){
 let singles=f5-2*pairs;
 assert(2*f5-2*pairs-(f5-bd)===singles+bd,"ticket deficit");
 cases++;
}
console.log("Terminal ticket arithmetic:",cases);
