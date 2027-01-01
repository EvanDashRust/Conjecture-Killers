// Pass 784: literal index/graph controls for the bounded-width construction.
// Fixtures avoid C3,C4,C8 but need not avoid higher dyadic cycles.
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=0x64784,Rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
let fixtures=0,short=0,light=0,edges=0,bags=0,running=0,maxAll=0,maxBip=0;
for(let k=0;k<3000;k++){
 let n=10+Math.floor(Rand()*35),adj=Array.from({length:n},()=>new Set()),parity=Array(n).fill(0);
 const add=(a,b)=>{adj[a].add(b);adj[b].add(a)};
 for(let v=1;v<n;v++){let possible=Array.from({length:v},(_,i)=>i).filter(i=>adj[i].size<3);
 let a=possible[Math.floor(Rand()*possible.length)];add(a,v);parity[v]=1-parity[a];}
 let bip=k%2===0;
 function bad(a,b){
   function dfs(v,l,seen){if(v===b)return l===2||l===3||l===7;if(l===7)return false;for(let w of adj[v])if(!seen.has(w)){seen.add(w);if(dfs(w,l+1,seen))return true;seen.delete(w)}return false}
   return dfs(a,0,new Set([a]));
 }
 let pairs=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!bip||parity[a]!==parity[b])pairs.push([a,b]);
 for(let i=pairs.length-1;i>0;i--){let j=Math.floor(Rand()*(i+1));[pairs[i],pairs[j]]=[pairs[j],pairs[i]]}
 for(let [a,b] of pairs)if(adj[a].size<3&&adj[b].size<3&&!adj[a].has(b)&&!bad(a,b)&&Rand()<.85)add(a,b);
 let root=Math.floor(Rand()*n),depth=Array(n).fill(-1),order=[root];depth[root]=0;
 for(let i=0;i<order.length;i++)for(let w of adj[order[i]])if(depth[w]<0){depth[w]=depth[order[i]]+1;order.push(w)}
 let parents=adj.map((a,v)=>[...a].filter(u=>depth[u]===depth[v]-1));
 let dom=Array(n),idom=Array(n).fill(-1);dom[root]=new Set([root]);let X=new Set(),M=Array.from({length:n},()=>[]);
 for(let v of order.slice(1)){
   let c=new Set(dom[parents[v][0]]);for(let u of parents[v])for(let a of c)if(!dom[u].has(a))c.delete(a);
   idom[v]=[...c].sort((a,b)=>depth[b]-depth[a])[0];c.add(v);dom[v]=c;
   let h=depth[v]-depth[idom[v]];
   if(parents[v].length>=2){assert(h!==2&&h!==4&&h>=3,"C4/C8 merger jump");if(h>3)X.add(v);else{M[idom[v]].push(v);short++}}
 }
 for(let a of order){assert(M[a].length<=(a===root?4:2),"local short-merge multiplicity")}
 const lca=(u,v)=>[...dom[u]].filter(a=>dom[v].has(a)).sort((a,b)=>depth[b]-depth[a])[0];
 let B=Array.from({length:n},(_,v)=>X.has(v)?new Set():new Set([v])),kept=[];
 for(let v of order.slice(1)){
   if(X.has(v))continue;
   if(parents[v].length===1){let u=parents[v][0];if(!X.has(u)){B[v].add(u);kept.push([u,v])}}
   else{
     let a=idom[v],us=new Set();
     for(let w of parents[v]){assert(!X.has(w)&&parents[w].length===1,"W unique inward");let u=parents[w][0];
       assert(parents[u].length===1&&parents[u][0]===a,"U unique inward");
       assert(!us.has(u),"distinct U arms");us.add(u);
       for(let x of [a,u,w])B[x].add(v);kept.push([w,v])
     }
   }
 }
 for(let u=0;u<n;u++)for(let v of adj[u])if(u<v&&depth[u]===depth[v]&&!X.has(u)&&!X.has(v)){
   let a=lca(u,v),h=depth[u]-depth[a];assert(h>=2,"triangle-free horizontal LCA");
   if(h!==2)continue;
   assert(parents[u].length===1&&parents[v].length===1,"shallow endpoints unique");
   let p=parents[u][0],q=parents[v][0];assert(p!==q&&idom[p]===a&&idom[q]===a,"actual 5-cycle arms");
   for(let x of [u,p,a,q,v])B[x].add(v);kept.push([u,v]);light++;
 }
 for(let v=0;v<n;v++)for(let x of X)B[v].delete(x);
 const T=Array.from({length:n},()=>[]);for(let v of order.slice(1)){T[v].push(idom[v]);T[idom[v]].push(v)}
 for(let [u,v] of kept){assert(B.some(b=>b.has(u)&&b.has(v)),"coverage");edges++}
 for(let x of order)if(!X.has(x)){
   let nodes=order.filter(v=>B[v].has(x));assert(nodes.length>0,"vertex present");
   let q=[nodes[0]],seen=new Set(q);for(let i=0;i<q.length;i++)for(let y of T[q[i]])if(!seen.has(y)&&B[y].has(x)){seen.add(y);q.push(y)}
   assert(q.length===nodes.length,"running intersection");running++;
 }
 for(let x of order){assert(B[x].size<=(bip?6:7),"bag size");bags++}
 maxAll=Math.max(maxAll,...B.map(b=>b.size));if(bip)maxBip=Math.max(maxBip,...B.map(b=>b.size));fixtures++;
}
// Complete finite support-label controls at a root with three outward neighbors.
// Each branch supplies two possible W labels; support size two or three.
let supp=[];for(let mask=1;mask<8;mask++){
 let I=[0,1,2].filter(i=>mask>>i&1);if(I.length<2)continue;
 for(let w=0;w<(1<<I.length);w++){let z=[-1,-1,-1];I.forEach((i,j)=>z[i]=(w>>j)&1);supp.push(z)}
}
let sets=0,mx=0;
function ok(a,b){
 let common=[0,1,2].filter(i=>a[i]>=0&&b[i]>=0);
 if(common.length===1)return a[common[0]]!==b[common[0]];
 for(let i=0;i<common.length;i++)for(let j=i+1;j<common.length;j++){
   if((a[common[i]]===b[common[i]])===(a[common[j]]===b[common[j]]))return false;
 }return true;
}
function rec(start,A){
 sets++;mx=Math.max(mx,A.length);
 for(let i=start;i<supp.length;i++)if(A.every(a=>ok(a,supp[i])))rec(i+1,[...A,supp[i]])
}
rec(0,[]);assert(mx===4,"root support maximum");
console.log("Graph geometry fixtures:",fixtures);
console.log("Short merger intervals:",short,"shallow horizontal edges:",light);
console.log("Retained-edge coverage:",edges,"running intersection:",running,"bag bound checks:",bags);
console.log("Max observed bag sizes (all / bipartite):",maxAll,maxBip);
console.log("Complete local root support families:",sets,"maximum:",mx);
