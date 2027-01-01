// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}

let fixtures=0,newBridges=0,chainChecks=0,remoteCollarTests=0,splitHalos=0,geometrySites=0,arith=0;
for(let tr=0;tr<180;tr++){
 let n=20+rng(60),es=[],seen=new Set();
 function e(u,v){if(u===v)return;let k=Math.min(u,v)+','+Math.max(u,v);if(!seen.has(k)){seen.add(k);es.push([u,v]);}}
 for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<n;i++)if(rng(4)===0)e(i,rng(n));
 let J=adj(n,es),dep=reach(J,0).d,D=Math.max(...dep);if(D<4)continue;
 let j=1+rng(D-1),cut=new Set(es.map(([u,v],i)=>Math.min(dep[u],dep[v])===j&&Math.max(dep[u],dep[v])===j+1?i:-1).filter(i=>i>=0));
 ck(cut.size>=2,'bridgeless spanning comp crosses actual collar twice');remoteCollarTests++;
 let oldAct=es.map(([u,v],f)=>reach(J,u,()=>true,k=>k!==f).d[v]>=0);
 let residualBridge=es.map(([u,v],f)=>!cut.has(f)&&reach(J,u,()=>true,k=>!cut.has(k)&&k!==f).d[v]<0);
 let {lab,cs}=components(J,i=>!cut.has(i)&&!residualBridge[i]);
 let be=[],orig=[];for(let i=0;i<es.length;i++)if(residualBridge[i]){let[u,v]=es[i];ck(lab[u]!==lab[v],'bridge connects distinct residual blocks');be.push([lab[u],lab[v]]);orig.push(i);}
 let T=adj(cs.length,be),marks=new Set();for(let e of cut){let[u,v]=es[e];marks.add(lab[u]);marks.add(lab[v]);}
 let keep=[];
 for(let f=0;f<be.length;f++){
  let [u,v]=be[f],l=reach(T,u,()=>true,k=>k!==f).d,r=reach(T,v,()=>true,k=>k!==f).d;
  let hasL=[...marks].some(x=>l[x]>=0),hasR=[...marks].some(x=>r[x]>=0),both=hasL&&hasR;
  keep.push(both);
  if(oldAct[orig[f]]){ck(both,'new bridge must be on marked subtree');newBridges++;}
 }
 let deg=T.map(a=>a.filter(([v,i])=>keep[i]).length),seenEdges=new Set(),chains=0;
 for(let u=0;u<T.length;u++)if(deg[u]&&(deg[u]!==2||marks.has(u)))for(let[v,f]of T[u])if(keep[f]&&!seenEdges.has(f)){
  chains++;seenEdges.add(f);let prev=u,x=v;
  while(deg[x]===2&&!marks.has(x)){let[y,e]=T[x].find(([y,e])=>keep[e]&&y!==prev);seenEdges.add(e);prev=x;x=y;}
 }
 ck(seenEdges.size===keep.filter(Boolean).length,'all relevant bridge edges covered by serial paths');
 ck(chains<=2*marks.size&&marks.size<=2*cut.size,'serial count only collar edges');chainChecks++;fixtures++;
}
// One original min terminal tree subdivided into artificial pieces. Add a
// two-dimensional local fabric projecting nonexpansively onto the tree. All
// tree edges necessarily paid by a terminal connector, so it is minimum.
for(let tr=0;tr<70;tr++){
 let pieces=3+rng(4),guard=10+rng(6),cuts=[0],es=[],proj=[],cols=[],n=0;
 for(let j=0;j<pieces;j++)cuts.push(cuts[j]+9*guard+rng(20));
 let L=cuts[cuts.length-1];for(let i=0;i<=L;i++){proj.push(i);n++;if(i>0)es.push([i-1,i]);}
 for(let i=0;i<=L;i++){let col=[i],prev=i;for(let k=1;k<=1+rng(8);k++){let u=n++;proj.push(i);col.push(u);es.push([prev,u]);prev=u;}cols.push(col);}
 for(let i=1;i<=L;i++)for(let k=1;k<Math.min(cols[i].length,cols[i-1].length);k++)if(rng(3)===0)es.push([cols[i-1][k],cols[i][k]]);
 let G=adj(n,es),claimed=new Set();
 ck(es.every(([u,v])=>Math.abs(proj[u]-proj[v])<=1),'minimal tree projection');
 for(let i=1;i<cuts.length;i++){
  let a=cuts[i-1],b=cuts[i],sources=[];for(let x=a+3*guard;x<=b-3*guard;x++)sources.push(x);
  let central=new Set();for(let x=a+2*guard;x<=b-2*guard;x++)central.add(x);
  let ds=Array(n).fill(-1),q=[...sources];for(let u of sources)ds[u]=0;
  for(let j=0;j<q.length;j++){let u=q[j];for(let [v]of G[u])if(v>L&&ds[v]<0){ds[v]=ds[u]+1;q.push(v);}}
  let W=new Set([...central,...q.filter(u=>u>L&&ds[u]<=Math.floor(guard/2)-1)]);
  for(let u of W){ck(!claimed.has(u),'artificial pieces have private actual halos');claimed.add(u);geometrySites++;}
  for(let u of W)if(u>L&&ds[u]<Math.floor(guard/2)-1)for(let[v]of G[u])if(v<=L)ck(central.has(v),'no return to artificial split or different piece');
  let d=reach(G,a+2*guard,u=>W.has(u)).d[b-2*guard];ck(d===b-a-4*guard,'exact central artificial-piece distance');splitHalos++;
 }
}
for(let i=0;i<5000;i++){
 let delta=.01+rng(240)/1000,eps=delta/32,beta=.5,gamma=.5+delta/8;
 ck(gamma+eps<beta*(1+delta),'thinness exponent');
 ck(3*beta-2*gamma>2*eps,'total local halo error exponent');
 ck(1-gamma-eps>0,'polynomial direct sharing exponent');
 let R=1000+rng(100000000),r=R**beta,g=R**gamma,m=R**(1+eps),q=R/g;
 let err=m*Math.sqrt(Math.log(2+m)/r),frac=err/(q*r);
 ck(Math.abs(frac-R**(gamma+eps-1.5*beta)*Math.sqrt(Math.log(2+m)))<1e-8,'local travel error ratio');
 arith++;
}
console.log(JSON.stringify({fixtures,newBridges,chainChecks,remoteCollarTests,splitHalos,geometrySites,arith}));
