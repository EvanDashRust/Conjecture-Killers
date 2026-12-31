// Pass 675: structural controls for sparse vertex-owners covering arbitrary edge loss.
// Synthetic graphs may contain dyadic cycles; signed comparisons are not tested here.
let seed=675;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function A(b,m){if(!b)throw Error(m)}
function add(G,u,v){if(u!==v){G[u].add(v);G[v].add(u)}}
function clone(G){return G.map(a=>new Set(a))}
function bfs(G,s,ok=()=>true){const p=Array(G.length).fill(-2),d=Array(G.length).fill(Infinity);if(!ok(s))return {p,d};let Q=[s];p[s]=-1;d[s]=0;for(let i=0;i<Q.length;i++)for(const w of G[Q[i]])if(ok(w)&&p[w]===-2){p[w]=Q[i];d[w]=d[Q[i]]+1;Q.push(w)}return {p,d}}
function path(B,t){A(B.p[t]!==-2,"reachable");let p=[];for(let v=t;v!==-1;v=B.p[v])p.push(v);return p.reverse()}
function intersection(I,J){return I[0]<=J[1]&&J[0]<=I[1]}
function merge(ints){let ret=[];for(const e of ints.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1])){if(!ret.length||e[0]>ret.at(-1)[1])ret.push(e.slice());else ret.at(-1)[1]=Math.max(ret.at(-1)[1],e[1])}return ret}
function cover(ints){let selected=[];for(const [lo,hi] of merge(ints.map(x=>x.I))){let right=lo;do{const possible=ints.filter(e=>e.I[0]<=right&&e.I[1]>right).sort((a,b)=>b.I[1]-a.I[1]);A(possible.length,"continuous cover");let e=possible[0];selected.push(e);right=e.I[1]}while(right<hi)}return selected}
function brutemin(ints){const full=JSON.stringify(merge(ints.map(x=>x.I)));let best=ints.length;for(let mask=1;mask<(1<<ints.length);mask++){let n=0,choices=[];for(let i=0;i<ints.length;i++)if(mask>>i&1){n++;choices.push(ints[i].I)}if(n<best&&JSON.stringify(merge(choices))===full)best=n}return best}
let cases=0,excursions=0,candidates=0,selected=0,localPaths=0,compTests=0,repeatCharges=0,bruteCovers=0,highLossCases=0,maxOwnersCharge=0,maxPerCandidate=0,maxComponents=0,maxLost=0;
function test(G,S,O,B,u,v){
 const n=G.length,T=new Set([...S,...O]),t=T.size,F=clone(G);for(const [a,b] of B){A(T.has(a)||T.has(b),"covered edge");F[a].delete(b);F[b].delete(a)}for(const s of S){for(const w of F[s])F[w].delete(s);F[s].clear()}
 const allowed=x=>!S.has(x),bf=bfs(F,u,allowed),f=bf.d,C=new Set(bf.p.map((p,i)=>p!==-2?i:-1).filter(v=>v>=0));
 if(!C.has(v)||u===v)return;const pF=Array.from(C).filter(x=>T.has(x)).length,w=C.size,L=f[v],Q=path(bfs(G,u),v),q=Q.length-1;let tests=[];
 function choose(P){let a=P[0],b=P.at(-1),h=bfs(F,a,x=>C.has(x)).d[b],c=f[a];A(a!==b&&h>=1&&Number.isFinite(h),"distinct terminal");A(P.slice(1,-1).every(x=>!C.has(x)),"outside");if(P.length===2)A(!F[a].has(b),"missing edge");tests.push({a,b,h,c,I:[c-2*h-3,c+2*h+3],P,ell:P.length-1})}
 let prev=0,inside=0,ks=0;for(let i=1;i<Q.length;i++)if(C.has(Q[i])){if(i===prev+1&&F[Q[prev]].has(Q[i]))inside++;else{choose(Q.slice(prev,i+1));ks++}prev=i}
 A(ks<=2*t,"at most two Q incidences per owner");excursions+=ks;
 for(const x of T){const N=Array.from(G[x]).filter(y=>C.has(y));if(C.has(x)){
   const missing=N.filter(y=>!F[x].has(y)).sort((a,b)=>Math.abs(f[b]-f[x])-Math.abs(f[a]-f[x]));
   if(missing.length){choose([x,missing[0]]);const I=tests.at(-1).I;A([x,...N].every(y=>I[0]<=f[y]&&f[y]<=I[1]),"internal owner extreme covers neighbor heights")}
   else A(N.every(y=>Math.abs(f[y]-f[x])<=1),"retained owner height")
  }else if(N.length>=2){N.sort((a,b)=>f[a]-f[b]);choose([N[0],x,N.at(-1)]);const I=tests.at(-1).I;A(N.every(y=>I[0]<=f[y]&&f[y]<=I[1]),"external owner extremes")}
 }
 A(tests.length<=3*t,"candidate count");candidates+=tests.length;if(!tests.length){A(L===q,"no excursions");cases++;return}
 const kept=cover(tests);if(tests.length<=9){A(kept.length===brutemin(tests),"minimum cover");bruteCovers++}
 A(JSON.stringify(merge(tests.map(e=>e.I)))===JSON.stringify(merge(kept.map(e=>e.I))),"same union");
 for(const e of tests){let k=kept.filter(j=>intersection(j.I,e.I)).length;A(k<=3,"candidate meets at most three");maxPerCandidate=Math.max(maxPerCandidate,k)}
 let sumV=0,sumZ=0,sumT=0,sumR=0,totalRestore=0,ss=0,sumH=0;const maxf=Math.max(...Array.from(C,v=>f[v]));const mass=i=>Array.from(C).filter(x=>f[x]===i).length;
 for(const e of kept){const {a,b,h,c,I,P}=e;sumH+=h;let l=c-2*h-2,U=c+h+1;for(let j=l;j<=c-h-1;j++)if(mass(j)<mass(l))l=j;for(let j=U;j<=c+2*h+2;j++)if(mass(j)<mass(U))U=j;
  const band=bfs(F,a,x=>C.has(x)&&f[x]>=l&&f[x]<=U),Y=new Set(band.p.map((p,i)=>p!==-2?i:-1).filter(v=>v>=0));A(band.d[b]===h,"retained shortest");
  const verts=Array.from(C).filter(v=>I[0]<=f[v]&&f[v]<=I[1]),V=verts.length,zI=verts.filter(v=>G[v].size<3).length,T_I=new Set(Array.from(T).filter(x=>(C.has(x)&&I[0]<=f[x]&&f[x]<=I[1])||Array.from(G[x]).some(y=>C.has(y)&&I[0]<=f[y]&&f[y]<=I[1]))),own=Array.from(Y).filter(x=>T.has(x));
  sumV+=V;sumZ+=zI;sumT+=T_I.size;sumR+=own.length;A((mass(l)+mass(U))*(h+2)<=2*V,"averaged cut");
  let groups=[],id=Array(n).fill(-1);for(const x of own){id[x]=groups.length;groups.push({owner:true,vs:[x]})}
  for(const x of Y)if(id[x]<0){const k=bfs(F,x,v=>Y.has(v)&&!T.has(v)),vs=Array.from(Y).filter(v=>k.p[v]!==-2);for(const y of vs){A(id[y]<0,"disjoint components");id[y]=groups.length}groups.push({owner:false,vs})}
  const GQ=groups.map(()=>new Set()),edge=new Map();for(const x of Y)for(const y of F[x])if(Y.has(y)&&id[x]!==id[y]){GQ[id[x]].add(id[y]);edge.set(id[x]+","+id[y],[x,y])}
  const R=path(bfs(GQ,id[a]),id[b]);let real=[],m=R.length-1,s=0,rest=0,low=0;
  for(let i=0;i<R.length;i++){
   const g=groups[R[i]],entry=i===0?a:edge.get(R[i-1]+","+R[i])[1],exit=i===R.length-1?b:edge.get(R[i]+","+R[i+1])[0];
   if(g.owner){A(entry===exit,"owner singleton");real.push(entry)}
   else{
    const K=new Set(g.vs),route=path(bfs(F,entry,v=>K.has(v)),exit);real.push(...route);s++;
    const restore=new Set(Array.from(T).filter(x=>Array.from(G[x]).some(y=>K.has(y))));
    A(Array.from(restore).every(x=>T_I.has(x)),"restored label within I");
    rest+=restore.size;for(const x of K){if(Array.from(G[x]).filter(y=>K.has(y)||restore.has(y)).length<3)low++}
    A(K.size+restore.size<=n,"actual restoration order");compTests++;
   }
  }
  A(m<=2*own.length,"owner edge count");A(s<=own.length+1,"component count");
  A(rest<=s*T_I.size,"repeat cap");A(low<=zI+mass(l)+mass(U),"before-deletion low-sites");
  A(real[0]===a&&real.at(-1)===b&&new Set(real).size===real.length,"actual quotient route");
  for(let i=1;i<real.length;i++)A(F[real[i-1]].has(real[i]),"real retained edge");
  const cycle=[...real,...P.slice(1,-1).reverse()];A(cycle.length>=3&&new Set(cycle).size===cycle.length,"single real closure");for(let i=0;i<cycle.length;i++)A(G[cycle[i]].has(cycle[(i+1)%cycle.length]),"cycle edge");
  A(real.length-1>=h,"upper route price");totalRestore+=rest;ss+=s;localPaths++;maxComponents=Math.max(maxComponents,s);
 }
 A(L<=q+11*sumH,"height cover");A(sumV<=2*w&&sumZ<=2*Array.from(C).filter(v=>G[v].size<3).length,"volume and low double bound");A(sumT<=6*t&&sumR<=2*pF,"owner charge");A(ss+totalRestore<=3*t+6*t+2*pF+2*pF*t,"global product charge");
 maxOwnersCharge=Math.max(maxOwnersCharge,sumT/(t||1));repeatCharges+=totalRestore;selected+=kept.length;cases++;if(B.length>3*t)highLossCases++;maxLost=Math.max(maxLost,B.length);
}
for(let i=0;i<500;i++){
 const n=12+rnd(37),G=Array.from({length:n},()=>new Set());for(let v=1;v<n;v++)add(G,v,v-1);for(let u=0;u<n;u++)for(let v=u+2;v<n;v++)if(rnd(8)===0)add(G,u,v);
 const S=new Set(),O=new Set();for(let v=0;v<n;v++){if(rnd(17)===0)S.add(v);if(rnd(9)===0)O.add(v)}
 const B=[];for(let u=0;u<n;u++)for(const v of G[u])if(u<v&&(O.has(u)||O.has(v))&&rnd(3)!==0)B.push([u,v]);
 const keep=Array.from({length:n},(_,x)=>x).filter(v=>!S.has(v));if(keep.length<2)continue;for(let j=0;j<4;j++)test(G,S,O,B,keep[rnd(keep.length)],keep[rnd(keep.length)]);
}
// Retain a long path, erase all its many hub shortcuts at a few owner sites.
for(let k=0;k<100;k++){
 const n=40+rnd(50),G=Array.from({length:n},()=>new Set()),O=new Set([1,Math.floor(n/2),n-2]),S=new Set(),B=[];
 for(let v=1;v<n;v++)add(G,v,v-1);
 for(const h of O)for(let v=0;v<n;v++)if(Math.abs(h-v)>1&&!G[h].has(v)){add(G,h,v);B.push([h,v])}
 test(G,S,O,B,0,n-1);
}
console.log(JSON.stringify({cases,excursions,candidates,selected,localPaths,compTests,repeatCharges,bruteCovers,highLossCases,maxOwnersCharge,maxPerCandidate,maxComponents,maxLost,scope:"finite structural checks only; no signed theorem or asymptotic constant certified"}));
// Independent stationary-interval controls for the two-mark owner extension.
let laneCases=0,lanePieces=0,laneBoundaryChecks=0,laneOwnerCuts=0,laneMaxDiscardRatio=0;
for(let trial=0;trial<300;trial++){
 const M=90+rnd(110),intervals=[[0,0]],rails=[[0],[0]],cur=[0,0];
 let edges=[];
 for(let h=0;h<M;h++){
  let mask=(h===0||h===M-1)?3:(trial%3===0?(h%60===0?3:2):trial%3===1?(h%45===0?3:((Math.floor(h/45)%2)?1:2)):1+rnd(3));
  if(h===M-1){let t=intervals.length;intervals.push([M,M]);for(let r=0;r<2;r++){edges.push([cur[r],t]);rails[r].push(t)}}
  else for(let r=0;r<2;r++){if(mask>>r&1){let v=intervals.length;intervals.push([h+1,h+1]);edges.push([cur[r],v]);cur[r]=v;rails[r].push(v)}else intervals[cur[r]][1]=h+1}
 }
 const t=intervals.length-1,railSet=new Set(rails.flat());for(let v=0;v<2*M;v++){let f=rnd(M+1);intervals.push([f,f])}
 const n=intervals.length+4,S=new Set(Array.from({length:4},(_,i)=>n-4+i)),F=Array.from({length:n},()=>new Set());
 for(const [u,v] of edges)add(F,u,v);
 const gap=(x,y)=>Math.max(0,intervals[x][0]-intervals[y][1],intervals[y][0]-intervals[x][1]);
 for(let u=0;u<intervals.length;u++)for(let v=u+1;v<intervals.length;v++)if(gap(u,v)<=1&&rnd(12)===0)add(F,u,v);
 const O=new Set();for(let v=1;v<intervals.length;v++)if(v!==t&&rnd(60)===0)O.add(v);
 const G=clone(F);for(const x of [...S,...O])for(let v=0;v<n;v++)if(rnd(7)===0)add(G,x,v); // new edges all meet owner or removed label
 const Q=path(bfs(F,0),t),seen=new Set(Q),stationary=Array.from(railSet).filter(v=>seen.has(v)&&intervals[v][1]>intervals[v][0]);
 const k=Q.length+1,K=k+O.size,R=Math.ceil(Math.sqrt(n/K))+2;
 let used=new Set(),labels=new Set([...O,...S,...stationary]),Blist=[],moves=0,trim=0,stationsLen=0,cutMass=0;
 const single=(x)=>intervals[x][0]===intervals[x][1],height=(x)=>intervals[x][0],mAt=(j)=>intervals.filter((iv,v)=>single(v)&&iv[0]===j).length;
 for(const y of stationary){
  let [a,b]=intervals[y];stationsLen+=b-a;
  let cutHeights=new Set([a,b]);for(const x of O)if(single(x)&&a<height(x)&&height(x)<b){cutHeights.add(height(x));laneOwnerCuts++}
  let cuts=Array.from(cutHeights).sort((x,y)=>x-y);
  for(let i=1;i<cuts.length;i++){let A0=cuts[i-1],B0=cuts[i];if(B0-A0<=4*R+4){trim+=B0-A0;continue}
   let l=A0+2,u=B0-R-1;for(let j=l;j<=A0+R+1;j++)if(mAt(j)<mAt(l))l=j;for(let j=u;j<=B0-2;j++)if(mAt(j)<mAt(u))u=j;
   A(l<u,"moving interval");cutMass+=mAt(l)+mAt(u);trim+=l-A0+B0-u;
   const r=rails[0].includes(y)?1:0;
   const p=rails[r].filter(v=>single(v)&&height(v)>=l&&height(v)<=u);
   A(p.length===u-l+1,"actual moving segment");
   const allowed=x=>x<intervals.length&&single(x)&&height(x)>=l&&height(x)<=u&&!labels.has(x);
   const search=bfs(F,p[0],allowed),C=new Set(search.p.map((v,i)=>v!==-2?i:-1).filter(v=>v>=0));
   A(search.d[p.at(-1)]===u-l,"shortest by height");A(p.every(v=>C.has(v)),"partial rail retained");
   for(const x of C){A(!used.has(x)&&(!railSet.has(x)||p.includes(x))&&!labels.has(x),"private moving component");used.add(x)}
   for(const x of C)if(height(x)>l&&height(x)<u)for(const v of G[x])A(C.has(v)||labels.has(v),"full physical interior stars");
   const path1=path(search,p.at(-1));A(path1.length===p.length,"minimum replacement");
   Blist.push({C,r,p,path1});moves+=u-l;lanePieces++;laneBoundaryChecks+=C.size;
  }
 }
 const total=rails.reduce((z,p)=>z+p.length-1,0),fixed=total-moves;
 A(total<=2*M,"two-lane order");A(M-stationsLen<=Q.length-1,"Q covers height by stationary intervals");A(fixed<=2*(Q.length-1)+trim,"fixed movement accounting");
 if(K*R)laneMaxDiscardRatio=Math.max(laneMaxDiscardRatio,fixed/(K*R));
 // Simultaneous actual replacements on the original rails.
 const rebuilt=rails.map((p,r)=>{let out=p.slice();const bs=Blist.filter(b=>b.r===r).sort((a,b)=>p.indexOf(a.p[0])-p.indexOf(b.p[0]));for(const b of bs){const i=out.indexOf(b.p[0]),j=out.indexOf(b.p.at(-1));A(i>=0&&j>=i,"ordered retained endpoints");out.splice(i,j-i+1,...b.path1)}return out});
 let got=new Set();for(const p of rebuilt){A(p[0]===0&&p.at(-1)===t&&new Set(p).size===p.length,"simple rebuilt rail");for(const v of p.slice(1,-1)){A(!got.has(v),"two disjoint rails");got.add(v)}for(let j=1;j<p.length;j++)A(F[p[j-1]].has(p[j]),"real chosen edge")}
 laneCases++;
}
console.log(JSON.stringify({laneCases,lanePieces,laneBoundaryChecks,laneOwnerCuts,laneMaxDiscardRatio,scope:"synthetic residual-height axioms, owner exclusion, actual rail substitutions; not min-flow dual or signed estimate verification"}));
