// Pass 801: local matching-cover descent and actual block-split audit.
// Synthetic controls; no claim these hosts avoid dyadic cycles.
let seed=0xc37fa173;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let stats={hosts:0,vertices:0,slabs:0,cuts:0,cutEdges:0,cutCoverSites:0,maxK:0,maxEdgeLoad:0,maxCoverLoad:0,maxDegree:0,blocks:0,bridges:0,rounds:0,paths:0,pathSites:0,blockSegments:0,discardedSites:0,coverCrossings:0,descendantChecks:0,finalComponents:0,hubFixtures:0};
function assert(x,msg){if(!x)throw Error(msg)}
function solveCover(G,layer,j){let L=G.map((_,v)=>v).filter(v=>layer[v]<=j),R=G.map((_,v)=>v).filter(v=>layer[v]>j),mateR=new Map,mateL=new Map,edges=[];for(let a of L)for(let b of G[a])if(layer[b]>j)edges.push([a,b]);
 function aug(a,seen){for(let b of G[a])if(layer[b]>j&&!seen.has(b)){seen.add(b);if(!mateR.has(b)||aug(mateR.get(b),seen)){mateR.set(b,a);mateL.set(a,b);return true}}return false}
 for(let a of L)if(!mateL.has(a))aug(a,new Set);
 let reachL=new Set(L.filter(a=>!mateL.has(a))),reachR=new Set,Q=[...reachL];for(let a of Q)for(let b of G[a])if(layer[b]>j&&mateL.get(a)!==b&&!reachR.has(b)){reachR.add(b);if(mateR.has(b)){let v=mateR.get(b);if(!reachL.has(v)){reachL.add(v);Q.push(v)}}}
 let C=new Set(L.filter(a=>!reachL.has(a)).concat([...reachR]));assert(C.size===mateR.size,"cover size differs matching");assert(edges.every(([a,b])=>C.has(a)||C.has(b)),"bad cover");
 return {C,edges:edges.length};}
function blocks(G){let timer=0,disc=Array(G.length).fill(-1),low=Array(G.length),st=[],B=[],map=new Map;function key(a,b){return Math.min(a,b)+","+Math.max(a,b)}function dfs(v,p){disc[v]=low[v]=timer++;for(let w of G[v])if(w!==p){if(disc[w]<0){st.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){let E=[];while(st.length){let e=st.pop();E.push(e);if(e[0]===v&&e[1]===w)break}let id=B.length;B.push(E);for(let [a,b] of E)map.set(key(a,b),id);}}else if(disc[w]<disc[v]){st.push([v,w]);low[v]=Math.min(low[v],disc[w]);}}}dfs(0,-1);assert(disc.every(x=>x>=0)&&st.length===0,"invalid block DFS");return {B,map,key};}
for(let it=0;it<620;it++){
 let ns=1+rnd(24),A=Array.from({length:ns},()=>[]),G=[],layer=[];for(let j=0;j<ns;j++){let k=rnd(9);for(let i=0;i<k;i++){A[j].push(G.length);G.push(new Set);layer.push(j)}}if(!G.length){A[0].push(0);G.push(new Set);layer.push(0)}
 function edge(a,b){if(a!==b){G[a].add(b);G[b].add(a)}}
 let n=G.length;if(it%5===0){stats.hubFixtures++;for(let v=1;v<n;v++)edge(0,v);}else{for(let v=1;v<n;v++)edge(v,it%3===0?rnd(v):v-1);for(let j=0;j<n*2;j++){let a=rnd(n),b=rnd(n);if(it%3!==0&&(rnd(4)===0||Math.abs(layer[a]-layer[b])<=1))edge(a,b)}}
 let list=[];for(let j=0;j<ns-1;j++){let o=solveCover(G,layer,j);list.push(o.C);stats.cutEdges+=o.edges;stats.cutCoverSites+=o.C.size;stats.maxEdgeLoad=Math.max(stats.maxEdgeLoad,o.edges);stats.maxCoverLoad=Math.max(stats.maxCoverLoad,o.C.size);stats.cuts++}
 const k=Math.max(0,...list.map(c=>c.size)),K=Math.max(...A.map(x=>x.length)),BB=blocks(G);let b=BB.B.length;stats.blocks+=b;stats.bridges+=BB.B.filter(e=>e.length===1).length;stats.maxK=Math.max(stats.maxK,K);stats.maxDegree=Math.max(stats.maxDegree,...G.map(v=>v.size));stats.vertices+=n;stats.hosts++;stats.slabs+=ns;
 let D=new Set;for(let v=0;v<n;v++)if((it%7===0&&G[v].size<3)||rnd(23)===0)D.add(v);
 function comps(){let seen=new Set(D),C=[];for(let v=0;v<n;v++)if(!seen.has(v)){let Q=[v];seen.add(v);for(let w of Q)for(let x of G[w])if(!seen.has(x)){seen.add(x);Q.push(x)}C.push(Q)}return C}
 function span(C){return[Math.min(...C.map(v=>layer[v])),Math.max(...C.map(v=>layer[v]))]}
 function path(C,l,h){let a=C.find(v=>layer[v]===l),d=C.find(v=>layer[v]===h),cs=new Set(C),p=new Map([[a,-1]]),Q=[a];for(let v of Q){if(v===d)break;for(let w of G[v])if(cs.has(w)&&!p.has(w)){p.set(w,v);Q.push(w)}}assert(p.has(d),"disconnected");let P=[];for(let v=d;v!==-1;v=p.get(v))P.push(v);return P.reverse()}
 for(let r=0;r<k;r++){let C=comps(),owner=new Map,sets=C.map(c=>new Set(c));C.forEach((a,i)=>a.forEach(v=>owner.set(v,i)));let P=[],seen=new Set;
  for(let A of C){let[l,h]=span(A);if(l===h)continue;let Q=path(A,l,h),q=new Set(Q);for(let j=l;j<h;j++){let cv=list[j];assert([...cv].filter(v=>sets[owner.get(A[0])].has(v)).length<=k-r,"parent cover budget");assert([...cv].some(v=>q.has(v)),"path failed to remove cover");stats.coverCrossings++}for(let v of Q){assert(!seen.has(v),"overlap");seen.add(v)}P.push(Q)}
  // Split paths into original block edge-runs; assign each transition vertex to previous run.
  let segs=[],discard=0,trans=0,used=new Set,total=0;for(let Q of P){total+=Q.length;if(Q.length===1){discard++;continue;}let ids=Q.slice(1).map((v,j)=>BB.map.get(BB.key(Q[j],v)));assert(ids.every(v=>v!==undefined),"missing path edge block");let local=new Set;for(let i=0;i<ids.length;){let id=ids[i],j=i+1;while(j<ids.length&&ids[j]===id)j++;assert(!local.has(id),"path revisited original block");local.add(id);let V=Q.slice(i===0?i:i+1,j+1);if(i>0)trans++;if(BB.B[id].length===1){discard+=V.length;}else if(V.length){for(let v of V){assert(!used.has(v),"duplicate block segment vertex");used.add(v)}for(let t=1;t<V.length;t++)assert(BB.map.get(BB.key(V[t-1],V[t]))===id,"segment left block");segs.push(V);}i=j;}}
  assert(segs.length<=P.length+b,"too many nonbridge visits");assert(trans<=Math.max(0,b-1),"too many original articulation transitions");assert(discard<=2*b+P.length,"bridge/singleton charge");assert(segs.reduce((s,p)=>s+p.length,0)+discard===total,"lost path mass");stats.paths+=P.length;stats.pathSites+=total;stats.blockSegments+=segs.length;stats.discardedSites+=discard;
  for(let v of seen)D.add(v);for(let A of comps()){let id=owner.get(A[0]),[l,h]=span(A);assert(A.every(v=>owner.get(v)===id),"merged descendants");let S=new Set(A);for(let j=l;j<h;j++){let cv=list[j],old=[...cv].filter(v=>sets[id].has(v)).length,now=[...cv].filter(v=>S.has(v)).length;assert(now<=old-1&&now<=k-r-1,"cover budget did not decrease");stats.descendantChecks++}}stats.rounds++}
 for(let A of comps()){let[l,h]=span(A);assert(l===h&&A.length<=K,"nontrivial final span");stats.finalComponents++}
}
console.log(JSON.stringify(stats));
