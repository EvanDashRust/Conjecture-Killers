// Exact cubic pathwidth automaton with delayed bag edges, physical path-family masks.
// A state uses n = width+1 slots; saturated cubic vertices are forgotten immediately.
// Triangle-free mode includes C3 in targets. No joins of decomposition subtrees.
function verify(n,limit,triangleFree,cap,timeMs,measure=false,allDegrees=true) {
 const t0=Date.now(),ALL=(1<<n)-1,MASK=limit===32?0xffffffff:(1<<limit)-1;
 const targets=[4,8,16,32].filter(x=>x<=limit);if(triangleFree)targets.unshift(3);
 let FORBID=0;for(let x of targets)FORBID|=1<<(x-1);
 const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c};
 const pair=(a,b)=>Math.min(a,b)*n+Math.max(a,b);
 const ends=e=>[Math.floor(e/n),e%n];
 const shape=[],ids=new Map(),shapeKey=(p,m)=>p.join(",")+":"+m;
 function addShape(p,em){const rem=ALL^em;for(let m=rem;;m=(m-1)&rem){let k=shapeKey(p,m);ids.set(k,shape.length);shape.push({p,em,im:m,use:em|m});if(!m)break}}
 function rec(rem,p,em){
  if(p.length)addShape(p.slice().sort((a,b)=>a-b),em);
  for(let a=0;a<n;a++)if(rem>>a&1)for(let b=a+1;b<n;b++)if(rem>>b&1)rec(rem&~((1<<(a+1))-1)&~(1<<b),[...p,pair(a,b)],em|(1<<a)|(1<<b));
 }
 // Enumerate each matching once by recursion on its least remaining endpoint.
 // rec picks minimum endpoint of the next pair greater than previous minimum.
 rec(ALL,[],0);
 if(ids.size!==shape.length)throw Error("duplicate shape");
 const edgeCodes=[],edgeIndex=new Map;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){edgeIndex.set(pair(i,j),edgeCodes.length);edgeCodes.push([i,j])}
 const trans=[],single=[],closes=[];
 for(let [u,v] of edgeCodes){
  let p0=pair(u,v),T=new Int32Array(shape.length).fill(-1),C=[];
  for(let k=0;k<shape.length;k++){
   const s=shape[k];if(s.p.length===1&&s.p[0]===p0)C.push(k);
   if((s.im>>u&1)||(s.im>>v&1))continue;
   let a=-1,b=-1;for(let i=0;i<s.p.length;i++){let [x,y]=ends(s.p[i]);if(x===u||y===u)a=i;if(x===v||y===v)b=i}
   if(a===b&&a!==-1)continue;
   let pp=s.p.filter((_,i)=>i!==a&&i!==b),im=s.im;
   function other(i,x){let [a,b]=ends(s.p[i]);return a===x?b:a}
   if(a===-1&&b===-1)pp.push(p0);
   else if(a!==-1&&b===-1){pp.push(pair(other(a,u),v));im|=1<<u}
   else if(a===-1&&b!==-1){pp.push(pair(u,other(b,v)));im|=1<<v}
   else{pp.push(pair(other(a,u),other(b,v)));im|=(1<<u)|(1<<v)}
   pp.sort((a,b)=>a-b);
   const id=ids.get(shapeKey(pp,im));if(id===undefined)throw Error("edge transition missing");T[k]=id;
  }
  trans.push(T);single.push(ids.get(shapeKey([p0],0)));closes.push(C);
 }
 const projections=new Map(),moves=new Map();
 function forgetMap(mask){let a=projections.get(mask);if(a)return a;a=new Int32Array(shape.length).fill(-1);for(let i=0;i<shape.length;i++){let q=shape[i];if(q.em&mask)continue;a[i]=ids.get(shapeKey(q.p,q.im&~mask))}projections.set(mask,a);return a}
 function moveMap(order){const k=order.join("");let a=moves.get(k);if(a)return a;a=new Uint16Array(shape.length);a.fill(65535);moves.set(k,a);return a}
 function remap(i,inv,map){if(map[i]!==65535)return map[i];let s=shape[i],p=s.p.map(e=>{let [a,b]=ends(e);return pair(inv[a],inv[b])}).sort((a,b)=>a-b),im=0;for(let v=0;v<n;v++)if(s.im>>v&1)im|=1<<inv[v];let j=ids.get(shapeKey(p,im));if(j===undefined)throw Error("move missing");map[i]=j;return j}
 // Exact stable-color refinement; order all equal colors exhaustively.
 function canon(ds,fs){
  let active=[];for(let i=0;i<n;i++)if(ds[i])active.push(i);
  let E=Array.from({length:n},()=>Array(n).fill(0)),role=Array.from({length:n},()=>[0,0,0,0]);
  for(let [i,v] of fs){let q=shape[i];if(q.p.length===1){let [a,b]=ends(q.p[0]);E[a][b]|=v;E[b][a]|=v}
   for(let j of active){if(q.em>>j&1){role[j][0]++;role[j][1]+=pc(v)}if(q.im>>j&1){role[j][2]++;role[j][3]+=pc(v)}}
  }
  let keys=active.map(i=>ds[i]+":"+role[i].join(",")),colors=[];
  const relabel=keys=>{let u=[...new Set(keys)].sort(),m=new Map(u.map((x,i)=>[x,i]));return keys.map(x=>m.get(x))};
  colors=relabel(keys);
  while(true){let next=active.map((i,j)=>colors[j]+":"+active.map((v,k)=>colors[k]+"/"+(E[i][v]>>>0)).sort().join(",")),q=relabel(next);if(new Set(q).size===new Set(colors).size){colors=q;break}colors=q}
  let classes=[];for(let c of [...new Set(colors)].sort((a,b)=>a-b))classes.push(active.filter((_,i)=>colors[i]===c));
  let empty=Array.from({length:n},(_,i)=>i).filter(i=>!ds[i]),best=null,bestOrder=null,bestDs=null;
  function permute(a,p,f){if(!a.length){f(p);return}for(let i=0;i<a.length;i++)permute(a.filter((_,j)=>i!==j),[...p,a[i]],f)}
  function visit(j,order){if(j<classes.length){permute(classes[j],[],p=>visit(j+1,[...order,...p]));return}
   order=[...order,...empty];let inv=[];for(let i=0;i<n;i++)inv[order[i]]=i;let map=moveMap(order),arr=[];
   for(let [i,v] of fs){let z=remap(i,inv,map);arr.push(z*4294967296+(v>>>0))}
   arr.sort((a,b)=>a-b);let better=!best; if(best){for(let i=0;i<arr.length;i++)if(arr[i]!==best[i]){better=arr[i]<best[i];break}}
   if(better){best=arr;bestOrder=order;bestDs=order.map(i=>ds[i])}
  }visit(0,[]);
  const key=bestDs.join("")+"|"+best.join(","),F=new Map(best.map(x=>[Math.floor(x/4294967296),(x%4294967296)>>>0]));
  return {key,ds:bestDs,fs:F,order:bestOrder};
 }
 function addEdge(F,u,v){
  let e=edgeIndex.get(pair(u,v));for(let i of closes[e])if((F.get(i)||0)&FORBID)return null;
  let G=new Map(F),s=single[e];G.set(s,(G.get(s)||0)|2);let T=trans[e];
  for(let [i,m] of F){let j=T[i];if(j<0)continue;let z=(m<<1)&MASK;if(z)G.set(j,((G.get(j)||0)|z)>>>0)}return G;
 }
 const init=canon(Array(n).fill(0),new Map),queue=[init],seen=new Map([[init.key,0]]);let graphEdges=[],expand=0,steps=0,accepted=0,byDepth={},winner=null,complete=false,stopped="";
 init.depth=0;init.parent=null;
 function options(ds,x){let a=[],z=[];for(let i=0;i<n;i++)if(i!==x)(ds[i]?a:z).push(i);
  const lo=Math.max(0,3-ds[x]);let N=[];
  function pick(j,p,need){if(need===0){N.push(p);return}for(let i=j;i<=a.length-need;i++)pick(i+1,[...p,a[i]],need-1)}
  for(let k=lo;k<=n-1;k++)for(let p=0;p<=Math.min(k,a.length);p++){let q=k-p;if(q>z.length)continue;let old=N.length;pick(0,[],p);for(let i=old;i<N.length;i++)N[i]=[...N[i],...z.slice(0,q)]}
  return N;
 }
 outer:for(let i=0;i<queue.length;i++){
  if(i%100===0&&(Date.now()-t0>timeMs||queue.length>cap)){stopped=queue.length>cap?"state cap":"time cap";break}
  let s=queue[i];let row=new Map;graphEdges[i]=row;expand++;byDepth[s.depth]=(byDepth[s.depth]||0)+1;let xs=s.ds.flatMap((d,j)=>d?[j]:[]);let z=s.ds.indexOf(0);if(z>=0)xs.push(z);
  for(let x of xs)for(let ns of options(s.ds,x)){steps++;let F=s.fs,ok=true;
   for(let v of ns){F=addEdge(F,x,v);if(F===null){ok=false;break}}if(!ok)continue;
   let ds=s.ds.slice();ds[x]=Math.min(3,ds[x]+ns.length);for(let v of ns)ds[v]=Math.min(3,ds[v]+1);
   let gone=1<<x;ds[x]=0;
   if(!(gone>>x&1))throw Error("chosen vertex not saturated");
   const projection=forgetMap(gone),G=new Map;for(let [i,v] of F){let j=projection[i];if(j>=0)G.set(j,((G.get(j)||0)|v)>>>0)}
   accepted++;
   if(ds.every(d=>d===0||d===3)){winner={parent:i,x,ns,gone,depth:s.depth+1};break outer}
   let q=canon(ds,G);if(!seen.has(q.key)){q.depth=s.depth+1;q.parent={i,x,ns,gone,order:q.order};seen.set(q.key,queue.length);queue.push(q)}let j=seen.get(q.key);row.set(j,1)
  }
  if(i%1000===0)report({expanded:i+1,states:queue.length,steps,accepted,depth:s.depth,elapsed:Date.now()-t0});
  if(i+1===queue.length)complete=true;
 }
 const result={n,width:n-1,limit,triangleFree,allDegrees,shapes:shape.length,expanded:expand,states:queue.length,steps,accepted,complete:complete&&!winner&&!stopped,stopped,winner,depth:Math.max(...queue.map(q=>q.depth)),byDepth,elapsed:Date.now()-t0};
 if(winner){let chain=[winner],k=winner.parent;while(queue[k].parent){chain.push(queue[k].parent);k=queue[k].parent.i}result.witnessSteps=chain.reverse()}
 if(result.complete){
 let deg=Array(queue.length).fill(0);for(let row of graphEdges)for(let j of row.keys())deg[j]++;
 let W=[];for(let i=0;i<deg.length;i++)if(!deg[i])W.push(i);
 let depth=Array(queue.length).fill(-Infinity);depth[0]=0;
 for(let i=0;i<W.length;i++){let a=W[i];for(let [b,g] of graphEdges[a]){depth[b]=Math.max(depth[b],depth[a]+1);if(!--deg[b])W.push(b)}}
 result.transitionGraph={edges:graphEdges.reduce((s,x)=>s+x.size,0),acyclic:W.length===queue.length,topological:W.length};
 if(W.length===queue.length){result.statesData=queue.map((q,i)=>({d:depth[i],ds:q.ds,fs:[...q.fs].map(([id,m])=>({p:shape[id].p,im:shape[id].im,m}))}));result.transitionGraph.maxSteps=Math.max(...depth);result.transitionGraph.maxPhysicalOrder=Math.max(...depth.map((w,i)=>w+queue[i].ds.filter(x=>x).length));}
 }
 if(measure){
  const ids=Array.from({length:queue.length},(_,i)=>i);
  result.samples=ids.map(id=>{let s=queue[id],steps=[],k=id;while(queue[k].parent){steps.push(queue[k].parent);k=queue[k].parent.i}return{id,steps:steps.reverse(),ds:s.ds,fs:[...s.fs].map(([i,m])=>({p:shape[i].p,im:shape[i].im,m}))}});
 }
 return result;
}

// Exact backtracking for the necessary two-path compatibility condition.
function backtrackTwoSided(S,minSum=20,maxSum=36){
 const n=7,D=[4,8,16],bad=Array.from({length:65536},(_,i)=>{let x=0;for(let k=1;k<16;k++)if(i>>k&1)for(let d of D)if(d-k>0&&d-k<16)x|=1<<(d-k);return x});
 for(let s of S){s.pair=Array.from({length:n},()=>new Uint16Array(n));for(let e of s.fs)if(e.p.length===1&&!e.im){let a=(e.p[0]/n)|0,b=e.p[0]%n;s.pair[a][b]=s.pair[b][a]=e.m} s.order=Array.from({length:n},(_,i)=>i).sort((a,b)=>s.pair[b].filter(x=>x).length-s.pair[a].filter(x=>x).length)}
 let stats={},w=null;
 outer:for(let t=maxSum;t>=minSum;t--){let st={pairs:0,nodes:0,compatible:0};for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let a=S[i],b=S[j];if(a.d+b.d!==t)continue;st.pairs++;let p=Array(n).fill(-1);function go(k,used){st.nodes++;if(k===n)return true;let u=a.order[k];for(let v=0;v<n;v++){if(used>>v&1)continue;let valid=true;for(let h=0;h<k;h++){let q=a.order[h];if(bad[a.pair[u][q]]&b.pair[v][p[q]]){valid=false;break}}if(valid){p[u]=v;if(go(k+1,used|1<<v))return true;p[u]=-1}}return false}if(go(0,0)){st.compatible++;w={i,j,p,d:[a.d,b.d],dsA:a.ds,dsB:b.ds};stats[t]=st;break outer}}stats[t]=st;report({t,st})}
 return {stats,w};
}
const report=x=>console.error(JSON.stringify(x));
const r=verify(7,16,true,100000,1000000,false);
if(!r.complete||!r.transitionGraph.acyclic||r.transitionGraph.maxSteps!==18)throw Error("expected audited ordinary closure");
const ans=backtrackTwoSided(r.statesData,Number(process.argv[2]||19),Number(process.argv[3]||36));
delete r.statesData;console.log(JSON.stringify({closure:r,twoSided:ans}));
