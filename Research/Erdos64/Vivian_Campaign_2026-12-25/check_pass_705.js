// Pass 705 finite geometry/arithmetic controls; synthetic graphs may contain dyadics.
let seed=705;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const ck=(x,m)=>{if(!x)throw Error(m);};
function maker(){let n=0,E=[],set=new Set();return {v(){return n++;},e(u,v){let k=[Math.min(u,v),Math.max(u,v)].join(":");if(u!==v&&!set.has(k)){set.add(k);E.push([u,v]);}},get n(){return n;},E,chain(u,v,len){let p=[u];for(let j=1;j<len;j++){let x=this.v();this.e(p.at(-1),x);p.push(x);}p.push(v);for(let j=0;j+1<p.length;j++)this.e(p[j],p[j+1]);return p;}};}
function adj(n,E,V=null,skip=-1){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++)if(i!==skip){let [u,v]=E[i];if(!V||(V.has(u)&&V.has(v))){A[u].push([v,i]);A[v].push([u,i]);}}return A;}
function bfs(A,roots){const q=[...roots],d=new Map(roots.map(x=>[x,0]));for(let i=0;i<q.length;i++)for(const [v] of A[q[i]])if(!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v);}return d;}
function comps(A){let C=[],seen=new Set();for(let v=0;v<A.length;v++)if(!seen.has(v)){const S=new Set(bfs(A,[v]).keys());for(const x of S)seen.add(x);C.push(S);}return C;}
function bridgeIds(n,E){let ids=[];for(let i=0;i<E.length;i++){const [u,v]=E[i];if(!bfs(adj(n,E,null,i),[u]).has(v))ids.push(i);}return ids;}
let depthFixtures=0,unionChecks=0,averages=0,haloFixtures=0,longSegments=0,haloSites=0,variableWidths=0,disjointChecks=0,cutoffChecks=0,closureFixtures=0,closureComps=0,activeSegments=0,gapChecks=0,parityStates=0,inverseChecks=0;
for(let trial=0;trial<240;trial++){
 const H=maker(),n=25+rand(55);for(let i=0;i<n;i++)H.v();for(let i=0;i<n;i++)H.e(i,(i+1)%n);for(let i=0;i<5;i++)H.e(rand(n),rand(n));
 const A=adj(n,H.E),d=bfs(A,[rand(n)]),ecc=Math.max(...d.values()),intervals=[];
 for(let j=0;j<4;j++){let a=rand(ecc+1),b=Math.min(ecc,a+rand(5));intervals.push([a,b]);}
 const f=x=>Math.min(...intervals.map(([a,b])=>Math.max(0,a-d.get(x),d.get(x)-b)));
 const L=1+rand(8),M=[...d.keys()].filter(x=>f(x)<=2*L).length;let min=Infinity;
 for(let l=L;l<=2*L;l++){let U=new Set([...d.keys()].filter(x=>f(x)<=l)),shell=[...U].filter(x=>f(x)===l),boundary=[...U].filter(x=>A[x].some(([y])=>!U.has(y)));
  ck(boundary.every(x=>f(x)===l),"real missing-star shell");min=Math.min(min,shell.length);unionChecks++;
 }ck(min*(L+1)<=M,"disjoint average outer shells");averages++;depthFixtures++;
}
// Variable-width halos on true minimum connecting trees with longer off-tree detours only.
for(let trial=0;trial<80;trial++){
 const F=maker(),center=F.v(),segs=[],T=new Set([center]),term=new Set();
 for(let j=0;j<4;j++){
  const leaf=F.v(),r=10+rand(13),l=8*r+10+rand(20),p=F.chain(center,leaf,l);
  for(const x of p)T.add(x);term.add(leaf);segs.push({p,r});
 }
 // Attach off-tree detours between nearby tree sites, always at least as long as the replaced interval.
 for(const {p,r} of segs){for(let j=3*r;j<p.length-3*r;j+=4){let x=p[j],y=p[Math.min(j+2,p.length-1)];F.chain(x,y,3+rand(4));}}
 const A=adj(F.n,F.E),used=new Set();
 for(let j=0;j<segs.length;j++){
  const {p,r}=segs[j],l=p.length-1,source=p.slice(3*r,l-3*r+1),central=p.slice(2*r,l-2*r+1),reach=new Map(source.map(x=>[x,0])),q=[...source],rad=Math.floor(r/2);
  for(let i=0;i<q.length;i++)if(reach.get(q[i])<rad)for(const [v] of A[q[i]])if(!T.has(v)&&!reach.has(v)){reach.set(v,reach.get(q[i])+1);q.push(v);}
  const off=q.filter(x=>!T.has(x)),W=new Set([...central,...off]);for(const x of W){ck(!used.has(x),"different-width private halo disjoint");used.add(x);ck(!term.has(x),"no terminal in measured halo");}
  let sizes=[];for(let t=1;t<rad;t++)sizes.push(off.filter(x=>reach.get(x)===t).length);const min=Math.min(...sizes),cut=sizes.indexOf(min)+1,V=new Set([...central,...off.filter(x=>reach.get(x)<=cut)]);
  ck(min*sizes.length<=off.length,"private cutoff average");
  const d=bfs(adj(F.n,F.E,V),[central[0]]);ck(d.get(central.at(-1))===l-4*r,"exact retained central distance");
  longSegments++;haloSites+=W.size;cutoffChecks++;disjointChecks++;
 }
 if(new Set(segs.map(s=>s.r)).size>1)variableWidths++;haloFixtures++;
}
// Closure ladders link distinct radial slabs, plus isolated pure closures separated by inactive bridges.
// Each abstract forest edge length is an actual allowable lower bound on real root-depth displacement.
function basis(n,E){const parent=Array.from({length:n},(_,i)=>i),tr=[],nt=[];function root(v){while(parent[v]!==v)v=parent[v];return v;}
 for(let i=0;i<E.length;i++){let [u,v]=E[i],a=root(u),b=root(v);if(a!==b){parent[a]=b;tr.push([u,v,i]);}else nt.push(i);}
 const A=Array.from({length:n},()=>[]);for(let [u,v,i] of tr){A[u].push([v,i]);A[v].push([u,i]);}
 const out=[];for(const i of nt){let [u,v]=E[i],q=[u],p=new Map([[u,null]]);for(let j=0;j<q.length&&!p.has(v);j++)for(const [w,k] of A[q[j]])if(!p.has(w)){p.set(w,[q[j],k]);q.push(w);}let c=[i];for(let w=v;w!==u;){let [z,k]=p.get(w);c.push(k);w=z;}out.push(c);}return out;
}
for(let trial=0;trial<180;trial++){
 let q=3+rand(6),width=10+rand(20),gap=width+rand(60),n=2*q,E=[],isRegion=[],depth=[],span=[];
 function add(a,b,region,len){E.push([a,b]);isRegion.push(region);span.push(len);}
 for(let i=0;i<q;i++){const left=i*(width+gap);depth.push(left+1,left+width);add(2*i,2*i+1,true,0);}
 // Each group of 2-3 slabs: ladder cycle(s); between groups inactive bridge on one rail.
 let start=0;
 while(start<q){let stop=Math.min(q,start+1+rand(3));if(stop===start+1){add(2*start,2*start+1,false,width+rand(10));}
  else for(let i=start;i<stop-1;i++){add(2*i,2*i+2,false,depth[2*i+2]-depth[2*i]+rand(10));add(2*i+1,2*i+3,false,depth[2*i+3]-depth[2*i+1]+rand(10));}
  if(stop<q)add(2*(stop-1),2*stop,false,depth[2*stop]-depth[2*(stop-1)]+rand(10));start=stop;
 }
 const bridges=new Set(bridgeIds(n,E)),EA=E.filter((_,i)=>!bridges.has(i)),A=adj(n,EA),CS=comps(A),B=basis(n,E),counts=Array(E.length).fill(0);
 for(let bits=0;bits<1<<B.length;bits++){const x=new Set();for(let j=0;j<B.length;j++)if(bits>>j&1)for(const i of B[j]){if(x.has(i))x.delete(i);else x.add(i);}for(const i of x)counts[i]++;parityStates++;}
 for(let i=0;i<E.length;i++)ck(counts[i]===(bridges.has(i)?0:(1<<B.length)/2),"bridge/nonbridge even-space marginal");
 for(const C of CS){let es=[];for(let i=0;i<E.length;i++)if(!bridges.has(i)&&E[i].every(v=>C.has(v)))es.push(i);
  if(!es.length)continue;let labels=new Set(es.filter(i=>isRegion[i]).map(i=>Math.floor(E[i][0]/2))),L=es.filter(i=>!isRegion[i]).reduce((s,i)=>s+span[i],0),len=labels.size;
  ck(len>0&&es.some(i=>!isRegion[i]),"active component both types");ck(L>=(len-1)*gap,"real gap payment");gapChecks++;closureComps++;activeSegments+=es.filter(i=>!isRegion[i]).length;
 }
 closureFixtures++;
}
for(let j=0;j<5000;j++){
 let k=1+rand(50),Lambda=k*(40+rand(1000)),C=1+rand(5),r=Math.max(10,Math.floor(Lambda/(10*C*k))),m=Math.ceil(Lambda*Lambda/(k*Math.log(2+Lambda/k)))+rand(3000);
 const rhs=C*(k*r+m/r+Math.sqrt(k*m*Math.log(2+m/k)));ck(rhs>=Lambda/10,"local volume scale arithmetic");
 ck(m>=Lambda*Lambda/(k*Math.log(2+Lambda/k)),"quadratic ratio");inverseChecks++;
}
ck(depthFixtures===240&&haloFixtures===80&&variableWidths>0&&closureFixtures===180&&gapChecks>0&&activeSegments>0,"nonvacuous");
console.log(JSON.stringify({depthFixtures,unionChecks,averages,haloFixtures,longSegments,haloSites,variableWidths,disjointChecks,cutoffChecks,closureFixtures,closureComps,activeSegments,gapChecks,parityStates,inverseChecks}));
