// Independent synthetic separator, common core, transit and threshold controls.
const result=(function(){
 let seed=584;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};const chk=(v,m)=>{if(!v)throw Error(m)};
 const stats={skeletons:0,components:0,ears:0,coreConnectivity:0,coreComponentsTouched:0,maxCoreComponentRatio:0,retainedComponents:0,contactPairs:0,pooledTransits:0,pooledMenus:0,rootCompletedConnectivity:0,rootCompletedCycles:0,prefixBoundChecks:0,duplicateOpenings:0,foldedPowerOpenings:0,syntheticPriceMatrices:0,signedThresholdTests:0};
 function graph(n){return Array.from({length:n},()=>new Set())} function edge(g,a,b){g[a].add(b);g[b].add(a)}
 function paths(g,a,b,allowed,limit=300000){
   let p=[a],seen=new Set([a]),out=[],calls=0;
   function f(v){if(++calls>limit)throw Error("path cap");if(v===b){out.push(p.slice());return}for(let u of g[v])if(allowed.has(u)&&!seen.has(u)){seen.add(u);p.push(u);f(u);p.pop();seen.delete(u)}}
   f(a);return out;
 }
 function bfs(g,source,targets,allowed,ban=new Set()){
   if(ban.has(source)||!allowed.has(source))return null;
   let q=[source],prev=new Map([[source,-1]]);
   for(let i=0;i<q.length;i++){let v=q[i];if(targets.has(v)){let p=[];for(let u=v;u!==-1;u=prev.get(u))p.push(u);return p.reverse()}
     for(let w of g[v])if(allowed.has(w)&&!ban.has(w)&&!prev.has(w)){prev.set(w,v);q.push(w)}
   }return null;
 }
 function components(g,allowed){
   let list=[],seen=new Set();
   for(let s of allowed)if(!seen.has(s)){let q=[s];seen.add(s);for(let i=0;i<q.length;i++)for(let w of g[q[i]])if(allowed.has(w)&&!seen.has(w)){seen.add(w);q.push(w)}list.push(q)}
   return list;
 }
 function twoConn(g,V){if(V.size<3)return false;for(let v of V){let U=new Set(V);U.delete(v);if(components(g,U).length!==1)return false}return true}
 function fan(g,v,C){
   // Enumerate first-hit paths to core; find two with disjoint open interiors by BFS.
   let seen=new Set([v]),path=[v],result=null;
   function dfs(u){
      if(result)return;
      if(C.has(u)){
         let ban=new Set(path.slice(1));let q=bfs(g,v,C,new Set(g.map((_,j)=>j)),ban);
         if(q&&q[q.length-1]!==u){result=[path.slice(),q];}
         return;
      }
      for(let w of g[u])if(!seen.has(w)){seen.add(w);path.push(w);dfs(w);path.pop();seen.delete(w);if(result)return;}
   }
   dfs(v);return result;
 }
 function disjointPair(g,x,z,p,q,V){
   for(let [a,b] of [[p,q],[q,p]]){
      // Allow trivial overlaps; ensure first path avoids other source and target.
      if(x===a){let r=bfs(g,z,new Set([b]),V,new Set([x]));if(r)return [[x],r];continue}
      if(z===b){let r=bfs(g,x,new Set([a]),V,new Set([z]));if(r)return [r,[z]];continue}
      if(x===b||z===a)continue;
      let allow=new Set(V);allow.delete(z);allow.delete(b);
      for(let path of paths(g,x,a,allow,50000)){
         let r=bfs(g,z,new Set([b]),V,new Set(path));if(r)return [path,r];
      }
   }
   return null;
 }
 for(let trial=0;trial<240;trial++){
   // B is an ear-grown graph; adding the universal receiver y produces a 3-connected R.
   let n0=4+rand(3),g=graph(n0);for(let i=0;i<n0;i++)edge(g,i,(i+1)%n0);let x=0,z=2,K=new Set();
   let nK=2+rand(4);
   for(let j=0;j<nK;j++){
      let n=g.length,a=rand(n),b=rand(n-1);if(b>=a)b++;
      let v=g.length;g.push(new Set());edge(g,a,v);
      let u=v;if(rand(2)===0){u=g.length;g.push(new Set());edge(g,v,u);}
      edge(g,u,b);K.add(v);
   }
   const keys=[...K];
   for(let j=0;j<2+rand(5);j++){
     let i=rand(keys.length),k=rand(keys.length-1);if(k>=i)k++;let v=g.length;g.push(new Set());edge(g,keys[i],v);edge(g,v,keys[k]);if(keys.length>2&&rand(3)===0){let r=rand(keys.length);edge(g,v,keys[r]);}if(rand(4)===0){let u=g.length;g.push(new Set());edge(g,v,u);edge(g,u,keys[i]);}
   }
   let all=new Set(g.map((_,i)=>i));chk(twoConn(g,all),"synthetic B not 2conn");stats.skeletons++;
   let comps=components(g,new Set([...all].filter(v=>!K.has(v))));stats.components+=comps.length;
   let C=new Set(Array.from({length:n0},(_,i)=>i));
   while([...K].some(v=>!C.has(v))){
      let v=[...K].find(w=>!C.has(w)),f=fan(g,v,C);chk(f!==null,"fan not found");let [a,b]=f;
      for(let u of [...a,...b])C.add(u);stats.ears++;chk(twoConn(g,C),"core not 2conn");stats.coreConnectivity++;
   }
   let touched=comps.filter(D=>D.some(v=>C.has(v)));
   chk(touched.length<=2*K.size+1,"core component bound");stats.coreComponentsTouched+=touched.length;stats.maxCoreComponentRatio=Math.max(stats.maxCoreComponentRatio,touched.length/(2*K.size+1));
   let keep=comps.filter(D=>D.every(v=>!C.has(v)));stats.retainedComponents+=keep.length;
   // Enumerate actual proper transits in retained components; extensions have the same fixed core approach.
   let full=paths(g,x,z,all).map(p=>p.length-1),width=Math.max(...full)-Math.min(...full),pmax=0;
   let pooled=new Map();
   for(let i=0;i<keys.length;i++)for(let j=i+1;j<keys.length;j++){
     let p=keys[i],q=keys[j],f=disjointPair(g,x,z,p,q,C);chk(f!==null,"core disjoint approaches");stats.contactPairs++;
     let shift=f[0].length+f[1].length-2,lens=[];
     for(let D of keep){
       let U=new Set(D.concat(p,q));for(let path of paths(g,p,q,U)){
          if(path.length<3)continue;let price=path.length-1;
          chk(full.includes(shift+price),"extension missing");lens.push(price);stats.pooledTransits++;
       }
     }
     if(lens.length){chk(Math.max(...lens)-Math.min(...lens)<=width,"pooled width");pmax=Math.max(pmax,...lens);pooled.set(p+","+q,lens);stats.pooledMenus++;}
   }
   for(let D of keep){
      let roots=keys.filter(k=>D.some(v=>g[v].has(k))),U=new Set(D.concat(roots));chk(roots.length>=2,"missing roots");
      // root-complete, with clique edge as a purely connectivity/length bound.
      let H=graph(g.length);for(let v of U)for(let w of g[v])if(U.has(w)&&!(K.has(v)&&K.has(w)))edge(H,v,w);
      for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++)edge(H,roots[i],roots[j]);
      chk(twoConn(H,U),"root completion");stats.rootCompletedConnectivity++;
      let limit=K.size*pmax,cycles=0;
      for(let a of U){
       const seen=new Set([a]);
       function cyc(v,len){for(let w of H[v])if(w===a&&len>=2){chk(len+1<=limit,"circumference bound");cycles++}
         else if(w>a&&!seen.has(w)){seen.add(w);cyc(w,len+1);seen.delete(w)}}
       cyc(a,0);
      }
      stats.rootCompletedCycles+=cycles;
      for(let p of roots)for(let v of D){
        for(let path of paths(H,p,v,U)){chk(path.length-1<=limit**2,"prefix cap");stats.prefixBoundChecks++}
      }
      // Fold contacts K_D and y to one label. y is universal to all original D vertices.
      const F=graph(D.length+1),hub=D.length,index=new Map(D.map((v,i)=>[v,i]));
      for(let i=0;i<D.length;i++){
       let v=D[i],contacts=roots.filter(k=>g[v].has(k));contacts.push(-1); // real receiver y
       if(contacts.length>=2){chk(contacts[0]!==contacts[1],"not distinct");stats.duplicateOpenings++;}
       edge(F,i,hub);for(let w of g[v])if(index.has(w))edge(F,i,index.get(w));
      }
      // Actual all D interior vertices have full stars in the pre-fold component including y.
   }
 }
 for(let t=0;t<10000;t++){
    let k=2+rand(12),W=rand(1000),Q=2**(2+rand(15));
    let used=new Set(),counts=new Map(),nonY=0;
    // A synthetic 2-degenerate projection at each dyadic power, and at most one high power per unordered pair.
    let highPairs=new Set(),edges=[];
    for(let d=2;d<=Q;d*=2){
       for(let j=1;j<k;j++){
          let a=rand(j);
          for(let v of new Set([a,rand(j)])){
             let key=v+","+j,powerKey=key+","+d;
             if(used.has(powerKey)||d>W&&highPairs.has(key))continue;
             used.add(powerKey);if(d>W)highPairs.add(key);
             nonY++;edges.push([v,j,d]);counts.set(d,(counts.get(d)||0)+1);
          }
       }
    }
    for(let n of counts.values())chk(n<=2*k-3,"projection count");
    chk(nonY<=k*(k-1)/2+(2*k-3)*Math.max(0,W>=2?Math.floor(Math.log2(W)):0),"non-y count");stats.syntheticPriceMatrices++;
    let c=.1+rand(100)/100,C=1+rand(100),L0=1+rand(100000),D=Math.max(2*L0,8*L0/c,128)+rand(1000000),epsilon=Math.min(1,c/(8*C)),G=epsilon*D/Math.log(2*D);
    let excess=c*(D-L0)-C*G*Math.log(2*Math.max(G,1))-L0;
    chk(excess>=0,"signed threshold");stats.signedThresholdTests++;
 }
 stats.foldHosts=0;stats.foldCycles=0;stats.foldOldCycles=0;stats.foldNovelDyadic=0;stats.foldNondyadic=0;
for(let trial=0;trial<200;trial++){
 let k=3+rand(4),m=3+rand(4),real=graph(k+m);for(let i=0;i<m;i++)edge(real,k+i,k+(i+1)%m);
 // Contact slots have private length-two or length-three leads, so no duplicates at the fold.
 for(let a=0;a<k;a++){let prev=a,len=2+rand(2);for(let j=1;j<len;j++){let v=real.length;real.push(new Set());edge(real,prev,v);prev=v;}edge(real,prev,k+rand(m))}
 const folded=graph(real.length-k+1),owner=new Map();let hub=0;
 for(let a=0;a<real.length;a++)for(let b of real[a])if(a<b){
   let u=a<k?hub:a-k+1,v=b<k?hub:b-k+1;
   chk(u!==v&&!folded[u].has(v),"unexpected fold duplicate");edge(folded,u,v);
   if(u===hub)owner.set(v,a);if(v===hub)owner.set(u,b);
 }
 let seen=new Set([hub]),p=[hub];
 function f(v){for(let u of folded[v]){
    if(u===hub&&p.length>=3){stats.foldCycles++;let a=owner.get(p[1]),b=owner.get(v);let expanded=[a,...p.slice(1).map(z=>z+k-1),b];
    for(let j=1;j<expanded.length;j++)chk(real[expanded[j-1]].has(expanded[j]),"unliftable cycle");
    if(a===b)stats.foldOldCycles++;else if((p.length&(p.length-1))===0)stats.foldNovelDyadic++;else stats.foldNondyadic++;
    }else if(!seen.has(u)){seen.add(u);p.push(u);f(u);p.pop();seen.delete(u);}
 }}
 f(hub);stats.foldHosts++;
}
stats.blockerHosts=0;stats.blockerTests=0;stats.blockerRecursionNodes=0;stats.blockerDepthChecks=0;stats.heavyGateCounts=0;stats.levelCapacityChecks=0;
for(let trial=0;trial<260;trial++){
 let pairs=1+rand(4),t=2*pairs,G=graph(t),K=new Set(Array.from({length:t},(_,i)=>i));
 // Root ring, a private gate for each root, gate ring, and nested heavy ladders joining disjoint gate pairs.
 for(let i=0;i<t;i++)if(i!==((i+1)%t))edge(G,i,(i+1)%t);
 let gates=[];for(let i=0;i<t;i++){let z=G.length;G.push(new Set());edge(G,i,z);gates.push(z)}
 for(let i=0;i<t;i++)edge(G,gates[i],gates[(i+1)%t]);
 let heavy=new Set();for(let g of gates)if(rand(2)===0)heavy.add(g);
 for(let j=0;j<pairs;j++){
   let a=gates[2*j],b=gates[2*j+1],depth=1+rand(8);
   for(let lev=0;lev<depth;lev++){let u=G.length;G.push(new Set());let v=G.length;G.push(new Set());edge(G,a,u);edge(G,b,v);edge(G,u,v);a=u;b=v;if(rand(3)!==0)heavy.add(u);if(rand(3)!==0)heavy.add(v);}
 }
 if(!heavy.size)heavy.add(gates[0]);
 let originalD=new Set(G.map((_,i)=>i).filter(i=>!K.has(i))),full=new Set(G.map((_,i)=>i));chk(twoConn(G,full),"ladder B not 2conn");
 let levelCapacity=[],seenHeavy=new Set(),maxDepth=-1,deepest=null;
 function rec(D,roots,depth){
   let marks=[...D].filter(u=>heavy.has(u));if(!marks.length)return;
   stats.blockerRecursionNodes++;levelCapacity[depth]=(levelCapacity[depth]||0)+roots.size;
   if(depth>maxDepth){maxDepth=depth;deepest=marks[0]}
   let blockers=new Set();
   for(let p of roots){
      let U=new Set(D);U.add(p);let blocker=null;
      for(let s of D){
         let targets=new Set(marks.filter(v=>v!==s));
         if(!bfs(G,p,targets,U,new Set([s]))){blocker=s;break}
      }
      chk(blocker!==null,"no single blocker");blockers.add(blocker);stats.blockerTests++;
   }
   for(let s of blockers)if(heavy.has(s)){chk(!seenHeavy.has(s),"double heavy");seenHeavy.add(s);}
   let next=components(G,new Set([...D].filter(v=>!blockers.has(v)))),childRoots=new Set();
   for(let C of next)if(C.some(v=>heavy.has(v))){
      chk([...roots].every(p=>!C.some(v=>G[v].has(p))),"heavy child hits old root");
      let contacts=new Set([...blockers].filter(s=>C.some(v=>G[v].has(s))));
      chk(contacts.size>=2,"insufficient child contacts");
      for(let s of contacts){chk(!childRoots.has(s),"two heavy child components share root");childRoots.add(s)}
      rec(new Set(C),contacts,depth+1);
   }
 }
 rec(originalD,K,0);
 chk(seenHeavy.size===heavy.size,"unaccounted heavy gate");
 for(let c of levelCapacity){chk(c<=t,"contact budget");stats.levelCapacityChecks++}
 let f=fan(G,deepest,K);chk(f!==null,"deep fan");
 let num=f[0].length+f[1].length-2;
 chk(num>=2*(maxDepth+1),"depth transit bound");stats.blockerDepthChecks++;
 chk(heavy.size<=t*Math.floor(num/2),"heavy gate bound");stats.heavyGateCounts+=heavy.size;stats.blockerHosts++;
}
return stats;
})();
console.log(JSON.stringify(result,null,2));
