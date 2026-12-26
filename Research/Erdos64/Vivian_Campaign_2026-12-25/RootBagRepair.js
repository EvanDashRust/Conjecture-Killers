function repairTest(bags,edges,D,maxBag=7){
 const N=bags.length;if(!N)throw Error("empty decomposition");let T=Array.from({length:N},()=>[]);for(let [u,v] of edges){if(u===v||u<0||v<0||u>=N||v>=N)throw Error("bad edge");T[u].push(v);T[v].push(u)}if(edges.length!==N-1)throw Error("not tree");
 let par=Array(N).fill(-2),tin=[],tout=[],order=[],depth=Array(N).fill(0);par[0]=-1;function dfs(u){tin[u]=order.length;order.push(u);for(let v of T[u])if(v!==par[u]){if(par[v]!==-2)throw Error("cycle");par[v]=u;depth[v]=depth[u]+1;dfs(v)}tout[u]=order.length-1}dfs(0);if(order.length!==N)throw Error("disconnected");
 let present=bags.map(b=>new Set(b)),def=[...new Set(D)],defSet=new Set(def),occ=new Map(def.map(d=>[d,[]])),rep=new Map;for(let i=0;i<N;i++)for(let d of present[i])if(defSet.has(d))occ.get(d).push(i);
 for(let d of def){let a=occ.get(d);if(!a.length)throw Error("defect absent");let set=new Set(a),todo=[a[0]],seen=new Set(todo);for(let i=0;i<todo.length;i++)for(let v of T[todo[i]])if(set.has(v)&&!seen.has(v)){seen.add(v);todo.push(v)}if(seen.size!==a.length)throw Error("defect occurrence disconnected");occ.set(d,a);rep.set(d,a[0])}
 const within=(v,u)=>tin[v]<=tin[u]&&tin[u]<=tout[v];
 let K=Math.ceil(Math.log2(N+1))+1,up=[par.map(v=>v<0?0:v)];for(let k=1;k<K;k++)up.push(up[k-1].map(v=>up[k-1][v]));function jump(u,d){for(let k=0;d;k++,d>>=1)if(d&1)u=up[k][u];return u}
 function neighbor(v,u){if(v===u)return -1;if(!within(v,u))return par[v];return jump(u,depth[u]-depth[v]-1)}
 let sub=Array(N).fill(0);for(let d of def)sub[rep.get(d)]++;for(let i=N-1;i>0;i--)sub[par[order[i]]]+=sub[order[i]];
 let diff=new Int32Array(N+1),badCount=0;function mark(l,r){if(l<=r){diff[l]++;diff[r+1]--;badCount++}}
 for(let v=0;v<N;v++){let here=[...present[v]].filter(d=>defSet.has(d)),h=def.length-here.length,size=present[v].size,counts=new Map;for(let w of T[v])counts.set(w,par[w]===v?sub[w]:def.length-sub[v]);for(let d of here){let w=neighbor(v,rep.get(d));if(w>=0)counts.set(w,counts.get(w)-1)}
  if(size+h>maxBag)mark(tin[v],tin[v]);
  for(let w of T[v])if(size+h-counts.get(w)>maxBag){if(par[w]===v)mark(tin[w],tout[w]);else{mark(0,tin[v]-1);mark(tout[v]+1,N-1)}}
 }
 let feasible=[],load=0;for(let i=0;i<N;i++){load+=diff[i];if(!load)feasible.push(order[i])}
 function build(r){let B=present.map(b=>new Set(b));for(let d of def)if(!B[r].has(d)){let prev=Array(N).fill(-2),q=[r];prev[r]=-1;let end=-1;for(let k=0;k<q.length;k++){let u=q[k];if(present[u].has(d)){end=u;break}for(let v of T[u])if(prev[v]===-2){prev[v]=u;q.push(v)}}for(let u=end;u>=0;u=prev[u])B[u].add(d)}return{bags:B.map(x=>[...x]),maxSize:Math.max(...B.map(x=>x.size))}}
 return {feasible:feasible.sort((a,b)=>a-b),badCount,witness:feasible.length?build(feasible[0]):null,build};
}
function randomized(){let seed=17,rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296},tested=0,roots=0,positive=0;for(let z=0;z<1600;z++){let n=1+(rng()*35|0),E=[],T=Array.from({length:n},()=>[]),B=Array.from({length:n},()=>[]);for(let i=1;i<n;i++){let j=rng()*i|0;E.push([i,j]);T[i].push(j);T[j].push(i)}let V=1+(rng()*20|0),D=[];for(let v=0;v<V;v++){let a=rng()*n|0,S=new Set([a]),q=[a],max=1+(rng()*Math.min(8,n)|0);while(S.size<max&&q.length){let i=q.shift();for(let j of T[i])if(S.size<max&&!S.has(j)&&rng()<.7){S.add(j);q.push(j)}}for(let i of S)B[i].push(v);if(rng()<.5)D.push(v)}let maxBag=1+(rng()*10|0),r=repairTest(B,E,D,maxBag),want=[];for(let i=0;i<n;i++)if(r.build(i).maxSize<=maxBag)want.push(i);if(r.feasible.join(",")!==want.join(","))throw Error("mismatch");tested++;roots+=n;if(want.length)positive++}return{tested,roots,positive,zeroMismatches:true}}
const fs=require("node:fs");if(process.argv[2]==="--selftest")console.log(JSON.stringify(randomized(),null,2));else{const d=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),r=repairTest(d.bags,d.edges,d.defects,d.maxBag||7);delete r.build;console.log(JSON.stringify(r,null,2))}
