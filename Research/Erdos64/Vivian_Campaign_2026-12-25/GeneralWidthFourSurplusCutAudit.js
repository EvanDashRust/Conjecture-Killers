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
 function ordered(O){let cap=O.map(u=>caps[roots.indexOf(u)]),P=O.map(u=>O.map(v=>u===v?1:familyMask(F,[pair(u,v)]))),k=cap.join(",")+"|"+P.flat().join(",");return {key:k,caps:cap,masks:P,rootOrder:O}}
 function perm(a,p,f){if(!a.length){f(p);return}for(let i=0;i<a.length;i++)perm(a.filter((_,j)=>j!==i),[...p,a[i]],f)}
 function visit(i,O){if(i===groups.length){let q=ordered(O);if(!best||q.key<best.key)best=q;return}perm(groups[i],[],p=>visit(i+1,[...O,...p]))}visit(0,[]);return best
}

for(let i=0;i<queue.length;i++){let q=queue[i],active=0,Z=[];for(let u=0;u<n;u++)if(q.ds[u])active|=1<<u;else Z.push(u);for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];rootSets++;let order=depthBounds[i]+pc(actual);

 function scan(start,F,ds,mask){visits++;let verts=Array.from({length:n},(_,u)=>u).filter(u=>actual>>u&1),min=verts.map(u=>Math.max(0,3-ds[u])),def=min.reduce((a,b)=>a+b,0);
 if(def<=4&&verts.length){for(let total=Math.max(3,def);total<=4;total++){function alloc(j,left,C){if(j===verts.length){if(left)return;let roots=verts.filter((_,i)=>C[i]>0),caps=C.filter(x=>x>0);if(!roots.length)return;eligible++;let p=portProfile(F,roots,caps),t=types.get(p.key);if(!t)t={caps:p.caps,masks:p.masks,count:0,min:order,max:order,example:{state:i,actual,rootEdges:rootEdges.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.rootOrder}};if(order<t.min){t.min=order;t.example={state:i,actual,rootEdges:rootEdges.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.rootOrder}}t.max=Math.max(t.max,order);t.count++;types.set(p.key,t);return}for(let e=min[j];e<=left;e++)alloc(j+1,left-e,[...C,e])}alloc(0,total,[])}}

  for(let j=start;j<rootEdges.length;j++){let [u,v]=rootEdges[j];if(!(actual>>u&1)||!(actual>>v&1))continue;let G=addEdge(F,u,v);if(G===null)continue;let D=ds.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);scan(j+1,G,D,mask|1<<j)}
 }scan(0,q.fs,q.ds,0)
 }if(i%1000===0)report({id:i,visits,eligible,types:types.size})}
result.portCatalogue={rootSets,visits,eligible,types:[...types.values()].map((t,id)=>({...t,id}))};

 return result;
}

function makeVariants(c,t,k,mode){
 let A=c.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===t),map=new Map;
 for(let o of A){
  let s=o.caps.flatMap((n,i)=>Array(n).fill(i));
  function save(p){let m=p.flatMap(u=>p.map(v=>o.masks[u][v])),key=m.join(",");if(!map.has(key))map.set(key,{id:o.id,p:p.slice(),m:Uint32Array.from(m)})}
  function visit(p,left){if(p.length===t){save(p);return}
   if((mode==="split"||mode==="partial")&&p.length===k){save([...p,...left]);return}
   let seen=new Set;for(let j=0;j<left.length;j++){let u=left[j];if(seen.has(u))continue;seen.add(u);if(mode==="split"&&p.length&&u<p.at(-1))continue;visit([...p,u],left.filter((_,i)=>i!==j))}
  }visit([],s)
 }return [...map.values()];
}
function countVariants(c,a,b,z){return [makeVariants(c,a+b,a,"split").length,makeVariants(c,a+z,a,"partial").length,makeVariants(c,b+z,b,"all").length];}
function skeletonWidth(rows,w){
 const n=rows.length,ALL=(1<<n)-1,pc=x=>{let c=0;for(;x;x&=x-1)c++;return c},memo=new Uint8Array(1<<n),order=[];
 function neigh(v,removed){let R=rows[v]&removed,old=-1;while(old!==R){old=R;for(let x=R;x;x&=x-1)R|=rows[31-Math.clz32(x&-x)]&removed}let z=rows[v];for(let x=R;x;x&=x-1)z|=rows[31-Math.clz32(x&-x)];return z&~removed&~(1<<v)}
 function visit(S){if(S===ALL)return [];if(memo[S])return null;for(let x=ALL^S;x;x&=x-1){let v=31-Math.clz32(x&-x);if(pc(neigh(v,S))>w)continue;let P=visit(S|1<<v);if(P)return [v,...P]}memo[S]=1;return null}
 return visit(0)
}
function makeSkeleton(A,B,a,b,z){
 let ra=1+Math.max(...A.p),rb=1+Math.max(...B.p),n=ra+rb;
 let rows=new Uint16Array(n);function add(u,v){if(u!==v){rows[u]|=1<<v;rows[v]|=1<<u}}
 function clique(V){for(let u of V)for(let v of V)add(u,v)}
 let LA=Array.from({length:ra},(_,i)=>i),LB=Array.from({length:rb},(_,i)=>ra+i),R=[...new Set([...A.p.slice(a),...B.p.slice(a).map(x=>ra+x)])];clique(LA);clique(LB);clique(R);
 for(let i=0;i<a;i++)add(A.p[i],ra+B.p[i]);
 return {rows:Array.from(rows),R,ra,rb}
}
function highSplitScan(c,a,b,z,targets){
 let A=makeVariants(c,a+b,a,"split"),B=makeVariants(c,a+z,a,"partial"),ta=a+b,tb=a+z,bad2=new Map;
 function bad(m){if(bad2.has(m))return bad2.get(m);let q=0;for(let x=0;x<32;x++)if(m>>>x&1)for(let d of targets){let n=d-2-x;if(n>=0&&n<32)q|=1<<n}bad2.set(m,q);return q}
 let pairs=0,ok=0,pass=0,fail=0,cache=new Map,failures=[],byType={},maxSize=0;
 for(let x of A)for(let y of B){pairs++;let valid=true;for(let i=0;i<a;i++)for(let j=i+1;j<a;j++){let p=x.m[i*ta+j],q=y.m[i*tb+j];if((p&1)&&(q&1)||(bad(p)&q))valid=false}if(!valid)continue;ok++;
 let sk=makeSkeleton(x,y,a,b,z),key=sk.rows.join(",");maxSize=Math.max(maxSize,sk.rows.length);let s=cache.get(key);if(s===undefined){s=skeletonWidth(sk.rows,4)||false;cache.set(key,s)}if(s)pass++;else{fail++;let k=x.id+":"+y.id;byType[k]=(byType[k]||0)+1;failures.push({A:x.id,B:y.id,pA:x.p,pB:y.p,sk})}}
 return {a,b,z,targets,variants:[A.length,B.length],pairs,ok,pass,fail,maxSize,skeletons:cache.size,byType,failures}
}
function independentVariants(c,t,k,mode){
 let out=new Map;
 for(let o of c.types){if(o.caps.reduce((x,y)=>x+y,0)!==t)continue;let slots=o.caps.flatMap((d,i)=>Array(d).fill(i));
 let p=Array.from({length:t},(_,i)=>i);
 function save(){let roots=p.map(i=>slots[i]);if(mode==="split"&&roots.slice(0,k).some((u,i)=>i&&roots[i-1]>u))return;if(mode!=="all"&&roots.slice(k).some((u,i)=>i&&roots[k+i-1]>u))return;
 let m=roots.flatMap(u=>roots.map(v=>o.masks[u][v])),key=m.join(",");if(!out.has(key))out.set(key,{id:o.id,p:roots,m:Uint32Array.from(m)})}
 for(;;){save();let i=t-2;while(i>=0&&p[i]>p[i+1])i--;if(i<0)break;let j=t-1;while(p[j]<p[i])j--;[p[i],p[j]]=[p[j],p[i]];for(let l=i+1,r=t-1;l<r;l++,r--)[p[l],p[r]]=[p[r],p[l]]}
 }return [...out.values()]
}
function checkElim(rows,order,w){let G=rows.map(m=>new Set(Array.from({length:rows.length},(_,i)=>i).filter(i=>m>>i&1))),seen=new Set;for(let u of order){if(seen.has(u)||G[u].size>w)return false;let N=[...G[u]];for(let v of N){G[v].delete(u);for(let z of N)if(v!==z)G[v].add(z)}G[u].clear();seen.add(u)}return seen.size===rows.length}
function independentHigh(c,a,b,z,targets){
 let A=independentVariants(c,a+b,a,"split"),B=independentVariants(c,a+z,a,"partial"),ta=a+b,tb=a+z,M=[...new Set([...A,...B].flatMap(o=>Array.from(o.m)))],ind=new Map(M.map((m,i)=>[m,i])),L=M.map(m=>Array.from({length:32},(_,i)=>i).filter(i=>m>>>i&1)),K=M.length,F=new Uint8Array(K*K);
 for(let i=0;i<K;i++)for(let j=0;j<K;j++)if((M[i]&M[j]&1)||L[i].some(x=>L[j].some(y=>targets.includes(x+y+2))))F[i*K+j]=1;
 for(let o of [...A,...B])o.m=Uint16Array.from(o.m,m=>ind.get(m));
 let pairs=0,ok=0,pass=0,fail=0,skeletons=new Map,failures=[];
 for(let x of A)for(let y of B){pairs++;let valid=true;for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(F[x.m[i*ta+j]*K+y.m[i*tb+j]])valid=false;if(!valid)continue;ok++;
 let sk=makeSkeleton(x,y,a,b,z),key=sk.rows.join(",");let order=skeletons.get(key);if(order===undefined){order=skeletonWidth(sk.rows,4)||false;if(order&&!checkElim(sk.rows,order,4))throw Error("literal elimination failed");skeletons.set(key,order)}
 if(order)pass++;else{fail++;failures.push({A:x.id,B:y.id,pA:x.p,pB:y.p,sk})}
 }return{a,b,z,pairs,ok,pass,fail,skeletons:skeletons.size,failures}
}
function generalCut(c,d){
 let A=c.types.filter(o=>o.caps.reduce((x,y)=>x+y,0)===d),perms=[];function perm(p,left){if(!left.length){perms.push(p);return}for(let i of left)perm([...p,i],left.filter(x=>x!==i))}perm([],Array.from({length:d},(_,i)=>i));
 let C=A.map(o=>{let st=o.caps.flatMap((x,i)=>Array(x).fill(i));return{id:o.id,st,L:st.map(u=>st.map(v=>Array.from({length:32},(_,i)=>i).filter(i=>(o.masks[u][v]>>>i)&1)))}}),pairs=0,checked=0,invalid=0,valid=0,success=0,failures=[];
 for(let i=0;i<C.length;i++)for(let j=i;j<C.length;j++){pairs++;let a=C[i],b=C[j];for(let p of perms){checked++;if(new Set(p.map((x,k)=>a.st[k]+":"+b.st[x])).size<d){invalid++;continue}valid++;let ok=false;for(let x=0;x<d&&!ok;x++)for(let y=x+1;y<d&&!ok;y++)if(a.L[x][y].some(u=>b.L[p[x]][p[y]].some(v=>[4,8,16,32].includes(u+v+2))))ok=true;if(ok)success++;else failures.push({a:a.id,b:b.id,p})}}
 return {d,types:A.length,pairs,checked,invalid,valid,success,failures}
}
function independentGeneral(c,d){
 let A=c.types.filter(o=>o.caps.reduce((x,y)=>x+y,0)===d), bad=new Map;
 function mask(m){if(bad.has(m))return bad.get(m);let x=0;for(let i=0;i<32;i++)if(m>>>i&1)for(let k of [4,8,16,32]){let j=k-2-i;if(j>=0&&j<32)x|=1<<j}bad.set(m,x);return x}
 let st=o=>o.caps.flatMap((n,i)=>Array(n).fill(i)),pairs=0,checked=0,invalid=0,valid=0,success=0,failures=[];
 for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){pairs++;let a=A[i],b=A[j],as=st(a),bs=st(b),P=Array.from({length:d},(_,i)=>i);
 function test(){checked++;let seen=new Set;for(let k=0;k<d;k++){let x=as[k]+":"+bs[P[k]];if(seen.has(x)){invalid++;return}seen.add(x)}valid++;for(let k=0;k<d;k++)for(let l=k+1;l<d;l++)if(mask(a.masks[as[k]][as[l]])&b.masks[bs[P[k]]][bs[P[l]]]){success++;return}failures.push([a.id,b.id,P.slice()])}
 for(;;){test();let p=d-2;while(p>=0&&P[p]>P[p+1])p--;if(p<0)break;let q=d-1;while(P[q]<P[p])q--;[P[p],P[q]]=[P[q],P[p]];for(let l=p+1,r=d-1;l<r;l++,r--)[P[l],P[r]]=[P[r],P[l]]}
 }return {d,types:A.length,pairs,checked,invalid,valid,success,failures}
}
const fs=require("fs"),bank=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),depthBounds=JSON.parse(fs.readFileSync("RootedProfileOrderRigidityResults.json","utf8")).general.lo,report=()=>{};
if(!bank.complete||bank.states!==6742||bank.n!==5||bank.limit!==32||bank.triangleFree)throw Error("need full general width-four closure");
const c=verify(5,32,false,100000,1,false,true,bank.checkpoint).portCatalogue;
const cuts=[3,4].map(d=>generalCut(c,d)),independentCuts=[3,4].map(d=>independentGeneral(c,d));if(JSON.stringify(cuts)!==JSON.stringify(independentCuts))throw Error("cut mismatch");
const high=highSplitScan(c,2,2,2,[4,8,16,32]),independent=independentHigh(c,2,2,2,[4,8,16,32]);if(high.ok!==independent.ok||JSON.stringify(high.failures.map(x=>JSON.stringify(x)).sort())!==JSON.stringify(independent.failures.map(x=>JSON.stringify(x)).sort()))throw Error("independent high split mismatch");
console.log(JSON.stringify({catalogue:c,cuts,independentCuts,high,independent},null,2))
