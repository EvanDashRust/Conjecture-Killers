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
  // p maps a's labels to b's; positive degree means an actual bag vertex.
  let ds=b.ds.slice();for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);let active=0,zero=[];for(let u=0;u<n;u++)if(ds[u])active|=1<<u;else zero.push(u);let F=merge(a,b,p);stats.joinProfiles++;
  for(let z=0;z<=zero.length;z++){
   let actual=active;for(let i=0;i<z;i++)actual|=1<<zero[i];
   if(a.d+b.d+actual.toString(2).replace(/0/g,"").length<capOrder)continue;
   let qs=[];if(!requireDefect)qs.push(-1);else{for(let u=0;u<n;u++)if((actual>>u&1)&&ds[u]<3)qs.push(u)}
   for(let q of qs){
    stats.rootCases++;let target=Array.from({length:n},(_,i)=>actual>>i&1?(i===q?2:3):0),seen=new Set;
    function go(A,deg,mask){
     stats.rootCalls++;if(seen.has(mask))return null;seen.add(mask);
     let chosen=-1,best=null,gap=Infinity;
     for(let u=0;u<n;u++)if(deg[u]<target[u]){
      let cand=[];for(let j=0;j<edge.length;j++){let e=edge[j];if(e.u!==u&&e.v!==u)continue;if(mask>>j&1)continue;let v=e.u===u?e.v:e.u;if(!(actual>>v&1)||(v===q&&deg[v]>=2))continue;if(allowed(A,e))cand.push(j)}
      let slack=cand.length-(target[u]-deg[u]);if(slack<0)return null;if(slack<gap){gap=slack;chosen=u;best=cand}
     }
     if(chosen<0)return {mask,q,actual,ds:deg};
     for(let j of best){let e=edge[j],d=deg.slice();d[e.u]=Math.min(3,d[e.u]+1);d[e.v]=Math.min(3,d[e.v]+1);stats.rootEdgeAttempts++;let r=go(advance(A,e),d,mask|1<<j);if(r)return r}return null;
    }
    let r=go(F,ds,0);if(r)return {...r,rootEdges:edge.flatMap((e,j)=>r.mask>>j&1?[[e.u,e.v]]:[])};
   }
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
    st.nodes++;if(k===n){st.basicBijections++;if(!full(a,b,p)){audit.reject(i,j,p);return null}st.joinSurvivors++;let r=audit.check(i,j,p,a,b,E,M);if(r){st.rootWinners++;return r}return null}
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
// Literal physical path-system and cycle audit; no shape transition reuse.
function materialize(n,steps){
 let bag=Array(n).fill(-1),G=[];
 function ensure(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}
 for(let t of steps){let a=ensure(t.x);for(let v of t.ns){let b=ensure(v);if(a===b||G[a].includes(b))throw Error("duplicate physical edge");G[a].push(b);G[b].push(a)}for(let u=0;u<n;u++)if(t.gone>>u&1)bag[u]=-1;if(t.order)bag=t.order.map(u=>bag[u])}
 return {G,bag};
}
function pc(x){let k=0;for(;x;x&=x-1)k++;return k}
function literalProfile(G,bag,n=7,limit=16){
 if(G.length>30)throw Error("literal mask size");
 let paths=[],site=new Int8Array(G.length).fill(-1),P=new Map,byPair=new Map;
 for(let i=0;i<n;i++)if(bag[i]>=0)site[bag[i]]=i;
 for(let a=0;a<n;a++)if(bag[a]>=0){
  let sets=Array.from({length:n},()=>new Set);
  function dfs(v,mask,len){let b=site[v];if(b>a)sets[b].add(mask);if(len>=limit-1)return;for(let w of G[v])if(!(mask>>w&1))dfs(w,mask|1<<w,len+1)}
  dfs(bag[a],1<<bag[a],0);
  for(let b=a+1;b<n;b++)if(sets[b].size){let p=a*n+b,A=[];for(let mask of sets[b]){let im=0;for(let u=0;u<n;u++)if(u!==a&&u!==b&&bag[u]>=0&&(mask>>bag[u]&1))im|=1<<u;A.push({mask,im,len:pc(mask)-1})}byPair.set(p,A);paths.push({p,A})}
 }
 function rec(k,used,im,l,p){for(let j=k;j<paths.length;j++){let {p:q,A}=paths[j];for(let w of A){if((used&w.mask)||l+w.len>=limit)continue;let ps=[...p,q],I=im|w.im,L=l+w.len,key=ps.join(",")+":"+I;P.set(key,(P.get(key)||0)|(1<<L));rec(j+1,used|w.mask,I,L,ps)}}}
 rec(0,0,0,0,[]);
 return {P,byPair,ds:bag.map(v=>v<0?0:Math.min(3,G[v].length))};
}
function forbiddenCycle(G,targets){let max=Math.max(...targets),T=new Set(targets);for(let s=0;s<G.length;s++){function dfs(v,mask,len){for(let w of G[v]){if(w===s){if(len>=2&&T.has(len+1))return true;continue}if(w<s||(mask>>w&1)||len>=max-1)continue;if(dfs(w,mask|1<<w,len+1))return true}return false}if(dfs(s,1<<s,0))return true}return false}
function stateMap(s){return new Map(s.fs.map(e=>[e.p.join(",")+":"+e.im,e.m>>>0]))}
function same(A,B){if(A.size!==B.size)return false;for(let [k,v] of A)if(B.get(k)!==v>>>0)return false;return true}
function shapeRecords(P){return [...P].map(([k,m])=>{let [p,im]=k.split(":");return {p:p.split(",").map(Number),im:Number(im),m:m>>>0}})}
function invariant(ds,P){let t=shapeRecords(P).map(e=>e.p.length+":"+pc(e.im)+":"+e.m).sort();return ds.slice().sort((a,b)=>a-b).join("")+"|"+t.join(",")}
function labelEquivalent(dsA,PA,dsB,PB,n=7){
 if(PA.size!==PB.size)return false;let a=shapeRecords(PA),b=shapeRecords(PB),p=Array(n).fill(-1);
 function roles(ds,fs){let r=Array.from({length:n},(_,i)=>[ds[i],0,0,0,0]),pair=Array.from({length:n},()=>new Uint16Array(n));for(let e of fs){let em=0;for(let x of e.p){let u=(x/n)|0,v=x%n;em|=1<<u|1<<v;if(e.p.length===1)pair[u][v]=pair[v][u]=pair[u][v]|e.m}for(let u=0;u<n;u++){if(em>>u&1){r[u][1]++;r[u][2]+=pc(e.m)}if(e.im>>u&1){r[u][3]++;r[u][4]+=pc(e.m)}}}return {r:r.map(x=>x.join(":")),pair}}
 let A=roles(dsA,a),B=roles(dsB,b),opts=A.r.map(x=>B.r.flatMap((y,j)=>x===y?[j]:[])),order=Array.from({length:n},(_,i)=>i).sort((i,j)=>opts[i].length-opts[j].length);
 function go(k,used){if(k===n){for(let e of a){let pairs=e.p.map(x=>{let u=p[(x/n)|0],v=p[x%n];return Math.min(u,v)*n+Math.max(u,v)}).sort((a,b)=>a-b),im=0;for(let u=0;u<n;u++)if(e.im>>u&1)im|=1<<p[u];if(PB.get(pairs.join(",")+":"+im)!==e.m)return false}return true}
  let u=order[k];for(let v of opts[u])if(!(used>>v&1)){let ok=true;for(let h=0;h<k;h++){let q=order[h];if(A.pair[u][q]!==B.pair[v][p[q]]){ok=false;break}}if(ok){p[u]=v;if(go(k+1,used|1<<v))return true;p[u]=-1}}return false}
 return go(0,0)
}
function independentClosure(n,limit,triangleFree,samples,report=()=>{}){
 let targets=[4,8,16,32].filter(x=>x<=limit);if(triangleFree)targets.unshift(3);let states=[],bank=new Map,records=0,candidates=0,accepted=0;
 for(let s of samples){let a=materialize(n,s.steps),p=literalProfile(a.G,a.bag,n,limit),P=stateMap(s);if(!same(p.P,P)||p.ds.join("")!==s.ds.join(""))throw Error("profile mismatch "+s.id);if(forbiddenCycle(a.G,targets))throw Error("representative contains target "+s.id);records+=P.size;let k=invariant(s.ds,P),A=bank.get(k)||[];A.push({ds:s.ds,P});bank.set(k,A);states.push({...a,p,id:s.id})}
 for(let {G,bag,p,id} of states){
  let ds=p.ds,xs=ds.flatMap((d,i)=>d?[i]:[]),empty=ds.indexOf(0);if(empty>=0)xs.push(empty);
  for(let x of xs){
   let active=[],z=[];for(let u=0;u<n;u++)if(u!==x)(ds[u]?active:z).push(u);
   for(let m=0;m<(1<<active.length);m++)for(let k=0;k<=z.length;k++){let ns=active.filter((_,i)=>m>>i&1).concat(z.slice(0,k));if(ns.length+ds[x]<3)continue;candidates++;let reject=false;
    for(let i=0;i<ns.length&&!reject;i++){let u=ns[i],p1=Math.min(u,x)*n+Math.max(u,x);for(let q of p.byPair.get(p1)||[])if(targets.includes(q.len+1)){reject=true;break}for(let j=0;j<i&&!reject;j++){let v=ns[j],p2=Math.min(u,v)*n+Math.max(u,v);for(let q of p.byPair.get(p2)||[])if(!(q.im>>x&1)&&targets.includes(q.len+2)){reject=true;break}}}if(reject)continue;
    accepted++;let H=G.map(a=>a.slice()),B=bag.slice();let ensure=i=>{if(B[i]<0){B[i]=H.length;H.push([])}return B[i]};let a=ensure(x);for(let u of ns){let b=ensure(u);H[a].push(b);H[b].push(a)}B[x]=-1;
    let q=literalProfile(H,B,n,limit);if(q.ds.every(d=>d===0||d===3))throw Error("completed graph");let A=bank.get(invariant(q.ds,q.P))||[];if(!A.some(s=>labelEquivalent(q.ds,q.P,s.ds,s.P,n)))throw Error("missing successor "+id);
   }
  }
  if(id%100===0)report({id,candidates,accepted});
 }
 return {states:states.length,records,bank:bank.size,candidates,accepted,complete:true};
}
function makeJoinedAudit(samples){
 const R=samples.map(s=>materialize(7,s.steps)),n=7,T=new Set([2,3,7,15]),edges=[];
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)edges.push([u,v]);
 let stats={physicalRejectSamples:0,physicalJoinSamples:0,mergedRecordSamples:0,allJoined:0,rootCases:0,rootCalls:0,edgeAttempts:0};
 function build(i,j,p){let H=Array.from({length:n},()=>[]);for(let [s,map] of [[R[i],p],[R[j],[0,1,2,3,4,5,6]]]){let L=Array(s.G.length).fill(-1);for(let u=0;u<n;u++)if(s.bag[u]>=0)L[s.bag[u]]=map[u];for(let u=0;u<L.length;u++)if(L[u]<0){L[u]=H.length;H.push([])}for(let u=0;u<s.G.length;u++)for(let v of s.G[u])if(u<v){let a=L[u],b=L[v];if(H[a].includes(b))throw Error("physical duplicate join");H[a].push(b);H[b].push(a)}}return H}
 function wouldClose(H,u,v){function dfs(a,seen,l){if(a===v)return T.has(l);if(l>=15)return false;for(let w of H[a])if(!(seen>>w&1)&&dfs(w,seen|1<<w,l+1))return true;return false}return dfs(u,1<<u,0)}
 function literalRoot(H){
  let active=0,Z=[],deg=Array.from({length:n},(_,i)=>Math.min(3,H[i].length)),initial=0,budget=4;
  for(let u=0;u<n;u++)if(deg[u])active|=1<<u;else Z.push(u);
  for(let j=0;j<edges.length;j++){let [u,v]=edges[j];if(!wouldClose(H,u,v))initial|=1<<j}
  function pop(x){let c=0;for(;x;x&=x-1)c++;return c}
  for(let z=0;z<=Z.length;z++){
   let actual=active;for(let i=0;i<z;i++)actual|=1<<Z[i];if(H.length-n+pop(actual)<3)continue;
   stats.rootCases++;let seen=new Set;
   function go(d,mask,frozen,spent){stats.rootCalls++;let key=mask*128+frozen;if(seen.has(key))return false;seen.add(key);
    let deficit=0,min1=true;for(let u=0;u<n;u++)if(actual>>u&1){deficit+=3-d[u];if(!d[u])min1=false}
    if(deficit<=budget&&min1)return true;
    let opts=Array.from({length:n},()=>[]),chosen=-1,lower=spent;
    for(let j=0;j<edges.length;j++){let [u,v]=edges[j];if(!(initial>>j&1)||(mask>>j&1)||!(actual>>u&1)||!(actual>>v&1)||frozen>>u&1||frozen>>v&1||(d[u]===3&&d[v]===3))continue;opts[u].push(j);opts[v].push(j)}
    for(let u=0;u<n;u++)if((actual>>u&1)&&!(frozen>>u&1)&&d[u]<3){if(!d[u]&&!opts[u].length)return false;lower+=Math.max(0,3-d[u]-opts[u].length);if(chosen<0)chosen=u}
    if(lower>budget||chosen<0)return false;
    if(d[chosen]&&spent+3-d[chosen]<=budget&&go(d,mask,frozen|1<<chosen,spent+3-d[chosen]))return true;
    for(let j of opts[chosen]){let [u,v]=edges[j];if(wouldClose(H,u,v))continue;stats.edgeAttempts++;let D=d.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);H[u].push(v);H[v].push(u);let r=go(D,mask|1<<j,frozen,spent);H[u].pop();H[v].pop();if(r)return true}return false;
   }
   if(go(deg,0,0,0))return true;
  }
  return false;
 }
 let rejects=0;
 function reject(i,j,p){rejects++;if(rejects%1999!==0)return;if(!forbiddenCycle(build(i,j,p),[4,8,16]))throw Error("false positive alternating cycle "+i+" "+j);stats.physicalRejectSamples++}
 function check(i,j,p,a,b,E,M){
  let H=build(i,j,p);stats.allJoined++;if(H.length>30)throw Error("audit mask capacity");
  if(stats.allJoined%97===1){if(forbiddenCycle(H,[3,4,8,16]))throw Error("false negative alternating cycle");stats.physicalJoinSamples++;let q=literalProfile(H,[0,1,2,3,4,5,6],7,16),F=M.merge(a,b,p);let k=0;for(let [key,m] of q.P){let id=E.ids.get(key);if(id===undefined||F[id]!==m)throw Error("merged path record mismatch");k++}if(F.filter(x=>x).length!==k)throw Error("extra merged path record");stats.mergedRecordSamples+=k}
  if(literalRoot(H))throw Error("literal degree-two root winner "+i+" "+j);return null;
 }
 return {reject,check,stats};
}
const report=x=>console.error(JSON.stringify(x));
const cap=Number(process.env.TIME_CAP_MS||600000),r=verify(7,16,true,100000,cap,true);
if(!r.complete||!r.transitionGraph.acyclic||r.transitionGraph.maxSteps!==18)throw Error("ordinary closure not complete");
const audit=makeJoinedAudit(r.samples);
const result=scanOneDefect(r.statesData,0,18,cap,0,report);
console.log(JSON.stringify({result,audit:audit.stats},null,2));
if(result.timed||result.w||Object.keys(result.stats).length!==19)process.exitCode=1;
