// Finite exact SP closures, laminar interior regions and damage accounting.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const pow=x=>x>0&&(x&(x-1))===0;
 let seed=0x64c307;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const count={graphs:0,vertices:0,parallelNodes:0,pureBranches:0,rankChecks:0,canonicalPairs:0,laminarTests:0,longPieces:0,terminalBranches:0,chunks:0,shortFactors:0,farTests:0,onionControls:0,onionMaxOrder:0};
 function gen(l,depth,onion=false){
   let next=2,E=[],nodes=[];
   const v=()=>next++;
   const edge=(a,b)=>{E.push([a,b]);return {a,b,l:1,vertices:new Set([a,b]),edge:true}};
   function path(a,b,l){let p=[a,...Array.from({length:l-1},v),b],f=[];for(let j=1;j<p.length;j++)f.push(edge(p[j-1],p[j]));return f}
   function parallel(a,b,l,dep){
     assert(l>=3&&!pow(l),"bad parallel length");
     let k=onion?2:2+rnd(3),branches=[],all=new Set([a,b]);
     for(let i=0;i<k;i++){
       let f=[];
       if(onion&&dep>0){let x=v(),y=v();f.push(edge(a,x),parallel(x,y,l-2,dep-1),edge(y,b))}
       else if(onion||!dep||l===3||rnd(4)===0)f=path(a,b,l);
       else {
        let rem=l,parts=[];while(rem){let s=1+rnd(Math.min(rem,l-1));parts.push(s);rem-=s}
        let joints=[a,...Array.from({length:parts.length-1},v),b];
        for(let j=0;j<parts.length;j++){let z=parts[j];if(z>=3&&!pow(z)&&rnd(2)===0)f.push(parallel(joints[j],joints[j+1],z,dep-1));else f.push(...path(joints[j],joints[j+1],z))}
       }
       assert(f.reduce((s,x)=>s+x.l,0)===l,"series length");
       for(let x of f)for(let y of x.vertices)all.add(y);
       branches.push(f);
     }
     let node={a,b,l,branches,vertices:all,edge:false};nodes.push(node);return node;
   }
   let root=parallel(0,1,l,depth),adj=Array.from({length:next},()=>[]),keys=new Set();
   for(let [a,b] of E){let k=a<b?a+":"+b:b+":"+a;assert(!keys.has(k),"duplicate");keys.add(k);adj[a].push(b);adj[b].push(a)}
   return {root,n:next,E,adj,nodes};
 }
 function audit(G,H){
   let {root,n,E,adj,nodes}=G,beta=E.length-n+1,b=0,pure=0;
   count.graphs++;count.vertices+=n;count.parallelNodes+=nodes.length;
   for(let u=2;u<n;u++)if(adj[u].length===2)b++;
   assert(beta===nodes.reduce((s,p)=>s+p.branches.length-1,0),"rank identity");
   let used=new Set();
   for(let node of nodes)for(let branch of node.branches)if(branch.every(x=>x.edge)){
      pure++;assert(branch.length>=3,"short pure branch");
      for(let e of branch.slice(0,-1)){let x=e.b;assert(adj[x].length===2&&!used.has(x),"pure internal not private bivalent");used.add(x)}
   }
   count.pureBranches+=pure;assert(pure>=beta+1&&b>=2*(beta+1),"bivalent budget");
   assert(b>=n-2-b+4,"majority budget");count.rankChecks++;
   if(n<=85){
    let canonical=[],byKey=new Map();for(let z of nodes){let key=z.a<z.b?z.a+":"+z.b:z.b+":"+z.a;if(!byKey.has(key))byKey.set(key,[]);byKey.get(key).push(z)}
    for(let p=2;p<n;p++)for(let q=p+1;q<n;q++){
      let seen=new Set([p,q]),within=[],parts=0;
      for(let r=0;r<n;r++)if(!seen.has(r)){let cur=[r];seen.add(r);for(let i=0;i<cur.length;i++)for(let v of adj[cur[i]])if(!seen.has(v)){seen.add(v);cur.push(v)}
        if(!cur.includes(0)&&!cur.includes(1)){parts++;within.push(...cur)}}
      if(parts<2)continue;
      let U=new Set(within),list=byKey.get(p+":"+q)||[];
      assert(list.some(z=>z.vertices.size===U.size+2&&[...U].every(x=>z.vertices.has(x))),"canonical side not constituent");
      canonical.push(U);count.canonicalPairs++;
    }
    for(let i=0;i<canonical.length;i++)for(let j=0;j<i;j++){
      let a=canonical[i],b=canonical[j];if([...a].some(x=>b.has(x)))assert([...a].every(x=>b.has(x))||[...b].every(x=>a.has(x)),"nonlaminar open sets");count.laminarTests++
    }
   }
   if(root.l<=H)return;
   let long=0,branches=0,terminal=0,runs=0,chunks=[],factors=[],shortLen=0,bad=new Set(),chunkSites=new Set();
   function mark(chunk){let vertices=new Set(chunk.flatMap(f=>[...f.vertices])),a=chunk[0].a,b=chunk.at(-1).b;
     vertices.delete(a);vertices.delete(b);
     // Each factor has all its internal incidences. At a serial interface two
     // neighboring factors account for all incidences in the parent branch.
     let whole=new Set([...vertices,a,b]);for(let x of vertices)assert(adj[x].every(y=>whole.has(y)),"lost internal star");
     for(let x of vertices){assert(!chunkSites.has(x),"chunk interiors overlap");chunkSites.add(x)}
     let x=[...vertices].find(x=>adj[x].length===2);assert(x!==undefined,"no internal bivalent");bad.add(x);chunks.push(chunk)
   }
   function flush(run){if(!run.length)return;runs++;let len=0,chunk=[];
     for(let f of run){factors.push(f);shortLen+=f.l;chunk.push(f);len+=f.l;if(len>H){assert(len<=2*H,"chunk length");mark(chunk);chunk=[];len=0}}
     assert(len<=H,"leftover");
   }
   function visit(node){long++;for(let branch of node.branches){branches++;let run=[],children=0;
     for(let f of branch){if(f.l>H){flush(run);run=[];children++;visit(f)}else run.push(f)}flush(run);if(!children)terminal++}
   }
   visit(root);
   let t=chunks.length;assert(terminal>=long+1&&t>=terminal,"terminal charging");
   assert(branches<=2*t&&runs<=3*t&&shortLen<=5*H*t,"volume budget");
   assert(bad.size===t,"distinct bad sites");
   let cover=new Set(factors.flatMap(f=>[...f.vertices]));assert(cover.size===n,"short factors do not cover");
   count.longPieces++;count.terminalBranches+=terminal;count.chunks+=t;count.shortFactors+=factors.length;
   for(let delta of [2,3,4,6]){
     let d=Array(n).fill(Infinity),q=[];for(let x=0;x<n;x++)if(adj[x].length>delta){d[x]=0;q.push(x)}
     for(let i=0;i<q.length;i++)for(let y of adj[q[i]])if(d[y]>d[q[i]]+1){d[y]=d[q[i]]+1;q.push(y)}
     let M=0;for(let j=0;j<=H;j++)M+=delta**j;
     for(let f of factors)assert([...f.vertices].filter(x=>d[x]>H).length<=M,"short factor low-degree bound");
     assert(d.filter(x=>x>H).length<=5*H*M*bad.size,"far-site damage");
     count.farTests++
   }
 }
 for(let t=0;t<700;t++){let l=3+rnd(25);if(pow(l))l++;audit(gen(l,1+rnd(4)),3+rnd(8))}
 for(let d=0;d<=9;d++){let g=gen(3+2*d,d,true);audit(g,3);let r=g.root,route=[];
   function choose(node){for(let f of node.branches[0]){if(f.edge)route.push(f.a);else choose(f)}}
   choose(r);route.push(r.b);assert(route.length===r.l+1,"onion route length");
   assert(route.slice(1,-1).filter(x=>g.adj[x].length===2).length===2,"onion bivalents on through path");
   count.onionControls++;count.onionMaxOrder=Math.max(count.onionMaxOrder,g.n)
 }
 return count;
}
console.log(JSON.stringify(run()));
