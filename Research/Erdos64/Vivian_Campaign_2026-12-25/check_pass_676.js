// Pass 676: aggregate owner-excursion routing and disjoint pair-neighborhood controls.
// Synthetic fixtures do not verify signed estimates or dyadic exclusion.
let seed=676;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function A(c,m){if(!c)throw Error(m)}
function add(G,u,v){if(u!==v){G[u].add(v);G[v].add(u)}}function clone(G){return G.map(s=>new Set(s))}
function bfs(G,s,ok=()=>true){let p=Array(G.length).fill(-2),d=Array(G.length).fill(Infinity),Q=[];if(!ok(s))return {p,d};Q.push(s);p[s]=-1;d[s]=0;for(let i=0;i<Q.length;i++)for(const v of G[Q[i]])if(ok(v)&&p[v]===-2){p[v]=Q[i];d[v]=d[Q[i]]+1;Q.push(v)}return {p,d}}
function path(B,t){A(B.p[t]!==-2,"reachable");let p=[];for(let v=t;v!==-1;v=B.p[v])p.push(v);return p.reverse()}
let cases=0,pairCount=0,excCount=0,selectedCount=0,componentCount=0,bigCount=0,smallCount=0,aggregateLabels=0,lowTotal=0;
for(let trial=0;trial<320;trial++){
 const p=2+R(5),sizes=Array.from({length:p},()=>12+R(25)),Fsets=[],W=sizes.reduce((s,x)=>s+x,0),n=W+4+R(5),G=Array.from({length:n},()=>new Set()),S=new Set(Array.from({length:n-W},(_,j)=>W+j)),O=new Set(),B=[];
 let off=0;for(const sz of sizes){let C=Array.from({length:sz},(_,i)=>off+i);for(let i=1;i<sz;i++)add(G,C[i-1],C[i]);for(let j=0;j<2;j++)O.add(C[R(sz)]);Fsets.push(C);off+=sz}
 for(const s of S){for(const C of Fsets){add(G,s,C[R(C.length)]);add(G,s,C[R(C.length)])}}
 for(const o of O)for(const C of Fsets)for(let k=0;k<4;k++){let v=C[R(C.length)];if(o!==v&&!G[o].has(v)){add(G,o,v);B.push([o,v])}}
 if(trial%3===0)for(const C of Fsets){O.add(C[0]);if(!G[C[0]].has(C[3])){add(G,C[0],C[3]);B.push([C[0],C[3]])}}
 const T=new Set([...S,...O]),F=clone(G);for(const [a,b] of B){F[a].delete(b);F[b].delete(a)}for(const s of S){for(const v of F[s])F[v].delete(s);F[s].clear()}
 let allK=[],sumQ=0,sumL=0,sumH=0,allV=new Set(),allY=new Set(),totalFixed=0,totalOwners=0,charges=0,testN=0;
 for(const C0 of Fsets){
  const C=new Set(C0),u=C0[0],v=trial%3===0?C0[3]:C0.at(-1),D=bfs(F,u,x=>C.has(x)),f=D.d,L=f[v],Q=path(bfs(G,u),v),q=Q.length-1;sumQ+=q;sumL+=L;pairCount++;
  let es=[],prev=0;for(let i=1;i<Q.length;i++)if(C.has(Q[i])){if(i!==prev+1||!F[Q[prev]].has(Q[i])){let a=Q[prev],b=Q[i],h=bfs(F,a,x=>C.has(x)).d[b],c=f[a];es.push({a,b,h,c,I:[c-2*h-3,c+2*h+3],P:Q.slice(prev,i+1)})}prev=i}
  excCount+=es.length;es.sort((a,b)=>b.h-a.h);let keep=[];for(const e of es)if(keep.every(k=>k.I[1]<e.I[0]||e.I[1]<k.I[0]))keep.push(e);
  for(const e of es)A(keep.some(k=>e.I[0]>=k.c-3*(2*k.h+3)&&e.I[1]<=k.c+3*(2*k.h+3)),"triple interval cover");
  selectedCount+=keep.length;let mass=j=>C0.filter(x=>f[x]===j).length;
  for(const e of keep){
   sumH+=e.h;const verts=C0.filter(x=>e.I[0]<=f[x]&&f[x]<=e.I[1]),V=verts.length;
   for(const x of verts){A(!allV.has(x),"global disjoint interval volume");allV.add(x)}
   if(e.h<=Math.sqrt(V)){smallCount++;continue}bigCount++;testN++;
   let l=e.c-2*e.h-2,U=e.c+e.h+1;for(let j=l;j<=e.c-e.h-1;j++)if(mass(j)<mass(l))l=j;for(let j=U;j<=e.c+2*e.h+2;j++)if(mass(j)<mass(U))U=j;
   A((mass(l)+mass(U))*(e.h+2)<=2*V,"cut averaging");let band=bfs(F,e.a,x=>C.has(x)&&f[x]>=l&&f[x]<=U),Y=new Set(C0.filter(x=>band.p[x]!==-2));A(band.d[e.b]===e.h,"retained path");
   for(const x of Y){A(!allY.has(x),"distinct global band");allY.add(x)}
   let own=Array.from(Y).filter(x=>T.has(x)),groups=[],id=Array(n).fill(-1);totalOwners+=own.length;
   for(const x of own){id[x]=groups.length;groups.push({owner:true,V:[x]})}
   for(const x of Y)if(id[x]<0){let comp=bfs(F,x,v=>Y.has(v)&&!T.has(v)),vs=Array.from(Y).filter(v=>comp.p[v]!==-2);for(const z of vs){A(id[z]<0,"component disjoint");id[z]=groups.length}groups.push({owner:false,V:vs})}
   let J=groups.map(()=>new Set()),edges=new Map();for(const x of Y)for(const y of F[x])if(Y.has(y)&&id[x]!==id[y]){J[id[x]].add(id[y]);edges.set(id[x]+","+id[y],[x,y])}
   let route=path(bfs(J,id[e.a]),id[e.b]),real=[],m=route.length-1;totalFixed+=m;A(m<=2*own.length,"quotient fixed connector bill");
   let s=0;for(let i=0;i<route.length;i++){const g=groups[route[i]],a=i===0?e.a:edges.get(route[i-1]+","+route[i])[1],b=i===route.length-1?e.b:edges.get(route[i]+","+route[i+1])[0];
    if(g.owner){A(a===b,"one owner");real.push(a)}else{let K=new Set(g.V),p=path(bfs(F,a,x=>K.has(x)),b);real.push(...p);s++;allK.push(K);
     let low=0;for(const v of K)if(Array.from(G[v]).filter(x=>K.has(x)||T.has(x)).length<3)low++;charges+=low;
    }
   }
   A(s<=own.length+1,"separate component count");A(new Set(real).size===real.length&&real[0]===e.a&&real.at(-1)===e.b,"simple quotient lift");
   const cy=[...real,...e.P.slice(1,-1).reverse()];A(cy.length>=3&&new Set(cy).size===cy.length,"actual closing cycle");for(let i=0;i<cy.length;i++)A(G[cy[i]].has(cy[(i+1)%cy.length]),"real closure");
  }
 }
 A(sumL<=sumQ+33*sumH,"aggregate height charge");A(totalOwners<=T.size&&totalFixed<=2*T.size,"global owner count");A(allK.length<=testN+T.size,"global component count");
 let used=new Set(),lab=new Set();for(const K of allK){for(const v of K){A(!used.has(v)&&!T.has(v),"shared-label component disjointness");used.add(v);for(const a of G[v])if(T.has(a))lab.add(a)}}
 A(used.size+lab.size<=n&&lab.size<=T.size,"restore labels once");aggregateLabels+=lab.size;lowTotal+=charges;componentCount+=allK.length;cases++;
}
console.log(JSON.stringify({aggregateCases:cases,pairCount,excCount,selectedCount,bigCount,smallCount,componentCount,aggregateLabels,lowTotal,scope:"structural aggregate packing only"}));
// Synthetic channel regions on a physical ring: private partner links plus long cross channels.
let ballCases=0,ballPairs=0,ballVertices=0,controlledEdges=0,isolations=0,rankChecks=0,maxBoundary=0;
for(let trial=0;trial<120;trial++){
 const k=2+R(6),r=5+R(5),R0=Math.floor(r/2),sz=2*r+8,m=2*k*sz,G=Array.from({length:m},()=>new Set()),pairs=[],bin=[],owner=new Map(),H=new Set();
 for(let v=0;v<m;v++)add(G,v,(v+1)%m);
 for(let b=0;b<2*k;b++){let X=Array.from({length:sz},(_,i)=>b*sz+i);bin.push(X);for(const v of X)owner.set(v,b%k)}
 for(let i=0;i<k;i++)pairs.push([bin[i],bin[i+k]]);
 function newv(){G.push(new Set());return G.length-1}
 function bridge(a,b,len){let last=a;for(let i=1;i<len;i++){let v=newv();add(G,last,v);last=v}add(G,last,b)}
 for(let i=0;i<k;i++){let [X,Y]=pairs[i];for(let j=r+1;j<sz-r-1;j+=2)bridge(X[j],Y[sz-1-j],1+R(r));}
 // Different pairs share no short proper ear: use long external channels.
 for(let i=0;i<k;i++){let X=pairs[i][0],Y=pairs[(i+1)%k][1];bridge(X[r+1],Y[r+1],2*r+2)}
 let all=new Set(),regions=[],bound=new Set();
 for(let i=0;i<k;i++){
  let [X,Y]=pairs[i],src=[...X.slice(r+1,sz-r-1),...Y.slice(r+1,sz-r-1)],dist=new Map(),queue=[];
  for(const x of src){dist.set(x,0);queue.push(x)}
  for(let j=0;j<queue.length;j++){let x=queue[j],d=dist.get(x);if(d===R0)continue;for(const v of G[x])if(v>=m&&!dist.has(v)){dist.set(v,d+1);queue.push(v)}}
  let full=queue.filter(x=>x>=m);for(const v of full){A(!all.has(v),"different pair balls disjoint");all.add(v)}
  let lev=1;for(let j=1;j<R0;j++)if(full.filter(v=>dist.get(v)===j).length<full.filter(v=>dist.get(v)===lev).length)lev=j;
  let K=new Set([...X,...Y,...full.filter(v=>dist.get(v)<=lev)]),cut=new Set([...X.slice(0,r+1),...X.slice(sz-r-1),...Y.slice(0,r+1),...Y.slice(sz-r-1),...full.filter(v=>dist.get(v)===lev)]);
  for(const v of cut)bound.add(v);for(const v of K)for(const y of G[v])if(!K.has(y)){A(cut.has(v)||H.has(y),"cut covered");controlledEdges++}
  regions.push({X,Y,K,cut});ballPairs++;ballVertices+=K.size;maxBoundary=Math.max(maxBoundary,cut.size)
 }
 const seen=new Set();for(const {K} of regions)for(const v of K){A(!seen.has(v),"whole regions disjoint");seen.add(v)}
 for(const {X,Y,K,cut} of regions){
  // A valid all-tip separator (not claimed minimum): restore X and keep its components.
  const sep=new Set(Y),reachable=new Set();for(const x of X){let B=bfs(G,x,v=>K.has(v)&&!sep.has(v));for(const v of K)if(B.p[v]!==-2)reachable.add(v)}
  const D=new Set([...reachable,...X]);A(X.every(v=>D.has(v))&&Y.every(v=>!D.has(v)),"one-sided restored interval");
  A(bfs(G,X[0],v=>D.has(v)).p[X.at(-1)]!==-2,"connected restored X");
  for(const v of D)for(const y of G[v])if(!D.has(y))A(cut.has(v)||cut.has(y)||sep.has(v)||sep.has(y),"restoration cut");
  isolations++;
 }
 ballCases++;
}
console.log(JSON.stringify({ballCases,ballPairs,ballVertices,controlledEdges,isolations,maxBoundary,scope:"private balls, actual cut cover and restored-side construction; not proof of four-ear combinatorial hypothesis"}));
