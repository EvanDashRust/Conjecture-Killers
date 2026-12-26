// Exact cubic pathwidth automaton with delayed bag edges, physical path-family masks.
// A state uses n = width+1 slots; saturated cubic vertices are forgotten immediately.
// Triangle-free mode includes C3 in targets. No joins of decomposition subtrees.
function verify(n,limit,triangleFree,cap,timeMs,measure=false,allDegrees=true,resume=null) {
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

// Exact join of two rooted partials, using the same physical path-family rules.
const C=Array.from({length:shape.length},()=>new Int16Array(shape.length).fill(-1)),cycles=Array.from({length:shape.length},()=>[]);
function components(a,b){let todo=a.em|b.em,term=a.em^b.em,p=[],adj=new Uint16Array(n);for(let code of a.p){let [u,v]=ends(code);adj[u]|=1<<v;adj[v]|=1<<u}for(let code of b.p){let [u,v]=ends(code);adj[u]|=1<<v;adj[v]|=1<<u}let cc=0,cyclic=0;
 while(todo){let reach=todo&-todo,old=0;while(reach!==old){old=reach;for(let u=0;u<n;u++)if(reach>>u&1)reach|=adj[u]}cc++;let e=reach&term,u=-1,v=-1;for(let j=0;j<n;j++)if(e>>j&1){if(u<0)u=j;else if(v<0)v=j;else throw Error("matching union degree");}if(u<0)cyclic++;else{if(v<0)throw Error("odd path endpoints");p.push(pair(u,v))}todo&=~reach}
 return{p,cc,cyclic};
}
for(let i=0;i<shape.length;i++)for(let j=i;j<shape.length;j++){let a=shape[i],b=shape[j];if((a.im&b.use)||(b.im&a.use))continue;let r=components(a,b);if(a.em===b.em&&r.cc===1&&r.cyclic===1){cycles[i].push(j);if(i!==j)cycles[j].push(i)}if(r.cyclic)continue;r.p.sort((a,b)=>a-b);let k=ids.get(shapeKey(r.p,a.im|b.im|(a.em&b.em)));if(k===undefined)throw Error("missing join shape");C[i][j]=C[j][i]=k}
const badCache=new Map;function reverse32(x){x=((x>>>1)&0x55555555)|((x&0x55555555)<<1);x=((x>>>2)&0x33333333)|((x&0x33333333)<<2);x=((x>>>4)&0x0f0f0f0f)|((x&0x0f0f0f0f)<<4);x=((x>>>8)&0x00ff00ff)|((x&0x00ff00ff)<<8);return((x>>>16)|(x<<16))>>>0}function badMask(m){let z=badCache.get(m);if(z!==undefined)return z;let r=reverse32(m);z=0;for(let d of targets)z|=d===32?(r<<1):r>>>(31-d);z=(z&MASK&~1)>>>0;badCache.set(m,z);return z}
function sum(a,b){let z=0;for(let i=1;i<limit;i++)if(a>>>i&1)z|=b<<i;return(z&MASK)>>>0}
function prep(s){if(s.J)return s.J;let F=new Uint32Array(shape.length),P=Array.from({length:n},()=>new Uint32Array(n)),Q=Array.from({length:n},()=>new Uint32Array(n)),list=s.fs;for(let [i,m] of s.fs){F[i]=m;let q=shape[i];if(q.p.length===1){let [u,v]=ends(q.p[0]);Q[u][v]|=m;Q[v][u]|=m;if(!q.im)P[u][v]=P[v][u]=m}}let order=Array.from({length:n},(_,i)=>i).sort((u,v)=>Number(!!s.ds[v])-Number(!!s.ds[u])||P[v].filter(x=>x).length-P[u].filter(x=>x).length);let counts=new Uint8Array(2*limit),limits=new Uint8Array(2*limit).fill(n*(n-1)/2);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let l=1;l<limit;l++){if(P[u][v]>>l&1)counts[l]++;if(Q[u][v]>>l&1)counts[limit+l]++}for(let l=1;l<limit;l++)for(let d of targets){let k=d-l;if(k>0&&k<limit){limits[l]=Math.min(limits[l],n*(n-1)/2-counts[limit+k]);limits[limit+l]=Math.min(limits[limit+l],n*(n-1)/2-counts[k])}}s.J={F,P,Q,list,order,counts,limits};return s.J}
let joinPairs=0,joinNodes=0,weakJoins=0,strongJoins=0,joinNew=0,starNew=0;

// Exact automorphisms act on relative join labelings. A global lexicographic minimum
// in each double orbit satisfies both source and target stabilizer conditions.
let autoCount=0,autoStates=0,orbitSkips=0,propagationSkips=0,countRejects=0;
function symmetry(s,J){
 if(J.orbits)return J.orbits;
 let role=Array.from({length:n},(_,u)=>[s.ds[u],0,0,0,0]),P=Array.from({length:n},()=>new Uint32Array(n));
 for(let [i,m] of J.list){let q=shape[i];if(q.p.length===1){let [u,v]=ends(q.p[0]);P[u][v]|=m;P[v][u]|=m}for(let u=0;u<n;u++){if(q.em>>u&1){role[u][1]++;role[u][2]+=pc(m)}if(q.im>>u&1){role[u][3]++;role[u][4]+=pc(m)}}}
 let keys=role.map(a=>a.join(":")),opts=keys.map(k=>keys.flatMap((x,u)=>x===k?[u]:[])),order=Array.from({length:n},(_,u)=>u).sort((u,v)=>opts[u].length-opts[v].length),p=Array(n).fill(-1);
 let orbits=new Uint8Array((1<<n)*n),count=0;
 function go(k,used){if(k===n){let map=moveMap(p.map((_,v)=>p.indexOf(v)));for(let [i,m] of J.list)if(J.F[remap(i,p,map)]!==m)return;count++;let fix=0;for(let u=0;u<n;u++)if(p[u]===u)fix|=1<<u;for(let f=fix;;f=(f-1)&fix){for(let u=0;u<n;u++)orbits[f*n+u]|=1<<p[u];if(!f)break}return}
  let u=order[k];for(let v of opts[u])if(!(used>>v&1)){let ok=true;for(let h=0;h<k;h++){let q=order[h];if(P[u][q]!==P[v][p[q]]){ok=false;break}}if(ok){p[u]=v;go(k+1,used|1<<v);p[u]=-1}}}
 go(0,0);if(!count)throw Error("missing identity");J.orbits=orbits;J.automorphisms=count;autoStates++;autoCount+=count;return orbits;
}
function forbiddenNeighbors(J,v,m,all=false){if(!m)return 0;let x=0,R=(all?J.Q:J.P)[v];for(let w=0;w<n;w++)if(m&R[w])x|=1<<w;return x}

function joinStates(a,b,callback){
 let A=prep(a),B=prep(b);joinPairs++;for(let l=1;l<2*limit;l++)if(B.counts[l]>A.limits[l]){countRejects++;return}let p=Array(n).fill(-1),AO=symmetry(a,A),BO=symmetry(b,B);
 function candidate(){
  weakJoins++;let inv=p,map=moveMap(p.map((_,v)=>p.indexOf(v))),r=[];
  for(let [i,m] of A.list){let j=remap(i,inv,map),bm=badMask(m);if(bm)for(let k of cycles[j])if(bm&B.F[k])return;r.push([j,m])}
  strongJoins++;let G=new Map(b.fs),ds=b.ds.slice();
  for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);
  for(let [i,m] of r){G.set(i,((G.get(i)||0)|m)>>>0);for(let [j,v] of B.list){let k=C[i][j];if(k>=0){let z=sum(m,v);if(z)G.set(k,((G.get(k)||0)|z)>>>0)}}}
  callback(ds,G,p);
 }
 let prefix=[0];for(let k=0;k<n;k++)prefix.push(prefix[k]|1<<A.order[k]); 
 function go(k,used,avail){joinNodes++;if(k===n){candidate();return}let u=A.order[k],mask=avail[u]&~used,orbA=AO[prefix[k]*n+u];for(let M=mask;M;M&=M-1){let bit=M&-M,v=31-Math.clz32(bit),orbB=BO[used*n+v];if(bit!==(orbB&-orbB)){orbitSkips++;continue}let next=avail.slice(),ok=true,union=0;for(let h=k+1;h<n;h++){let w=A.order[h],forb=forbiddenNeighbors(B,v,badMask(A.P[u][w]),true)|forbiddenNeighbors(B,v,badMask(A.Q[u][w])),m=next[w]&~(bit|forb);if(orbA>>w&1)m&=~((1<<(v+1))-1);next[w]=m;if(!m){ok=false;break}union|=m}if(!ok||pc(union)<n-k-1){propagationSkips++;continue}p[u]=v;go(k+1,used|bit,next);p[u]=-1}}
 go(0,0,Array(n).fill(ALL));
}

 const init=canon(Array(n).fill(0),new Map),queue=[init],seen=new Map([[init.key,0]]);let graphEdges=[],expand=0,steps=0,accepted=0,byDepth={},winner=null,complete=false,stopped="";
 init.depth=0;init.parent=null;
 function pack(q){return q.ds.join('')+'|'+q.depth+'|'+[...q.fs].map(([i,m])=>(i*(limit===32?4294967296:65536)+(m>>>0)).toString(36)).join('.')+'|'+JSON.stringify(q.parent)}
 function hash(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
 function restore(t){
  if(t===null)return init;
  let ds,F,depth;
  if(t.join){let a=queue[t.join[0]],b=queue[t.join[1]],p=t.p,order=p.map((_,v)=>p.indexOf(v)),map=moveMap(order),B=prep(b),R=[];ds=b.ds.slice();F=new Map(b.fs);
   for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);
   for(let [i,m] of a.fs){let j=remap(i,p,map);for(let k of cycles[j])if(badMask(m)&B.F[k])throw Error("invalid checkpoint join");R.push([j,m])}
   for(let [i,m] of R){F.set(i,((F.get(i)||0)|m)>>>0);for(let [j,v] of b.fs){let k=C[i][j];if(k>=0){let z=sum(m,v);if(z)F.set(k,((F.get(k)||0)|z)>>>0)}}}depth=Math.max(a.depth,b.depth)+1;
  }else{let a=queue[t.i];F=a.fs;ds=a.ds.slice();for(let v of t.ns){F=addEdge(F,t.x,v);if(F===null)throw Error("invalid checkpoint star");ds[v]=Math.min(3,ds[v]+1)}if(ds[t.x]+t.ns.length<3)throw Error("checkpoint degree");ds[t.x]=0;let project=forgetMap(t.gone),G=new Map;for(let [i,m] of F){let j=project[i];if(j>=0)G.set(j,((G.get(j)||0)|m)>>>0)}F=G;depth=a.depth+1}
  let q=canon(ds,F);q.depth=depth;q.parent=t;return q;
 }
 let resumeFrom=0;if(resume){queue.length=0;seen.clear();if(resume.parents){for(let [t,h] of resume.parents){let q=restore(t);if(hash(pack(q))!==h)throw Error("checkpoint state hash mismatch "+queue.length);if(seen.has(q.key))throw Error("duplicate checkpoint");seen.set(q.key,queue.length);queue.push(q)}}else{for(let line of resume.lines){let [ds0,depth0,field,par]=line.split('|');let ds=[...ds0].map(Number),F=new Map;for(let x of field?field.split('.'):[]){let v=parseInt(x,36);F.set(Math.floor(v/(limit===32?4294967296:65536)),v%(limit===32?4294967296:65536))}let enc=[...F].map(([i,m])=>i*4294967296+(m>>>0)).sort((a,b)=>a-b);let key=ds0+'|'+enc.join(',');if(seen.has(key))throw Error('duplicate checkpoint state');seen.set(key,queue.length);queue.push({key,ds,fs:F,depth:Number(depth0),parent:JSON.parse(par)})}}resumeFrom=Math.max(0,resume.expanded-1);expand=resumeFrom;}

 function options(ds,x){let a=[],z=[];for(let i=0;i<n;i++)if(i!==x)(ds[i]?a:z).push(i);
  const lo=Math.max(0,3-ds[x]);let N=[];
  function pick(j,p,need){if(need===0){N.push(p);return}for(let i=j;i<=a.length-need;i++)pick(i+1,[...p,a[i]],need-1)}
  for(let k=lo;k<=n-1;k++)for(let p=0;p<=Math.min(k,a.length);p++){let q=k-p;if(q>z.length)continue;let old=N.length;pick(0,[],p);for(let i=old;i<N.length;i++)N[i]=[...N[i],...z.slice(0,q)]}
  return N;
 }
 outer:for(let i=resumeFrom;i<queue.length;i++){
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
   let q=canon(ds,G);if(!seen.has(q.key)){q.depth=s.depth+1;q.parent={i,x,ns,gone,order:q.order};seen.set(q.key,queue.length);queue.push(q);starNew++}let j=seen.get(q.key);row.set(j,1)
  }

// Every unordered pair is joined once, at expansion of its later-discovered state.
// Empty ordinary state is identity and cannot yield a new profile.
  if(i>0)for(let j=1;j<=i;j++){
   if(queue.length>cap||Date.now()-t0>timeMs){stopped=queue.length>cap?"state cap":"time cap";break outer}
   joinStates(s,queue[j],(ds,F,p)=>{
    if(winner)return;
    if(ds.every(d=>d===0||d===3)){winner={join:[i,j],p:p.slice(),depth:Math.max(s.depth,queue[j].depth)+1};return}
    let q=canon(ds,F);if(!seen.has(q.key)){q.depth=Math.max(s.depth,queue[j].depth)+1;q.parent={join:[i,j],p:p.slice(),order:q.order};seen.set(q.key,queue.length);queue.push(q);joinNew++}
   });if(winner)break outer;
  }

  if(i%100===0)report({expanded:i+1,states:queue.length,steps,accepted,depth:s.depth,joinPairs,joinNodes,weakJoins,strongJoins,starNew,joinNew,elapsed:Date.now()-t0});
  if(i+1===queue.length)complete=true;
 }
 const result={n,width:n-1,limit,triangleFree,allDegrees,shapes:shape.length,expanded:expand,states:queue.length,steps,accepted,complete:complete&&!winner&&!stopped,stopped,winner,depth:queue.reduce((a,q)=>Math.max(a,q.depth),0),byDepth,joinPairs,joinNodes,weakJoins,strongJoins,starNew,joinNew,cycleShapes:cycles.reduce((a,b)=>a+b.length,0),joinShapes:C.reduce((a,b)=>a+b.filter(x=>x>=0).length,0),autoStates,autoCount,orbitSkips,propagationSkips,countRejects,resumeFrom,elapsed:Date.now()-t0};
 if(winner)result.witnessStates=queue.map(q=>q.parent);
 if(false&&result.complete){
 let deg=Array(queue.length).fill(0);for(let row of graphEdges)for(let j of row.keys())deg[j]++;
 let W=[];for(let i=0;i<deg.length;i++)if(!deg[i])W.push(i);
 let depth=Array(queue.length).fill(-Infinity);depth[0]=0;
 for(let i=0;i<W.length;i++){let a=W[i];for(let [b,g] of graphEdges[a]){depth[b]=Math.max(depth[b],depth[a]+1);if(!--deg[b])W.push(b)}}
 result.transitionGraph={edges:graphEdges.reduce((s,x)=>s+x.size,0),acyclic:W.length===queue.length,topological:W.length};
 if(W.length===queue.length){result.transitionGraph.maxSteps=Math.max(...depth);result.transitionGraph.maxPhysicalOrder=Math.max(...depth.map((w,i)=>w+queue[i].ds.filter(x=>x).length));}
 }
 if(false&&measure){
  const ids=Array.from({length:queue.length},(_,i)=>i);
  result.samples=ids.map(id=>{let s=queue[id],steps=[],k=id;while(queue[k].parent){steps.push(queue[k].parent);k=queue[k].parent.i}return{id,steps:steps.reverse(),ds:s.ds,fs:[...s.fs].map(([i,m])=>({p:shape[i].p,im:shape[i].im,m}))}});
 }
 if(measure)result.checkpoint={expanded:expand,parents:queue.map(q=>[q.parent,hash(pack(q))])};
 if(measure===true)result.statesData=queue.map((q,i)=>({id:i,parent:q.parent,ds:q.ds,fs:[...q.fs].map(([i,m])=>({p:shape[i].p,im:shape[i].im,m}))}));

// Complete small-cut port profiles from exact root-edge-updated linear-forest records.
const types=new Map;let eligible=0,visits=0,rootSets=0;const rootEdges=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)rootEdges.push([u,v]);
function familyMask(F,p,avoid=0){let em=0;for(let e of p){let [u,v]=ends(e);em|=1<<u|1<<v}let free=ALL&~(em|avoid),m=0;let pp=p.slice().sort((a,b)=>a-b);for(let im=free;;im=(im-1)&free){let id=ids.get(shapeKey(pp,im));if(id!==undefined)m|=F.get(id)||0;if(!im)break}return m>>>0}


function portProfile(F,roots,caps){
 let groups=[1,2,3,4].map(c=>roots.filter((u,i)=>caps[i]===c)),best=null;
 const total=caps.reduce((a,b)=>a+b,0),matchings=[[0,1,2,3],[0,2,1,3],[0,3,1,2]];
 function two(a,b,c,d){if(a===b&&c===d)return a!==c?1:0;if(a===b){if(a===c||a===d)return 0;return familyMask(F,[pair(c,d)],1<<a)}if(c===d){if(c===a||c===b)return 0;return familyMask(F,[pair(a,b)],1<<c)}if(a===c||a===d||b===c||b===d)return 0;return familyMask(F,[pair(a,b),pair(c,d)])}
 function ordered(O){let cap=O.map(u=>caps[roots.indexOf(u)]),P=O.map(u=>O.map(v=>u===v?1:familyMask(F,[pair(u,v)]))),stubs=O.flatMap((u,i)=>Array(cap[i]).fill(u)),four=total===4?matchings.map(m=>two(...m.map(j=>stubs[j]))):[];let k=cap.join(",")+"|"+P.flat().join(",")+"|"+four.join(",");return {key:k,caps:cap,masks:P,four,rootOrder:O}}
 function perm(a,p,f){if(!a.length){f(p);return}for(let i=0;i<a.length;i++)perm(a.filter((_,j)=>j!==i),[...p,a[i]],f)}
 function visit(i,O){if(i===groups.length){let q=ordered(O);if(!best||q.key<best.key)best=q;return}perm(groups[i],[],p=>visit(i+1,[...O,...p]))}visit(0,[]);return best
}

for(let i=0;i<queue.length;i++){let q=queue[i],active=0,Z=[];for(let u=0;u<n;u++)if(q.ds[u])active|=1<<u;else Z.push(u);for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];rootSets++;let order=depthBounds[i]+pc(actual);

 function scan(start,F,ds,mask){visits++;let verts=Array.from({length:n},(_,u)=>u).filter(u=>actual>>u&1),min=verts.map(u=>Math.max(0,3-ds[u])),def=min.reduce((a,b)=>a+b,0);
 if(def<=4&&verts.length){for(let total=Math.max(3,def);total<=4;total++){function alloc(j,left,C){if(j===verts.length){if(left)return;let roots=verts.filter((_,i)=>C[i]>0),caps=C.filter(x=>x>0);if(!roots.length)return;eligible++;let p=portProfile(F,roots,caps),t=types.get(p.key);if(!t)t={caps:p.caps,masks:p.masks,four:p.four,count:0,min:order,max:order,example:{state:i,actual,rootEdges:rootEdges.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.rootOrder}};if(order<t.min){t.min=order;t.example={state:i,actual,rootEdges:rootEdges.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.rootOrder}}t.max=Math.max(t.max,order);t.count++;types.set(p.key,t);return}for(let e=min[j];e<=left;e++)alloc(j+1,left-e,[...C,e])}alloc(0,total,[])}}

  for(let j=start;j<rootEdges.length;j++){let [u,v]=rootEdges[j];if(!(actual>>u&1)||!(actual>>v&1))continue;let G=addEdge(F,u,v);if(G===null)continue;let D=ds.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);scan(j+1,G,D,mask|1<<j)}
 }scan(0,q.fs,q.ds,0)
 }if(i%1000===0)report({id:i,visits,eligible,types:types.size})}
result.portCatalogue={rootSets,visits,eligible,types:[...types.values()].map((t,id)=>({...t,id}))};

 return result;
}

function variantsFull(c,mode){
 let A=c.types.filter(o=>o.caps.length===4&&o.caps.every(x=>x===1)),out=new Map;
 const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),double=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]],idx=new Map(double.map((q,i)=>[K(q),i]));
 for(let o of A){function rec(p,left){if(!left.length){if(mode==="A"&&p[0]>p[1]||mode!=="all"&&p[2]>p[3])return;let P=p.map(i=>p.map(j=>o.masks[i][j])),F=double.map(q=>o.four[idx.get(K(q.map(([i,j])=>[p[i],p[j]])))]),key=P.flat().join(",")+"|"+F.join(",");if(!out.has(key))out.set(key,{id:o.id,p,P,F,n:o.min});return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:4},(_,i)=>i))}
 return [...out.values()]
}
function compositionTables(){
 const singles=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)singles.push([[i,j]]);
 const patterns=[[],...singles,[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]],K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),idx=new Map(patterns.map((p,i)=>[K(p),i])),table=[];
 for(let i=0;i<patterns.length;i++)for(let j=0;j<patterns.length;j++){let X=patterns[i],Y=patterns[j],a=X.flat().filter(x=>x<2),b=Y.flat().filter(x=>x<2);if(a.length!==b.length||a.some(x=>!b.includes(x)))continue;let E=[...X,...Y.map(([u,v])=>[u+4,v+4]),...a.map(u=>[u,u+4])],G=Array.from({length:8},()=>[]);for(let [u,v] of E){G[u].push(v);G[v].push(u)}let seen=new Set,M=[],ok=true;let parent=u=>u<4?u-2:u-4;
 for(let u=0;u<8;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);for(let k=0;k<Q.length;k++){let v=Q[k];if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(ends.length!==2){ok=false;break}M.push(ends.map(parent))}
 if(!ok)continue;let k=idx.get(K(M));if(k===undefined)throw Error("invalid composed matching");table.push({i,j,k,edges:a.length})
 }return {patterns,table}
}
function maskSum(x,y,k){let m=0;for(let i=0;i<32;i++)if(x>>>i&1){let d=i+k;if(d<32)m|=y<<d}return m>>>0}
function vector(o){return [1,...[0,1,2,3].flatMap(i=>[0,1,2,3].filter(j=>i<j).map(j=>o.P[i][j])),...o.F]}
function compose(X,Y,T){let a=vector(X),b=vector(Y),C=Array(10).fill(0);for(let r of T.table)C[r.k]=(C[r.k]|maskSum(a[r.i],b[r.j],r.edges))>>>0;return C}
function fullHigh(c){
 let A=variantsFull(c,"A"),B=variantsFull(c,"B"),candidates=variantsFull(c,"all"),T=compositionTables(),bad=new Map;
 function forbid(m){if(bad.has(m))return bad.get(m);let t=0;for(let i=0;i<32;i++)if(m>>>i&1)for(let d of [4,8,16,32]){let k=d-2-i;if(k>=0&&k<32)t|=1<<k}bad.set(m,t);return t}
 let C=candidates.map(o=>({...o,V:vector(o)})),checked=0,compatible=0,sub=0,unsub=0,types=new Map,records=[];
 for(let a of A)for(let b of B){checked++;if(forbid(a.P[0][1])&b.P[0][1])continue;compatible++;let P=compose(a,b,T),fits=C.filter(o=>o.V.every((m,i)=>(m&~P[i])===0));if(fits.length)sub++;else unsub++;let key=P.join(",");if(!types.has(key))types.set(key,{count:0,fits:fits.length,example:{a:a.id,b:b.id,pA:a.p,pB:b.p,P},best:fits.sort((x,y)=>x.n-y.n)[0]||null});types.get(key).count++;records.push({a:a.id,b:b.id,pA:a.p,pB:b.p,P,n:a.n+b.n,fit:fits.length?{id:fits[0].id,p:fits[0].p,n:fits[0].n}:null})}
 return {variants:[A.length,B.length,C.length],table:T,checked,compatible,sub,unsub,types:[...types.values()],records}
}
function portKit(max=4,target=[4,8,16,32]){
 const K=p=>p.map(([i,j])=>[Math.min(i,j),Math.max(i,j)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";"),patterns=[],indices=[],perms=[],remap=[];
 for(let d=0;d<=max;d++){let P=[[]];for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)P.push([[i,j]]);if(d===4)P.push([[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]);patterns[d]=P;indices[d]=new Map(P.map((p,i)=>[K(p),i]));let Q=[];function rec(p,left){if(!left.length){Q.push(p);return}for(let v of left)rec([...p,v],left.filter(x=>x!==v))}rec([],Array.from({length:d},(_,i)=>i));perms[d]=Q;remap[d]=Q.map(p=>P.map(M=>indices[d].get(K(M.map(([i,j])=>[p[i],p[j]])))))}
 function norm(g){let M=new Map;return g.map(x=>{if(!M.has(x))M.set(x,M.size);return M.get(x)})}
 function permute(o,i){let d=o.g.length,p=perms[d][i];return{g:norm(p.map(j=>o.g[j])),V:remap[d][i].map(j=>o.V[j]),p}}
 function key(o){return o.g.join(",")+"|"+o.V.join(",")}
 function canon(o){let best=null;for(let i=0;i<perms[o.g.length].length;i++){let q=permute(o,i),k=key(q);if(!best||k<best.key)best={...q,key:k}}return best}
 function fromCatalogue(o){let g=o.caps.flatMap((c,i)=>Array(c).fill(i)),d=g.length,V=patterns[d].map(p=>p.length===0?1:p.length===1?o.masks[g[p[0][0]]][g[p[0][1]]]:o.four[indices[4].get(K(p))-7]);return {g,V,id:o.id,n:o.min}}
 function variants(o,a,mode){let d=o.g.length,M=new Map;for(let i=0;i<perms[d].length;i++){let p=perms[d][i];if(mode==="A"&&p.slice(0,a).some((v,j)=>j&&p[j-1]>v)||p.slice(a).some((v,j)=>j&&p[a+j-1]>v))continue;let q=permute(o,i),k=key(q);if(!M.has(k))M.set(k,q)}return [...M.values()]}
 let T=new Map;function tables(d,e,a){let k=[d,e,a].join(","),q=T.get(k);if(q)return q;let p=d+e-2*a;if(p>4||p<0)throw Error("bad parent");let comp=[],cycles=[];
 for(let i=0;i<patterns[d].length;i++)for(let j=0;j<patterns[e].length;j++){let X=patterns[d][i],Y=patterns[e][j],A=X.flat().filter(u=>u<a),B=Y.flat().filter(u=>u<a);if(A.length!==B.length||A.some(u=>!B.includes(u)))continue;
 let G=Array.from({length:d+e},()=>[]);for(let [u,v] of [...X,...Y.map(([u,v])=>[d+u,d+v]),...A.map(u=>[u,d+u])]){G[u].push(v);G[v].push(u)}let seen=new Set,ended=[],cyc=0,components=0;function parent(u){return u<d?u-a:d-a+u-d-a}
 for(let u=0;u<G.length;u++)if(G[u].length&&!seen.has(u)){let Q=[u],ends=[];seen.add(u);components++;for(let k=0;k<Q.length;k++){let v=Q[k];if(G[v].length===1)ends.push(v);for(let w of G[v])if(!seen.has(w)){seen.add(w);Q.push(w)}}if(!ends.length)cyc++;else if(ends.length===2)ended.push(ends.map(parent));else throw Error("bad degree")}
 if(cyc){if(cyc===1&&components===1)cycles.push({i,j,edges:A.length});continue}
 let k=indices[p].get(K(ended));if(k===undefined)throw Error("bad matching");comp.push({i,j,k,edges:A.length})
 }q={comp,cycles,p};T.set(k,q);return q}
 let badCache=new Map;function bad(x,k){let key=x*5+k,t=badCache.get(key);if(t!==undefined)return t;t=0;for(let i=0;i<32;i++)if(x>>>i&1)for(let d of target){let j=d-k-i;if(j>=0&&j<32)t|=1<<j}badCache.set(key,t);return t}
 function sum(x,y,k){let t=0;for(let i=0;i<32;i++)if((x>>>i&1)&&i+k<32)t|=y<<(i+k);return t>>>0}
 function join(A,B,a){let d=A.g.length,e=B.g.length,Q=tables(d,e,a);for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(A.g[i]===A.g[j]&&B.g[i]===B.g[j])return {kind:"duplicate"};
 for(let r of Q.cycles)if(bad(A.V[r.i],r.edges)&B.V[r.j])return{kind:"cycle"};
 let g=norm([...A.g.slice(a),...B.g.slice(a).map(u=>100+u)]),V=Array(patterns[Q.p].length).fill(0);for(let r of Q.comp)V[r.k]=(V[r.k]|sum(A.V[r.i],B.V[r.j],r.edges))>>>0;
 return {kind:"profile",g,V}
 }
 function subset(Q,P){if(Q.g.length!==P.g.length)return false;for(let i=0;i<Q.g.length;i++)for(let j=i+1;j<Q.g.length;j++)if(Q.g[i]===Q.g[j]&&P.g[i]!==P.g[j])return false;return Q.V.every((m,i)=>(m&~P.V[i])===0)}
 return {patterns,perms,remap,canon,permute,variants,key,fromCatalogue,tables,join,subset}
}
function exceptionalClosure(cat,initial,opts={}){
 let K=portKit(),ordinary=[],OMap=new Map,OM=Array.from({length:5},()=>[]),special=[],SMap=new Map,variantCache=new Map,subCache=new Map;
 for(let x of cat.types){let q=K.canon(K.fromCatalogue(x));if(!OMap.has(q.key)){let o={...q,id:x.id,tag:"o"+x.id,n:x.min};OMap.set(q.key,o);ordinary.push(o)}}
 for(let o of ordinary){let d=o.g.length,M=new Map;for(let i=0;i<K.perms[d].length;i++){let q=K.permute(o,i),key=K.key(q);if(!M.has(key))M.set(key,{...q,id:o.id,tag:o.tag,n:o.n})}OM[d].push(...M.values())}
 function substitute(q){if(subCache.has(q.key))return subCache.get(q.key);let r=OM[q.g.length].find(o=>K.subset(o,q));subCache.set(q.key,r||false);return r||null}
 function add(q,origin){let p=K.canon(q),o=substitute(p);if(o)return {kind:"ordinary",id:o.id};if(SMap.has(p.key))return{kind:"old",id:SMap.get(p.key).id};let s={...p,id:special.length,tag:"s"+special.length,origin};SMap.set(p.key,s);special.push(s);return{kind:"new",id:s.id}}
 for(let q of initial)add(q,{initial:q.source});
 let stats={ordinary:ordinary.length,initial:special.length,expanded:0,variantPairs:0,duplicate:0,cycle:0,ordinarySub:0,existingSpecial:0,newSpecial:0,byParent:{},byRound:[],zero:[],stopped:null};
 function variants(o,a,mode){let k=[o.tag,a,mode].join(","),V=variantCache.get(k);if(!V){V=K.variants(o,a,mode);variantCache.set(k,V)}return V}
 let max=opts.cap||1000,deadline=Date.now()+(opts.timeMs||60000);
 outer:for(let i=0;i<special.length;i++){let A=special[i],round={i,d:A.g.length,start:special.length,pairs:0,cycle:0,duplicate:0,ordinary:0,old:0,new:0};let candidates=[...ordinary,...special.slice(0,i+1)];
 for(let B of candidates){let d=A.g.length,e=B.g.length;
 for(let a=Math.max(1,Math.ceil((d+e-4)/2));a<=Math.min(d,e);a++){
 let VA=variants(A,a,"A"),VB=variants(B,a,"B");for(let x of VA)for(let y of VB){round.pairs++;stats.variantPairs++;let q=K.join(x,y,a);
 if(q.kind==="duplicate"){stats.duplicate++;round.duplicate++;continue}
 if(q.kind==="cycle"){stats.cycle++;round.cycle++;continue}
 let p=q.g.length;stats.byParent[p]=(stats.byParent[p]||0)+1;
 if(p===0){stats.zero.push({A:A.tag,B:B.tag,a,pA:x.p,pB:y.p,q});stats.stopped="target-free complete profile";break outer}
 let z=add(q,{A:A.tag,B:B.tag,a,pA:x.p,pB:y.p});if(z.kind==="ordinary"){round.ordinary++;stats.ordinarySub++}else if(z.kind==="old"){round.old++;stats.existingSpecial++}else{round.new++;stats.newSpecial++;if(special.length>max){stats.stopped="state cap";break outer}}
 }
 if(Date.now()>deadline){stats.stopped="time cap";break outer}
 }
 }stats.expanded++;round.end=special.length;stats.byRound.push(round)
 }return {stats,special,ordinary:ordinary.map(o=>({id:o.id,g:o.g,V:o.V}))}
}
function literalKit(target=[4,8,16,32]){
 const max=4,pat=[],pIndex=[],perms=[];
 function keyPairs(p){let A=p.map(q=>q.slice().sort((a,b)=>a-b)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);return JSON.stringify(A)}
 for(let d=0;d<=max;d++){
 let P=[];for(let k=0;k<=d;k+=2){for(let S=0;S<1<<d;S++)if(S.toString(2).replace(/0/g,"").length===k){let R=Array.from({length:d},(_,i)=>i).filter(i=>S>>i&1);function match(L,p){if(!L.length){P.push(p);return}let u=L[0];for(let j=1;j<L.length;j++)match(L.slice(1).filter((_,i)=>i!==j-1),[...p,[u,L[j]]])}match(R,[])}}
 // Explicit standard vector order: empty, singles lex, doubles lex by pair tuple.
 P.sort((a,b)=>a.length-b.length||keyPairs(a).localeCompare(keyPairs(b)));pat[d]=P;pIndex[d]=new Map(P.map((p,i)=>[keyPairs(p),i]));
 let Q=[],p=Array.from({length:d},(_,i)=>i);for(;;){Q.push(p.slice());let i=d-2;while(i>=0&&p[i]>p[i+1])i--;if(i<0)break;let j=d-1;while(p[j]<p[i])j--;[p[i],p[j]]=[p[j],p[i]];for(let l=i+1,r=d-1;l<r;l++,r--)[p[l],p[r]]=[p[r],p[l]]}perms[d]=Q
 }
 function remap(o,p){let d=o.g.length,raw=p.map(i=>o.g[i]),g=raw.map((u,i)=>[...new Set(raw.slice(0,i+1))].indexOf(u)),V=pat[d].map(q=>o.V[pIndex[d].get(keyPairs(q.map(([i,j])=>[p[i],p[j]])))]);
 return {g,V,p}}
 function key(o){return o.g.join(",")+"|"+o.V.join(",")}
 function canon(o){let A=perms[o.g.length].map(p=>remap(o,p));A.sort((a,b)=>key(a)<key(b)?-1:key(a)>key(b)?1:0);return {...A[0],key:key(A[0])}}
 function variants(o,a,side){let M=new Map;for(let p of perms[o.g.length]){if(side==="A"&&p.slice(0,a).some((x,i)=>i&&p[i-1]>x)||p.slice(a).some((x,i)=>i&&p[a+i-1]>x))continue;let q=remap(o,p);M.set(key(q),q)}return [...M.values()]}
 let cache=new Map,lists=new Map;function lengths(m){let a=lists.get(m);if(!a){a=Array.from({length:32},(_,i)=>i).filter(i=>m>>>i&1);lists.set(m,a)}return a}
 function targetSum(A,B,k){let tag=A+":"+B+":"+k,v=cache.get(tag);if(v!==undefined)return v;v=lengths(A).some(x=>lengths(B).some(y=>target.includes(x+y+k)));cache.set(tag,v);return v}
 function combineSum(A,B,k){let v=0;for(let x of lengths(A))for(let y of lengths(B))if(x+y+k<32)v|=1<<(x+y+k);return v>>>0}
 // Build a table by explicit external-endpoint tracing. For each selected local matching,
 // follow alternating local and crossing edges, consuming each used abstract vertex.
 let tables=new Map;function table(d,e,a){let id=[d,e,a].join(","),cached=tables.get(id);if(cached)return cached;let p=d+e-2*a,cyc=[],out=[];
 for(let i=0;i<pat[d].length;i++)for(let j=0;j<pat[e].length;j++){let X=pat[d][i],Y=pat[e][j],L=Array(d+e).fill(-1),cross=Array(d+e).fill(-1);for(let [u,v] of X){L[u]=v;L[v]=u}for(let [u,v] of Y){L[d+u]=d+v;L[d+v]=d+u}
 let used=0,ok=true;for(let k=0;k<a;k++){if((L[k]>=0)!==(L[d+k]>=0))ok=false;if(L[k]>=0){cross[k]=d+k;cross[d+k]=k;used++}}if(!ok)continue;
 let external=[];for(let u=a;u<d;u++)if(L[u]>=0)external.push(u);for(let u=d+a;u<d+e;u++)if(L[u]>=0)external.push(u);
 if(!external.length){if(!used){out.push({i,j,m:0,k:0});continue}let start=L.findIndex(x=>x>=0),x=start,vis=new Set;do{vis.add(x);x=L[x];vis.add(x);x=cross[x];if(x<0)throw Error("bad closed trace")}while(x!==start&&!vis.has(x));if(x===start&&vis.size===2*used)cyc.push({i,j,k:used});continue}
 let seen=new Set,M=[];function parent(u){return u<d?u-a:u-2*a}
 for(let u of external){if(seen.has(u))continue;let x=u;for(;;){if(seen.has(x))throw Error("path trace cycle");seen.add(x);x=L[x];seen.add(x);if(cross[x]<0){M.push([parent(u),parent(x)]);break}x=cross[x]}}
 if(seen.size!==external.length+2*used)continue;let m=pIndex[p].get(keyPairs(M));if(m===undefined)throw Error("pairing trace");out.push({i,j,m,k:used})
 }cached={p,cyc,out};tables.set(id,cached);return cached}
 function join(A,B,a){let d=A.g.length,e=B.g.length,seen=new Set;for(let i=0;i<a;i++){let k=A.g[i]+":"+B.g[i];if(seen.has(k))return{kind:"duplicate"};seen.add(k)}
 let T=table(d,e,a);for(let q of T.cyc)if(targetSum(A.V[q.i],B.V[q.j],q.k))return{kind:"cycle"};
 let raw=[...A.g.slice(a),...B.g.slice(a).map(i=>i+100)],g=raw.map((u,i)=>[...new Set(raw.slice(0,i+1))].indexOf(u)),V=Array(pat[T.p].length).fill(0);for(let q of T.out)V[q.m]=(V[q.m]|combineSum(A.V[q.i],B.V[q.j],q.k))>>>0;return{kind:"profile",g,V}
 }
 return {pat,perms,key,canon,variants,join,remap}
}
function auditExceptional(c,closure,full){
 let K=literalKit(),P=portKit(),ordinary=closure.ordinary.map(o=>({...o,tag:"o"+o.id})),special=closure.special,known=new Set(special.map(x=>x.key)),V=new Map,stats={initial:0,initialMismatch:0,initialSubstitutions:0,initialExceptions:0,variantPairs:0,duplicate:0,cycle:0,special:0,unexpected:[],round:[]};
 function variants(o,a,mode){let k=o.tag+":"+a+":"+mode,r=V.get(k);if(!r){r=K.variants(o,a,mode);V.set(k,r)}return r}
 for(let h of full.records){let A=P.fromCatalogue(c.types[h.a]),B=P.fromCatalogue(c.types[h.b]),q=K.join(K.remap(A,h.pA),K.remap(B,h.pB),2);stats.initial++;if(q.kind!=="profile"||JSON.stringify(q.V)!==JSON.stringify(h.P)){stats.initialMismatch++;continue}if(h.fit){let X=K.remap(P.fromCatalogue(c.types[h.fit.id]),h.fit.p);if(!P.subset(X,q))throw Error("substitution not subset");stats.initialSubstitutions++}else{let p=K.canon(q);if(!known.has(p.key))throw Error("missing initial exception");stats.initialExceptions++}}
 for(let i=0;i<special.length;i++){let A=special[i],count={i,pairs:0,cycles:0,duplicates:0,special:0};for(let B of [...ordinary,...special.slice(0,i+1)]){let d=A.g.length,e=B.g.length;for(let a=Math.max(0,Math.ceil((d+e-4)/2));a<=Math.min(d,e);a++)for(let x of variants(A,a,"A"))for(let y of variants(B,a,"B")){
 count.pairs++;stats.variantPairs++;let q=K.join(x,y,a);if(q.kind==="cycle"){count.cycles++;stats.cycle++;continue}if(q.kind==="duplicate"){count.duplicates++;stats.duplicate++;continue}let p=K.canon(q);if(!known.has(p.key))stats.unexpected.push({A:A.tag,B:B.tag,a,p});else{stats.special++;count.special++}
 }}stats.round.push(count)}
 return stats
}
function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function representative(t,reps){
 let e=t.example,a=reps[e.state],G=[],M=Array(a.G.length).fill(-1),slot=Array(5).fill(-1);
 for(let u=0;u<5;u++)if(e.actual>>u&1){slot[u]=G.length;G.push([]);if(a.bag[u]>=0)M[a.bag[u]]=slot[u]}
 for(let u=0;u<a.G.length;u++)if(M[u]<0){M[u]=G.length;G.push([])}
 for(let u=0;u<a.G.length;u++)for(let v of a.G[u])if(u<v){G[M[u]].push(M[v]);G[M[v]].push(M[u])}
 for(let [u,v] of e.rootEdges){G[slot[u]].push(slot[v]);G[slot[v]].push(slot[u])}
 let roots=e.roots.map(u=>slot[u]);if(G.length!==t.min)throw Error("representative order");
 return{G,roots}
}
function widthCertificate(G,R,w,cap=100000){
 let n=G.length,rows=G.map(L=>L.reduce((a,v)=>a|1n<<BigInt(v),0n)),ALL=(1n<<BigInt(n))-1n,seen=new Set,visits=0;
 for(let u of R)for(let v of R)if(u!==v)rows[u]|=1n<<BigInt(v);
 function pop(x){let c=0;while(x){x&=x-1n;c++}return c}
 function nb(u,S){let z=rows[u]&S,old=-1n;while(old!==z){old=z;for(let i=0;i<n;i++)if(z>>BigInt(i)&1n)z|=rows[i]&S}let a=rows[u];for(let i=0;i<n;i++)if(z>>BigInt(i)&1n)a|=rows[i];return a&~S&~(1n<<BigInt(u))}
 function visit(S){if(S===ALL)return [];if(visits++>cap)return "limit";if(seen.has(S))return null;let A=[];for(let u=0;u<n;u++)if(!(S>>BigInt(u)&1n)){let d=pop(nb(u,S));if(d<=w)A.push([u,d])}A.sort((a,b)=>a[1]-b[1]);for(let [u] of A){let r=visit(S|1n<<BigInt(u));if(r==="limit")return r;if(r)return [u,...r]}seen.add(S);return null}return{order:visit(0n),visits}
}
function repHigh(c,scan,ck){
 let R=materializeParents(ck,5),ids=[...new Set(scan.failures.flatMap(q=>[q.A,q.B]))],reps=new Map(ids.map(i=>[i,representative(c.types[i],R)])),out={passes:0,fail:0,limit:0,records:[]};
 for(let q of scan.failures){let A=reps.get(q.A),B=reps.get(q.B),n=A.G.length,G=[...A.G.map(L=>L.slice()),...B.G.map(L=>L.map(v=>v+n))];for(let i=0;i<2;i++){let u=A.roots[q.pA[i]],v=n+B.roots[q.pB[i]];G[u].push(v);G[v].push(u)}let roots=[...q.pA.slice(2).map(i=>A.roots[i]),...q.pB.slice(2).map(i=>n+B.roots[i])],z=widthCertificate(G,roots,4,2000);if(Array.isArray(z.order))out.passes++;else if(z.order==="limit")out.limit++;else out.fail++;out.records.push({...q,G,roots,...z})}
 return {out,reps:[...reps]}
}
const fs=require("fs"),bank=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),depthBounds=JSON.parse(fs.readFileSync("RootedProfileOrderRigidityResults.json","utf8")).general.lo,report=()=>{};
if(!bank.complete||bank.states!==6742||bank.n!==5||bank.limit!==32||bank.triangleFree)throw Error("need full general width-four closure");
const c=verify(5,32,false,100000,1,false,true,bank.checkpoint).portCatalogue;
const full=fullHigh(c),K=portKit(),initial=new Map;
for(let x of full.records.filter(x=>!x.fit)){let p=K.canon({g:[0,1,2,3],V:x.P});if(!initial.has(p.key))initial.set(p.key,{...p,source:[x.a,x.b,x.pA,x.pB]})}
const closure=exceptionalClosure(c,[...initial.values()],{cap:1000,timeMs:3600000}),independent=auditExceptional(c,closure,full);
if(closure.stats.stopped||independent.initialMismatch||independent.unexpected.length||closure.stats.variantPairs!==independent.variantPairs)throw Error("exceptional closure mismatch");
console.log(JSON.stringify({catalogue:c,full,closure,independent},null,2))
