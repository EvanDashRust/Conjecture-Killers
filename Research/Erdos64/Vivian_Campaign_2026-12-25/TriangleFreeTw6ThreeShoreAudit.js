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
 if(def<=6&&verts.length){for(let t=Math.max(3,def);t<=6;t++){function alloc(j,left,C){if(j===verts.length){if(left)return;let roots=verts.filter((_,i)=>C[i]>0),caps=C.filter(x=>x>0);if(!roots.length)return;defStats.eligible++;defStats.byDef[t]=(defStats.byDef[t]||0)+1;let p=maskPort(F,roots,caps),g=cat.get(p.key);if(!g)g={caps:p.caps,masks:p.masks,count:0,min:order,max:order,example:{state:i,actual,rootEdges:RE.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.roots}};if(order<g.min){g.min=order;g.example={state:i,actual,rootEdges:RE.flatMap((e,k)=>mask>>k&1?[e]:[]),roots:p.roots}}g.max=Math.max(g.max,order);g.count++;cat.set(p.key,g);return}for(let e=min[j];e<=left;e++)alloc(j+1,left-e,[...C,e])}alloc(0,t,[])}}

  for(let j=start;j<RE.length;j++){let [u,v]=RE[j];if(!(actual>>u&1)||!(actual>>v&1))continue;let F2=addEdge(F,u,v);if(F2===null)continue;let D=ds.slice();D[u]=Math.min(3,D[u]+1);D[v]=Math.min(3,D[v]+1);scan(j+1,F2,D,mask|1<<j)}
 }scan(0,q.fs,q.ds,0)
 }if(i%500===0)report({state:i,...defStats,types:cat.size})}
result.ports={...defStats,types:[...cat.values()].map((g,id)=>({...g,id})),patterns:Object.fromEntries([...patterns])};
 return result;
}

function makeVariants(c,t,k,mode){
 let A=c.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===t),map=new Map;
 for(let o of A){
  let s=o.caps.flatMap((n,i)=>Array(n).fill(i));
  function save(p){let m=p.flatMap(u=>p.map(v=>o.masks[u][v])),key=m.join(",");if(!map.has(key))map.set(key,{id:o.id,p:p.slice(),m:Uint16Array.from(m)})}
  function visit(p,left){if(p.length===t){save(p);return}
   if((mode==="split"||mode==="partial")&&p.length===k){save([...p,...left]);return}
   let seen=new Set;for(let j=0;j<left.length;j++){let u=left[j];if(seen.has(u))continue;seen.add(u);if(mode==="split"&&p.length&&u<p.at(-1))continue;visit([...p,u],left.filter((_,i)=>i!==j))}
  }visit([],s)
 }return [...map.values()];
}
function countVariants(c,a,b,z){return [makeVariants(c,a+b,a,"split").length,makeVariants(c,a+z,a,"partial").length,makeVariants(c,b+z,b,"all").length];}
function tripleScan(c,a,b,z,targets){
 let A=makeVariants(c,a+b,a,"split"),B=makeVariants(c,a+z,a,"partial"),C=makeVariants(c,b+z,b,"all"),ta=a+b,tb=a+z,tc=b+z;
 let bad2=new Uint16Array(65536),cache=new Map, bad3=(x,y)=>{let k=x*65536+y,r=cache.get(k);if(r!==undefined)return r;let m=0;for(let i=0;i<16;i++)if(x>>i&1)for(let j=0;j<16;j++)if(y>>j&1)for(let d of targets){let n=d-3-i-j;if(n>=0&&n<16)m|=1<<n}cache.set(k,m);return m};
 for(let m=0;m<65536;m++)for(let x=0;x<16;x++)if(m>>x&1)for(let d of targets){let n=d-2-x;if(n>=0&&n<16)bad2[m]|=1<<n}
 let pairs=0,abOK=0,cChecks=0,cPairOK=0,cTripleReject=0,positives=0,witness=[];
 for(let x of A)for(let y of B){pairs++;let ok=true;for(let i=0;i<a;i++)for(let j=i+1;j<a;j++){let p=x.m[i*ta+j],q=y.m[i*tb+j];if((p&1)&&(q&1)||(bad2[p]&q))ok=false}if(!ok)continue;abOK++;
 let pair=[],triple=[];
 for(let i=0;i<b;i++)for(let j=i+1;j<b;j++){let q=x.m[(a+i)*ta+a+j];pair.push([i*tc+j,bad2[q]|(q&1)])}
 for(let i=0;i<z;i++)for(let j=i+1;j<z;j++){let q=y.m[(a+i)*tb+a+j];pair.push([(b+i)*tc+b+j,bad2[q]|(q&1)])}
 for(let i=0;i<b;i++)for(let j=0;j<z;j++){let f=0;for(let k=0;k<a;k++)f|=bad3(x.m[k*ta+a+i],y.m[k*tb+a+j]);triple.push([i*tc+b+j,f])}
 for(let w of C){cChecks++;let m=w.m,ok=true;for(let [i,f] of pair)if(m[i]&f){ok=false;break}if(!ok)continue;cPairOK++;
 for(let [i,f] of triple)if(m[i]&f){ok=false;break}if(!ok){cTripleReject++;continue}
 positives++;if(witness.length<100000)witness.push({A:x.id,B:y.id,C:w.id,pA:x.p,pB:y.p,pC:w.p})
 }
 }return {a,b,z,targets,variants:[A.length,B.length,C.length],pairs,abOK,cChecks,cPairOK,cTripleReject,positives,witness}
}
function independentVariants(c,t,k,mode){
 let out=new Map;
 for(let o of c.types){if(o.caps.reduce((x,y)=>x+y,0)!==t)continue;let slots=o.caps.flatMap((d,i)=>Array(d).fill(i));
 let p=Array.from({length:t},(_,i)=>i);
 function save(){let roots=p.map(i=>slots[i]);if(mode==="split"&&roots.slice(0,k).some((u,i)=>i&&roots[i-1]>u))return;if(mode!=="all"&&roots.slice(k).some((u,i)=>i&&roots[k+i-1]>u))return;
 let m=roots.flatMap(u=>roots.map(v=>o.masks[u][v])),key=m.join(",");if(!out.has(key))out.set(key,{id:o.id,p:roots,m:Uint16Array.from(m)})}
 for(;;){save();let i=t-2;while(i>=0&&p[i]>p[i+1])i--;if(i<0)break;let j=t-1;while(p[j]<p[i])j--;[p[i],p[j]]=[p[j],p[i]];for(let l=i+1,r=t-1;l<r;l++,r--)[p[l],p[r]]=[p[r],p[l]]}
 }return [...out.values()]
}
function independentTriple(c,a,b,z,targets){
 let A=independentVariants(c,a+b,a,"split"),B=independentVariants(c,a+z,a,"partial"),C=independentVariants(c,b+z,b,"all"),ta=a+b,tb=a+z,tc=b+z;
 let M=[...new Set([...A,...B,...C].flatMap(o=>Array.from(o.m)))],ind=new Map(M.map((m,i)=>[m,i])),L=M.map(m=>Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1)),K=M.length,F=new Uint8Array(K*K);
 for(let i=0;i<K;i++)for(let j=0;j<K;j++){if((M[i]&M[j]&1)||L[i].some(x=>L[j].some(y=>targets.includes(x+y+2))))F[i*K+j]=1}
 for(let o of [...A,...B,...C])o.m=Uint16Array.from(o.m,m=>ind.get(m));
 let pairs=0,abOK=0,cChecks=0,cPairOK=0,cTripleReject=0,positives=0,witness=[];
 for(let x of A)for(let y of B){pairs++;let ok=true;for(let i=0;i<a;i++)for(let j=i+1;j<a;j++)if(F[x.m[i*ta+j]*K+y.m[i*tb+j]])ok=false;if(!ok)continue;abOK++;
 for(let w of C){cChecks++;let ok=true;for(let i=0;i<b;i++){for(let j=i+1;j<b;j++)if(F[x.m[(a+i)*ta+a+j]*K+w.m[i*tc+j]]){ok=false;break}if(!ok)break}if(!ok)continue;
 for(let i=0;i<z;i++){for(let j=i+1;j<z;j++)if(F[y.m[(a+i)*tb+a+j]*K+w.m[(b+i)*tc+b+j]]){ok=false;break}if(!ok)break}if(!ok)continue;cPairOK++;
 for(let i=0;i<a&&ok;i++)for(let j=0;j<b&&ok;j++)for(let k=0;k<z&&ok;k++){let X=L[x.m[i*ta+a+j]],Y=L[y.m[i*tb+a+k]],Z=L[w.m[j*tc+b+k]];if(X.some(u=>Y.some(v=>Z.some(t=>targets.includes(u+v+t+3)))))ok=false}
 if(!ok){cTripleReject++;continue}positives++;if(witness.length<100000)witness.push({A:x.id,B:y.id,C:w.id,pA:x.p,pB:y.p,pC:w.p})
 }
 }return {a,b,z,targets,variants:[A.length,B.length,C.length],pairs,abOK,cChecks,cPairOK,cTripleReject,positives,witness}
}
function physicalTriple(c,r){
 let results=[],cache=new Map;
 for(let h of r.witness){let ids=[h.A,h.B,h.C],orders=ids.map(i=>c.types[i]),graphs=orders.map(o=>{let R=o.caps.length,n=o.min;if(cache.has(o.id))return cache.get(o.id);if(n!==o.max||n>8)throw Error("not small");let Gs=[],base=Array.from({length:n},()=>[]),E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){if(v<R){if(o.masks[u][v]&2){base[u].push(v);base[v].push(u)}}else E.push([u,v])}
 for(let set=0;set<1<<E.length;set++){let G=base.map(L=>L.slice());E.forEach(([u,v],i)=>{if(set>>i&1){G[u].push(v);G[v].push(u)}});if(G.some((L,i)=>L.length<Math.max(0,3-(o.caps[i]||0))))continue;
 let P=Array.from({length:R},()=>Array(R).fill(0));let targetIn=false;for(let u=0;u<n;u++){if(u<R)P[u][u]=1;function dfs(v,seen,l){for(let w of G[v]){if(w===u&&l>=2&&[3,4,8,16].includes(l+1))targetIn=true;if(seen>>w&1)continue;if(u<R&&w<R)P[u][w]|=1<<(l+1);dfs(w,seen|1<<w,l+1)}}dfs(u,1<<u,0)}
 if(!targetIn&&JSON.stringify(P)===JSON.stringify(o.masks))Gs.push(G)
 }if(!Gs.length)throw Error("no graphs");cache.set(o.id,Gs);return Gs});
 for(let A of graphs[0])for(let B of graphs[1])for(let C of graphs[2]){
 let a=r.a,b=r.b,z=r.z,n=A.length,m=B.length,G=[...A.map(L=>L.slice()),...B.map(L=>L.map(v=>v+n)),...C.map(L=>L.map(v=>v+n+m))];
 function add(u,v){if(G[u].includes(v))throw Error("duplicate edge");G[u].push(v);G[v].push(u)}
 for(let i=0;i<a;i++)add(h.pA[i],n+h.pB[i]);for(let i=0;i<b;i++)add(h.pA[a+i],n+m+h.pC[i]);for(let i=0;i<z;i++)add(n+h.pB[a+i],n+m+h.pC[b+i]);
 let cycles=[];for(let s=0;s<G.length;s++){function dfs(p){let v=p.at(-1);for(let u of G[v]){if(u===s&&[3,4,8,16].includes(p.length)&&p[1]<v)cycles.push(p.slice());else if(u>s&&!p.includes(u)&&p.length<16)dfs([...p,u])}}dfs([s])}
 let shore=u=>u<n?0:u<n+m?1:2,dyadic=cycles.filter(p=>p.length!==3),cross=p=>p.reduce((sum,u,i)=>sum+Number(shore(u)!==shore(p[(i+1)%p.length])),0);if(!dyadic.length)throw Error("residual failure");
 results.push({h,edges:G.flatMap((L,u)=>L.filter(v=>u<v).map(v=>[u,v])),cycle:dyadic[0],crossing:cross(dyadic[0]),triangles:cycles.filter(p=>p.length===3).length,cycleLengths:[...new Set(dyadic.map(p=>p.length))]})
 }
 }return results;
}
const fs=require("fs"),manifest=JSON.parse(fs.readFileSync("TreewidthSixClosureParents-Manifest.json","utf8"));
const checkpoint={expanded:manifest.expanded,parents:manifest.parts.flatMap(p=>fs.readFileSync(p.file,"utf8").trim().split("\n").map(JSON.parse))};
const depthBounds=JSON.parse(fs.readFileSync("RootedProfileOrderRigidityResults.json","utf8")).triangleFree.lo,report=()=>{};
const c=verify(7,16,true,100000,1,"parents",true,checkpoint).ports;
let all=[];for(let target of [[4,8,16],[3,4,8,16]])for(let pat of [[2,2,4],[2,3,3],[3,3,3]]){
 let a=tripleScan(c,...pat,target),b=independentTriple(c,...pat,target);
 if(a.positives!==b.positives||a.cPairOK!==b.cPairOK||a.abOK!==b.abOK||JSON.stringify(a.witness.map(x=>JSON.stringify(x)).sort())!==JSON.stringify(b.witness.map(x=>JSON.stringify(x)).sort()))throw Error("independent scan mismatch");
 all.push({primary:a,independent:b,physical:physicalTriple(c,a)})
}console.log(JSON.stringify(all,null,2))
