// Pass 699 geometry controls only; these graphs need not avoid dyadics.
// Run with node check_pass_699.js. No dependencies.
let seed=699;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const ck=(b,m)=>{if(!b)throw Error(m);};
function adj(V,E,skip=-1){const A=new Map([...V].map(v=>[v,[]]));E.forEach((e,i)=>{if(i!==skip&&A.has(e.u)&&A.has(e.v)){A.get(e.u).push([e.v,i]);A.get(e.v).push([e.u,i]);}});return A;}
function reach(A,x){const S=new Set([x]),q=[x];for(let i=0;i<q.length;i++)for(const [y] of A.get(q[i]))if(!S.has(y)){S.add(y);q.push(y);}return S;}
function path(A,x,y){const p=new Map([[x,null]]),q=[x];for(let i=0;i<q.length&&!p.has(y);i++)for(const [v] of A.get(q[i]))if(!p.has(v)){p.set(v,q[i]);q.push(v);}if(!p.has(y))return null;const a=[];for(let z=y;z!==null;z=p.get(z))a.push(z);return a.reverse();}
function comps(A){const seen=new Set(),cs=[];for(const v of A.keys())if(!seen.has(v)){const c=reach(A,v);cs.push(c);for(const x of c)seen.add(x);}return cs;}
function bridges(V,E){const A=adj(V,E),out=[];for(let i=0;i<E.length;i++){const e=E[i];if(!A.has(e.u)||!A.has(e.v))continue;if(!reach(adj(V,E,i),e.u).has(e.v))out.push(i);}return out;}

function blocks(V,E){
 const A=adj(V,E),low=new Map(),disc=new Map(),stack=[],out=[];let tick=0;
 function dfs(v,pe){disc.set(v,++tick);low.set(v,tick);
  for(const [w,i] of A.get(v)){
   if(i===pe)continue;
   if(!disc.has(w)){stack.push(i);dfs(w,i);low.set(v,Math.min(low.get(v),low.get(w)));
    if(low.get(w)>=disc.get(v)){let block=[],j;do{j=stack.pop();block.push(j);}while(j!==i);out.push(block);}
   }else if(disc.get(w)<disc.get(v)){stack.push(i);low.set(v,Math.min(low.get(v),disc.get(w)));}
  }
 }
 for(const v of V)if(!disc.has(v))dfs(v,-1);ck(!stack.length,"Tarjan stack");
 return out;
}
function edgeVerts(B,E){return new Set(B.flatMap(i=>[E[i].u,E[i].v]));}
function cutset(V,E){const num=comps(adj(V,E)).length,cs=new Set();for(const v of V){let W=new Set(V);W.delete(v);if(comps(adj(W,E)).length>num)cs.add(v);}return cs;}
function forest(V,E,marks,offset){
 const BB=blocks(V,E),BV=BB.map(B=>edgeVerts(B,E)),T=new Set([...V,...BB.map((_,i)=>offset+i)]),TE=[];
 BV.forEach((C,i)=>{for(const v of C)TE.push({u:v,v:offset+i});});
 let TA=adj(T,TE),live=new Set(T),drop=[...T].filter(v=>!marks.has(v)&&TA.get(v).length<=1),degree=new Map([...TA].map(([v,x])=>[v,x.length]));
 for(let i=0;i<drop.length;i++){
  const v=drop[i];if(!live.has(v)||marks.has(v)||degree.get(v)>1)continue;live.delete(v);
  for(const [w] of TA.get(v))if(live.has(w)){degree.set(w,degree.get(w)-1);if(degree.get(w)<=1&&!marks.has(w))drop.push(w);}
 }
 const RA=adj(live,TE),split=new Set([...marks].filter(x=>live.has(x)));
 for(const [x,es] of RA){if(x<offset&&es.length>=3)split.add(x);if(x>=offset&&es.length>=3)for(const [v] of es)split.add(v);}
 const chains=[],used=new Set();
 for(const v of split){for(const [center] of RA.get(v)||[]){
  if(center<offset||RA.get(center).length!==2||used.has(center))continue;
  let cur=v,c=center,real=[v],bb=[];
  while(true){
   ck(!used.has(c)&&RA.get(c).length===2,"clean center");used.add(c);bb.push(c-offset);
   const nxt=RA.get(c).find(([v])=>v!==cur)[0];real.push(nxt);
   if(split.has(nxt))break;
   ck(RA.get(nxt).length===2,"internal real degree");const nc=RA.get(nxt).find(([v])=>v!==c)[0];cur=nxt;c=nc;
  }chains.push({real,bb});
 }}
 for(const [v,es] of RA)if(v>=offset&&es.length===2)ck(used.has(v),"every degree-two center covered");
 return {BB,BV,live,RA,split,chains};
}
function basis(V,E){
 const tree=[],nt=[],uf=new Map([...V].map(v=>[v,v]));function find(x){while(uf.get(x)!==x)x=uf.get(x);return x;}
 E.forEach((e,i)=>{let a=find(e.u),b=find(e.v);if(a===b)nt.push(i);else{uf.set(a,b);tree.push({...e,id:i});}});
 const A=adj(V,tree),out=[];
 for(const i of nt){let e=E[i],q=[e.u],p=new Map([[e.u,null]]);for(let j=0;j<q.length&&!p.has(e.v);j++)for(const [v,jj] of A.get(q[j]))if(!p.has(v)){p.set(v,[q[j],tree[jj].id]);q.push(v);}
  let c=[i],v=e.v;while(v!==e.u){let [w,ee]=p.get(v);c.push(ee);v=w;}out.push(c);
 }return out;
}
let blockChecks=0,chainChecks=0,activeChains=0,activeWithoutBridge=0,inactiveChains=0,parityBasisChecks=0,cutChecks=0,portChecks=0,dfsChecks=0,legalDeletes=0,cutPathChecks=0,radialChecks=0,mixedChecks=0;

let cases=0,slots=0,partial=0,bridgeSlots=0,segments=0,paths=0,cycleLifts=0,incidences=0;
for(let trial=0;trial<280;trial++){
 const special=trial<24,r0=3+trial%4,q=special?2*r0+2:5+rand(8),base=[],pair=new Set();
 const add=(u,v)=>{let k=[Math.min(u,v),Math.max(u,v)].join(',');if(!pair.has(k)){pair.add(k);base.push([u,v]);}};
 if(special){for(let j=0;j<r0;j++){add(2*j,2*j+1);add(2*j+1,2*j+2);add(2*j,2*j+2);}add(0,q-1);add(q-2,q-1);}else{for(let i=0;i<q;i++)add(i,(i+1)%q);for(let i=0;i<q+3;i++){let u=rand(q),v=rand(q);if(u!==v)add(u,v);}}
 const E=[],L=[],lOf=new Map();let n=q;
 const push=(u,v)=>E.push({u,v});
 for(const [u,v] of base){
  let prev=u,k=special?(v===q-1||u===q-1?0:1):rand(4);for(let j=0;j<k;j++){
   const a=n++,b=n++,c=n++,d=n++,id=L.length;
   const S=[a,b,c,d];L.push(S);for(const x of S)lOf.set(x,id);
   push(prev,a);push(a,c);push(a,d);push(c,d);push(c,b);push(d,b);prev=b;
  }push(prev,v);
 }
 const V=new Set(Array.from({length:n},(_,i)=>i)),A=adj(V,E);
 const root=rand(n),dist=new Map([[root,0]]),rq=[root];
 for(let i=0;i<rq.length;i++)for(const [y] of A.get(rq[i]))if(!dist.has(y)){dist.set(y,dist.get(rq[i])+1);rq.push(y);}
 const ecc=Math.max(...dist.values()),a=rand(ecc+1),b=a+rand(ecc+1-a),U=new Set([...V].filter(v=>special?(trial%2===0||v!==q-1):(dist.get(v)>=a&&dist.get(v)<=b)));
 const AU=adj(U,E),boundary=new Set([...U].filter(v=>A.get(v).some(([w])=>!U.has(w))));
 const EB=bridges(U,E),BS=new Set(EB);
 const elig=new Set();
 for(let i=0;i<L.length;i++){
   const xs=L[i],all=xs.every(v=>U.has(v)&&A.get(v).every(([w])=>U.has(w)));
   if(all)elig.add(i);else if(xs.some(v=>U.has(v))){partial++;ck(xs.some(v=>boundary.has(v)),"partial must meet boundary");}
 }
 const W=new Set([...U].filter(v=>elig.has(lOf.get(v)))),C=comps(adj(W,E)),core=new Set([...U].filter(v=>!W.has(v)));
 const QE=[];
 for(let i=0;i<E.length;i++){const e=E[i];if(core.has(e.u)&&core.has(e.v))QE.push({...e,k:0,route:[e.u,e.v]});}
 for(const c of C){
   const ids=new Set([...c].map(v=>lOf.get(v))),cut=[];
   E.forEach((e,i)=>{if(c.has(e.u)!==c.has(e.v)){let x=c.has(e.u)?e.u:e.v,y=c.has(e.u)?e.v:e.u;cut.push([x,y,i]);}});
   ck(cut.length===2&&cut.every(x=>core.has(x[1])),"full string cut");
   const [f,g]=cut;ck(f[1]!==g[1],"fixture loop");
   const p=path(adj(c,E),f[0],g[0]);ck(p!==null,"internal route");
   const seam=[f[2],g[2]];E.forEach((e,i)=>{if(c.has(e.u)&&c.has(e.v)&&lOf.get(e.u)!==lOf.get(e.v))seam.push(i);});
   ck(seam.length===ids.size+1,"seam count");
   QE.push({u:f[1],v:g[1],k:ids.size,route:[f[1],...p,g[1]],seam,support:[...c],supportE:E.map((e,i)=>c.has(e.u)||c.has(e.v)?i:-1).filter(i=>i>=0)});slots++;
 }
 const QA=adj(core,QE);
 for(const v of core)ck(QA.get(v).length===AU.get(v).length,"core degrees");
 const qBr=bridges(core,QE);
 for(const i of qBr){const e=QE[i];if(e.k){bridgeSlots++;ck(e.seam.every(j=>BS.has(j)),"physical bridges for bridge slot");}}
 const bareOrig=E.filter(e=>U.has(e.u)&&U.has(e.v)&&!lOf.has(e.u)&&!lOf.has(e.v)).length;
 ck(QE.filter(e=>!e.k).length<=bareOrig+12*boundary.size,"partial bare edges");


 const OE=E.filter(e=>U.has(e.u)&&U.has(e.v)&&!lOf.has(e.u)&&!lOf.has(e.v)),OW=new Set(OE.flatMap(e=>[e.u,e.v])),OA=adj(OW,OE);
 const mixed=[...OW].filter(v=>A.get(v).some(([w])=>elig.has(lOf.get(w)))).length;
 const lowOrig=[...OW].filter(v=>A.get(v).length<3).length;
 ck([...OW].filter(v=>OA.get(v).length<3).length<=mixed+3*boundary.size+lowOrig,"mixed site boundary accounting");mixedChecks++;
 // Expanded all-decorated nonbridge blocks, exact parity cuts, and inactive cutvertices.
 const D=QE.filter(e=>e.k),qIndex=new Map(QE.map((e,i)=>[e,i]));
 const marks=new Set([...boundary].filter(v=>core.has(v)));if(core.has(0))marks.add(0);
 for(const e of QE)if(!e.k){marks.add(e.u);marks.add(e.v);}
 const actualCuts=cutset(U,E),fr=forest(core,D,marks,n+1000),cbasis=basis(core,QE);
 for(let i=0;i<fr.BB.length;i++){
  const ids=fr.BB[i],X=fr.BV[i];
  if(ids.length===1)continue;
  const XV=new Set(X);let XE=[];
  for(const j of ids){const e=D[j];for(const v of e.support)XV.add(v);XE.push(...e.supportE.map(z=>E[z]));}
  ck(cutset(XV,XE).size===0&&comps(adj(XV,XE)).length===1,"physical nonbridge block expansion");blockChecks++;
  const BA=adj(XV,XE),Z=new Set([...XV].filter(v=>BA.get(v).length!==A.get(v).length));
  // Test the deletion owner's counting interface (synthetic hosts need not be minimal).
  const root2=[...XV][0],par=new Map([[root2,null]]),children=new Map([...XV].map(v=>[v,[]]));
  function dfs(v){for(const [z] of BA.get(v))if(!par.has(z)){par.set(z,v);children.get(v).push(z);dfs(z);}}dfs(root2);
  function subtree(v){let out=[v];for(let j=0;j<out.length;j++)out.push(...children.get(out[j]));return new Set(out);}
  for(const v of XV){const own=new Map();for(const x of children.get(v)){
   const W=subtree(x);if([...W].some(z=>Z.has(z)))continue;
   const ancestors=new Set();for(let z=v;z!==null;z=par.get(z))ancestors.add(z);
   const loss=new Map();for(const z of W)for(const [y] of A.get(z))if(!W.has(y)){ck(ancestors.has(y),"full-star clean subtree touches ancestors only");loss.set(y,(loss.get(y)||0)+1);}
   const owners=[...loss].filter(([y,l])=>l>A.get(y).length-Math.min(3,A.get(y).length)).map(([y])=>y);
   let legal=true;for(const y of V)if(!W.has(y)&&A.get(y).filter(([z])=>!W.has(z)).length<Math.min(3,A.get(y).length))legal=false;
   ck(legal===(owners.length===0),"owner criterion exact");if(legal)legalDeletes++;dfsChecks++;
   if(owners.length){const y=owners[0];own.set(y,(own.get(y)||0)+1);}
  }for(const c of own.values())ck(c<=3,"owner multiplicity");}
 }
 for(const ch of fr.chains){
  const allD=ch.bb.flatMap(i=>fr.BB[i]),ids=new Set(allD.map(i=>qIndex.get(D[i]))),
        allReal=new Set(ch.bb.flatMap(i=>[...fr.BV[i]])),u=ch.real[0],v=ch.real.at(-1);
  if(ch.bb.length===1&&allD.length>1)continue;
  const open=new Set([...allReal].filter(x=>x!==u&&x!==v));
  for(const x of open)ck(QA.get(x).every(([_,i])=>ids.has(i)),"chain open contacts");
  const extV=new Set([...core].filter(v=>!open.has(v))),extE=QE.filter((_,i)=>!ids.has(i)),active=!!path(adj(extV,extE),u,v);
  let sel;if(ch.bb.length===1)sel=new Set(ids);
  else {const x=ch.real[1];sel=new Set(fr.BB[ch.bb[0]].map(j=>qIndex.get(D[j])).filter(i=>QE[i].u===x||QE[i].v===x));}
  let nonzero=false;
  for(const cycle of cbasis){parityBasisChecks++;if(cycle.filter(i=>sel.has(i)).length%2){nonzero=true;for(const block of ch.bb)ck(fr.BB[block].some(j=>cycle.includes(qIndex.get(D[j]))),"odd cycle crosses every chain block");}}
  ck(active===nonzero,"external bypass iff nonzero parity on fundamental cycle basis");chainChecks++;
  if(active){activeChains++;if(ch.bb.length>=2&&ch.bb.every(i=>fr.BB[i].length>=2))activeWithoutBridge++;}
  else {inactiveChains++;for(const x of ch.real.slice(1,-1)){ck(actualCuts.has(x),"inactive internal joint actual cutvertex");cutChecks++;}
   for(const i of ch.bb)if(fr.BB[i].length===1){const e=D[fr.BB[i][0]];ck(e.seam.every(j=>BS.has(j)),"inactive bridge seam");for(const j of e.seam){const se=E[j];for(const x of [se.u,se.v])if(lOf.has(x)&&e.support.includes(x)){ck(actualCuts.has(x),"inward leaf port actual cutvertex");portChecks++;}}}
  }
 }
 // All actual cutvertices in induced U: disjoint path cover and radial tree-length arithmetic.
 const boundaryMarks=new Set(boundary);if(!special&&a===0)boundaryMarks.add(root);
 if(U.size<V.size){
  const F=forest(U,E,boundaryMarks,n+2000),cutCovered=new Set(),usedV=new Set();
  for(const ch of F.chains){
   const actual=[];
   for(let j=0;j<ch.bb.length;j++){const ids=F.BB[ch.bb[j]],BV=F.BV[ch.bb[j]],BE=ids.map(i=>E[i]);const pp=path(adj(BV,BE),ch.real[j],ch.real[j+1]);ck(pp!==null,"physical block passage");if(j)actual.push(...pp.slice(1));else actual.push(...pp);}
   const pp=actual.slice(1,-1);ck(new Set(pp).size===pp.length,"simple cut-chain passage");
   for(const x of pp){ck(!usedV.has(x),"disjoint cut paths");usedV.add(x);if(actualCuts.has(x))cutCovered.add(x);}cutPathChecks++;
   if(!special){ck(2*ch.bb.length<=4*(b-a)+3,"radial cut segment length");radialChecks++;}
  }
  for(const x of actualCuts)ck(F.split.has(x)||cutCovered.has(x),"cut covered or split");
 }
 cases++;
}
ck(cases===280&&blockChecks>0&&activeWithoutBridge>0&&inactiveChains>0&&cutChecks>0&&portChecks>0&&dfsChecks>0&&cutPathChecks>0,"nonvacuous geometry controls");
console.log(JSON.stringify({cases,slots,blockChecks,chainChecks,activeChains,activeWithoutBridge,inactiveChains,parityBasisChecks,cutChecks,portChecks,dfsChecks,legalDeletes,cutPathChecks,radialChecks,mixedChecks}));
