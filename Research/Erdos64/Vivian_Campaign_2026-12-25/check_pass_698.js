// Pass 698 geometry controls only; these graphs need not avoid dyadics.
// Run with node check_pass_698.js. No dependencies.
let seed=698;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const ck=(b,m)=>{if(!b)throw Error(m);};
function adj(V,E,skip=-1){const A=new Map([...V].map(v=>[v,[]]));E.forEach((e,i)=>{if(i!==skip&&A.has(e.u)&&A.has(e.v)){A.get(e.u).push([e.v,i]);A.get(e.v).push([e.u,i]);}});return A;}
function reach(A,x){const S=new Set([x]),q=[x];for(let i=0;i<q.length;i++)for(const [y] of A.get(q[i]))if(!S.has(y)){S.add(y);q.push(y);}return S;}
function path(A,x,y){const p=new Map([[x,null]]),q=[x];for(let i=0;i<q.length&&!p.has(y);i++)for(const [v] of A.get(q[i]))if(!p.has(v)){p.set(v,q[i]);q.push(v);}if(!p.has(y))return null;const a=[];for(let z=y;z!==null;z=p.get(z))a.push(z);return a.reverse();}
function comps(A){const seen=new Set(),cs=[];for(const v of A.keys())if(!seen.has(v)){const c=reach(A,v);cs.push(c);for(const x of c)seen.add(x);}return cs;}
function bridges(V,E){const A=adj(V,E),out=[];for(let i=0;i<E.length;i++){const e=E[i];if(!A.has(e.u)||!A.has(e.v))continue;if(!reach(adj(V,E,i),e.u).has(e.v))out.push(i);}return out;}
let cases=0,slots=0,partial=0,bridgeSlots=0,segments=0,paths=0,cycleLifts=0,incidences=0;
for(let trial=0;trial<320;trial++){
 const q=5+rand(8),base=[],pair=new Set();
 const add=(u,v)=>{let k=[Math.min(u,v),Math.max(u,v)].join(',');if(!pair.has(k)){pair.add(k);base.push([u,v]);}};
 for(let i=0;i<q;i++)add(i,(i+1)%q);
 for(let i=0;i<q+3;i++){let u=rand(q),v=rand(q);if(u!==v)add(u,v);}
 const E=[],L=[],lOf=new Map();let n=q;
 const push=(u,v)=>E.push({u,v});
 for(const [u,v] of base){
  let prev=u,k=rand(4);for(let j=0;j<k;j++){
   const a=n++,b=n++,c=n++,d=n++,id=L.length;
   const S=[a,b,c,d];L.push(S);for(const x of S)lOf.set(x,id);
   push(prev,a);push(a,c);push(a,d);push(c,d);push(c,b);push(d,b);prev=b;
  }push(prev,v);
 }
 const V=new Set(Array.from({length:n},(_,i)=>i)),A=adj(V,E);
 const root=rand(n),dist=new Map([[root,0]]),rq=[root];
 for(let i=0;i<rq.length;i++)for(const [y] of A.get(rq[i]))if(!dist.has(y)){dist.set(y,dist.get(rq[i])+1);rq.push(y);}
 const ecc=Math.max(...dist.values()),a=rand(ecc+1),b=a+rand(ecc+1-a),U=new Set([...V].filter(v=>dist.get(v)>=a&&dist.get(v)<=b));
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
   QE.push({u:f[1],v:g[1],k:ids.size,route:[f[1],...p,g[1]],seam});slots++;
 }
 const QA=adj(core,QE);
 for(const v of core)ck(QA.get(v).length===AU.get(v).length,"core degrees");
 const qBr=bridges(core,QE);
 for(const i of qBr){const e=QE[i];if(e.k){bridgeSlots++;ck(e.seam.every(j=>BS.has(j)),"physical bridges for bridge slot");}}
 const bareOrig=E.filter(e=>U.has(e.u)&&U.has(e.v)&&!lOf.has(e.u)&&!lOf.has(e.v)).length;
 ck(QE.filter(e=>!e.k).length<=bareOrig+12*boundary.size,"partial bare edges");

 // Actual bridge forest: each leaf has a boundary, and every unmarked run is short.
 const F=E.filter((_,i)=>!BS.has(i)),FC=comps(adj(U,F)),ci=new Map();
 FC.forEach((c,i)=>{for(const v of c)ci.set(v,i);});
 const TE=EB.map(i=>({u:ci.get(E[i].u),v:ci.get(E[i].v),p:E[i]})),T=new Set(FC.map((_,i)=>i)),TA=adj(T,TE);
 const marks=new Set([...boundary].map(v=>ci.get(v)));if(a===0)marks.add(ci.get(root));
 for(const [v,es] of TA)if(es.length===1)ck(marks.has(v),"bridge forest leaf");
 for(const v of T){
  if(!TA.get(v).length)continue;
  let best=Infinity;for(const z of marks){let p=path(TA,v,z);if(p)best=Math.min(best,p.length-1);}
  ck(best<=b-a,"forest node distance");
 }
 const used=new Set(),seenInternal=new Set();let sc=0,lost=0,covered=0;
 for(const v of T)if(marks.has(v)||TA.get(v).length!==2)for(const [x,eid] of TA.get(v)){
  if(used.has(eid))continue;let prev=v,cur=x,es=[eid],vs=[v,x];used.add(eid);
  while(!marks.has(cur)&&TA.get(cur).length===2){let [nx,ne]=TA.get(cur).find(([y])=>y!==prev);ck(!used.has(ne),"tree reuse");used.add(ne);es.push(ne);vs.push(nx);prev=cur;cur=nx;}
  sc++;segments++;ck(es.length<=2*(b-a)+1,"segment width");
  if(es.length<=2){lost+=es.length;continue;}
  const actual=[];for(let j=1;j<es.length-1;j++){
   const tedge=TE[es[j]],from=vs[j],to=vs[j+1],p=tedge.p;
   const u=ci.get(p.u)===from?p.u:p.v,w=ci.get(p.u)===to?p.u:p.v;
   if(actual.length){let pp=path(adj(FC[from],F),actual.at(-1),u);ck(pp!==null,"bridge connector");actual.push(...pp.slice(1));}else actual.push(u);
   actual.push(w);covered++;
  }
  ck(new Set(actual).size===actual.length,"simple bridge path");
  for(const x of actual){ck(!seenInternal.has(x),"disjoint bridge paths");seenInternal.add(x);}
  paths++;lost+=2;
 }
 ck(used.size===TE.length&&covered+lost===TE.length&&sc<=2*(boundary.size+1),"bridge forest partition");
 ck(EB.length<=2*(boundary.size+1)*(2*(b-a)+1),"bridge bound");

 // Incidence graph geometry: every selected simple cycle has a literal physical lift.
 const hi=new Set([...core].filter(v=>A.get(v).length>=4)),ordinary=new Set([...core].filter(v=>!hi.has(v)));
 const DE=QE.filter(e=>e.k&&ordinary.has(e.u)&&ordinary.has(e.v)),PC=comps(adj(ordinary,DE)),pc=new Map();
 PC.forEach((c,i)=>{for(const x of c)pc.set(x,i);});
 const IE=[],ip=new Map();
 for(let i=0;i<QE.length;i++){let e=QE[i];if(!e.k)continue;let y=hi.has(e.u)?e.u:hi.has(e.v)?e.v:null;if(y===null)continue;let z=e.u===y?e.v:e.u;if(!ordinary.has(z))continue;let p=n+pc.get(z),key=y+":"+p;
  if(!ip.has(key)){ip.set(key,i);IE.push({u:y,v:p});incidences++;}
 }
 const IV=new Set([...hi,...PC.map((_,i)=>n+i)]),IA=adj(IV,IE);
 const oriented=(e,u)=>e.u===u?e.route:[...e.route].reverse();
 function testCycle(vs){
   const phys=[];let k=0;
   const append=p=>{if(!phys.length)phys.push(...p);else{ck(phys.at(-1)===p[0],"physical concatenation");phys.push(...p.slice(1));}};
   // Start at high label; every two incidence edges traverse one distinct component.
   const j=vs.findIndex(x=>hi.has(x));vs=[...vs.slice(j),...vs.slice(0,j)];
   for(let i=0;i<vs.length;i+=2){
    let y=vs[i],p=vs[i+1],z=vs[(i+2)%vs.length],e=QE[ip.get(y+":"+p)],f=QE[ip.get(z+":"+p)];
    let r=oriented(e,y),u=r.at(-1),w=f.u===z?f.v:f.u;
    append(r);k+=e.k;
    let cp=path(adj(PC[p-n],DE),u,w);ck(cp!==null,"ordinary connectivity");
    for(let j=0;j+1<cp.length;j++){let ed=DE.find(e=>(e.u===cp[j]&&e.v===cp[j+1])||(e.v===cp[j]&&e.u===cp[j+1]));append(oriented(ed,cp[j]));k+=ed.k;}
    append(oriented(f,w));k+=f.k;
   }
   ck(phys[0]===phys.at(-1)&&new Set(phys.slice(0,-1)).size===phys.length-1&&k>=vs.length,"actual simple physical lift");
   for(let i=0;i+1<phys.length;i++)ck(AU.get(phys[i]).some(([v])=>v===phys[i+1]),"literal physical edge");
   cycleLifts++;
 }
 for(const y of hi){function dfs(p){
   if(p.length>8)return;
   for(const [z] of IA.get(p.at(-1))){if(z===y){if(p.length>=4&&p[1]<p.at(-1))testCycle(p);continue;}if(!p.includes(z)&&(!hi.has(z)||z>y))dfs([...p,z]);}
  }dfs([y]);}
 cases++;
}
ck(cases===320&&slots>0&&partial>0&&bridgeSlots>0&&paths>0,"nonvacuous controls");
const receipt=JSON.stringify({cases,slots,partial,bridgeSlots,segments,paths,incidences,cycleLifts});
console.log(receipt);
