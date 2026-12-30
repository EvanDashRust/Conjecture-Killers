// Synthetic graph and path-menu controls; no counterexample claim.
const result=(function(){
 let state=582;const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)%n};
 const chk=(v,m)=>{if(!v)throw Error(m)};
 const stats={graphs:0,triples:0,tight:0,zeroWidthPairPairs:0,tightNonzeroDistances:0,sourceStars:0,narrowWalks:0,expansions:0,expandedPairMenus:0,slotWidthChecks:0,weightedCycleChecks:0,markerWidthChecks:0,degreeGuardMatrices:0,strongNeighborChecks:0};
 const powers=new Set(Array.from({length:30},(_,i)=>2**i));
 function graph(n){return Array.from({length:n},()=>new Set())}
 function edge(g,a,b){g[a].add(b);g[b].add(a)}
 function menu(g,a,b){
   let d=Infinity,p=-1,seen=new Set([a]),lens=new Set();
   function dfs(v,k){if(v===b){d=Math.min(d,k);p=Math.max(p,k);lens.add(k);return}for(let u of g[v])if(!seen.has(u)){seen.add(u);dfs(u,k+1);seen.delete(u)}}
   dfs(a,0);return {d,p,w:p-d,lens};
 }
 for(let t=0;t<650;t++){
   const n=4+rand(6),g=graph(n);
   for(let i=0;i<n;i++)edge(g,i,(i+1)%n);
   for(let j=0;j<rand(n+3);j++){let a=rand(n),b=rand(n);if(a!==b)edge(g,a,b)}
   const M=Array.from({length:n},()=>Array(n));
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)M[i][j]=M[j][i]=menu(g,i,j);
   stats.graphs++;
   for(let x=0;x<n;x++)for(let y=0;y<n;y++)for(let z=y+1;z<n;z++)if(x!==y&&x!==z){
     let w=M[x][y].w+M[x][z].w,d=M[y][z].d;
     chk(d<=w,"common-source width");stats.triples++;if(d===w){stats.tight++;if(w>0)stats.tightNonzeroDistances++}
     if(M[x][y].w===0||M[x][z].w===0)stats.zeroWidthPairPairs++;
   }
   let W=rand(n),H=1+rand(n),N=graph(n),labels=new Map();
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j].w<=W){
     let p=[...M[i][j].lens].find(v=>v>=H&&powers.has(v));if(p!==undefined){edge(N,i,j);labels.set(i*n+j,p);labels.set(j*n+i,p)}
   }
   if(H>3*W)for(let x=0;x<n;x++){let nei=[...N[x]];for(let i=0;i<nei.length;i++)for(let j=i+1;j<nei.length;j++){
      chk(M[nei[i]][nei[j]].d<=2*W,"cluster diameter");chk(labels.get(x*n+nei[i])===labels.get(x*n+nei[j]),"power drift");stats.sourceStars++;
   }}
   // Strong-neighbor inequality with arbitrary signed excess vectors satisfying all pair constraints.
   let ex=Array.from({length:n},()=>rand(n)-n); // may be negative
   for(let i=0;i<n;i++)if(rand(3)===0)ex[i]=rand(n);
   let valid=true;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(ex[i]+ex[j]>=M[i][j].d)valid=false;
   if(valid){stats.degreeGuardMatrices++;for(let i=0;i<n;i++){chk([...N[i]].filter(j=>ex[j]>=W).length<=1,"two strong narrow neighbors");stats.strongNeighborChecks++;}}
 }
 // Expanded wheel-minus-receiver tests, with actual marker path when retained.
 function connected(g,ban=-1){
   let first=g.findIndex((_,i)=>i!==ban),seen=new Set([first]),q=[first];
   for(let i=0;i<q.length;i++)for(let j of g[q[i]])if(j!==ban&&!seen.has(j)){seen.add(j);q.push(j)}
   return seen.size===g.length-(ban>=0);
 }
 for(let t=0;t<140;t++){
   let n=4+rand(4),R=graph(n);for(let i=1;i<n;i++){edge(R,0,i);edge(R,i,1+(i%(n-1)))}
   let hub=rand(n),keys=[];for(let i=0;i<n;i++)for(let j of R[i])if(i<j)keys.push([i,j]);let marker=keys[rand(keys.length)];
   let keep=Array.from({length:n},(_,i)=>i).filter(i=>i!==hub),map=new Map(keep.map((v,i)=>[v,i])),logical=graph(keep.length),G=graph(keep.length),slots=new Map();
   function path(a,b,len){let prev=a;for(let i=1;i<len;i++){let u=G.length;G.push(new Set());edge(G,prev,u);prev=u;}edge(G,prev,b)}
   for(let [a,b] of keys)if(a!==hub&&b!==hub){
      let u=map.get(a),v=map.get(b),isMarker=a===marker[0]&&b===marker[1];edge(logical,u,v);
      let lengths=rand(3)===0?[1]:[2+rand(3),3+rand(3)];
      if(isMarker)lengths=[2+rand(3),3+rand(3)];
      for(let d of lengths)path(u,v,d);
      slots.set(u*logical.length+v,{lengths,marker:isMarker,w:Math.max(...lengths)-Math.min(...lengths)});
      slots.set(v*logical.length+u,slots.get(u*logical.length+v));
   }
   for(let ban=0;ban<G.length;ban++)chk(connected(G,ban),"expansion not 2conn");stats.expansions++;
   const cyc=[];
   function cycles(a,v,seen,ws){for(let u of logical[v]){let w=slots.get(v*logical.length+u).w;if(u===a&&seen.size>=3){cyc.push(ws+w);continue}if(u>a&&!seen.has(u)){seen.add(u);cycles(a,u,seen,ws+w);seen.delete(u)}}}
   for(let i=0;i<logical.length;i++)cycles(i,i,new Set([i]),0);
   for(let a=0;a<logical.length;a++)for(let b=a+1;b<logical.length;b++){
     let actual=menu(G,a,b),seen=new Set([a]),lens=new Set();
     function rec(v,vals){if(v===b){for(let z of vals)lens.add(z);return}for(let u of logical[v])if(!seen.has(u)){seen.add(u);let next=new Set();for(let z of vals)for(let w of slots.get(v*logical.length+u).lengths)next.add(z+w);rec(u,next);seen.delete(u)}}
     rec(a,new Set([0]));chk(lens.size===actual.lens.size&&[...lens].every(v=>actual.lens.has(v)),"pair expansion");stats.expandedPairMenus++;
     for(let s of slots.values()){chk(s.w<=actual.w,"slot width");stats.slotWidthChecks++;if(s.marker)stats.markerWidthChecks++;}
     for(let w of cyc){chk(w<=2*actual.w,"cycle width");stats.weightedCycleChecks++;}
   }
 }
 stats.longCycles=0;stats.antipodalStars=0;stats.oddCycleChecks=0;stats.syntheticDenseComponents=0;
for(let P of [8,16,32,64,128])for(let W=1;W<=Math.floor(P/8);W++){
 const n=2*P-W,M=graph(n);
 for(let x=0;x<n;x++)for(let j=0;j<n;j++)if(x<j&&((j-x)===P||(j-x)===n-P))edge(M,x,j);
 const d=(a,b)=>Math.min(Math.abs(a-b),n-Math.abs(a-b));
 for(let x=0;x<n;x++){const nei=[...M[x]];if(nei.length===2){chk(d(nei[0],nei[1])<=2*W,"antipodal star");stats.antipodalStars++}}
 let visited=new Set();for(let x=0;x<n;x++)if(!visited.has(x)){let q=[x];visited.add(x);for(let i=0;i<q.length;i++)for(let u of M[q[i]])if(!visited.has(u)){visited.add(u);q.push(u)}
 if(q.length%2===1){chk(q.length*W>=P,"odd girth");stats.oddCycleChecks++}}
 stats.longCycles++;
}
for(let t=0;t<200;t++){
 let W=1+rand(30),P=2**(10+rand(5)),k=8+rand(20),m=1+rand(k-1),g=graph(k);
 for(let i=0;i<m;i++)for(let j=m;j<k;j++)edge(g,i,j);
 let d0=Math.min(m,k-m),delta=d0/k;if(P<=(6/delta+1)*W)continue;
 const coord=Array.from({length:k},(_,i)=>(i<m?0:P)+rand(W+1));
 for(let x=0;x<k;x++){for(let y of g[x])for(let z of g[x])chk(Math.abs(coord[y]-coord[z])<=2*W,"dense same-part cluster")}
 stats.syntheticDenseComponents++;
}
return stats;
})();
console.log(JSON.stringify(result,null,2));
