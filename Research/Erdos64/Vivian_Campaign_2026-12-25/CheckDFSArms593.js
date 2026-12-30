// DFS ancestor-boundary and maximal-arm controls, on synthetic graphs.
// They test actual path topology; no synthetic graph is presumed to be a minimum.
let seed=5930413;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,m){if(!x)throw Error(m);}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(A,u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
function validPath(A,p){ck(new Set(p).size===p.length,"repeat");for(let i=1;i<p.length;i++)ck(A[p[i-1]].has(p[i]),"nonedge");}
let graphs=0,subtrees=0,boundaryEdges=0,witnesses=0,projectionCollisions=0,conditionalBudget=0,layerProfiles=0;
for(let t=0;t<600;t++){
 let h=2+rnd(10),n=h+10+rnd(45),A=graph(n),K=new Set(Array.from({length:h},(_,i)=>i));
 for(let i=h;i<n;i++){if(i>h&&rnd(3)!==0)add(A,i,h+rnd(i-h));for(let z=0;z<2+rnd(4);z++)add(A,i,rnd(n));}
 let parent=Array(n).fill(-2),depth=Array(n).fill(-1),tin=Array(n).fill(-1),tout=Array(n).fill(-1),time=0;
 function dfs(v,p,d){parent[v]=p;depth[v]=d;tin[v]=time++;for(let w of A[v])if(!K.has(w)&&tin[w]<0)dfs(w,v,d+1);tout[v]=time;}
 for(let v=h;v<n;v++)if(tin[v]<0)dfs(v,-1,0);
 let maxDepth=Math.max(...depth),at=Array.from({length:maxDepth+1},()=>[]);
 for(let v=h;v<n;v++)at[depth[v]].push(v);
 for(let d=0;d<=maxDepth;d++){
  let pairs=new Map(),allInterior=new Set(),byPower=new Map(),good=true,all=true;
  for(let root of at[d]){
   subtrees++;let sub=new Set(Array.from({length:n-h},(_,i)=>h+i).filter(v=>tin[root]<=tin[v]&&tin[v]<tout[root]));
   const labels=new Set();
   for(let u of sub)for(let v of A[u])if(!sub.has(v)){ck(K.has(v)||depth[v]<d&&tin[v]<=tin[root]&&tin[root]<tout[v],"nonancestor boundary");labels.add(v);boundaryEdges++;}
   let found=null;
   // Find a genuine power path through this subtree, up to length 8.
   for(let x of labels){
    let p=[x],seen=new Set(p);
    function search(v){let len=p.length-1;if(v!==x&&!sub.has(v)){
     return v!==x&&labels.has(v)&&[2,4,8].includes(len);
    }
    if(len>=8)return false;
    for(let w of A[v])if(!seen.has(w)&&(sub.has(w)||v!==x&&labels.has(w))){seen.add(w);p.push(w);if(search(w))return true;p.pop();seen.delete(w);}return false;}
    if(search(x)){found=p.slice();break;}
   }
   if(!found){all=false;continue;}
   validPath(A,found);witnesses++;
   let e=found.length-1;for(let v of found.slice(1,-1)){ck(sub.has(v)&&!allInterior.has(v),"nonprivate");allInterior.add(v);}
   let a=found[0],b=found.at(-1),key=[e,Math.min(a,b),Math.max(a,b)].join(",");
   if(pairs.has(key)){let p=pairs.get(key);if(p[0]!==a)p=p.slice().reverse();let cyc=[...found,...p.slice(1,-1).reverse()];validPath(A,cyc);ck(A[cyc.at(-1)].has(cyc[0])&&cyc.length===2*e,"collision");projectionCollisions++;good=false;}else pairs.set(key,found);
   byPower.set(e,(byPower.get(e)||0)+1);
  }
  let prev=at.slice(0,d).reduce((z,a)=>z+a.length,h);if([...byPower.values()].some(c=>c>2*prev))good=false;
  if(all&&good){ck(at[d].length<=6*prev,"layer bound");conditionalBudget++;}
  layerProfiles++;
 }
 graphs++;
}
let armGraphs=0,arms=0,residualComponents=0,rootChecks=0,longestChecks=0,neighborBudgetChecks=0;
for(let t=0;t<1000;t++){
 let h=1+rnd(7),n=h+15+rnd(60),A=graph(n),K=new Set(Array.from({length:h},(_,i)=>i)),ell=2+rnd(7);
 if(t%5===0){ // targeted many short leaf branches
  for(let i=h;i<n;i++){add(A,i,rnd(h));if(i>h&&rnd(4)===0)add(A,i,i-1);}
 }else for(let i=h;i<n;i++)for(let j=0;j<1+rnd(5);j++)add(A,i,rnd(n));
 let Z=new Set(),count=0;
 function find(root,len,blocked){
  let p=[root],seen=new Set(p);function walk(v,left){if(left===0)return true;
   for(let w of A[v])if(!blocked.has(w)&&!seen.has(w)){seen.add(w);p.push(w);if(walk(w,left-1))return true;p.pop();seen.delete(w);}return false;}
  return walk(root,len)?p.slice():null;
 }
 for(let root of K)while(true){let p=find(root,ell,new Set([...K,...Z]));if(!p)break;validPath(A,p);for(let v of p.slice(1)){ck(!K.has(v)&&!Z.has(v),"not private");Z.add(v);}count++;}
 let X=new Set([...K,...Z]),neighbors=new Set();for(let v of K)for(let w of A[v])if(!K.has(w))neighbors.add(w);
 for(let root of K){ck(!find(root,ell,X),"maximal arms");rootChecks++;}
 let seen=new Set(X),covered=new Set();
 for(let root of neighbors)if(!seen.has(root)){
  let W=[root];seen.add(root);for(let i=0;i<W.length;i++)for(let v of A[W[i]])if(!seen.has(v)){seen.add(v);W.push(v);}
  let B=new Set(W),blocked=new Set(Array.from({length:n},(_,i)=>i).filter(i=>!B.has(i)));
  ck(!find(root,ell-1,blocked),"root path");
  // If the component admits any path longer than 2ell-4,
  // first hit from the root would have supplied a whole arm.
  for(let v of W){ck(!find(v,2*ell-3,blocked),"long path countercontrol");longestChecks++;covered.add(v);}
  residualComponents++;
 }
 ck([...neighbors].every(v=>Z.has(v)||covered.has(v)),"lost neighbor");
 ck(neighbors.size<=ell*count+covered.size,"budget");neighborBudgetChecks++;
 armGraphs++;arms+=count;
}
// Recurrence bound with h>=1, r classes and L+1 depth layers:
let recurrence=0;
for(let t=0;t<1000;t++){let h=1+rnd(100),L=rnd(15),r=Math.floor(Math.log2(L+2)),prev=BigInt(h);
 for(let j=0;j<=L;j++){let z=2n*BigInt(r)*prev;prev+=z;}
 ck(prev-BigInt(h)===BigInt(h)*(BigInt(1+2*r)**BigInt(L+1)-1n),"DFS recurrence");recurrence++;
}
console.log(JSON.stringify({graphs,subtrees,boundaryEdges,witnesses,projectionCollisions,conditionalBudget,layerProfiles,armGraphs,arms,residualComponents,rootChecks,longestChecks,neighborBudgetChecks,recurrence}));
