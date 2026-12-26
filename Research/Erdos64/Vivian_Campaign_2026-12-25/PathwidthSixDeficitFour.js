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


// Two-path screening

function backtrackTwoSided(S,minSum=20,maxSum=36){
 const n=7,D=[4,8,16],bad=Array.from({length:65536},(_,i)=>{let x=0;for(let k=1;k<16;k++)if(i>>k&1)for(let d of D)if(d-k>0&&d-k<16)x|=1<<(d-k);return x});
 for(let s of S){s.pair=Array.from({length:n},()=>new Uint16Array(n));for(let e of s.fs)if(e.p.length===1&&!e.im){let a=(e.p[0]/n)|0,b=e.p[0]%n;s.pair[a][b]=s.pair[b][a]=e.m} s.order=Array.from({length:n},(_,i)=>i).sort((a,b)=>s.pair[b].filter(x=>x).length-s.pair[a].filter(x=>x).length)}
 let stats={},w=null;
 outer:for(let t=maxSum;t>=minSum;t--){let st={pairs:0,nodes:0,compatible:0};for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let a=S[i],b=S[j];if(a.d+b.d!==t)continue;st.pairs++;let p=Array(n).fill(-1);function go(k,used){st.nodes++;if(k===n)return true;let u=a.order[k];for(let v=0;v<n;v++){if(used>>v&1)continue;let valid=true;for(let h=0;h<k;h++){let q=a.order[h];if(bad[a.pair[u][q]]&b.pair[v][p[q]]){valid=false;break}}if(valid){p[u]=v;if(go(k+1,used|1<<v))return true;p[u]=-1}}return false}if(go(0,0)){st.compatible++;w={i,j,p,d:[a.d,b.d],dsA:a.ds,dsB:b.ds};stats[t]=st;break outer}}stats[t]=st;report({t,st})}
 return {stats,w};
}

function makeJoinEngine(S){
 const n=7,ALL=127,D=[4,8,16],bad=new Uint16Array(65536),shapes=[],ids=new Map,ends=e=>[(e/n)|0,e%n],key=(p,im)=>p.join(",")+":"+im;
 for(let i=0;i<65536;i++){let x=0;for(let k=1;k<16;k++)if(i>>k&1)for(let d of D)if(d-k>0&&d-k<16)x|=1<<(d-k);bad[i]=x}
 function add(p,em){let r=ALL^em;for(let im=r;;im=(im-1)&r){let q={p:p.slice(),em,im};ids.set(key(p,im),shapes.length);shapes.push(q);if(!im)break}}
 function rec(rem,p,em){if(p.length)add(p.slice().sort((a,b)=>a-b),em);for(let a=0;a<n;a++)if(rem>>a&1)for(let b=a+1;b<n;b++)if(rem>>b&1)rec(rem&~((1<<(a+1))-1)&~(1<<b),[...p,a*n+b],em|1<<a|1<<b)}rec(ALL,[],0);
 function connected(a,b){let v=-1;for(let i=0;i<n;i++)if(a.em>>i&1){v=i;break}let reach=1<<v;for(;;){let old=reach;for(let e of [...a.p,...b.p]){let [u,w]=ends(e);if((reach>>u&1)||(reach>>w&1))reach|=1<<u|1<<w}if(reach===old)break}return reach===a.em}
 const compat=shapes.map(a=>shapes.flatMap((b,j)=>a.em===b.em&&!(a.im&b.im)&&connected(a,b)?[j]:[]));
 let maps=new Map;
 function mapping(p){let k=p.join(""),m=maps.get(k);if(m)return m;m=new Uint16Array(shapes.length);for(let i=0;i<shapes.length;i++){let a=shapes[i],q=a.p.map(e=>{let [u,v]=ends(e);return Math.min(p[u],p[v])*n+Math.max(p[u],p[v])}).sort((a,b)=>a-b),im=0;for(let u=0;u<n;u++)if(a.im>>u&1)im|=1<<p[u];m[i]=ids.get(key(q,im))}maps.set(k,m);return m}
 function pop(x){let c=0;for(;x;x&=x-1)c++;return c}
 for(let s of S){s.pair=Array.from({length:n},()=>new Uint16Array(n));s.F=new Uint16Array(shapes.length);s.list=[];for(let e of s.fs){let id=ids.get(key(e.p,e.im));if(id===undefined)throw Error("shape");s.F[id]=e.m;s.list.push([id,bad[e.m]]);if(e.p.length===1&&!e.im){let [a,b]=ends(e.p[0]);s.pair[a][b]=s.pair[b][a]=e.m}}s.list.sort((a,b)=>pop(b[1])-pop(a[1]));s.order=Array.from({length:n},(_,i)=>i).sort((a,b)=>s.pair[b].filter(x=>x).length-s.pair[a].filter(x=>x).length)}
 function full(a,b,p){let map=mapping(p);for(let [i,m] of a.list)if(m)for(let j of compat[map[i]])if(m&b.F[j])return false;return true}
 return {bad,shapes,ids,compat,mapping,full,states:S};
}
function scanFull(S,minSum=12,maxSum=19,time=120000,report=()=>{}){
 let E=makeJoinEngine(S),{bad,full}=E,n=7,t0=Date.now(),stats={},w=null,timed=false;
 outer:for(let t=maxSum;t>=minSum;t--){let st={pairs:0,nodes:0,basicBijections:0,fullSurvivors:0};for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let a=S[i],b=S[j];if(a.d+b.d!==t)continue;if((st.pairs&1023)===0&&Date.now()-t0>time){stats[t]=st;timed=true;break outer}st.pairs++;let p=Array(n).fill(-1);function go(k,used){st.nodes++;if(k===n){st.basicBijections++;if(full(a,b,p)){st.fullSurvivors++;return true}return false}let u=a.order[k];for(let v=0;v<n;v++){if(used>>v&1)continue;let valid=true;for(let h=0;h<k;h++){let q=a.order[h];if(bad[a.pair[u][q]]&b.pair[v][p[q]]){valid=false;break}}if(valid){p[u]=v;if(go(k+1,used|1<<v))return true;p[u]=-1}}return false}if(go(0,0)){w={i,j,p,d:[a.d,b.d],dsA:a.ds,dsB:b.ds};stats[t]=st;break outer}}stats[t]=st;report({t,st,elapsed:Date.now()-t0})}
 return {stats,w,timed,elapsed:Date.now()-t0,shapes:E.shapes.length,compat:E.compat.reduce((a,b)=>a+b.length,0)};
}
function makeCompletion(E){
 const {shapes,ids,mapping,bad}=E,n=7,K=shapes.length,ALL=127,ends=e=>[(e/n)|0,e%n],key=(p,im)=>p.join(",")+":"+im,D=[3,4,8,16];
 const C=Array.from({length:K},()=>new Int16Array(K).fill(-1));
 function combine(a,b){
  if((a.im&(b.em|b.im))||(b.im&(a.em|a.im)))return -1;
  let todo=a.em|b.em,term=a.em^b.em,p=[],adj=new Int8Array(n);
  for(let code of a.p){let [u,v]=ends(code);adj[u]|=1<<v;adj[v]|=1<<u}
  for(let code of b.p){let [u,v]=ends(code);adj[u]|=1<<v;adj[v]|=1<<u}
  while(todo){let reach=todo&-todo,old=0;while(reach!==old){old=reach;for(let u=0;u<n;u++)if(reach>>u&1)reach|=adj[u]}
   let e=reach&term, u=-1,v=-1;for(let j=0;j<n;j++)if(e>>j&1){if(u<0)u=j;else if(v<0)v=j;else return -1}if(v<0)return -1;p.push(u*n+v);todo&=~reach;
  }
  p.sort((a,b)=>a-b);let id=ids.get(key(p,a.im|b.im|(a.em&b.em)));if(id===undefined)throw Error("missing merged shape");return id;
 }
 for(let i=0;i<K;i++)for(let j=i;j<K;j++)C[i][j]=C[j][i]=combine(shapes[i],shapes[j]);
 let nonNeg=C.reduce((a,row)=>a+row.filter(x=>x>=0).length,0);
 let edge=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){let p=u*n+v;edge.push({u,v,id:ids.get(key([p],0)),closes:shapes.flatMap((q,i)=>q.p.length===1&&q.p[0]===p?[i]:[])})}
 let forb=0;for(let d of D)forb|=1<<(d-1);
 function sum(a,b){let z=0;for(let i=1;i<16;i++)if(a>>i&1)z|=b<<i;return z&65535}
 function merge(a,b,p){
  let map=mapping(p),G=b.F.slice(),A=[];
  for(let [i,m] of a.list){let k=map[i],v=a.F[i];G[k]|=v;A.push([k,v])}
  for(let [i,m] of A)for(let [j,v0] of b.list){let k=C[i][j];if(k<0)continue;G[k]|=sum(m,b.F[j])}
  return G;
 }
 function allowed(F,e){for(let i of e.closes)if(F[i]&forb)return false;return true}
 function advance(F,e){let G=F.slice();G[e.id]|=2;for(let i=0;i<K;i++)if(F[i]){let k=C[i][e.id];if(k>=0)G[k]|=(F[i]<<1)&65535}return G}
 let stats={joinProfiles:0,rootCases:0,rootCalls:0,rootEdgeAttempts:0};
 function complete(a,b,p,requireDefect=true,capOrder=Infinity){
 let ds=b.ds.slice();for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);let active=0,zero=[];for(let u=0;u<n;u++)if(ds[u])active|=1<<u;else zero.push(u);let F=merge(a,b,p);stats.joinProfiles++;
 const budget=4;function pop(x){let c=0;for(;x;x&=x-1)c++;return c}
 for(let z=0;z<=zero.length;z++){
  let actual=active;for(let i=0;i<z;i++)actual|=1<<zero[i];
  // Exclude empty graph, singleton, and the 2-vertex single-edge control.
  if(a.d+b.d+pop(actual)<3)continue;
  stats.rootCases++;let seen=new Set;
  function go(A,deg,mask,frozen,spent){
   stats.rootCalls++;let k=mask*128+frozen;if(seen.has(k))return null;seen.add(k);
   let deficit=0,min1=true;for(let u=0;u<n;u++)if(actual>>u&1){deficit+=3-deg[u];if(!deg[u])min1=false}
   if(deficit<=budget&&min1)return {mask,actual,ds:deg,deficit,rootEdges:edge.flatMap((e,j)=>mask>>j&1?[[e.u,e.v]]:[])};
   if(spent>budget)return null;
   let options=Array.from({length:n},()=>[]),lower=spent,chosen=-1,gap=Infinity;
   for(let j=0;j<edge.length;j++){let e=edge[j];if(mask>>j&1)continue;if(!(actual>>e.u&1)||!(actual>>e.v&1)||frozen>>e.u&1||frozen>>e.v&1)continue;if(deg[e.u]===3&&deg[e.v]===3)continue;if(!allowed(A,e))continue;options[e.u].push(j);options[e.v].push(j)}
   for(let u=0;u<n;u++)if((actual>>u&1)&&!(frozen>>u&1)&&deg[u]<3){let cand=options[u];if(!deg[u]&&!cand.length)return null;lower+=Math.max(0,3-deg[u]-cand.length);let slack=cand.length-(3-deg[u]);if(slack<gap){gap=slack;chosen=u}}
   if(lower>budget||chosen<0)return null;
   if(deg[chosen]>0&&spent+3-deg[chosen]<=budget){let r=go(A,deg,mask,frozen|1<<chosen,spent+3-deg[chosen]);if(r)return r}
   for(let j of options[chosen]){let e=edge[j],d=deg.slice();d[e.u]=Math.min(3,d[e.u]+1);d[e.v]=Math.min(3,d[e.v]+1);stats.rootEdgeAttempts++;let r=go(advance(A,e),d,mask|1<<j,frozen,spent);if(r)return r}
   return null;
  }
  let r=go(F,ds,0,0,0);if(r)return r;
 }
 return null;
 }
 return {C,nonNeg,edge,merge,allowed,advance,stats,complete};
}
function scanOneDefect(S,minSum=0,maxSum=18,time=180000,minOrder=0,report=()=>{}){
 let E=makeJoinEngine(S),M=makeCompletion(E),{bad,full}=E,n=7,t0=Date.now(),stats={},w=null,timed=false;
 outer:for(let t=maxSum;t>=minSum;t--){
  let st={pairs:0,nodes:0,basicBijections:0,joinSurvivors:0,rootWinners:0,skippedSymmetry:0};
  for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){
   let a=S[i],b=S[j];if(a.d+b.d!==t)continue;if((st.pairs&511)===0&&Date.now()-t0>time){stats[t]=st;timed=true;break outer}st.pairs++;
   let p=Array(n).fill(-1),order=[...a.order].sort((u,v)=>Number(!!a.ds[v])-Number(!!a.ds[u]));
   function go(k,used,lastAZ=-1){
    st.nodes++;if(k===n){st.basicBijections++;if(!full(a,b,p))return null;st.joinSurvivors++;let r=M.complete(a,b,p,true,minOrder);if(r){st.rootWinners++;return r}return null}
    let u=order[k],usedEmpty=false;
    for(let v=0;v<n;v++){
     if(used>>v&1)continue;
     if(!a.ds[u]&&v<=lastAZ){st.skippedSymmetry++;continue}
     if(!b.ds[v]){if(usedEmpty){st.skippedSymmetry++;continue}usedEmpty=true}
     let valid=true;for(let h=0;h<k;h++){let q=order[h];if(bad[a.pair[u][q]]&b.pair[v][p[q]]){valid=false;break}}
     if(valid){p[u]=v;let r=go(k+1,used|1<<v,a.ds[u]?lastAZ:v);if(r)return r;p[u]=-1}
    }return null
   }
   let r=go(0,0);if(r){w={i,j,p:p.slice(),d:[a.d,b.d],dsA:a.ds,dsB:b.ds,completion:r};stats[t]=st;break outer}
  }
  stats[t]=st;report({t,st,completion:{...M.stats},elapsed:Date.now()-t0});
 }
 return {stats,w,timed,completion:M.stats,elapsed:Date.now()-t0,nonNeg:M.nonNeg};
}
const report=x=>console.error(JSON.stringify(x));
const cap=Number(process.env.TIME_CAP_MS||600000),r=verify(7,16,true,100000,cap,false);
if(!r.complete||!r.transitionGraph.acyclic||r.transitionGraph.maxSteps!==18)throw Error("ordinary closure not complete");
const states=r.statesData;delete r.statesData;
const high=backtrackTwoSided(states,20,36);
if(high.w||Object.keys(high.stats).length!==17)throw Error("high-depth screen incomplete");
const level19=scanFull(states,19,19,cap,report);
if(level19.w||level19.timed||!level19.stats[19])throw Error("level 19 incomplete");
const roots=scanOneDefect(states,0,18,cap,0,report);
console.log(JSON.stringify({ordinary:r,high,level19,roots},null,2));
if(roots.timed||roots.w||Object.keys(roots.stats).length!==19)process.exitCode=1;
