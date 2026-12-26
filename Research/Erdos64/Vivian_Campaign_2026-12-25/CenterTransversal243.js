// Pass 243: occurrence-level center conflict and exact physical lifting checks.
// Run: node pass243_center_transversal.js
const assert=(x,m="assertion")=>{if(!x)throw Error(m)};
const mod=(x,n)=>(x%n+n)%n;
function words(N,rounds){
  const out=[];
  for(const [step,parts,ring] of rounds){
    let i=0;for(const len of parts){out.push({ring,w:Array.from({length:len},(_,j)=>mod(step*(i+j),N))});i+=len;}
    assert(i===N);
  }
  return out;
}
function build(W){
  const sites=[],occ=[],comps=[],byLabel=new Map();
  for(const {ring,w} of W){
    const C={ring,P:[]}, count=ring?w.length:w.length-2;
    for(let i=0;i<count;i++){
      const U={id:sites.length,comp:comps.length,i,occ:[],nb:[]};sites.push(U);C.P.push(U);
      const labels=ring?[w[i]]:i===0?w.slice(0,2):i===count-1?w.slice(-2):[w[i+1]];
      for(const x of labels){const a={id:occ.length,x,site:U,corner:-1};occ.push(a);U.occ.push(a);
        if(!byLabel.has(x))byLabel.set(x,[]);byLabel.get(x).push(a);}
    }
    for(let i=0;i<count;i++){if(i>0||ring)C.P[i].nb.push(C.P[mod(i-1,count)]);if(i+1<count||ring)C.P[i].nb.push(C.P[mod(i+1,count)]);}
    comps.push(C);
  }
  const G=Array.from({length:sites.length+occ.length},()=>new Set());
  function add(u,v){assert(u!==v&&!G[u].has(v),"physical not simple");G[u].add(v);G[v].add(u);}
  for(const U of sites)for(const V of U.nb)if(U.id<V.id)add(U.id,V.id);
  for(const [x,A] of byLabel){assert(A.length===3,"label incidence");
    for(const a of A){a.corner=sites.length+a.id;add(a.site.id,a.corner);}
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)add(A[i].corner,A[j].corner);}
  assert(G.every(a=>a.size===3),"physical not cubic");
  const blocked=new Set(occ.filter(a=>a.site.occ.length===2).map(a=>a.x));
  const Cs=comps.map((C,ci)=>{
    if(C.P.length%2===0)return [];
    const L=C.P.length,A=[];
    for(let i=0;i<L;i++){
      if(!C.ring&&(i<2||i>L-3||i%2))continue;
      const U=C.P[i],a=C.P[mod(i-1,L)].occ[0],b=C.P[mod(i+1,L)].occ[0];
      if(a.x===b.x||blocked.has(a.x)||blocked.has(b.x))continue;
      A.push({ci,i,ends:[a,b],idx:-1,conf:new Set()});
    }return A;
  });
  const all=Cs.flat(),endMap=new Map();
  for(let i=0;i<all.length;i++){const u=all[i];u.idx=i;for(const a of u.ends){if(!endMap.has(a.id))endMap.set(a.id,[]);endMap.get(a.id).push(u);}}
  function link(u,v){if(u.ci===v.ci)return;u.conf.add(v.idx);v.conf.add(u.idx)}
  for(const u of all)for(const a of u.ends){
    for(const az of byLabel.get(a.x))if(az!==a){
      for(const v of endMap.get(az.id)||[])link(u,v);
      for(const Y of az.site.nb)if(Y.occ.length===1){
        const y=Y.occ[0];
        for(const b of byLabel.get(y.x))if(b!==y)for(const v of endMap.get(b.id)||[])link(u,v);
      }
    }
  }
  assert(all.every(u=>u.conf.size<=40),"degree bound");
  // Independent direct definition, not relying on construction of above conflict set.
  const areConflict=(u,v)=>{
    for(const a of u.ends)for(const b of v.ends){
      if(a.x===b.x)return true;
      for(const az of byLabel.get(a.x))if(az!==a)
        for(const bz of byLabel.get(b.x))if(bz!==b&&az.site.occ.length===1&&bz.site.occ.length===1&&az.site.nb.includes(bz.site))return true;
    }return false;
  };
  let pairs=0;for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++)if(all[i].ci!==all[j].ci){
    assert(all[i].conf.has(j)===areConflict(all[i],all[j]),"conflict mismatch");pairs++;
  }
  return {comps,sites,occ,byLabel,G,Cs,all,pairs,blocked};
}
function cycleScan(G,targets,callback){
  const n=G.length,cap=Math.max(...targets),wanted=new Set(targets);let count=0;
  for(let s=0;s<n;s++){
    const P=[s], used=new Uint8Array(n);used[s]=1;
    function dfs(u){
      if(wanted.has(P.length)&&G[u].has(s)&&P[1]<u){count++;callback(P);}
      if(P.length===cap)return;
      for(const v of G[u])if(v>s&&!used[v]){used[v]=1;P.push(v);dfs(v);P.pop();used[v]=0;}
    }dfs(s);
  }return count;
}
function pick(B,shorts=[]){
  // A short-circle selection is pre-fixed (the test uses disjoint recorded pairs).
  const chosen=shorts.slice(),fixed=new Set(chosen.map(u=>u.ci));
  const remain=B.Cs.filter((A,i)=>B.comps[i].P.length%2&&!fixed.has(i));
  const order=remain.map(A=>A.filter(u=>!chosen.some(v=>v.conf.has(u.idx)))).sort((a,b)=>a.length-b.length);
  assert(order.every(A=>A.length>=80),"Haxell threshold not reached");
  function rec(i){if(i===order.length)return true;for(const u of order[i])if(!chosen.some(v=>v.conf.has(u.idx))){chosen.push(u);if(rec(i+1))return true;chosen.pop();}return false;}
  assert(rec(0),"transversal not found");return {chosen,minRemaining:Math.min(...order.map(A=>A.length))};
}
function donor(B,chosen){
  const M=new Map(chosen.map(u=>[u.ci,u])), N=B.byLabel.size, K=Array.from({length:N},()=>new Set()), E=new Map();
  const key=(u,v)=>u<v?u+","+v:v+","+u;
  function add(a,b,short=false){assert(a.x!==b.x&&!K[a.x].has(b.x),"donor not simple");K[a.x].add(b.x);K[b.x].add(a.x);E.set(key(a.x,b.x),{a,b,short});}
  function pair(A){assert(A.length%2===0);for(let j=0;j<A.length;j+=2)add(A[j].occ[0],A[j+1].occ[0]);}
  for(let ci=0;ci<B.comps.length;ci++){
    const C=B.comps[ci],P=C.P,L=P.length,u=M.get(ci);
    if(!C.ring){add(P[0].occ[0],P[0].occ[1],true);add(P[L-1].occ[0],P[L-1].occ[1],true);}
    if(!u){pair(C.ring?P:P.slice(1,-1));continue;}
    const i=u.i;add(P[mod(i-1,L)].occ[0],P[i].occ[0]);add(P[i].occ[0],P[mod(i+1,L)].occ[0]);
    if(C.ring)pair(Array.from({length:L-3},(_,j)=>P[mod(i+2+j,L)]));
    else {pair(P.slice(1,i-1));pair(P.slice(i+2,-1));}
  }
  assert(K.every(a=>a.size>=3),"donor degree");
  const endpoint=(e,x)=>e.a.x===x?e.a:e.b;
  function lift(Q){
    const h=Q.length,turns=[],edges=[];let b=0,a0=0;
    for(let i=0;i<h;i++){
      const x=Q[i],p=Q[mod(i-1,h)],q=Q[mod(i+1,h)],left=E.get(key(p,x)),right=E.get(key(x,q)),A=endpoint(left,x),Z=endpoint(right,x);
      turns.push([A,Z]);edges.push(right);b+=A===Z;if(right.short)a0++;
    }
    assert(a0+4*b<=h||4*b<=h&&a0===0,"bad turn budget");
    let extra=3*b+a0, P=[];
    function put(x){if(P[P.length-1]!==x)P.push(x)}
    for(const [A,Z] of turns){
      put(A.site.id);if(A===Z)continue;put(A.corner);
      if(extra){put(B.byLabel.get(A.x).find(a=>a!==A&&a!==Z).corner);extra--;}
      put(Z.corner);put(Z.site.id);
    }
    if(P[0]===P[P.length-1])P.pop();
    assert(extra===0&&P.length===4*h&&new Set(P).size===P.length,"not simple exact lift");
    assert(P.every((x,i)=>B.G[x].has(P[mod(i+1,P.length)])),"nonedge lift");
    return [h,b,a0];
  }
  return {K,E,lift};
}
function test(name,W,short=false){
  const B=build(W);
  const small=cycleScan(B.G,[4,8],()=>{throw Error("physical short dyadic")});assert(small===0);
  const S=short?B.Cs.filter((A,i)=>B.comps[i].P.length<119&&B.comps[i].P.length%2).map(A=>A[0]):[];
  assert(S.length<=4);
  if(S.length){const ends=S.flatMap(u=>u.ends.map(a=>a.x));assert(new Set(ends).size===ends.length,"short endpoints overlap");}
  const {chosen,minRemaining}=pick(B,S),D=donor(B,chosen),counts={};
  cycleScan(D.K,[4,8],P=>{let k=D.lift(P).join(",");counts[k]=(counts[k]||0)+1});
  const targeted={};
  for(const u of chosen){
    const x=B.comps[u.ci].P[u.i].occ[0].x,a=u.ends[0].x,z=u.ends[1].x,P=[x,a],seen=new Set(P);
    function visit(v){
      if(P.length===16){if(v===z){const k=D.lift(P).join(",");targeted[k]=(targeted[k]||0)+1;}return;}
      if(v===z)return;
      for(const w of D.K[v])if(!seen.has(w)){seen.add(w);P.push(w);visit(w);P.pop();seen.delete(w);}
    }visit(a);
  }
  return {name,physical:B.G.length,logical:D.K.length,components:B.comps.length,centers:chosen.length,shortCenters:S.length,blockedLabels:B.blocked.size,
          minRemaining,maxConflictDegree:Math.max(...B.all.map(u=>u.conf.size)),auditPairs:B.pairs,cyclesLifted:counts,centerTargeted16:targeted,
          chosen:chosen.map(u=>[u.ci,u.i])};
}
const tests=[
  ["three odd rings",words(119,[[1,[119],true],[2,[119],true],[3,[119],true]])],
  ["fifteen odd rings",words(605,[[1,Array(5).fill(121),true],[7,Array(5).fill(121),true],[13,Array(5).fill(121),true]])],
  ["nine odd paths",words(1011,[[1,Array(3).fill(337),false],[5,Array(3).fill(337),false],[11,Array(3).fill(337),false]])],
  ["four short odd rings and seven long ones",words(1083,[[1,[5,7,9,11,1051],true],[5,Array(3).fill(361),true],[11,Array(3).fill(361),true]]),true]
];
const out=tests.map(([n,w,s])=>test(n,w,s));console.log(JSON.stringify(out,null,2));
