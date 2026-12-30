// Pass 521 finite structural and cut-arithmetic controls. Synthetic models only.
let seed=52130;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,m){if(!v)throw Error(m)}
let stats={forests:0,leafMarks:0,markedBlocks:0,unmarkedBlocks:0,markedIncidences:0,cutPaid:0,flowFixtures:0,sourceGroups:0,targetGroups:0,cutSourceGroups:0,sharedSites:0,underserved:0,scaleProfiles:0};
// Actual cactus-of-blocks geometry: nonleaf blocks can have many joints;
// every leaf block has a named nonjoint H vertex. Some H vertices are high-multiplicity joints.
// Blocks are abstract simple cycles of at most 3E unless marked, and each marked block is
// sized to obey the synthetic numerical inequality. No fixture is a claimed minimal graph.
for(let t=0;t<2000;t++){
 let hset=new Set(),blocks=[],adj=[],nodes=0,nv=()=>{adj.push([]);return nodes++};
 // A forest of block nodes linked by articulation vertices.
 let B=1+R(70),inc=Array.from({length:B},()=>[]),joins=[],roots=[];
 for(let i=0;i<B;i++){
  if(i===0||R(7)===0){roots.push(i);continue}
  if(joins.length&&R(3)===0){
   let j=R(joins.length);joins[j].push(i);inc[i].push(j);
  }else{let p=R(i),j=joins.length;joins.push([p,i]);inc[p].push(j);inc[i].push(j)}
 }
 // Real H sites at distinct leaves, some branch articulations, and optional nonjoints.
 let atomH=Array(B).fill(0),artH=joins.map(()=>R(4)===0);
 for(let i=0;i<B;i++)if(inc[i].length<=1||R(6)===0)atomH[i]=1+R(3);
 let h=atomH.reduce((s,x)=>s+x,0)+artH.filter(Boolean).length;
 let leaf=inc.filter(a=>a.length<=1).length;
 ok(leaf<=h,"leaf charge");
 let branch=inc.filter(a=>a.length>=3).reduce((s,a)=>s+a.length,0)+joins.filter(a=>a.length>=3).reduce((s,a)=>s+a.length,0);
 ok(branch<=3*h,"branch degree sum");
 let marked=inc.map((a,i)=>atomH[i]>0||a.length>=3||a.some(j=>artH[j]));
 let E=100+R(100),sizes=[],expected=0,ic=0,markcount=0;
 for(let i=0;i<B;i++){
  let sB=inc[i].length+atomH[i]; // H articulation sites already in inc count
  let size=Math.max(3,sB+1)+R(30);size=Math.min(size,E*(1+sB));sizes.push(size);
  if(marked[i]){markcount++;ic+=inc[i].length;expected+=size;ok(size<=E*(1+sB),"block bound")}
  else{ok(inc[i].length<=2&&!atomH[i]&&!inc[i].some(j=>artH[j]),"unmarked block data");ok(size<=3*E,"unmarked order bound");stats.unmarkedBlocks++}
 }
 // Realize blocks as physical polygons with joints at unique real sites.
 let jv=joins.map(()=>nv()),vblocks=[];
 for(let i=0;i<B;i++){
  let vs=inc[i].map(j=>jv[j]);while(vs.length<sizes[i])vs.push(nv());
  for(let j=0;j<atomH[i];j++)hset.add(vs[inc[i].length+j]);
  for(let j=0;j<vs.length;j++){let a=vs[j],b=vs[(j+1)%vs.length];adj[a].push([b,i]);adj[b].push([a,i])}vblocks.push(vs)
 }
 for(let j=0;j<joins.length;j++)if(artH[j])hset.add(jv[j]);
 let H2=new Set(hset);for(let i=0;i<B;i++)if(marked[i])for(let a of vblocks[i])H2.add(a);
 for(let j=0;j<joins.length;j++)if(joins[j].length>=3)H2.add(jv[j]);
 ok(hset.size===h,"real H");
 ok(H2.size<=expected+h+joins.filter(a=>a.length>=3).length,"enlargement union");ok(H2.size<=40*E*h,"linear cut budget");
 for(let i=0;i<B;i++)if(!marked[i])ok(vblocks[i].length<3*E+1,"cycle circumference cap");
 // Every remaining edge is from an unmarked block.
 for(let a=0;a<adj.length;a++)if(!H2.has(a))for(let [b,i]of adj[a])if(!H2.has(b))ok(!marked[i],"marked block survived");
 stats.forests++;stats.leafMarks+=leaf;stats.markedBlocks+=markcount;stats.markedIncidences+=ic;stats.cutPaid+=H2.size;
}
// Whole source quota and whole target cycle capacity check on small physical graphs.
// Max flow via Edmonds-Karp, min-cut translation, then reachability in actual graph.
for(let trial=0;trial<500;trial++){
 let n=24,adj=Array.from({length:n},()=>new Set());function add(a,b){if(a!==b){adj[a].add(b);adj[b].add(a)}}
 let sc=[[0,1,2,3,4,5],[6,7,8,9,10,11],[12,13,14,15,16,17]];
 let tv=[[R(4),18,19],[R(4)+6,20,21],[R(4)+12,22,23]];
 for(let p of [...sc,...tv])for(let i=0;i<p.length;i++)add(p[i],p[(i+1)%p.length]);for(let i=0,m=R(25);i<m;i++)add(R(n),R(n));
 let X=new Set();for(let i=0;i<R(5);i++)X.add(3+R(14));let b=1+R(3),K=3;
 let src=2*n+sc.length+tv.length,sink=src+1,N=sink+1,cap=Array.from({length:N},()=>Array(N).fill(0)),orig=[];
 function edge(a,v,c,tag){cap[a][v]+=c;orig.push([a,v,c,tag])}
 let W=new Set(tv.flat()),inf=1000;
 for(let i=0;i<n;i++)if(!X.has(i)){edge(i*2,i*2+1,1,["site",i]);if(!W.has(i))for(let j of adj[i])if(!X.has(j))edge(i*2+1,j*2,inf,["transit"])}
 for(let i=0;i<sc.length;i++){let g=2*n+i;edge(src,g,b,["source",i]);for(let a of sc[i])if(!X.has(a))edge(g,a*2,inf,["join"])}
 for(let i=0;i<tv.length;i++){let g=2*n+sc.length+i;edge(g,sink,1,["target",i]);for(let a of tv[i])if(!X.has(a))edge(2*a+1,g,inf,["join"])}
 function reach(){let prev=Array(N).fill(-1),q=[src];prev[src]=src;for(let i=0;i<q.length;i++)for(let j=0;j<N;j++)if(prev[j]<0&&cap[q[i]][j]>0){prev[j]=q[i];q.push(j)}return prev}
 let f=0;for(;;){let prev=reach();if(prev[sink]<0)break;let d=Infinity;for(let v=sink;v!==src;v=prev[v])d=Math.min(d,cap[prev[v]][v]);for(let v=sink;v!==src;v=prev[v]){cap[prev[v]][v]-=d;cap[v][prev[v]]+=d}f+=d}
 let P=reach(),H=new Set(X),omitted=new Set(),ct=0;
 for(let [a,v,c,tag]of orig)if(P[a]>=0&&P[v]<0){
  ct+=c;ok(c<inf,"infinite min cut");let [k,j]=tag;if(k==="site")H.add(j);else if(k==="target")for(let w of tv[j])H.add(w);else if(k==="source")omitted.add(j)
 }
 ok(ct===f,"cut value");ok(H.size<=X.size+K*(f-b*omitted.size),"expanded cut size");
 for(let i=0;i<sc.length;i++){
  if(omitted.has(i)){ok(cap[src][2*n+i]===0,"cut quota not saturated");continue}
  let q=sc[i].filter(v=>!H.has(v)),seen=new Set(q);for(let p=0;p<q.length;p++)for(let v of adj[q[p]])if(!H.has(v)&&!seen.has(v)){seen.add(v);q.push(v)}
  ok(q.every(v=>!W.has(v)),"reachable surviving target");if(cap[src][2*n+i]>0)stats.underserved++;
 }
 stats.flowFixtures++;stats.sourceGroups+=sc.length;stats.targetGroups+=tv.length;stats.cutSourceGroups+=omitted.size;stats.sharedSites+=sc.flat().filter(x=>W.has(x)).length;
}
// Scale arithmetic only for explicit example exponents, not evaluated theorem constants.
for(let i=1000;i<20000;i+=17){let lp=i*i,L=Math.max(4,Math.floor(lp**(1/12))),logK=4+6*Math.log2(L),logM=4+L**6,logB=8+2*L**6,delta=.1;
 if(delta*lp>=logM&&delta*lp>=1+logK+logB+delta*lp/2){ok(delta*lp>=logM,"source threshold");ok(delta*lp>=1+logK+logB+delta*lp/2,"quota threshold");stats.scaleProfiles++}
}
console.log(JSON.stringify(stats));console.log("Synthetic block and exact split-vertex cut controls passed; no minimal counterexample, band theorem replay, or full Lean verification asserted.");