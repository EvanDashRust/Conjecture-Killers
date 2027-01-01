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
let fixtures=0,activeCriterion=0,bondEdges=0,bonds=0,stripActive=0,stripSeparators=0,nested=0,negParity=0,aligned=0,mixedClasses=0;
for(let trial=0;trial<150;trial++){
 let D=15+rng(18),layers=[[0]],n=1,es=[],seen=new Set();
 function e(u,v){if(u===v)return;let k=Math.min(u,v)+','+Math.max(u,v);if(!seen.has(k)){seen.add(k);es.push([u,v]);}}
 for(let d=1;d<=D;d++){let w=2+rng(4),a=[];for(let i=0;i<w;i++)a.push(n++);layers.push(a);
  for(let u of a){let prev=layers[d-1];e(u,prev[rng(prev.length)]);if(rng(3)===0)e(u,prev[rng(prev.length)]);}
  if(rng(2)===0)for(let i=1;i<a.length;i++)e(a[i-1],a[i]);
 }
 let g=adj(n,es),{d,p}=reach(g,0),z=layers[D][0],P=[];for(let u=z;u>=0;u=p[u])P.push(u);P.reverse();ck(P.length===D+1,'assigned depth');
 let cuts=[];for(let a=2;a<D-1;a+=3+rng(3))cuts.push(a);
 let deleted=new Set(es.map(([u,v],i)=>cuts.includes(Math.min(d[u],d[v]))&&d[u]!==d[v]?i:-1).filter(i=>i>=0));
 let s=setup(g,es,deleted),{lab,cs,terms,Q,T,C,forest,byComp}=s;
 // Exact activity criterion: exterior equivalence classes span the tree split iff active.
 for(let j=0;j<cs.length;j++){
  let forbidden=new Set(byComp[j]),ts=[...terms[j]],labels=new Map(),cls=0;
  for(let u of ts)if(!labels.has(u)){let {d}=reach(C,u,()=>true,i=>!forbidden.has(i));for(let v of ts)if(d[v]>=0)labels.set(v,cls);cls++;}
  for(let f of byComp[j]){
   let [u,v]=forest[f],left=reach(T,u,()=>true,i=>i!==f).d;
   let a=new Set(ts.filter(x=>left[x]>=0).map(x=>labels.get(x))),b=new Set(ts.filter(x=>left[x]<0).map(x=>labels.get(x)));
   let cross=[...a].some(x=>b.has(x)),active=reach(C,u,()=>true,i=>i!==f).d[v]>=0;
   ck(cross===active,'terminal exterior class criterion');activeCriterion++;
  }
 }
 let prior=null;
 for(let i=1;i<cuts.length;i++){
  let a=cuts[i-1],b=cuts[i],x=lab[P[a+1]],lo=lab[P[a]],hi=lab[P[b+1]];ck(lab[P[b]]===x,'whole geodesic strip');
  let connected=reach(Q,lo,v=>v!==x).d[hi]>=0;
  if(connected){
   let {p:pt,d:dt}=reach(T,P[a+1]);ck(dt[P[b]]>=b-a-1,'intrinsic through length');
   for(let u=P[b];u!==P[a+1];u=pt[u]){
    let f=forest.findIndex(([v,w])=>(v===u&&w===pt[u])||(w===u&&v===pt[u]));
    ck(f>=0&&reach(C,u,()=>true,j=>j!==f).d[pt[u]]>=0,'through tree edge active');
   }stripActive++;
  }else{
   let R=reach(g,0,v=>lab[v]!==x).d;ck(R[z]<0,'physical separator');
   let contacts=new Set();for(let u=0;u<n;u++)if(R[u]>=0)for(let [v]of g[u])if(R[v]<0)contacts.add(v);
   ck([...contacts].every(v=>lab[v]===x&&terms[x].has(v)),'true small boundary of separator');
   if(prior){ck(prior.every((d,u)=>d<0||R[u]>=0)&&R.some((d,u)=>d>=0&&prior[u]<0),'strict nesting');nested++;}
   prior=R;stripSeparators++;
  }
 }

 // Stronger dichotomy: every off-component attachment group either
 // spans the band, with an active real tree path, or is face-pure.
 for(let i=1;i<cuts.length;i++){
  let a=cuts[i-1],b=cuts[i],span=false;
  for(let x=0;x<cs.length;x++){
   if(!cs[x].every(u=>d[u]>=a+1&&d[u]<=b))continue;
   let groups=new Map();
   for(let k of deleted){let [u,v]=es[k];if(lab[v]===x)[u,v]=[v,u];if(lab[u]!==x)continue;
    let dd=reach(Q,lab[v],y=>y!==x).d;
    let gk=dd.findIndex(z=>z>=0);if(!groups.has(gk))groups.set(gk,{low:[],high:[]});
    let s1=groups.get(gk);if(d[u]===a+1)s1.low.push(u);if(d[u]===b)s1.high.push(u);
   }
   for(let group of groups.values())if(group.low.length&&group.high.length){
    let u=group.low[0],v=group.high[0],{p,d:dt}=reach(T,u);ck(dt[v]>=b-a-1,'mixed exterior class span');
    while(v!==u){let f=forest.findIndex(([x,y])=>(x===v&&y===p[v])||(y===v&&x===p[v]));ck(f>=0&&reach(C,v,()=>true,j=>j!==f).d[p[v]]>=0,'mixed class active tree edges');v=p[v];}
    span=true;mixedClasses++;
   }
  }
  if(!span){let x=lab[P[a+1]],rr=reach(g,0,u=>lab[u]!==x).d,ff=reach(g,z,u=>lab[u]!==x).d;
   ck(rr[z]<0,'inactive strip true separation');
   for(let u of cs[x]){if(g[u].some(([v])=>rr[v]>=0))ck(d[u]===a+1,'root contacts all inner face');if(g[u].some(([v])=>ff[v]>=0))ck(d[u]===b,'far contacts all outer face');}
   aligned++;
  }
 }
 // Choose an actual connected component outside one ball; its complement is connected.
 let r=2+rng(D-3),first=layers[r+1][0],out=reach(g,first,u=>d[u]>r).d,shore=new Set(out.map((x,i)=>x>=0?i:-1).filter(i=>i>=0));
 let cut=new Set(es.map(([u,v],i)=>shore.has(u)!==shore.has(v)?i:-1).filter(i=>i>=0));
 let z2=setup(g,es,cut);ck(z2.cs.length===2,'bond connected sides');
 for(let [i,[u,v]]of z2.forest.entries()){ck(reach(z2.C,u,()=>true,j=>j!==i).d[v]>=0,'every bond tree edge active');bondEdges++;}bonds++;
 fixtures++;
}
// Explicit dual-lane bands: the quotient has a circuit through both cuts,
// unlike the common single-through-component controls.
let dualLane=0;
for(let trial=0;trial<40;trial++){
 let D=14+rng(30),es=[],L=[0],R=[0],n=1;for(let d=1;d<D;d++){L.push(n++);R.push(n++);}
 L.push(n);R.push(n++);
 for(let i=1;i<=D;i++){es.push([L[i-1],L[i]],[R[i-1],R[i]]);}
 let g=adj(n,es),d=reach(g,0).d,cuts=[];for(let a=2;a<D-1;a+=3+rng(3))cuts.push(a);
 let deleted=new Set(es.map(([u,v],i)=>cuts.includes(Math.min(d[u],d[v]))?i:-1).filter(i=>i>=0));
 let {lab,Q,T,C,forest}=setup(g,es,deleted);
 for(let j=1;j<cuts.length;j++){let a=cuts[j-1],b=cuts[j],x=lab[L[a+1]],lo=lab[L[a]],hi=lab[L[b+1]];
  ck(reach(Q,lo,u=>u!==x).d[hi]>=0,'dual-lane exterior circuit');
  let {p,d:dt}=reach(T,L[a+1]);ck(dt[L[b]]===b-a-1,'dual-lane intrinsic length');
  for(let u=L[b];u!==L[a+1];u=p[u]){let f=forest.findIndex(([v,w])=>(u===v&&p[u]===w)||(u===w&&p[u]===v));ck(reach(C,u,()=>true,e=>e!==f).d[p[u]]>=0,'dual-lane active');}
  dualLane++;
 }
}
// Arithmetic parity identity with individually negative as well as positive
// signed edge weights. This tests the averaging interface, not cycle hypotheses.
for(let trial=0;trial<120;trial++){
 let n=4+rng(4),es=[];for(let i=0;i<n;i++)es.push([i,(i+1)%n]);for(let j=0;j<4;j++){let u=rng(n),v=rng(n);if(u!==v)es.push([u,v]);}
 let w=es.map(()=>rng(21)-10),count=0,tot=0,inc=Array(es.length).fill(0);
 for(let mask=0;mask<(1<<es.length);mask++){let p=Array(n).fill(0),sum=0;for(let j=0;j<es.length;j++)if(mask>>j&1){let[u,v]=es[j];p[u]^=1;p[v]^=1;sum+=w[j];}if(p.some(Boolean))continue;count++;tot+=sum;for(let j=0;j<es.length;j++)if(mask>>j&1)inc[j]++;}
 ck(inc.every(v=>v*2===count)&&2*tot===count*w.reduce((a,b)=>a+b,0),'signed parity averaging');negParity++;
}
console.log(JSON.stringify({fixtures,activeCriterion,bonds,bondEdges,stripActive,stripSeparators,nested,dualLane,negParity,aligned,mixedClasses}));
