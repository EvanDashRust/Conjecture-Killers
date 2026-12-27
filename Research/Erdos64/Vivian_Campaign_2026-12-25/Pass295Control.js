// Pass 295: exact small controls for ordinary doubled corridors and attachment-tree coverage.
// No model calls or counterexample enumeration.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const patterns=[
 {u:1,inn:[0,0],out:[0,0]},
 {u:2,inn:[0,1],out:[0,1]},
 {u:2,inn:[0,1],out:[1,0]},
 {u:2,inn:[1,0],out:[0,1]},
 {u:2,inn:[1,0],out:[1,0]},
 {u:2,inn:[0,0],out:[1,1]},
 {u:2,inn:[1,1],out:[0,0]}
];
let chains=0,routings=0,invalid=0,cutTests=0;
function check(seq){
 // The two special nodes use distinct anchors for their parallel incidences.
 let left={u:2,out:[0,1]},right={u:2,inn:[0,1]},all=[left,...seq,right];
 for(let i=0;i+1<all.length;i++)if(all[i].out[0]===all[i].out[1]&&all[i+1].inn[0]===all[i+1].inn[1]){invalid++;return}
 let singles=seq.map((p,i)=>p.u===1?i:-1).filter(i=>i>=0);
 // If two singleton ordinary nodes occur, a cut isolates intermediate nodes.
 if(singles.length>=2){
  let a=singles[0],b=singles[1];assert(b>a+1,"adjacent singletons cannot have distinct parallel slots");
  // Build the exact small graph with an outside edge between special ends.
  let ids=[],n=0;for(let p of all)ids.push(Array.from({length:p.u},()=>n++));
  let adj=Array.from({length:n},()=>new Set);function e(v,w){adj[v].add(w);adj[w].add(v)}
  for(let i=0;i<all.length;i++)if(all[i].u===2)e(ids[i][0],ids[i][1]);
  for(let i=0;i+1<all.length;i++)for(let j=0;j<2;j++)e(ids[i][all[i].out[j]],ids[i+1][all[i+1].inn[j]]);
  e(ids[0][0],ids.at(-1)[0]);let del=new Set([ids[a+1][0],ids[b+1][0]]);
  let q=[ids[0][0]],seen=new Set(q);for(let i=0;i<q.length;i++)for(let v of adj[q[i]])if(!del.has(v)&&!seen.has(v)){seen.add(v);q.push(v)}
  assert(!seen.has(ids[a+2][0]),"singleton pair must isolate interior");cutTests++;return;
 }
 chains++;
 for(let enter=0;enter<2;enter++){
  let j=enter,raw=-(seq.length+1);
  for(let p of seq){
   if(p.u===2){let exit=1-p.inn[j],k=p.out.indexOf(exit);assert(k>=0,"rung route");j=k;raw+=2;}
   else j=0;
  }
  assert(raw>=seq.length-3,"corridor raw excess");routings++;
 }
}
function gen(r,seq=[]){if(seq.length===r){check(seq);return}for(let p of patterns)gen(r,[...seq,p])}
for(let r=0;r<=6;r++)gen(r);

// Every tree hull of attachment sites is the union of paths of a neighbor-order chain.
let trees=0,orders=0,hullEdges=0;
function treeFromSeq(n,pr){
 let degree=Array(n).fill(1);for(let x of pr)degree[x]++;
 let adj=Array.from({length:n},()=>[]);
 for(let x of pr){let y=degree.findIndex(v=>v===1);adj[x].push(y);adj[y].push(x);degree[x]--;degree[y]--;}
 let [u,v]=degree.map((d,i)=>d===1?i:-1).filter(i=>i>=0);adj[u].push(v);adj[v].push(u);return adj;
}
function route(adj,u,v){let path=[];function dfs(x,p){if(x===v)return true;for(let y of adj[x])if(y!==p){let z=Math.min(x,y)+":"+Math.max(x,y);path.push(z);if(dfs(y,x))return true;path.pop()}return false}assert(dfs(u,-1),"tree route");return path}
for(let n=2;n<=6;n++){
 for(let i=0;i<n**(n-2);i++){
  let k=i,pr=[];for(let j=0;j<n-2;j++){pr.push(k%n);k=Math.floor(k/n)}
  let adj=treeFromSeq(n,pr);trees++;
  for(let mask=1;mask<2**n;mask++){
   let a=Array.from({length:n},(_,j)=>j).filter(j=>mask>>j&1),expected=new Set,got=new Set;
   for(let x of a)for(let y of a)for(let e of route(adj,x,y))expected.add(e);
   for(let j=1;j<a.length;j++)for(let e of route(adj,a[j-1],a[j]))got.add(e);
   assert(got.size===expected.size&&[...expected].every(x=>got.has(x)),"ordered hull coverage");
   orders++;hullEdges+=got.size;
  }
 }
}
console.log({chains,routings,invalid,cutTests,trees,orders,hullEdges});

// In every small simple quotient obeying P with two bivalents, the virtual
// marker removes all cut vertices. Check exact even-set parity marginals.
function P(g){
 const n=g.length;
 for(let q=0;q<n;q++){
  let alive=Array(n).fill(true),changed=true;
  while(changed){changed=false;for(let v=0;v<n;v++)if(alive[v]&&g[v].reduce((a,x,u)=>a+(x&&alive[u]?1:0),0)<(v===q?2:3)){alive[v]=false;changed=true;}}
  if(alive.some(Boolean))return false;
 }
 return true;
}
function conn(n,es,omit=-1){
 let root=Array.from({length:n},(_,i)=>i).find(i=>i!==omit),seen=new Set([root]),q=[root];
 for(let k=0;k<q.length;k++)for(let [u,v] of es){let w=u===q[k]?v:v===q[k]?u:-1;if(w>=0&&w!==omit&&!seen.has(w)){seen.add(w);q.push(w)}}
 return seen.size===n-(omit>=0?1:0);
}
let qs=0,cutCases=0,evenSets=0,edgeMarginals=0,partitions=0;
for(let n=4;n<=6;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let z=0;z<2**pairs.length;z++){
  let es=pairs.filter((_,i)=>z>>i&1),deg=Array(n).fill(0);for(let [u,v] of es){deg[u]++;deg[v]++}
  let ends=deg.map((d,i)=>d===2?i:-1).filter(i=>i>=0);
  if(ends.length!==2||deg.some(d=>d<2)||!conn(n,es))continue;
  let g=Array.from({length:n},()=>Array(n).fill(0));for(let [u,v] of es)g[u][v]=g[v][u]=1;
  if(!P(g))continue;qs++;
  if(Array.from({length:n},(_,i)=>i).some(i=>!conn(n,es,i)))cutCases++;
  es=[...es,ends];for(let v=0;v<n;v++)assert(conn(n,es,v),"restored quotient 2-connected");
  let even=[];
  for(let mask=0;mask<2**es.length;mask++){
   let par=0;for(let i=0;i<es.length;i++)if(mask>>i&1)for(let v of es[i])par^=1<<v;
   if(!par)even.push(mask);
  }
  evenSets+=even.length;
  for(let i=0;i<es.length;i++){assert(even.filter(m=>m>>i&1).length*2===even.length,"edge marginal");edgeMarginals++}
  for(let v=0;v<n;v++){
   let ids=es.map((e,i)=>e.includes(v)?i:-1).filter(i=>i>=0);
   for(let a=1;a<2**ids.length-1;a++){
    let p=even.filter(m=>ids.reduce((x,i,j)=>x^((a>>j&1)&(m>>i&1)),0)).length;
    assert(p*2===even.length,"partition marginal");partitions++;
   }
  }
 }
}
console.log({qs,cutCases,evenSets,edgeMarginals,partitions});

// Two explicit nonsaturated cut/block-chain controls: diamonds glued at an ear,
// and diamonds joined by a bridge between ears. The free ears carry the marker.
for(let bridge of [false,true]){
 let n=bridge?8:7,es=[[0,1],[0,2],[1,2],[1,3],[2,3]];
 let off=bridge?4:3;
 for(let [u,v] of [[0,1],[0,2],[1,2],[1,3],[2,3]])es.push([u+off,v+off]);
 if(bridge)es.push([3,4]);
 let g=Array.from({length:n},()=>Array(n).fill(0));for(let [u,v] of es)g[u][v]=g[v][u]=1;
 assert(P(g),"diamond chain P");
 assert(!conn(n,es,3),"diamond chain has cut");
 es.push([0,n-1]);for(let v=0;v<n;v++)assert(conn(n,es,v),"diamond chain restored");
}
console.log({explicitCutChains:2});
