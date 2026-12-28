console.log(JSON.stringify(// Pass351: synthetic 3-connected skeletons, preserved cycles, cap/attachment cuts.
(function(){
let graphs=0,cycles=0,capTests=0,cutTests=0,flowTests=0,unmarkedStars=0,markedCharges=0,blockTests=0,bridgedHighRim=0,zeroPaths=0,seed=351;
const rng=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const assert=(c,m)=>{if(!c)throw Error(m);};
const bits=(n)=>Array.from({length:n},(_,i)=>i);
function reach(A,s,V){if(!V.has(s))return new Set();let q=[s],R=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(V.has(v)&&!R.has(v)){R.add(v);q.push(v);}return R;}
function connected(A,V){return !V.size||reach(A,V.values().next().value,V).size===V.size;}
function maxFlow(n,E,A,B,V){
 let s=2*n,t=s+1,size=t+1,C=Array.from({length:size},()=>Array(size).fill(0));
 for(let v of V){C[2*v][2*v+1]=1;if(A.has(v))C[s][2*v]=1;if(B.has(v))C[2*v+1][t]=1;}
 for(let [u,v] of E)if(V.has(u)&&V.has(v)){C[2*u+1][2*v]=n;C[2*v+1][2*u]=n;}
 let flow=0;while(true){let q=[s],p=Array(size).fill(-1);p[s]=s;for(let i=0;i<q.length;i++)for(let v=0;v<size;v++)if(C[q[i]][v]>0&&p[v]<0){p[v]=q[i];q.push(v);}if(p[t]<0)break;for(let v=t;v!==s;v=p[v]){C[p[v]][v]--;C[v][p[v]]++;}flow++;}
 return flow;
}
function cyclesOf(A){let cs=[];function dfs(p){let u=p.at(-1);for(let v of A[u]){if(v===p[0]&&p.length>=3){cs.push(p.slice());continue;}if(!p.includes(v)&&v>p[0])dfs([...p,v]);}}
 for(let i=0;i<A.length;i++)dfs([i]);return cs;}
function edge(u,v){return u<v?u*100+v:v*100+u;}
function run(A0,E0){
 let n=A0.length,V=new Set(bits(n));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let U=new Set(V);U.delete(i);U.delete(j);if(!connected(A0,U))return;}
 // Remove physical incoming marker for the cut/damage model.
 let [s,t]=E0[rng(E0.length)],E=E0.filter(([u,v])=>edge(u,v)!==edge(s,t)),A=bits(n).map(()=>[]);
 for(let [u,v] of E){A[u].push(v);A[v].push(u);}graphs++;
 let cs=cyclesOf(A).sort((a,b)=>b.length-a.length);
 if(!cs.length)return;
 for(let test=0;test<3;test++){
  let C=cs[test===0?0:rng(cs.length)],CV=new Set(C),CE=new Set(C.map((u,i)=>edge(u,C[(i+1)%C.length])));cycles++;
  for(let delta=3;delta<=Math.min(5,n-1);delta++){
   let H=new Set([...V].filter(v=>A[v].length>delta)),low=new Set([...V].filter(v=>!H.has(v)));
   let B=new Set([...low].filter(v=>A[v].some(x=>H.has(x)))),source=new Set(C.filter(v=>low.has(v)));
   for(let v of source)if(B.has(v))zeroPaths++;
   let zv=[...low],best=null;
   for(let mask=0;mask<2**zv.length;mask++){
    let Z=new Set(zv.filter((_,i)=>mask>>i&1));if(best&&Z.size>=best.size)continue;
    let U=new Set(zv.filter(v=>!Z.has(v)));let ok=true;
    for(let v of source)if(U.has(v)&&[...reach(A,v,U)].some(x=>B.has(x))){ok=false;break;}
    if(ok)best=Z;
   }
   assert(best,"no separator");let flow=maxFlow(n,E,source,B,low);assert(flow===best.size,"low separator maxflow");flowTests++;
   let kept=new Set(best),U=new Set([...low].filter(v=>!best.has(v)));
   for(let v of source)if(U.has(v))for(let x of reach(A,v,U))kept.add(x);
   for(let v of C)kept.add(v);let K=bits(n).map(()=>[]);
   for(let [u,v] of E)if(kept.has(u)&&kept.has(v)&&(!H.has(u)&&!H.has(v)||CE.has(edge(u,v)))){K[u].push(v);K[v].push(u);}
   let marks=new Set([...best,...C.filter(v=>H.has(v)),...([s,t].filter(v=>kept.has(v)))]);
   if(C.some(v=>H.has(v)))bridgedHighRim++;
   assert(marks.size<=best.size+C.filter(v=>H.has(v)).length+2,"mark count");markedCharges++;
   for(let v of kept){assert(K[v].length<=delta,"cap");if(!marks.has(v)){assert(K[v].length===A[v].length,"unmarked star lost");unmarkedStars++;}}
   for(let i=0;i<C.length;i++)assert(K[C[i]].includes(C[(i+1)%C.length]),"rim edge lost");
   cutTests++;
   // Count projection of marks onto the C-block using maximal 2-connected vertex set.
   // In a simple graph the block containing C is the union of all cycles sharing >=2 sites with it transitively.
   let block=new Set(C),kc=cyclesOf(K);while(true){let b=block.size;for(let cyc of kc)if(cyc.filter(v=>block.has(v)).length>=2)for(let v of cyc)block.add(v);if(block.size===b)break;}
   let drop=new Set([...kept].filter(v=>!block.has(v))),proj=new Set([...marks].filter(v=>block.has(v)));
   while(drop.size){let Q=reach(K,drop.values().next().value,drop);for(let v of Q)drop.delete(v);
    let T=new Set();for(let v of Q)for(let w of K[v])if(block.has(w))T.add(w);
    // Components wholly outside C's connected component need no projection.
    assert(T.size<=1,"block branch multi-attachment");
    if(T.size){assert([...Q].some(v=>marks.has(v)),"uncharged block branch");proj.add(T.values().next().value);}
   }
   assert(proj.size<=marks.size,"projection increases marks");blockTests++;
   // Greedy excess deletion preserving prescribed cycle.
   let F=E.slice(),deg=A.map(a=>a.length),X=deg.reduce((v,d)=>v+Math.max(0,d-delta),0),steps=0,M=new Set();
   while(deg.some(d=>d>delta)){let ix=F.findIndex(([u,v])=>(deg[u]>delta||deg[v]>delta)&&!CE.has(edge(u,v)));assert(ix>=0,"no deletion");let [u,v]=F[ix];F.splice(ix,1);deg[u]--;deg[v]--;M.add(u);M.add(v);steps++;}
   assert(steps<=X&&M.size<=H.size+X,"excess deletion bound");capTests++;
  }
 }
}
for(let n=4;n<=7;n++)for(let test=0;test<280;test++){let E=[],A=bits(n).map(()=>[]);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rng(10)<7){E.push([u,v]);A[u].push(v);A[v].push(u);}run(A,E);}
return {graphs,cycles,capTests,cutTests,flowTests,unmarkedStars,markedCharges,blockTests,bridgedHighRim,zeroPaths,status:"passed"};
})(),null,2));
