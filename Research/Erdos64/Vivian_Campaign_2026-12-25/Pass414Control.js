// Pass 414. Independent finite checks of replacement-core retention and local charges.
// No repository code or dependencies used. Node.js or any standard JavaScript runtime.
function runPass414() {
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const cores=[
    {name:"theta",v:2,edges:[[0,1],[0,1],[0,1]],cycles:[[0,1],[0,2],[1,2]]},
    {name:"K4",v:4,edges:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]},
    {name:"K33",v:6,edges:Array.from({length:9},(_,k)=>[Math.floor(k/3),3+k%3])}
  ];
  for(const c of cores.slice(1)) {
    c.cycles=[];
    for(let mask=1;mask<(1<<c.edges.length);mask++){
      const ids=c.edges.map((_,i)=>i).filter(i=>mask>>i&1);
      if(ids.length!==(c.v===4?3:4))continue;
      const deg=Array(c.v).fill(0);
      for(const i of ids)for(const x of c.edges[i])deg[x]++;
      if(deg.every(d=>d===0||d===2))c.cycles.push(ids);
    }
  }
  let seed=4142026;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
  const results=[];
  function forest(n,edges){const p=Array.from({length:n},(_,i)=>i);function root(u){while(p[u]!==u)u=p[u];return u}for(const [u,v] of edges){const a=root(u),b=root(v);if(a===b)return false;p[a]=b}return true}
  for(const c of cores){
    let V=c.v,E=c.edges.length,L=V+E;
    // Subdivide every core edge with two actual sites. This tests retention for
    // two positions on the same branch, not just one dummy site per edge.
    let physical=[];
    for(let i=0;i<E;i++){const [u,v]=c.edges[i],a=V+2*i,b=a+1;physical.push([u,a],[a,b],[b,v])}
    const masks=[];
    let remnantChecks=0;
    for(const cyc of c.cycles){
      let deleted=new Set();
      for(const i of cyc){for(const v of c.edges[i])deleted.add(v);deleted.add(V+2*i);deleted.add(V+2*i+1)}
      const remaining=Array.from({length:V+2*E},(_,i)=>i).filter(i=>!deleted.has(i));
      const edgeSet=physical.filter(([u,v])=>!deleted.has(u)&&!deleted.has(v));
      assert(forest(V+2*E,edgeSet),"remnant not a forest");
      assert(edgeSet.length===Math.max(0,remaining.length-1),"remnant not connected");
      let mask=0;
      for(let i=0;i<V;i++)if(!deleted.has(i))mask|=1<<i;
      for(let i=0;i<E;i++){assert(deleted.has(V+2*i)===deleted.has(V+2*i+1),"split route");if(!deleted.has(V+2*i))mask|=1<<(V+i)}
      masks.push(mask);remnantChecks++;
    }
    const available=Array.from({length:L},(_,i)=>masks.reduce((m,x,j)=>m|((x>>i&1)?1<<j:0),0));
    let compatiblePairs=0;
    for(let i=0;i<L;i++)for(let j=i;j<L;j++) {
      let expected;
      if(c.name==="theta")expected=i===j&&i>=V;
      else if(c.name==="K4") {
        const a=i<V?[i]:c.edges[i-V],b=j<V?[j]:c.edges[j-V];
        expected=a.some(x=>b.includes(x));
      } else expected=!(i<V&&j<V&&i!==j&&Math.floor(i/3)===Math.floor(j/3));
      assert(Boolean(available[i]&available[j])===expected,"pair characterization");
      if(expected)compatiblePairs++;
    }
    const feasible=[];
    for(let mask=0;mask<(1<<L);mask++){
      const a=Array.from({length:L},(_,i)=>i).filter(i=>mask>>i&1);
      if(a.every(i=>a.every(j=>available[i]&available[j])))feasible.push(a);
    }
    const weightTrials=200;
    for(let it=0;it<weightTrials;it++){
      const w=Array.from({length:L},()=>rand()%101);
      let best=0;
      for(const a of feasible)best=Math.max(best,a.reduce((s,i)=>s+w[i],0));
      let formula;
      if(c.name==="theta")formula=Math.max(...w.slice(V));
      else if(c.name==="K4"){
        const stars=Array.from({length:V},(_,i)=>w[i]+c.edges.reduce((s,e,j)=>s+(e.includes(i)?w[V+j]:0),0));
        const triangles=c.cycles.map(a=>a.reduce((s,i)=>s+w[V+i],0));
        formula=Math.max(...stars,...triangles);
      }else formula=w.slice(V).reduce((a,b)=>a+b,0)+Math.max(...w.slice(0,3))+Math.max(...w.slice(3,6));
      assert(best===formula,"weighted local optimum");
    }
    results.push({core:c.name,replacements:c.cycles.length,remnantChecks,compatiblePairs,feasibleLabelSubsets:feasible.length,weightTrials});
    c.available=available;c.masks=masks;
  }
  // Check simultaneous survival of a quotient circuit under arbitrary contact pairs
  // satisfying the local compatibility tests, including repeated contacts.
  let circuitTrials=0;
  for(let it=0;it<20000;it++){
    const k=1+rand()%20,profile=[];
    for(let i=0;i<k;i++){
      const c=cores[rand()%cores.length],a=c.available.length;
      let x,y;
      do{x=rand()%a;y=rand()%a}while(!(c.available[x]&c.available[y]));
      const choice=c.masks.findIndex(z=>(z>>x&1)&&(z>>y&1));
      assert(choice>=0,"no simultaneous remnant");profile.push(choice);
    }
    assert(profile.length===k,"circuit profile");circuitTrials++;
  }
  // Verify rank loss and cut accounting for synthetic multigraphs, including loops.
  let ledgerTrials=0;
  for(let it=0;it<10000;it++){
    const m=2+rand()%30,edges=[];
    for(let i=1;i<m;i++)if(rand()%4)edges.push([i,rand()%i]);
    let extra=rand()%40,all=edges.slice();
    for(let j=0;j<extra;j++)all.push([rand()%m,rand()%m]);
    const p=Array.from({length:m},(_,i)=>i);function root(u){while(p[u]!==u)u=p[u];return u}
    let degrees=Array(m).fill(0),c=m;
    for(const [u,v] of all){if(u!==v){degrees[u]++;degrees[v]++}const a=root(u),b=root(v);if(a!==b){p[a]=b;c--}}
    const rank=all.length-m+c;assert(rank<=extra,"rank deletion");
    const b=degrees.reduce((s,x)=>s+Math.max(0,3-x),0);
    assert(b+2*extra>=m+2*c,"cut ledger");ledgerTrials++;
  }
  // Dreamer topology-only negative control: rings of disjoint diamonds.
  let ringTrials=0;
  for(let m=3;m<=8;m++){
    const n=4*m,adj=Array.from({length:n},()=>[]),edges=[];
    function add(u,v,link){adj[u].push([v,link]);adj[v].push([u,link]);edges.push([u,v])}
    for(let i=0;i<m;i++){let a=4*i,b=a+1,u=a+2,v=a+3;add(a,u,false);add(a,v,false);add(b,u,false);add(b,v,false);add(u,v,false);add(b,4*((i+1)%m),true)}
    assert(adj.every(a=>a.length===3),"ring not cubic");
    let shortest=Infinity;
    for(let start=0;start<n;start++){
      function dfs(u,seen,depth,link){for(const [v,l] of adj[u]){if(v===start&&depth>=3&&(link||l))shortest=Math.min(shortest,depth);else if(v>start&&!seen.has(v)&&depth<shortest){seen.add(v);dfs(v,seen,depth+1,link||l);seen.delete(v)}}}
      dfs(start,new Set([start]),1,false);
    }
    assert(shortest===3*m,"diamond ring circuit minimum");ringTrials++;
  }
  return {results,circuitTrials,ledgerTrials,ringTrials,scope:"Synthetic local core, incidence and arithmetic checks; not an Erdős 64 proof or a realization of the abstract diamond ring."};
}
const results=runPass414();
if(typeof console!=="undefined")console.log(JSON.stringify(results,null,2));
