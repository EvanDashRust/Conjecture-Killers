// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}
function setup(g,es,deleted){
 let {lab,cs}=components(g,i=>!deleted.has(i)),terms=cs.map(()=>new Set()),qes=[],ce=[];
 for(let i of deleted){let [u,v]=es[i];terms[lab[u]].add(u);terms[lab[v]].add(v);qes.push([lab[u],lab[v]]);ce.push([u,v]);}
 let forest=[],byComp=cs.map(()=>[]);
 for(let j=0;j<cs.length;j++){
  let ts=[...terms[j]];if(ts.length<2)continue;
  let {p}=reach(g,ts[0],()=>true,i=>!deleted.has(i)),used=new Set();
  for(let u of ts)while(p[u]>=0){if(used.has(u))break;used.add(u);u=p[u];}
  for(let u of used){byComp[j].push(forest.length);forest.push([u,p[u]]);}
 }
 let Q=adj(cs.length,qes),T=adj(g.length,forest),C=adj(g.length,[...forest,...ce]);
 return {lab,cs,terms,Q,T,C,forest,byComp};
}

let trials=0,inactiveEdges=0,inactiveInterior=0,segmentBlocks=0,cutVertices=0,stripChecks=0,midpointChecks=0,haloStripChecks=0;
function audit(g,es,deleted){
 let s=setup(g,es,deleted),{lab,cs,terms,T,C,forest,byComp}=s;
 let active=forest.map(([u,v],i)=>reach(C,u,()=>true,j=>j!==i).d[v]>=0);
 for(let i=0;i<forest.length;i++)if(!active[i]){
  let[u,v]=forest[i],orig=es.findIndex(([a,b])=>a===u&&b===v||a===v&&b===u);
  ck(orig>=0&&!deleted.has(orig),'actual inactive forest edge');
  ck(reach(g,u,()=>true,j=>j!==orig&&!deleted.has(j)).d[v]>=0,'inactive edge cannot be residual bridge');inactiveEdges++;
 }
 for(let j=0;j<cs.length;j++){
  let isMark=u=>terms[j].has(u)||T[u].length!==2;
  let split=cs[j].filter(u=>T[u].length&&isMark(u));
  let seen=new Set(),seg=[];
  for(let u of split)for(let[v,f]of T[u])if(!seen.has(f)){
   let path=[u,v],edgeIds=[f];seen.add(f);let prev=u,x=v;
   while(!isMark(x)){let[y,ff]=T[x].find(([q])=>q!==prev);path.push(y);edgeIds.push(ff);seen.add(ff);prev=x;x=y;}
   ck(edgeIds.every(i=>active[i]===active[f]),'uniform activity along suppressed segment');
   seg.push({path,active:active[f]});
   if(!active[f]){
    for(let p of path.slice(1,-1)){
     let start=path.find(x=>x!==p),rr=reach(g,start,y=>y!==p,e=>!deleted.has(e)).d;
     ck(cs[j].every(x=>x===p||rr[x]>=0),'inactive segment interior not articulation');inactiveInterior++;
    }
    // All remaining segment vertices survive in one component after deleting
    // any other site: verifies common nonbridge block membership.
    for(let p of cs[j]){
     let rest=path.filter(x=>x!==p);if(rest.length<2)continue;
     let rr=reach(g,rest[0],y=>y!==p,e=>!deleted.has(e)).d;
     ck(rest.every(x=>rr[x]>=0),'inactive real path lies in one block');
    }segmentBlocks++;
   }
  }
  let ncut=0;
  for(let p of cs[j]){
   let u=cs[j].find(x=>x!==p);if(u===undefined)continue;
   let rr=reach(g,u,x=>x!==p,e=>!deleted.has(e)).d;
   if(cs[j].some(x=>x!==p&&rr[x]<0)){
    ncut++;ck(T[p].length>0,'residual articulation on terminal tree');
    ck(isMark(p)||T[p].every(([q,e])=>active[e]),'ordinary articulation on active segment');
   }
  }
  let L=byComp[j].filter(i=>active[i]).length;
  ck(ncut<=L+split.length,'cut vertex price');cutVertices+=ncut;
 }
 return {...s,active};
}
// Hamiltonian cycle ensures true 2-connectivity; add chords and choose arbitrary
// real deleted edges. Geometry needs a pruned terminal tree, not its optimizer.
for(let tr=0;tr<140;tr++){
 let n=12+rng(30),es=[],seen=new Set();
 function e(u,v){if(u===v)return;let k=Math.min(u,v)+','+Math.max(u,v);if(!seen.has(k)){seen.add(k);es.push([u,v]);}}
 for(let i=0;i<n;i++)e(i,(i+1)%n);
 for(let i=0;i<n;i++)if(rng(3)!==0)e(i,rng(n));
 let g=adj(n,es),del=new Set(es.map((_,i)=>rng(5)===0?i:-1).filter(i=>i>=0));if(!del.size)del.add(0);
 audit(g,es,del);trials++;
}
// Actual two-rail BFS layered graphs, with random same-depth rungs.
for(let tr=0;tr<100;tr++){
 let D=12+rng(24),es=[],L=[0],R=[0],n=1;
 for(let d=1;d<D;d++){L.push(n++);R.push(n++);}
 L.push(n);R.push(n++);
 for(let d=1;d<=D;d++){es.push([L[d-1],L[d]],[R[d-1],R[d]]);if(d<D&&rng(3)===0)es.push([L[d],R[d]]);}
 let g=adj(n,es),dep=reach(g,0).d,cuts=[];for(let a=2;a<D-1;a+=3+rng(5))cuts.push(a);
 let del=new Set(es.map(([u,v],i)=>dep[u]!==dep[v]&&cuts.includes(Math.min(dep[u],dep[v]))?i:-1).filter(i=>i>=0));
 let {lab,cs,terms,T,C,forest,byComp,active}=audit(g,es,del);
 for(let i=1;i<cuts.length;i++){
  let a=cuts[i-1],b=cuts[i],x=lab[L[a+1]],lo=L[a+1],hi=L[b],I=byComp[x].filter(f=>!active[f]).length,A=byComp[x].filter(f=>active[f]).length;
  ck(lab[hi]===x&&A+I>=b-a-1,'true tree longitudinal budget');stripChecks++;
  let gap=b-a-1;
  if(I<gap/4&&gap>=4){
   let {p}=reach(T,lo),path=[];for(let u=hi;u!==lo;u=p[u])path.push(u);path.push(lo);
   let mid=path.find(u=>dep[u]===a+1+Math.floor(gap/2));ck(mid!==undefined,'tree hits middle real depth');
   let candidates=path.filter(u=>T[u].some(([v,e])=>active[e]));ck(candidates.length>0,'active tree site exists');
   let dpath=reach(T,mid).d,v=candidates.sort((u,v)=>dpath[u]-dpath[v])[0];
   ck(dpath[v]<=I+1,'middle within inactive budget of active site');
   let ac=reach(T,v,()=>true,e=>active[e]).d,term=[...terms[x]].filter(u=>ac[u]>=0);
   ck(term.length>0,'active subtree reaches terminal');
   ck(Math.max(...term.map(u=>ac[u]))>=gap/2-I-2,'same-face or other-face excursion');midpointChecks++;
  }
  // Any off-tree search wholly inside F cannot enter another strip, independent
  // of radius (or the chosen forest minimum).
  let d=reach(g,lo,()=>true,e=>!del.has(e)).d;
  ck(d.every((v,u)=>v<0||dep[u]>=a+1&&dep[u]<=b),'residual halo cannot cross cut');
  haloStripChecks++;
 }
 trials++;
}
// Explicit inactive long corridors: two terminal pairs on a cycle, with the
// unused rail longer than the chosen one, and separate exterior triangles.
let forcedInactive=0;
for(let tr=0;tr<70;tr++){
 let d=7+rng(20),es=[],n=4,l1=0,l2=1,r1=2,r2=3;
 es.push([l1,l2],[r1,r2]);let prev=l1;
 for(let j=1;j<d;j++){let u=n++;es.push([prev,u]);prev=u;}es.push([prev,r1]);
 prev=l2;for(let j=1;j<d+5;j++){let u=n++;es.push([prev,u]);prev=u;}es.push([prev,r2]);
 let x=n++,y=n++,del=new Set();for(let [u,v]of [[l1,x],[l2,x],[r1,y],[r2,y]]){del.add(es.length);es.push([u,v]);}
 let g=adj(n,es),{lab,forest,byComp,active}=audit(g,es,del);
 ck(byComp[lab[l1]].filter(i=>!active[i]).length>=d,'explicit inactive corridor actually realized');forcedInactive++;trials++;
}
// Numerical absorption control for external private-shell threshold:
let arith=0;const C0=6,a0=1/(32*C0*C0),b0=1/(2*C0);
for(let j=0;j<5000;j++){
 let k=1+rng(50),S=1000+rng(500000),V=a0*S*S/(k*Math.log(2+S/k)),m=V*rng(1001)/1000;
 ck(C0*Math.sqrt(k*m*Math.log(2+m/k))<=S/4+1e-8,'external square-root absorption');
 ck((S-S/4-C0*Math.sqrt(k*m*Math.log(2+m/k)))/C0>=b0*S-1e-8,'external fresh-shell rate');
 arith++;
}
console.log(JSON.stringify({trials,inactiveEdges,inactiveInterior,segmentBlocks,cutVertices,stripChecks,midpointChecks,haloStripChecks,forcedInactive,arith}));
