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
const bad=new Uint16Array(65536);for(let i=0;i<65536;i++){let z=0;for(let u=1;u<16;u++)if(i>>u&1)for(let d of targets)if(d-u>0&&d-u<16)z|=1<<(d-u);bad[i]=z}
function sum(a,b){let z=0;for(let i=1;i<16;i++)if(a>>i&1)z|=b<<i;return z&65535}
function prep(s){if(s.J)return s.J;let F=new Uint16Array(shape.length),P=Array.from({length:n},()=>new Uint16Array(n)),Q=Array.from({length:n},()=>new Uint16Array(n)),list=s.fs;for(let [i,m] of s.fs){F[i]=m;let q=shape[i];if(q.p.length===1){let [u,v]=ends(q.p[0]);Q[u][v]|=m;Q[v][u]|=m;if(!q.im)P[u][v]=P[v][u]=m}}let order=Array.from({length:n},(_,i)=>i).sort((u,v)=>Number(!!s.ds[v])-Number(!!s.ds[u])||P[v].filter(x=>x).length-P[u].filter(x=>x).length);let counts=new Uint8Array(32),limits=new Uint8Array(32).fill(n*(n-1)/2);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let l=1;l<16;l++){if(P[u][v]>>l&1)counts[l]++;if(Q[u][v]>>l&1)counts[16+l]++}for(let l=1;l<16;l++)for(let d of targets){let k=d-l;if(k>0&&k<16){limits[l]=Math.min(limits[l],n*(n-1)/2-counts[16+k]);limits[16+l]=Math.min(limits[16+l],n*(n-1)/2-counts[k])}}s.J={F,P,Q,list,order,counts,limits};return s.J}
let joinPairs=0,joinNodes=0,weakJoins=0,strongJoins=0,joinNew=0,starNew=0;

// Exact automorphisms act on relative join labelings. A global lexicographic minimum
// in each double orbit satisfies both source and target stabilizer conditions.
let autoCount=0,autoStates=0,orbitSkips=0,propagationSkips=0,countRejects=0;
function symmetry(s,J){
 if(J.orbits)return J.orbits;
 let role=Array.from({length:n},(_,u)=>[s.ds[u],0,0,0,0]),P=Array.from({length:n},()=>new Uint16Array(n));
 for(let [i,m] of J.list){let q=shape[i];if(q.p.length===1){let [u,v]=ends(q.p[0]);P[u][v]|=m;P[v][u]|=m}for(let u=0;u<n;u++){if(q.em>>u&1){role[u][1]++;role[u][2]+=pc(m)}if(q.im>>u&1){role[u][3]++;role[u][4]+=pc(m)}}}
 let keys=role.map(a=>a.join(":")),opts=keys.map(k=>keys.flatMap((x,u)=>x===k?[u]:[])),order=Array.from({length:n},(_,u)=>u).sort((u,v)=>opts[u].length-opts[v].length),p=Array(n).fill(-1);
 let orbits=new Uint8Array((1<<n)*n),count=0;
 function go(k,used){if(k===n){let map=moveMap(p.map((_,v)=>p.indexOf(v)));for(let [i,m] of J.list)if(J.F[remap(i,p,map)]!==m)return;count++;let fix=0;for(let u=0;u<n;u++)if(p[u]===u)fix|=1<<u;for(let f=fix;;f=(f-1)&fix){for(let u=0;u<n;u++)orbits[f*n+u]|=1<<p[u];if(!f)break}return}
  let u=order[k];for(let v of opts[u])if(!(used>>v&1)){let ok=true;for(let h=0;h<k;h++){let q=order[h];if(P[u][q]!==P[v][p[q]]){ok=false;break}}if(ok){p[u]=v;go(k+1,used|1<<v);p[u]=-1}}}
 go(0,0);if(!count)throw Error("missing identity");J.orbits=orbits;J.automorphisms=count;autoStates++;autoCount+=count;return orbits;
}
function forbiddenNeighbors(J,v,m,all=false){if(!m)return 0;let x=0,R=(all?J.Q:J.P)[v];for(let w=0;w<n;w++)if(m&R[w])x|=1<<w;return x}

function joinStates(a,b,callback){
 let A=prep(a),B=prep(b);joinPairs++;for(let l=1;l<32;l++)if(B.counts[l]>A.limits[l]){countRejects++;return}let p=Array(n).fill(-1),AO=symmetry(a,A),BO=symmetry(b,B);
 function candidate(){
  weakJoins++;let inv=p,map=moveMap(p.map((_,v)=>p.indexOf(v))),r=[];
  for(let [i,m] of A.list){let j=remap(i,inv,map),bm=bad[m];if(bm)for(let k of cycles[j])if(bm&B.F[k])return;r.push([j,m])}
  strongJoins++;let G=new Map(b.fs),ds=b.ds.slice();
  for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);
  for(let [i,m] of r){G.set(i,((G.get(i)||0)|m)>>>0);for(let [j,v] of B.list){let k=C[i][j];if(k>=0){let z=sum(m,v);if(z)G.set(k,((G.get(k)||0)|z)>>>0)}}}
  callback(ds,G,p);
 }
 let prefix=[0];for(let k=0;k<n;k++)prefix.push(prefix[k]|1<<A.order[k]); 
 function go(k,used,avail){joinNodes++;if(k===n){candidate();return}let u=A.order[k],mask=avail[u]&~used,orbA=AO[prefix[k]*n+u];for(let M=mask;M;M&=M-1){let bit=M&-M,v=31-Math.clz32(bit),orbB=BO[used*n+v];if(bit!==(orbB&-orbB)){orbitSkips++;continue}let next=avail.slice(),ok=true,union=0;for(let h=k+1;h<n;h++){let w=A.order[h],forb=forbiddenNeighbors(B,v,bad[A.P[u][w]],true)|forbiddenNeighbors(B,v,bad[A.Q[u][w]]),m=next[w]&~(bit|forb);if(orbA>>w&1)m&=~((1<<(v+1))-1);next[w]=m;if(!m){ok=false;break}union|=m}if(!ok||pc(union)<n-k-1){propagationSkips++;continue}p[u]=v;go(k+1,used|bit,next);p[u]=-1}}
 go(0,0,Array(n).fill(ALL));
}

 const init=canon(Array(n).fill(0),new Map),queue=[init],seen=new Map([[init.key,0]]);let graphEdges=[],expand=0,steps=0,accepted=0,byDepth={},winner=null,complete=false,stopped="";
 init.depth=0;init.parent=null;
 function pack(q){return q.ds.join('')+'|'+q.depth+'|'+[...q.fs].map(([i,m])=>(i*65536+(m>>>0)).toString(36)).join('.')+'|'+JSON.stringify(q.parent)}
 function hash(s){let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,"0")}
 function restore(t){
  if(t===null)return init;
  let ds,F,depth;
  if(t.join){let a=queue[t.join[0]],b=queue[t.join[1]],p=t.p,order=p.map((_,v)=>p.indexOf(v)),map=moveMap(order),B=prep(b),R=[];ds=b.ds.slice();F=new Map(b.fs);
   for(let u=0;u<n;u++)ds[p[u]]=Math.min(3,ds[p[u]]+a.ds[u]);
   for(let [i,m] of a.fs){let j=remap(i,p,map);for(let k of cycles[j])if(bad[m]&B.F[k])throw Error("invalid checkpoint join");R.push([j,m])}
   for(let [i,m] of R){F.set(i,((F.get(i)||0)|m)>>>0);for(let [j,v] of b.fs){let k=C[i][j];if(k>=0){let z=sum(m,v);if(z)F.set(k,((F.get(k)||0)|z)>>>0)}}}depth=Math.max(a.depth,b.depth)+1;
  }else{let a=queue[t.i];F=a.fs;ds=a.ds.slice();for(let v of t.ns){F=addEdge(F,t.x,v);if(F===null)throw Error("invalid checkpoint star");ds[v]=Math.min(3,ds[v]+1)}if(ds[t.x]+t.ns.length<3)throw Error("checkpoint degree");ds[t.x]=0;let project=forgetMap(t.gone),G=new Map;for(let [i,m] of F){let j=project[i];if(j>=0)G.set(j,((G.get(j)||0)|m)>>>0)}F=G;depth=a.depth+1}
  let q=canon(ds,F);q.depth=depth;q.parent=t;return q;
 }
 let resumeFrom=0;if(resume){queue.length=0;seen.clear();if(resume.parents){for(let [t,h] of resume.parents){let q=restore(t);if(hash(pack(q))!==h)throw Error("checkpoint state hash mismatch "+queue.length);collect(q,queue.length,shape,ids,shapeKey);if(seen.has(q.key))throw Error("duplicate checkpoint");seen.set(q.key,queue.length);queue.push(q)}}else{for(let line of resume.lines){let [ds0,depth0,field,par]=line.split('|');let ds=[...ds0].map(Number),F=new Map;for(let x of field?field.split('.'):[]){let v=parseInt(x,36);F.set(Math.floor(v/65536),v%65536)}let enc=[...F].map(([i,m])=>i*4294967296+(m>>>0)).sort((a,b)=>a-b);let key=ds0+'|'+enc.join(',');if(seen.has(key))throw Error('duplicate checkpoint state');seen.set(key,queue.length);queue.push({key,ds,fs:F,depth:Number(depth0),parent:JSON.parse(par)})}}resumeFrom=Math.max(0,resume.expanded-1);expand=resumeFrom;}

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
 return result;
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
function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
const bank=[],n=7;
function pop(x){let c=0;for(;x;x&=x-1)c++;return c}
function collect(q,id,shapes,ids,key){
 let P=Array.from({length:n},()=>Array(n).fill(0)),Q=Array.from({length:n},()=>Array(n).fill(0)),role=Array.from({length:n},(_,i)=>[q.ds[i],0,0,0,0]),F=q.fs;
 for(let [k,m] of F){let s=shapes[k];if(s.p.length===1){let u=s.p[0]/n|0,v=s.p[0]%n;Q[u][v]|=m;Q[v][u]|=m;if(!s.im)P[u][v]=P[v][u]=m}for(let u=0;u<n;u++){if(s.em>>u&1){role[u][1]++;role[u][2]+=pop(m)}if(s.im>>u&1){role[u][3]++;role[u][4]+=pop(m)}}}
 let roles=role.map(x=>x.join(":")),opt=roles.map(x=>roles.flatMap((y,i)=>x===y?[i]:[])),order=Array.from({length:n},(_,i)=>i).sort((i,j)=>opt[i].length-opt[j].length),p=Array(n).fill(-1),aut=[];
 function check(){for(let [k,m] of F){let s=shapes[k],p2=s.p.map(e=>{let a=p[e/n|0],b=p[e%n];return Math.min(a,b)*n+Math.max(a,b)}).sort((a,b)=>a-b),im=0;for(let u=0;u<n;u++)if(s.im>>u&1)im|=1<<p[u];let dest=ids.get(key(p2,im));if(F.get(dest)!==m)return false}return true}
 function go(k,used){if(k===n){if(check())aut.push(p.slice());return}let u=order[k];for(let v of opt[u])if(!(used>>v&1)){let ok=true;for(let h=0;h<k;h++){let w=order[h];if(Q[u][w]!==Q[v][p[w]]){ok=false;break}}if(ok){p[u]=v;go(k+1,used|1<<v);p[u]=-1}}}
 go(0,0);let I=Array.from({length:n},(_,i)=>i),gens=[],known=new Map([[I.join(""),I]]);
 for(let a of aut)if(!known.has(a.join(""))){gens.push(a);let arr=[...known.values()];for(let k=0;k<arr.length;k++)for(let g of gens){let h=arr[k].map(v=>g[v]),s=h.join("");if(!known.has(s)){known.set(s,h);arr.push(h)}}}
 if(known.size!==aut.length)throw Error("group generators mismatch "+id);
 let counts=Array(32).fill(0),limits=Array(32).fill(21);for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let l=1;l<16;l++){if(P[u][v]>>l&1)counts[l]++;if(Q[u][v]>>l&1)counts[16+l]++}for(let l=1;l<16;l++)for(let d of [3,4,8,16]){let k=d-l;if(k>0&&k<16){limits[l]=Math.min(limits[l],21-counts[16+k]);limits[16+l]=Math.min(limits[16+l],21-counts[k])}}
 let ord=Array.from({length:n},(_,i)=>i).sort((a,b)=>Q[b].filter(x=>x).length-Q[a].filter(x=>x).length);
 bank.push({P,Q,counts,limits,gens,aut:aut.length,order:ord,ds:q.ds});
}
function independentJoins(B,R,productions,start,end,funcs,report=()=>{},doMembership=true){
 const n=7,N=B.length,D=[3,4,8,16],bad=new Uint16Array(65536);for(let m=0;m<65536;m++){let z=0;for(let k=1;k<16;k++)if(m>>k&1)for(let d of D)if(d-k>0&&d-k<16)z|=1<<(d-k);bad[m]=z}let stats={pairs:0,countRejects:0,nodes:0,candidateLabelings:0,orbits:0,accepted:0,rejected:0,records:0,maxOrder:0,membershipChecks:0};
 let successors=new Map;for(let [i,j,c] of productions){let k=i*N+j,a=successors.get(k)||[];a.push(c);successors.set(k,a)}let cache=new Map;
 function profile(id){if(cache.has(id))return cache.get(id);let a=R[id],q=funcs.literalProfile(a.G,a.bag,n,16);if(cache.size>=256)cache.delete(cache.keys().next().value);cache.set(id,q);return q}
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),ma=Array(a.G.length).fill(-1),mb=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)ma[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mb[b.bag[v]]=root(v);for(let [r,M] of [[a,ma],[b,mb]]){for(let u=0;u<r.G.length;u++)if(M[u]<0){M[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=M[u],y=M[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let i=Math.max(1,start);i<end;i++){let a=B[i];for(let j=1;j<=i;j++){
  let b=B[j];stats.pairs++;let skip=false;for(let k=1;k<32;k++)if(b.counts[k]>a.limits[k]){skip=true;break}if(skip){stats.countRejects++;if(successors.has(i*N+j))throw Error("pigeonhole rejects accepted pair");continue}
  let p=Array(n).fill(-1),seen=new Set,accepted=0,order=a.order.slice().sort((u,v)=>Number(!!a.ds[v])-Number(!!a.ds[u]));
  function markOrbit(){let k=p.join("");if(seen.has(k))return false;let arr=[p.slice()];seen.add(k);for(let t=0;t<arr.length;t++){let s=arr[t];for(let g of a.gens){let h=g.map(u=>s[u]),key=h.join("");if(!seen.has(key)){seen.add(key);arr.push(h)}}for(let g of b.gens){let h=s.map(v=>g[v]),key=h.join("");if(!seen.has(key)){seen.add(key);arr.push(h)}}}return true}
  function candidate(){stats.candidateLabelings++;if(!markOrbit())return;stats.orbits++;let H=glue(R[i],R[j],p);if(funcs.forbiddenCycle(H.G,[3,4,8,16])){stats.rejected++;return}stats.accepted++;accepted++;stats.maxOrder=Math.max(stats.maxOrder,H.G.length);
   if(doMembership){let q=funcs.literalProfile(H.G,H.bag,n,16);stats.records+=q.P.size;if(q.ds.every(d=>d===0||d===3))throw Error("literal completed join");let C=successors.get(i*N+j)||[];let found=false;for(let k of C){let r=profile(k);stats.membershipChecks++;if(funcs.labelEquivalent(q.ds,q.P,r.ds,r.P,n)){found=true;break}}if(!found)throw Error("independent literal join lacks successor "+i+" "+j)}}
  function go(k,used,lastZero=-1){stats.nodes++;if(k===n){candidate();return}let u=order[k],empty=false;for(let v=0;v<n;v++)if(!(used>>v&1)){if(!a.ds[u]&&v<=lastZero)continue;if(!b.ds[v]){if(empty)continue;empty=true}let ok=true;for(let h=0;h<k;h++){let w=order[h],z=p[w];if((bad[a.P[u][w]]&b.Q[v][z])||(bad[a.Q[u][w]]&b.P[v][z])){ok=false;break}}if(ok){p[u]=v;go(k+1,used|1<<v,a.ds[u]?lastZero:v);p[u]=-1}}}
  go(0,0);if(accepted>(successors.get(i*N+j)||[]).length)throw Error("possible missing primary accepted labeling "+i+" "+j+" "+accepted);
 }if(i%250===0)report({i,...stats})}
 return{start,end,stats};
}
const fs=require("node:fs"),d=JSON.parse(fs.readFileSync(process.argv[2],"utf8")).closure,start=Number(process.argv[3]||1),end=Number(process.argv[4]||d.states),report=x=>console.error(JSON.stringify(x));if(!d.complete||d.states!==6174)throw Error("need complete primary closure output");const R=materializeParents(d.checkpoint,7);verify(7,16,true,50000,0,false,true,d.checkpoint);console.log(JSON.stringify(independentJoins(bank,R,d.productions.joins,start,end,{literalProfile,forbiddenCycle,labelEquivalent},report,true),null,2));
