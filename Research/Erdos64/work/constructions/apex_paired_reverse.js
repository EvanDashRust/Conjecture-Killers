const fs=require("fs");
const {decode}=require("./apex_paired_packing.js");
function search(n,edges,target){
 const N=n+2*edges.length, adj=Array.from({length:N},()=>[]);
 function add(x,y,w){adj[x].push([y,w]);adj[y].push([x,w]);}
 function pop(x,y){adj[x].pop();adj[y].pop();}
 for(let i=0;i<edges.length;i++){
   const [a,b]=edges[i],x=n+2*i;
   add(a,x,1);add(x,x+1,2);add(x+1,b,1);
 }
 function bad(x,y,w){
   function visit(u,seen,len){
     for(const [v,d] of adj[u]){
       if(seen&(1<<v))continue;
       const z=len+d;
       if(v==y){if(!(z&(z-1)))return true;}
       else if(visit(v,seen|1<<v,z))return true;
     }
     return false;
   }
   return visit(x,1<<x,w);
 }
 // Eliminate forbidden dyadics already entirely on initial packed routes.
 for(let i=0;i<edges.length;i++){const [a,b]=edges[i],v=n+2*i;
   const h=adj[a].findIndex(row=>row[0]===v);
   const q=adj[v].findIndex(row=>row[0]===a);
   adj[a].splice(h,1);adj[v].splice(q,1);const killed=bad(a,v,1);
   add(a,v,1);if(killed)return {calls:0,witness:null};
 }
 const opts=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!bad(a,b,2))opts.push([a,b,2,-1,a,b]);
 for(let i=0;i<edges.length;i++)for(let e=0;e<2;e++){
   const a=edges[i][e],port=n+2*i+e;
   for(let b=0;b<n;b++)if(a!==b&&!bad(port,b,1))opts.push([port,b,1,port,Math.min(a,b),Math.max(a,b)]);
 }
 let calls=0;
 function go(pool,chosen){
   ++calls;if(chosen.length===target)return chosen;
   for(let i=0;i<=pool.length-(target-chosen.length);i++){
     const o=pool[i]; add(o[0],o[1],o[2]);
     const remaining=pool.slice(i+1).filter(t=> (o[3]===-1||o[3]!==t[3])&&(o[4]!==t[4]||o[5]!==t[5])&&!bad(t[0],t[1],t[2]));
     const solution=go(remaining,chosen.concat([o])); pop(o[0],o[1]);
     if(solution)return solution;
   }
   return null;
 }
 return {calls:0,witness:go(opts,[]),searched:()=>calls};
}
if(require.main===module){
 const stat={};for(const g of fs.readFileSync(0,"utf8").trim().split(/\s+/)){
   const [n,F]=decode(g),L=Number(process.argv[2]);const q=search(n,F,L);
   const key=''+[n,L,F.length],s=stat[key]??={types:0,clean:0,survive:0,calls:0};
   s.types++;if(q.searched){s.clean++;s.calls+=q.searched();}
   if(q.witness){s.survive++;if(s.survive===1)console.log("first",key,g,JSON.stringify(q.witness));}
 }
 console.log(stat);
}
module.exports={search};
