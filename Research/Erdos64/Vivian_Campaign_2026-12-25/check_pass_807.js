// Pass 807: deterministic geometry controls for the variable-radius packing.
let seed=0x783c1e95;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(x,m){if(!x)throw Error(m)}
const stats={hosts:0,vertices:0,eligible:0,bad:0,selected:0,removed:0,coverSites:0,pathSites:0,radiusRange:0,maxPickedRadius:0,distinctRadii:0,zeroBad:0};
for(let j=0;j<540;j++){
 let n=12+rnd(190),G=Array.from({length:n},()=>new Set);function e(a,b){if(a!==b){G[a].add(b);G[b].add(a)}}
 // Vary line-like, ring, tree, branched hub, and chorded chain examples.
 for(let v=1;v<n;v++)e(v,j%5===0||j%5===1?v-1:j%5===2?Math.floor((v-1)/2):j%5===3?(rnd(4)?v-1:0):v-1);
 if(j%5===1)e(0,n-1);if(j%5===4)for(let z=0;z<Math.floor(n/8);z++)e(rnd(n),rnd(n));
 function bfs(v){let d=Array(n).fill(-1),p=Array(n).fill(-1),Q=[v];d[v]=0;for(let a of Q)for(let b of G[a])if(d[b]<0){d[b]=d[a]+1;p[b]=a;Q.push(b)}ck(Q.length===n,"not connected");return{d,p};}
 let D=G.map((_,v)=>bfs(v)),M=2+rnd(6),R=1+rnd(8),bad=[];
 for(let v=0;v<n;v++){let ecc=Math.max(...D[v].d);if(ecc<R)continue;stats.eligible++;let T=[];for(let t=R;t<=ecc;t++){let w=D[v].d.filter(x=>x<=t).length;if(w<=M*(t+1))T.push(t);}if(T.length){let t=T[rnd(T.length)];bad.push({v,t,r:Math.floor(t/2),w:D[v].d.filter(x=>x<=t).length});}}
 stats.bad+=bad.length;stats.hosts++;stats.vertices+=n;if(!bad.length){stats.zeroBad++;continue;}
 let un=bad.slice().sort((a,b)=>b.t-a.t),used=new Set,paths=[],selected=[],covered=new Set;
 while(un.length){let x=un.shift(),inner=D[x.v].d.map((d,v)=>d<=x.r?v:-1).filter(v=>v>=0);for(let v of inner){ck(!used.has(v),"intersecting picked balls");used.add(v);}selected.push(x);
 let w=D[x.v].d.findIndex(z=>z===x.r);ck(w>=0,"no geodesic");let P=[];while(w>=0){P.push(w);w=D[x.v].p[w];}ck(P.length===x.r+1&&P.at(-1)===x.v,"bad path");for(let k=1;k<P.length;k++)ck(G[P[k-1]].has(P[k]),"nonphysical path");paths.push(P);
 covered.add(x.v);let keep=[];for(let y of un){if(inner.some(v=>D[y.v].d[v]<=y.r)){ck(y.t<=x.t,"not largest");ck(D[x.v].d[y.v]<=x.r+y.r&&D[x.v].d[y.v]<=x.t,"not covered by full bad ball");covered.add(y.v);stats.removed++;}else keep.push(y)}un=keep;
 }
 let S=paths.reduce((s,p)=>s+p.length,0),seen=new Set;for(let p of paths)for(let v of p){ck(!seen.has(v),"paths overlap");seen.add(v)}
 ck(covered.size===bad.length,"lost bad center");ck(bad.length<=selected.reduce((s,x)=>s+x.w,0),"cover cardinality");ck(bad.length<=2*M*S,"weighted upper bound");
 ck(selected.length<=2*S/R,"number of paths");stats.selected+=selected.length;stats.coverSites+=selected.reduce((s,x)=>s+x.w,0);stats.pathSites+=S;stats.maxPickedRadius=Math.max(stats.maxPickedRadius,...selected.map(x=>x.t));stats.distinctRadii+=new Set(selected.map(x=>x.t)).size;stats.radiusRange+=Math.max(...bad.map(x=>x.t))-Math.min(...bad.map(x=>x.t));
}
console.log(JSON.stringify(stats));
