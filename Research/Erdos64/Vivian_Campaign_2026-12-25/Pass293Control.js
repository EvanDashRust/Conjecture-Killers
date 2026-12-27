// Pass 293 finite graph controls, run with Node.js.
// Abstract incidence graphs only; no physical counterexample census.
"use strict";
const assert=(b,m)=>{if(!b)throw Error(m)};
function P(g){
 const n=g.length;
 // For each possible exceptional vertex, iteratively peel thresholds 2 there, 3 elsewhere.
 for(let q=0;q<n;q++){
  let alive=Array(n).fill(true), changed=true;
  while(changed){changed=false;
   for(let v=0;v<n;v++)if(alive[v]&&g[v].reduce((a,x,u)=>a+(x&&alive[u]?1:0),0)<(v===q?2:3)){alive[v]=false;changed=true;}
  }
  if(alive.some(Boolean))return false;
 }
 return true;
}
function countEdges(g,vs){let e=0;for(let i of vs)for(let j of vs)if(i<j)e+=g[i][j];return e}
function isTwoTree(g,vs){
 let a=[...vs];while(a.length>2){let v=a.find(v=>a.filter(u=>g[v][u]).length===2);if(v===undefined)return false;let [x,y]=a.filter(u=>g[v][u]);if(!g[x][y])return false;a=a.filter(u=>u!==v)}
 return a.length===2&&g[a[0]][a[1]]===1;
}
function clusters(g){
 const n=g.length,te=[],seen=new Set;
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)if(g[a][b]&&g[a][c]&&g[b][c])te.push([a,b,c]);
 let cs=[];for(let i=0;i<te.length;i++)if(!seen.has(i)){
  seen.add(i);let q=[i], vs=new Set(te[i]);for(let k=0;k<q.length;k++)for(let j=0;j<te.length;j++)if(!seen.has(j)&&te[j].filter(v=>te[q[k]].includes(v)).length>=2){seen.add(j);q.push(j);te[j].forEach(v=>vs.add(v))}
  cs.push([...vs]);
 }
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(g[a][b]&&!cs.some(c=>c.includes(a)&&c.includes(b)))cs.push([a,b]);
 return cs;
}
let tested=0, legal=0, sat=0, pairs=0, clusterCount=0, cycleChecks=0;
for(let n=2;n<=6;n++){
 let edges=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)edges.push([u,v]);
 for(let mask=0;mask<2**edges.length;mask++){
  tested++;let g=Array.from({length:n},()=>Array(n).fill(0));
  edges.forEach(([u,v],k)=>{if(mask>>k&1)g[u][v]=g[v][u]=1});if(!P(g))continue;legal++;
  let vs=Array.from({length:n},(_,i)=>i),m=countEdges(g,vs);
  if(m===2*n-3){sat++;assert(isTwoTree(g,vs),"saturation");}
  let cs=clusters(g);clusterCount+=cs.length;
  for(let i=0;i<cs.length;i++){
   let c=cs[i];assert(countEdges(g,c)===2*c.length-3&&isTwoTree(g,c),"cluster");
   for(let v of vs)if(!c.includes(v)){assert(c.filter(u=>g[u][v]).length<=1,"excursion");pairs++}
   for(let j=0;j<i;j++)assert(c.filter(v=>cs[j].includes(v)).length<=1,"intersection");
  }
  // Enumerate simple incidence cycles, with alternating distinct clusters/vertices.
  // Start from a cluster and use only cluster indices >= start to deduplicate partly.
  for(let start=0;start<cs.length;start++){
   function walk(cpath,vpath){
    let last=cpath.at(-1);
    for(let v of cs[last])if(!vpath.includes(v)){
     for(let j=start;j<cs.length;j++)if(j!==last&&cs[j].includes(v)){
      if(j===start&&cpath.length>=3){
       let vp=[...vpath,v],k=vp.length,thin=cpath.map((_,i)=>!!g[vp[(i+k-1)%k]][vp[i]]);
       let tt=thin.filter((x,i)=>x&&thin[(i+1)%k]).length;
       assert(tt>=2,"thin-thin cycle");cycleChecks++;
      }else if(!cpath.includes(j))walk([...cpath,j],[...vpath,v]);
     }
    }
   }
   walk([start],[]);
  }
 }
}
console.log({tested,legal,sat,clusterCount,pairs,cycleChecks});
let strips=0,longest=0;
function testStrip(n,edges){
 let g=Array.from({length:n},()=>[]);for(let [u,v] of edges){g[u].push(v);g[v].push(u)}
 let lens=new Set;
 function dfs(u,mask,l){if(u===n-1){lens.add(l);return}for(let v of g[u])if(!(mask>>v&1))dfs(v,mask|1<<v,l+1)}
 dfs(0,1,0);let a=[...lens].sort((x,y)=>x-y);strips++;
 assert(a.at(-1)===n-1&&a.length===n-a[0],"strip spectrum");longest=Math.max(longest,n);
}
function go(n,e,u,v){testStrip(n,e);if(n===13)return;let w=n,ne=[...e,[u,w],[v,w]];go(n+1,ne,u,w);go(n+1,ne,v,w)}
go(3,[[0,1],[0,2],[1,2]],1,2);
console.log({strips,longest});
