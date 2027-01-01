// Pass 800: deterministic geometry-only audit (no claim random hosts are true minima).
let seed=0x8a719c41;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let stats={hosts:0,vertices:0,regions:0,slabs:0,longEdges:0,stages:0,paths:0,crossChecks:0,descendantChecks:0,finalComponents:0,maxK:0,maxCut:0,maxDelta:0};
function assert(x,msg){if(!x)throw Error(msg)}
for(let trial=0;trial<480;trial++){
 let G=[],where=[],slab=[],regions=[],outside=[];function vertex(r,s){let v=G.length;G.push(new Set);where.push(r);slab.push(s);return v}
 function edge(a,b){if(a===b)return;G[a].add(b);G[b].add(a)}
 const nr=1+rnd(4);
 for(let r=0;r<nr;r++){let count=1+rnd(20),R=[];regions.push(R);for(let s=0;s<count;s++){let B=[];for(let j=0,K=rnd(6);j<K;j++)B.push(vertex(r,s));R.push(B)}if(R.flat().length===0)R[0].push(vertex(r,0));let L=R.flat();for(let i=1;i<L.length;i++)edge(L[i-1],L[i]);for(let j=0;j<L.length*2;j++){let a=L[rnd(L.length)],b=L[rnd(L.length)];if(rnd(4)===0||Math.abs(slab[a]-slab[b])<=1)edge(a,b)}}
 for(let j=0,jmax=1+rnd(8);j<jmax;j++)outside.push(vertex(-1,-1));for(let i=1;i<outside.length;i++)edge(outside[0],outside[i]);
 for(let R of regions){let L=R.flat();edge(L[0],outside[0]);edge(L[L.length-1],outside[rnd(outside.length)]);for(let j=0;j<rnd(6);j++)edge(L[rnd(L.length)],outside[rnd(outside.length)])}
 if(nr>1){for(let j=0;j<nr;j++){let L=regions[j].flat(),M=regions[(j+1)%nr].flat();edge(L[rnd(L.length)],M[rnd(M.length)]);}}
 let U=regions.flat(2),Z=new Set(U.filter(v=>[...G[v]].some(w=>where[w]!==where[v]))),D=new Set(Z),K=Math.max(...regions.flat().map(B=>B.length)),Delta=Math.max(...U.map(v=>G[v].size));
 function cuts(C){let r=where[C[0]],s=regions[r].length,arr=Array(Math.max(0,s-1)).fill(0),set=new Set(C);for(let v of C)for(let w of G[v])if(v<w&&set.has(w)){let l=Math.min(slab[v],slab[w]),h=Math.max(slab[v],slab[w]);for(let j=l;j<h;j++)arr[j]++;}return arr}
 let k=Math.max(0,...regions.flatMap(R=>cuts(R.flat())));stats.maxCut=Math.max(stats.maxCut,k);stats.maxK=Math.max(stats.maxK,K);stats.maxDelta=Math.max(stats.maxDelta,Delta);
 for(let v of U)for(let w of G[v])if(v<w&&where[v]===where[w]&&Math.abs(slab[v]-slab[w])>1)stats.longEdges++;
 function comps(){let seen=new Set(D),C=[];for(let v of U)if(!seen.has(v)){let Q=[v];seen.add(v);for(let w of Q)for(let x of G[w])if(!seen.has(x)){assert(where[x]===where[v],"unremoved exterior");seen.add(x);Q.push(x)}C.push(Q);}assert(C.length<=Delta*D.size+1,"component count");return C}
 function span(C){return [Math.min(...C.map(v=>slab[v])),Math.max(...C.map(v=>slab[v]))]}
 function path(C,l,h){let a=C.find(v=>slab[v]===l),b=C.find(v=>slab[v]===h),set=new Set(C),parent=new Map([[a,-1]]),Q=[a];for(let v of Q){if(v===b)break;for(let w of G[v])if(set.has(w)&&!parent.has(w)){parent.set(w,v);Q.push(w)}}assert(parent.has(b),"disconnected");let P=[];for(let v=b;v!==-1;v=parent.get(v))P.push(v);return P.reverse()}
 for(let i=0;i<k;i++){let C=comps(),owner=new Map,cost=C.map(cuts),removed=new Set;C.forEach((A,id)=>A.forEach(v=>owner.set(v,id)));
  for(let j=0;j<C.length;j++){let A=C[j],[l,h]=span(A);if(l===h)continue;let P=path(A,l,h),a=cost[j];for(let q=l;q<h;q++){assert(a[q]<=k-i,"initial cut budget");assert(P.slice(1).some((v,p)=>(slab[v]<=q)!==(slab[P[p]]<=q)),"missed cut");stats.crossChecks++}
   for(let v of P){assert(!removed.has(v),"overlapping deletion");removed.add(v);D.add(v)}stats.paths++}
  for(let A of comps()){let id=owner.get(A[0]);assert(A.every(v=>owner.get(v)===id),"merged descendant");let [l,h]=span(A),b=cuts(A);for(let q=l;q<h;q++){assert(b[q]<=cost[id][q]-1,"no budget decrement");assert(b[q]<=k-i-1,"residual budget");stats.descendantChecks++}}
  stats.stages++}
 let C=comps();for(let A of C){let [l,h]=span(A);assert(l===h&&A.length<=K,"nontrivial span at zero");stats.finalComponents++}assert(U.length<=D.size+K*(Delta*D.size+1),"final volume");stats.hosts++;stats.vertices+=G.length;stats.regions+=nr;stats.slabs+=regions.reduce((s,R)=>s+R.length,0);
}
console.log(JSON.stringify(stats));
