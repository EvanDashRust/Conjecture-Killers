// Synthetic cycle-space averaging, exact packing-depth and bounded-layer controls.
const result=(function(){
 let seed=586;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};const ck=(v,m)=>{if(!v)throw Error(m)};
 let stats={graphs:0,cycleSpaceStates:0,edgeMarginals:0,evenDecompositions:0,validSignedWeights:0,signedAverageChecks:0,hierarchyGraphs:0,physicalCycles:0,packingStates:0,richSlots:0,richSlotWitnesses:0,inactiveChildren:0,inactiveSiblingChecks:0,activeNodes:0,activePureUnary:0,longCycleBanks:0,plainRunChecks:0,arithmeticClockChecks:0};
 function edgesGraph(n){let es=[],adj=Array.from({length:n},()=>[]);return {es,adj,add(a,b){let i=es.length;es.push([a,b]);adj[a].push([b,i]);adj[b].push([a,i]);return i;}}}
 function simpleCycles(g){
   const found=new Map(),n=g.adj.length;
   for(let start=0;start<n;start++){let seen=new Set([start]),p=[],verts=[start];function dfs(v){
      for(let [u,e] of g.adj[v]){
       if(u===start&&verts.length>=3){let list=p.concat(e),key=list.slice().sort((a,b)=>a-b).join(",");if(!found.has(key))found.set(key,{edges:list,vertices:verts.slice()});}
       else if(u>start&&!seen.has(u)){seen.add(u);p.push(e);verts.push(u);dfs(u);verts.pop();p.pop();seen.delete(u);}
      }
   }dfs(start)}
   return [...found.values()];
 }
 for(let j=0;j<350;j++){
   let n=3+rand(6),g=edgesGraph(n),set=new Set();function add(a,b){let k=[a,b].sort((a,b)=>a-b).join(",");if(a!==b&&!set.has(k)){set.add(k);g.add(a,b)}}
   for(let i=1;i<n;i++)if(rand(5)!==0)add(i,rand(i));
   for(let i=0;i<2+rand(8);i++)add(rand(n),rand(n));
   if(g.es.length>14)continue;
   let cycles=simpleCycles(g),nb=new Set(cycles.flatMap(c=>c.edges)),m=g.es.length,counts=Array(m).fill(0),states=0,cycleDecompositions=0;
   let signed=Array.from({length:m},()=>rand(7)-5),valid=cycles.every(c=>c.edges.reduce((s,e)=>s+signed[e],0)<=-3),sumSigned=0;
   for(let mask=0;mask<2**m;mask++){
     let parity=Array(n).fill(0);for(let i=0;i<m;i++)if((mask>>>i)&1){let [a,b]=g.es[i];parity[a]^=1;parity[b]^=1}
     if(parity.some(Boolean))continue;states++;
     let rest=mask,k=0,weight=0;
     for(let i=0;i<m;i++)if((mask>>>i)&1){counts[i]++;weight+=signed[i]}
     while(rest){let c=cycles.find(c=>c.edges.every(e=>(rest>>>e)&1));ck(c,"even set lacks cycle");for(let e of c.edges)rest^=1<<e;k++}
     cycleDecompositions+=k;if(valid){ck(weight<=-3*k,"signed decomposition");sumSigned+=weight;}
   }
   for(let e=0;e<m;e++){ck(counts[e]===(nb.has(e)?states/2:0),"incorrect marginal");stats.edgeMarginals++}
   if(valid){let total=[...nb].reduce((s,e)=>s+signed[e],0);ck(Math.abs(total/2-sumSigned/states)<1e-8,"signed average");if(nb.size)ck(total<=-6*(1-1/states),"signed cap");stats.validSignedWeights++;stats.signedAverageChecks++}
   stats.graphs++;stats.cycleSpaceStates+=states;stats.evenDecompositions+=cycleDecompositions;
 }
 // Synthetic nested parallel/series physical bodies. Small enough for exact maximum packing by bitmask.
 for(let trial=0;trial<110;trial++){
   let g=edgesGraph(0),atoms=[],slots=[];
   const node=()=>{g.adj.push([]);return g.adj.length-1};
   function path(a,b,l){for(let i=1;i<l;i++){let v=node();g.add(a,v);a=v;}g.add(a,b)}
   let made=0;
   function body(a,b,depth,parent){
      let atom={a,b,depth,parent,children:[],slots:[],start:g.es.length,end:0},id=atoms.length;atoms.push(atom);made++;
      if(depth>=2||made>=5||rand(3)===0){path(a,b,2);path(a,b,3);}
      else {
        let u=rand(2);if(u===0)g.add(a,b);else path(a,b,2);
        let sl={a,b,parent:id,children:[],start:g.es.length,end:0},cur=a;
        let k=1+rand(3);k=Math.min(k,Math.max(1,7-made));
        for(let i=0;i<k;i++){let x=rand(2)===0?cur:node();if(x!==cur)g.add(cur,x);let z=(i===k-1&&rand(2)===0)?b:node();let child=body(x,z,depth+1,id);sl.children.push(child);atom.children.push(child);cur=z;}
        if(cur!==b)g.add(cur,b);sl.end=g.es.length;atom.slots.push(slots.length);slots.push(sl);
      }
      atom.end=g.es.length;return id;
   }
   let a=node(),b=node();body(a,b,0,-1);
   if(g.adj.length>40)continue;
   const cs=simpleCycles(g).filter(c=>c.edges.length>=4);let supports=cs.map(c=>atoms.map((a,i)=>[a,i]).filter(([a])=>c.edges.every(e=>a.start<=e&&e<a.end)).sort((a,b)=>b[0].depth-a[0].depth)[0][1]);
   let masks=cs.map(c=>c.vertices.reduce((s,v)=>s|(1n<<BigInt(v)),0n)),best={n:-1,w:-1,p:[],hist:[]},states=0;
   function better(p,w){
      if(p.length!==best.n)return p.length>best.n;
      let hist=Array(3).fill(0);for(let i of p)hist[atoms[supports[i]].depth]++;
      for(let i=0;i<hist.length;i++)if(hist[i]!==best.hist[i])return hist[i]<best.hist[i];
      return false;
   }
   function choose(i,mask,p,w){states++;if(states>2000000)throw Error("packing cap");if(i===cs.length){if(better(p,w)){let hist=Array(3).fill(0);for(let j of p)hist[atoms[supports[j]].depth]++;best={n:p.length,w,p:p.slice(),hist};}return}
     choose(i+1,mask,p,w);if((mask&masks[i])===0n){p.push(i);choose(i+1,mask|masks[i],p,w+atoms[supports[i]].depth);p.pop();}}
   if(cs.length>18)continue;choose(0,0n,[],0);stats.packingStates+=states;stats.hierarchyGraphs++;stats.physicalCycles+=cs.length;
   const inside=(i,a)=>cs[i].edges.every(e=>e>=a.start&&e<a.end);
   let active=atoms.map(a=>best.p.some(i=>inside(i,a))),count=active.filter(Boolean).length;
   function openPacking(a){
     let ids=cs.map((c,i)=>i).filter(i=>inside(i,a)&&!cs[i].vertices.includes(a.a)&&!cs[i].vertices.includes(a.b)),max=0;
     function rec(j,mask,n){if(j===ids.length){max=Math.max(max,n);return}rec(j+1,mask,n);let i=ids[j];if((mask&masks[i])===0n)rec(j+1,mask|masks[i],n+1)}rec(0,0n,0);
     return max;
   }
   stats.openPackingChecks=(stats.openPackingChecks||0)+atoms.length+slots.length;
   for(let a of atoms.concat(slots))ck(openPacking(a)<=best.p.filter(i=>inside(i,a)).length,"lex packing containment");
   let special=0;for(let i=0;i<atoms.length;i++)if(active[i]&&(atoms[i].children.filter(j=>active[j]).length!==1||best.p.some(c=>supports[c]===i)))special++;
   ck(special<=2*best.n-1,"special-node count");stats.specialNodeChecks=(stats.specialNodeChecks||0)+1;
   stats.activeNodes+=count;stats.activePureUnary+=atoms.filter((a,i)=>active[i]&&a.children.filter(j=>active[j]).length===1&&!best.p.some(c=>supports[c]===i)).length;
   for(let s of slots){
      let rich=cs.some((c,i)=>inside(i,s)&&!c.vertices.includes(s.a)&&!c.vertices.includes(s.b));
      if(rich){stats.richSlots++;ck(best.p.some(i=>inside(i,s)),"rich slot not packed");stats.richSlotWitnesses++}
      let a_count=s.children.filter(i=>active[i]).length,inactive=0;
      for(let j=0;j<s.children.length;j++)if(!active[s.children[j]]){
         inactive++;stats.inactiveChildren++;
         ck(j===0||j===s.children.length-1||active[s.children[j-1]]||active[s.children[j+1]],"unprotected inactive sibling");stats.inactiveSiblingChecks++;
      }
      ck(inactive<=2+2*a_count,"inactive-child count");
   }
   if(best.n>0)stats.longCycleBanks++;
 }
 // Aligned finite-price and dyadic clock arithmetic at explicit scales.
 for(let t=0;t<1800;t++){
    let H=4+rand(20),S=1;while(S<=H||S<8)S*=2;
    let pal=[1];for(let p=4;p<=H;p*=2)pal.push(p);
    let a=[];
    for(let i=0;i<16;i++){let x=pal[rand(pal.length)],valid=true;for(let j=0;j<a.length;j++)if(a[j]!==0&&((a[j]+x+2*(i-j))&(a[j]+x+2*(i-j)-1))===0)valid=false;a.push(valid?x:0)}
    let h=a.filter(x=>x===0).length;ck(a.length<=14*h+8*S+6,"aligned inequality");stats.plainRunChecks++;
    let R=256,u=64+rand(128); // test the end-block range and even correction arithmetic
    let D=R*u/4,first=rand(u),last=(R/4-4)*u+rand(u),base=last-first;
    ck(base>=D-5*u&&base<=D-3*u,"clock span");stats.arithmeticClockChecks++;
 }
 return stats;
})();
console.log(JSON.stringify(result,null,2));
