// Independent synthetic exact hierarchical charge and opened receiver-deletion tests.
const result=(function(){
 let seed=583;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};const assert=(v,m)=>{if(!v)throw Error(m)};
 const stats={trees:0,eligibleTrees:0,eligibleSubpieces:0,positiveParallelNodes:0,linearChecks:0,logChecks:0,selectedParallelNodes:0,smallRuns:0,mixedExactRunChecks:0,expandedBodies:0,markerRestoredConnectivity:0,terminalCores:0,missingInternalContactChecks:0,coresWithTails:0};
 function makeEdge(){return {kind:"edge",b:1,r:0,t:0}}
 function calc(node){
   if(node.kind==="edge")return true;
   if(node.kind==="parallel"){
      let ok=true;for(let c of node.parts)if(!calc(c))ok=false;
      node.r=node.parts.reduce((s,c)=>s+c.r,0);node.t=Math.max(...node.parts.map(c=>c.t));
      if(node.b>3&&node.r===0)ok=false;
      return ok;
   }
   let ok=true,run=0;
   for(let c of node.parts)if(!calc(c))ok=false;
   node.r=node.parts.reduce((s,c)=>s+c.r,0)+node.joints.filter(Boolean).length;node.t=node.parts.reduce((s,c)=>s+c.t,0)+node.joints.filter(Boolean).length;
   for(let i=0;i<node.parts.length;i++){
      let c=node.parts[i];
      if(c.r>0)run=0;else {run+=c.b;if(run>3)ok=false}
      if(node.joints[i])run=0;
   }
   if(node.b>3&&node.r===0)ok=false;return ok;
 }
 function makeSeries(b,depth){
   let parts=[],r=b;while(r>0){
     let l=1;if(r>=4&&depth>0&&rand(2)===0)l=3+rand(r-3);
     parts.push(l===1?makeEdge():makeParallel(l,depth-1));r-=l;
   }
   let joints=parts.slice(1).map(()=>rand(3)===0);
   return {kind:"series",b,parts,joints,r:0,t:0};
 }
 function makeParallel(b,depth){
   let m=2+rand(2);return {kind:"parallel",b,parts:Array.from({length:m},()=>makeSeries(b,depth)),r:0,t:0};
 }
 function audit(n){
    stats.eligibleSubpieces++;if(n.kind==="parallel"&&n.b>3){stats.positiveParallelNodes++;assert(n.parts.every(c=>c.r>=1),"branch missing charge")}
    assert(n.b<=12*n.r+3,"linear charge law");stats.linearChecks++;
    if(n.r>0){assert(n.t>0&&n.b<=6*n.t*Math.log2(n.r)+15*n.t+3,"log charge law");stats.logChecks++}
    for(let c of n.parts||[])audit(c);
 }
 function selected(n,depth,rec){
   if(n.b<=3)return;
   if(n.kind==="parallel"){
      rec.p++;rec.levels[depth]=(rec.levels[depth]||0)+1;
      let c=n.parts.reduce((a,b)=>a.r<=b.r?a:b);assert(c.r>=1&&2*c.r<=n.r,"halving");
      selected(c,depth+1,rec);return;
   }
   rec.series++;
   let run=0;function clear(){if(run){assert(run<=3,"clean run too long");rec.runs++;run=0}}
   for(let i=0;i<n.parts.length;i++){
      let c=n.parts[i];
      if(c.b>3){clear();selected(c,depth,rec)}
      else if(c.r>0){clear();rec.positive++}
      else run+=c.b;
      if(n.joints[i]){clear();rec.bad++}
   }
   clear();
 }
 let eligible=[];
 for(let j=0;j<3000;j++){
   const b=4+rand(24),n=j%2===0?makeSeries(b,3):makeParallel(b,2);stats.trees++;
   if(!calc(n))continue;
   eligible.push(n);stats.eligibleTrees++;audit(n);
   let rec={p:0,series:0,runs:0,positive:0,bad:0,levels:[]};selected(n,0,rec);
   assert(rec.series<=rec.p+1,"series count");
   assert(rec.runs<=rec.series+rec.p+rec.positive+rec.bad,"runs count");
   assert(rec.positive<=n.t&&rec.bad<=n.t,"t budget");
   assert(rec.levels.every(k=>k<=n.t),"level charge");
   assert(rec.p<=n.t*(1+Math.log2(n.r)),"parallel budget");
   assert(n.b<=3*(rec.runs+rec.positive),"terminal partition");
   stats.selectedParallelNodes+=rec.p;stats.smallRuns+=rec.runs;
 }
 for(let i=0;i<1000;i++){
   let h=rand(10),k=1+rand(h+1),runs=Array.from({length:k},()=>eligible[rand(eligible.length)]);
   let b=runs.reduce((s,r)=>s+r.b,0),r=runs.reduce((s,r)=>s+r.r,0),t=runs.reduce((s,r)=>s+r.t,0);
   assert(b<=12*r+3*(h+1),"mixed linear");
   if(r>0)assert(b<=6*t*Math.log2(r)+15*t+3*(h+1),"mixed log");stats.mixedExactRunChecks++;
 }
 function graph(n){return Array.from({length:n},()=>new Set())}
 function edge(g,a,b){g[a].add(b);g[b].add(a)}
 function connected(g,ban=-1,extra=null){
   let begin=g.findIndex((_,i)=>i!==ban),seen=new Set([begin]),q=[begin];
   for(let i=0;i<q.length;i++){let v=q[i],nei=[...g[v]];if(extra&&v===extra[0])nei.push(extra[1]);if(extra&&v===extra[1])nei.push(extra[0]);for(let u of nei)if(u!==ban&&!seen.has(u)){seen.add(u);q.push(u)}}
   return q.length===g.length-(ban>=0);
 }
 for(let t=0;t<190;t++){
    let n=4+rand(4),R=graph(n);
    for(let i=1;i<n;i++){edge(R,0,i);edge(R,i,1+i%(n-1))}
    if(t%3===0)for(let j=0;j<3;j++){let a=rand(n),b=rand(n);if(a!==b)edge(R,a,b)}
    let edges=[];for(let i=0;i<n;i++)for(let j of R[i])if(i<j)edges.push([i,j]);
    let marker=edges[rand(edges.length)],y=rand(n),keep=Array.from({length:n},(_,i)=>i).filter(i=>i!==y),map=new Map(keep.map((v,i)=>[v,i])),G=graph(keep.length);
    function path(a,b,d){let v=a;for(let k=1;k<d;k++){let u=G.length;G.push(new Set());edge(G,v,u);v=u;}edge(G,v,b)}
    for(let [a,b] of edges)if(a!==y&&b!==y&&!(a===marker[0]&&b===marker[1])){
      if(rand(3)===0){path(map.get(a),map.get(b),2);path(map.get(a),map.get(b),3)}else path(map.get(a),map.get(b),1+rand(2));
    }
    let extra=marker.includes(y)?null:marker.map(v=>map.get(v));assert(connected(G),"deleted body disconnected");
    for(let ban=0;ban<G.length;ban++){assert(connected(G,ban,extra),"capped body not 2conn");stats.markerRestoredConnectivity++;}
    stats.expandedBodies++;
    for(let j=0;j<10;j++){
       let a=rand(G.length),b=rand(G.length);if(a===b)continue;
       let seen=new Set([a]),V=new Set(),path=[a];
       function dfs(v){if(v===b){for(let w of path)V.add(w);return}for(let u of G[v])if(!seen.has(u)){seen.add(u);path.push(u);dfs(u);path.pop();seen.delete(u)}}
       dfs(a);let miss=[...V].filter(v=>v!==a&&v!==b&&[...G[v]].some(u=>!V.has(u)));
       assert(miss.length<=2,"too many nonchain contacts");stats.terminalCores++;stats.missingInternalContactChecks+=miss.length;if(miss.length)stats.coresWithTails++;
    }
 }
 return stats;
})();
console.log(JSON.stringify(result,null,2));
