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
 let resumeFrom=0;if(resume){queue.length=0;seen.clear();if(resume.parents){for(let [t,h] of resume.parents){let q=restore(t);if(hash(pack(q))!==h)throw Error("checkpoint state hash mismatch "+queue.length);if(seen.has(q.key))throw Error("duplicate checkpoint");seen.set(q.key,queue.length);queue.push(q)}}else{for(let line of resume.lines){let [ds0,depth0,field,par]=line.split('|');let ds=[...ds0].map(Number),F=new Map;for(let x of field?field.split('.'):[]){let v=parseInt(x,36);F.set(Math.floor(v/65536),v%65536)}let enc=[...F].map(([i,m])=>i*4294967296+(m>>>0)).sort((a,b)=>a-b);let key=ds0+'|'+enc.join(',');if(seen.has(key))throw Error('duplicate checkpoint state');seen.set(key,queue.length);queue.push({key,ds,fs:F,depth:Number(depth0),parent:JSON.parse(par)})}}resumeFrom=Math.max(0,resume.expanded-1);expand=resumeFrom;}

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

// Port-labelled profiles for residual deficits 5 and 6, all lengths through 15.
const cat=new Map,patterns=new Map,defStats={rootSets:0,visits:0,eligible:0,byDef:{}};const RE=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)RE.push([u,v]);
function allPatterns(t){if(patterns.has(t))return patterns.get(t);let M=[];function pairings(A,p){if(!A.length){M.push(p);return}let u=A[0];for(let j=1;j<A.length;j++)pairings(A.slice(1).filter((_,k)=>k!==j-1),[...p,[u,A[j]]])}for(let m=1;m<(1<<t);m++){if(pc(m)%2)continue;let A=Array.from({length:t},(_,i)=>i).filter(i=>m>>i&1);pairings(A,[])}patterns.set(t,M);return M}
function maskPort(F,roots,caps){
 let singles=roots.map(u=>roots.map(v=>u===v?1:0)),fcache=new Map;
 function fm(p,avoid){p=p.slice().sort((a,b)=>a-b);let key=p.join(",")+":"+avoid,x=fcache.get(key);if(x!==undefined)return x;let em=0;for(let e of p){let [u,v]=ends(e);em|=1<<u|1<<v}let free=ALL&~(em|avoid),m=0;for(let im=free;;im=(im-1)&free){let j=ids.get(shapeKey(p,im));if(j!==undefined)m|=F.get(j)||0;if(!im)break}m>>>=0;fcache.set(key,m);return m}
 for(let u=0;u<roots.length;u++)for(let v=u+1;v<roots.length;v++)singles[u][v]=singles[v][u]=fm([pair(roots[u],roots[v])],0);
 let keys=roots.map((u,i)=>caps[i]+":"+roots.flatMap((v,j)=>i===j?[]:[caps[j]+"/"+singles[i][j]]).sort().join(","));for(;;){let uniq=[...new Set(keys)].sort(),ci=keys.map(x=>uniq.indexOf(x)),next=roots.map((u,i)=>ci[i]+":"+roots.flatMap((v,j)=>i===j?[]:[ci[j]+"/"+singles[i][j]]).sort().join(","));if(new Set(next).size===uniq.length){keys=next;break}keys=next}
 let groups=[];for(let c of [...new Set(caps)].sort((a,b)=>a-b))for(let k of [...new Set(keys.filter((_,i)=>caps[i]===c))].sort())groups.push(roots.flatMap((u,i)=>caps[i]===c&&keys[i]===k?[i]:[]));
 let best=null;
 function value(P,stubs){let em=0,zero=0,p=[];for(let [i,j] of P){let u=stubs[i],v=stubs[j];if(u===v){if((em|zero)>>u&1)return 0;zero|=1<<u}else{if((em|zero)&((1<<u)|(1<<v)))return 0;em|=1<<u|1<<v;p.push(pair(u,v))}}if(!p.length)return 1;return fm(p,zero)}
 function visit(k,O){if(k<groups.length){perm(groups[k],[],p=>visit(k+1,[...O,...p]));return}let c=O.map(i=>caps[i]),m=O.map(i=>O.map(j=>singles[i][j])),key=c.join("")+"|"+m.flat().join(",");if(!best||key<best.key)best={key,caps:c,masks:m,roots:O.map(i=>roots[i])}}
 function perm(a,p,f){if(!a.length){f(p);return}for(let i=0;i<a.length;i++)perm(a.filter((_,j)=>j!==i),[...p,a[i]],f)}visit(0,[]);return best;
}
for(let i=0;i<queue.length;i++){let q=queue[i],active=0,Z=[];for(let u=0;u<n;u++)if(q.ds[u])active|=1<<u;else Z.push(u);for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];defStats.rootSets++;let order=depthBounds[i]+pc(actual);
 function scan(start,F,ds,mask){defStats.visits++;let verts=Array.from({length:n},(_,u)=>u).filter(u=>actual>>u&1),min=verts.map(u=>Math.max(0,3-ds[u])),def=min.reduce((a,b)=>a+b,0);
 if(def<=8&&verts.length){for(let t=Math.max(3,def);t<=8;t++){function alloc(j,left,C){if(j===verts.length){if(left)return;let roots=verts.filter((_,i)=>C[i]>0),caps=C.filter(x=>x>0);if(!roots.length)return;defStats.eligible++;defStats.byDef[t]=(defStats.byDef[t]||0)+1;let p=maskPort(F,roots,caps),g=cat.get(p.key);if(!g)g={caps:p.caps,masks:p.masks,count:0,min:order,max:order,example:{state:i,actual,rootEdges:RE.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.roots}};if(order<g.min){g.min=order;g.example={state:i,actual,rootEdges:RE.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.roots}}g.max=Math.max(g.max,order);g.count++;cat.set(p.key,g);return}for(let e=min[j];e<=left;e++)alloc(j+1,left-e,[...C,e])}alloc(0,t,[])}}

  for(let j=start;j<RE.length;j++){let [u,v]=RE[j];if(!(actual>>u&1)||!(actual>>v&1))continue;let F2=addEdge(F,u,v);if(F2===null)continue;let D=ds.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);scan(j+1,F2,D,mask|1<<j)}
 }scan(0,q.fs,q.ds,0)
 }if(i%500===0)report({state:i,...defStats,types:cat.size})}
result.ports={...defStats,types:[...cat.values()].map((g,id)=>({...g,id})),patterns:Object.fromEntries([...patterns])};
 return result;
}

function scanSingleCut(c,d,targets,timeMs=60000,resume=null){
 const A=c.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===d),start=Date.now(),T=d*(d-1)/2, bad=new Uint16Array(65536);
 for(let m=0;m<65536;m++)for(let x=0;x<16;x++)if(m>>x&1)for(let z of targets){let y=z-2-x;if(y>=0&&y<16)bad[m]|=1<<y}
 const bits=targets.flatMap(z=>Array.from({length:z-1},(_,x)=>[x,z-2-x])).filter(([x,y])=>x<16&&y<16);
 const B=A.map(o=>{let stubs=o.caps.flatMap((k,i)=>Array(k).fill(i)),counts=new Uint8Array(16),row=o.caps.map(()=>new Uint8Array(16));
 for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){let u=stubs[i],v=stubs[j],m=o.masks[u][v];for(let x=0;x<16;x++)if(m>>x&1){counts[x]++;row[u][x]++}}
 for(let u=0;u<o.caps.length;u++){row[u].fill(0);for(let v=0;v<o.caps.length;v++){let m=o.masks[u][v],k=o.caps[v]-(u===v?1:0);for(let x=0;x<16;x++)if(m>>x&1)row[u][x]+=k}}
 return {...o,stubs,counts,row}});
 let stats=resume?{...resume,stopped:false}:{d,types:A.length,pairs:0,countReject:0,rowReject:0,searchReject:0,searchNodes:0,survivors:0,sample:[],next:[0,0],stopped:false};
 for(let i=stats.next[0];i<B.length;i++){for(let j=i===stats.next[0]?Math.max(i,stats.next[1]):i;j<B.length;j++){
 if(stats.pairs%1000===0&&Date.now()-start>timeMs){stats.next=[i,j];stats.stopped=true;return stats}
 stats.pairs++;let a=B[i],b=B[j];if(bits.some(([x,y])=>a.counts[x]+b.counts[y]>T)){stats.countReject++;continue}
 let dom=a.caps.map((_,u)=>b.caps.flatMap((_,v)=>bits.some(([x,y])=>a.row[u][x]+b.row[v][y]>d-1)?[]:[v]));if(dom.some((v,u)=>v.length<a.caps[u])||b.caps.some((k,v)=>dom.filter(L=>L.includes(v)).length<k)){stats.rowReject++;continue}
 const ord=a.caps.map((_,u)=>u).sort((u,v)=>dom[u].length-dom[v].length||a.caps[v]-a.caps[u]||u-v);
 const rem=b.caps.slice(),edges=[];let witness=null;
 function go(k,port,lo){stats.searchNodes++;if(k===ord.length){witness=edges.slice();return true}let u=ord[k];if(port===a.caps[u])return go(k+1,0,0);for(let v of dom[u]){if(v<lo||!rem[v])continue;let ok=true;for(let [x,y] of edges){if((x===u&&y===v)||(bad[a.masks[u][x]]&b.masks[v][y])){ok=false;break}}if(!ok)continue;rem[v]--;edges.push([u,v]);if(go(k,port+1,v+1))return true;edges.pop();rem[v]++}return false}
 if(go(0,0,0)){stats.survivors++;if(stats.sample.length<100)stats.sample.push({a:a.id,b:b.id,edges:witness})}else stats.searchReject++;
 }stats.next=[i+1,i+1]}
 return stats;
}
function independentFast(c,d,targets,timeMs=90000,resume=null){
 let start=Date.now(),types=c.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===d),M=[...new Set(types.flatMap(o=>o.masks.flat()))],mIndex=new Map(M.map((m,i)=>[m,i])),K=M.length,L=M.map(m=>Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1)),bad=new Uint8Array(K*K);
 for(let i=0;i<K;i++)for(let j=0;j<K;j++)for(let x of L[i])for(let y of L[j])if(targets.includes(x+y+2))bad[i*K+j]=1;
 let A=types.map(o=>{let s=o.caps.flatMap((n,i)=>Array(n).fill(i)),pm=s.map(u=>s.map(v=>mIndex.get(o.masks[u][v]))),h=Array(16).fill(0);for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)for(let l of L[pm[i][j]])h[l]++;return{...o,s,pm,h}});
 let stats=resume?{...resume,stopped:false}:{d,total:0,prefilter:0,negative:0,checks:0,positive:[],next:[0,0],stopped:false,masks:K};
 const T=d*(d-1)/2;
 for(let i=stats.next[0];i<A.length;i++){for(let j=i===stats.next[0]?Math.max(i,stats.next[1]):i;j<A.length;j++){
 if(stats.total%10000===0&&Date.now()-start>timeMs){stats.next=[i,j];stats.stopped=true;return stats}
 stats.total++;let a=A[i],b=A[j];let conflict=false;for(let k of targets){for(let v=0;v<=k-2;v++)if(a.h[v]+b.h[k-2-v]>T){conflict=true;break}if(conflict)break}if(conflict){stats.prefilter++;continue}
 let p=new Int16Array(d);
 function visit(k,used){stats.checks++;if(k===d)return Array.from(p);for(let v=0;v<d;v++){if(used>>v&1)continue;let ok=true;for(let j=0;j<k;j++){let u=p[j];if((a.s[k]===a.s[j]&&b.s[v]===b.s[u])||bad[a.pm[k][j]*K+b.pm[v][u]]){ok=false;break}}if(!ok)continue;p[k]=v;let q=visit(k+1,used|1<<v);if(q)return q}return null}
 let q=visit(0,0);if(q)stats.positive.push([a.id,b.id,q]);else stats.negative++;
 }stats.next=[i+1,i+1]}return stats
}
function auditResidual(c,pairs,d){
 const targets=[4,8,16];
 const ids=[...new Set(pairs.flatMap(x=>[x.a,x.b]))],B=new Map;
 function masks(G,r){let P=Array.from({length:r},()=>Array(r).fill(0));for(let u=0;u<r;u++){P[u][u]=1;function go(v,seen,l){if(v!==u&&v<r)P[u][v]|=1<<l;for(let w of G[v])if(!(seen>>w&1))go(w,seen|1<<w,l+1)}go(u,1<<u,0)}return P}
 function cycle(G,ts,cutAt=-1){let best=null;for(let s=0;s<G.length;s++){function go(p,mask){let u=p.at(-1);for(let v of G[u]){if(v===s&&ts.includes(p.length)&&p.length>=3){if(!best||p.length<best.length)best=p.slice()}else if(v>s&&!(mask>>v&1)&&p.length<Math.max(...ts))go([...p,v],mask|1<<v)}}go([s],1<<s)}return best}

 for(let id of ids){let o=c.types[id],gs=[],r=o.caps.length,scanned=0;for(let n=o.min;n<=o.max;n++){
 let E=[],base=Array.from({length:n},()=>[]);for(let u=0;u<r;u++)for(let v=u+1;v<r;v++)if(o.masks[u][v]&2){base[u].push(v);base[v].push(u)}for(let u=0;u<n;u++)for(let v=Math.max(r,u+1);v<n;v++)E.push([u,v]);if(E.length>24)throw Error("large exception");
 for(let m=0;m<2**E.length;m++){scanned++;let G=base.map(L=>L.slice());E.forEach(([u,v],i)=>{if(m>>i&1){G[u].push(v);G[v].push(u)}});if(G.some((x,i)=>i<r?x.length<Math.max(0,3-o.caps[i]):x.length<3))continue;if(cycle(G,[3,4,8,16]))continue;if(JSON.stringify(masks(G,r))===JSON.stringify(o.masks))gs.push(G)}}if(!gs.length)throw Error("no physical realizations");B.set(id,{id,scanned,gs});}
 let result=[],allFail=0;for(let {a,b} of pairs){let A=c.types[a],D=c.types[b],aSt=A.caps.flatMap((n,i)=>Array(n).fill(i)),bSt=D.caps.flatMap((n,i)=>Array(n).fill(i)),maps=new Map;
 function perm(p,unused){if(unused.length){for(let v of unused)perm([...p,v],unused.filter(x=>x!==v));return}let C=aSt.map((u,i)=>[u,bSt[p[i]]]);if(new Set(C.map(x=>x.join(","))).size!==d)return;for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){let m=A.masks[C[i][0]][C[j][0]],n=D.masks[C[i][1]][C[j][1]];for(let x=0;x<16;x++)if(m>>x&1)for(let y=0;y<16;y++)if(n>>y&1&&targets.includes(x+y+2))return}C.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);maps.set(JSON.stringify(C),C)}perm([],Array.from({length:d},(_,i)=>i));
 let checks=0,cyc={},failure=[],example=null,triangle=0;for(let x of B.get(a).gs)for(let y of B.get(b).gs)for(let C of maps.values()){checks++;let n=x.length,G=[...x.map(L=>L.slice()),...y.map(L=>L.map(v=>v+n))];for(let [u,v] of C){G[u].push(v+n);G[v+n].push(u)}if(cycle(G,[3]))triangle++;let p=cycle(G,targets);if(!p){allFail++;failure.push({x,y,C})}else{let crossing=p.reduce((sum,u,i)=>sum+Number((u<n)!==(p[(i+1)%p.length]<n)),0);let key=p.length+":"+crossing;cyc[key]=(cyc[key]||0)+1;if(!example)example={G,p,C}}}result.push({a,b,edgeMatrices:maps.size,checks,cyc,triangle,failure,example})
 }return {types:[...B.values()],result,allFail};
}
const fs=require("fs"),manifest=JSON.parse(fs.readFileSync("TreewidthSixClosureParents-Manifest.json","utf8"));
const checkpoint={expanded:manifest.expanded,parents:manifest.parts.flatMap(p=>fs.readFileSync(p.file,"utf8").trim().split("\n").map(JSON.parse))};
const depthBounds=JSON.parse(fs.readFileSync("RootedProfileOrderRigidityResults.json","utf8")).triangleFree.lo,report=()=>{};
const c=verify(7,16,true,100000,1,"parents",true,checkpoint).ports;
if(process.argv.includes("--catalogue")){console.log(JSON.stringify(c));process.exit(0)}
const primary=scanSingleCut(c,8,[4,8,16],3600000),independent=independentFast(c,8,[4,8,16],3600000);
if(primary.stopped||independent.stopped||primary.pairs!==independent.total||primary.countReject!==independent.prefilter||JSON.stringify(primary.sample.map(x=>[x.a,x.b]))!==JSON.stringify(independent.positive.map(x=>x.slice(0,2))))throw Error("audit mismatch");
const physical=auditResidual(c,primary.sample,8);if(physical.allFail)throw Error("residual counterexample");
console.log(JSON.stringify({rootSets:c.rootSets,visits:c.visits,eligible:c.eligible,byDef:c.byDef,primary,independent,physical},null,2))
