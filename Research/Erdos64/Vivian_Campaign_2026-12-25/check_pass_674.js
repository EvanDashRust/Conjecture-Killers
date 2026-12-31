// Pass 674 self-authored finite controls: actual excursions, interval selection,
// exact local distances, low-site exposure, and restoration accounting.
let seed=674;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function as(b,m){if(!b)throw Error(m)}
function bfs(adj,s,ok=()=>true){let p=Array(adj.length).fill(-2),d=Array(adj.length).fill(Infinity),queue=[];if(!ok(s))return {p,d};p[s]=-1;d[s]=0;queue.push(s);for(let i=0;i<queue.length;i++)for(const w of adj[queue[i]])if(ok(w)&&p[w]===-2){p[w]=queue[i];d[w]=d[queue[i]]+1;queue.push(w)}return {p,d}}
function path(b,t){as(b.p[t]!==-2,"reachable");let p=[];for(let v=t;v!==-1;v=b.p[v])p.push(v);return p.reverse()}
function clone(a){return a.map(s=>new Set(s))}
function add(a,u,v){if(u!==v){a[u].add(v);a[v].add(u)}}
let cases=0,excursions=0,selected=0,externalEdges=0,externalVertex=0,zeroExcursions=0,maxCoverRatio=0,restoredChecks=0,multi=0;
function check(G,F,retained,u,v,S,B){
 const CF=bfs(F,u,w=>retained.has(w)),C=new Set(CF.p.map((p,i)=>p!==-2?i:-1).filter(i=>i>=0)),f=CF.d,L=f[v];as(Number.isFinite(L),"F terminals");const Q=path(bfs(G,u),v),q=Q.length-1;
 const ex=[];let prev=0,inside=0;
 for(let i=1;i<Q.length;i++)if(C.has(Q[i])){
  if(i===prev+1&&F[Q[prev]].has(Q[i]))inside++;
  else{
   const a=Q[prev],b=Q[i],h=bfs(F,a,w=>C.has(w)).d[b],R=h+1,c=f[a],I=[c-2*R-1,c+2*R+1];as(h>=1&&Number.isFinite(h),"excursion distance");
   as(Q.slice(prev+1,i).every(w=>!C.has(w)),"outside interior");
   const E=Q.slice(prev,i+1);ex.push({a,b,h,R,c,I,E,ell:i-prev});
   if(i-prev===1)externalEdges++;else externalVertex++;
  }
  prev=i;
 }
 as(prev===Q.length-1,"last component point");as(inside+ex.reduce((s,x)=>s+x.ell,0)===q,"full Q accounted");
 for(let j=0;j<L;j++){let hit=false;for(let i=0;i<Q.length-1;i++)if(C.has(Q[i])&&C.has(Q[i+1])&&F[Q[i]].has(Q[i+1])&&Math.min(f[Q[i]],f[Q[i+1]])<=j&&Math.max(f[Q[i]],f[Q[i+1]])>=j+1)hit=true;for(const e of ex)if(Math.min(f[e.a],f[e.b])<=j&&Math.max(f[e.a],f[e.b])>=j+1)hit=true;as(hit,"continuous height cover")}
 const sorted=ex.slice().sort((a,b)=>b.R-a.R),keep=[];for(const e of sorted)if(keep.every(k=>e.I[0]>k.I[1]||e.I[1]<k.I[0]))keep.push(e);
 for(const e of ex)as(keep.some(k=>k.R>=e.R&&e.I[0]>=k.c-3*(2*k.R+1)&&e.I[1]<=k.c+3*(2*k.R+1)),"triple dilation");
 const H=keep.reduce((s,x)=>s+x.h,0);as(L<=inside+3*keep.reduce((s,x)=>s+x.I[1]-x.I[0]+1,0),"height span cover");if(H)maxCoverRatio=Math.max(maxCoverRatio,(L-inside)/H);else as(L<=q,"no excursion");
 const mass=new Map();for(const w of C)mass.set(f[w],(mass.get(f[w])||0)+1);const m=i=>mass.get(i)||0,fmax=Math.max(...Array.from(C,w=>f[w]));let totalSize=0,totalLow=0;const z=Array.from(C).filter(w=>F[w].size<3).length;
 for(const e of keep){
  const {a,b,h,R,c,I}=e;
  let l=0,U=fmax;if(c-2*R>0){l=c-2*R;for(let j=l;j<=c-R;j++)if(m(j)+m(j-1)<m(l)+m(l-1))l=j}
  if(c+2*R<fmax){U=c+R;for(let j=U;j<=c+2*R;j++)if(m(j)+m(j+1)<m(U)+m(U+1))U=j}
  const X=bfs(F,a,w=>C.has(w)&&f[w]>=l&&f[w]<=U),Y=new Set(X.p.map((p,i)=>p!==-2?i:-1).filter(i=>i>=0));
  as(X.d[b]===h,"local exact shortest");const P=path(X,b),iv=Array.from(C).filter(w=>f[w]>=I[0]&&f[w]<=I[1]),V=iv.length,zI=iv.filter(w=>F[w].size<3).length;
  const boundary=(l===0?0:m(l))+(U===fmax?0:m(U));as(boundary<=4*V/(R+1)+1e-9,"averaged boundaries");as(Y.size<=V,"local volume");as(Array.from(Y).filter(w=>Array.from(F[w]).filter(t=>Y.has(t)).length<3).length<=zI+boundary,"actual low accounting");
  const cycle=[...P,...e.E.slice(1,-1).reverse()];as(new Set(cycle).size===cycle.length&&cycle.length>=3,"genuine simple cycle");for(let i=0;i<cycle.length;i++)as(G[cycle[i]].has(cycle[(i+1)%cycle.length]),"real cycle edges");
  // Restore deleted vertices with actual retained edges in the ambient graph G minus B.
  const G0=clone(G);for(const [x,y] of B){G0[x].delete(y);G0[y].delete(x)}
  const AS=new Set(Array.from(S).filter(x=>Array.from(G0[x]).some(w=>Y.has(w))));
  let before=0,z0I=0;for(const w of iv)if(G0[w].size<3)z0I++;
  for(const w of Y){const dg=Array.from(G0[w]).filter(t=>Y.has(t)||AS.has(t)).length;if(dg<3)before++}
  as(before<=z0I+boundary,"restore actual stars");as(Y.size+AS.size<=V+S.size,"restored order");restoredChecks++;
  totalSize+=V;totalLow+=zI;
 }
 as(totalSize<=C.size&&totalLow<=z,"disjoint charges");cases++;excursions+=ex.length;selected+=keep.length;if(!ex.length)zeroExcursions++;if(ex.length>=2)multi++;
}
for(let i=0;i<400;i++){
 const n=12+rnd(42),G=Array.from({length:n},()=>new Set());for(let v=1;v<n;v++)add(G,v,v-1);for(let u=0;u<n;u++)for(let v=u+2;v<n;v++)if(rnd(11)===0)add(G,u,v);
 const S=new Set();for(let v=1;v<n-1;v++)if(rnd(8)===0)S.add(v);const B=[];for(let u=0;u<n;u++)for(const v of G[u])if(u<v&&rnd(9)===0)B.push([u,v]);
 const F=clone(G);for(const [u,v] of B){F[u].delete(v);F[v].delete(u)}for(const v of S){for(const w of F[v])F[w].delete(v);F[v].clear()}
 const kept=new Set(Array.from({length:n},(_,v)=>v).filter(v=>!S.has(v)));
 for(let k=0;k<4;k++){const u=Array.from(kept)[rnd(kept.size)],C=bfs(F,u,w=>kept.has(w)),verts=Array.from(kept).filter(v=>v!==u&&C.p[v]!==-2);if(verts.length)check(G,F,kept,u,verts[rnd(verts.length)],S,B)}
}
// Explicit path with many exterior shortcut vertices and direct missing edges.
for(let i=0;i<120;i++){
 const m=40+rnd(60),G=Array.from({length:m+20},()=>new Set()),F=Array.from({length:m+20},()=>new Set()),S=new Set(Array.from({length:20},(_,j)=>m+j)),B=[];
 for(let v=1;v<m;v++){add(G,v,v-1);add(F,v,v-1)}
 let pos=0,j=0;while(pos<m-4){const next=Math.min(m-1,pos+3+rnd(7));if(j%2===0&&j<20){add(G,pos,m+j);add(G,m+j,next)}else{add(G,pos,next);B.push([pos,next])}pos=next;j++}
 for(let k=0;k<20;k++)add(G,m+k,rnd(m));
 const kept=new Set(Array.from({length:m},(_,v)=>v));check(G,F,kept,0,m-1,S,B)
}
console.log(JSON.stringify({cases,excursions,selected,externalEdges,externalVertex,zeroExcursions,multi,maxCoverRatio,restoredChecks,scope:"synthetic structural controls; no signed-charge, dyadic-free hypothesis, or asymptotic constants tested"}));
