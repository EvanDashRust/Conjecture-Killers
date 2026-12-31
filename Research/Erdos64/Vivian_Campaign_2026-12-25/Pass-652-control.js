// Pass 652: capped direct flow and terminal-core controls.
// No original graph theorem is tested here. C is computed by exhaustive
// local cut inspection for each synthetic graph, not assumed from math.
let seed=652;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function assert(x){if(!x)throw Error("assertion")}
function pop(m){let r=0;while(m){m&=m-1;r++}return r}
function bits(m,n){return Array.from({length:n},(_,i)=>i).filter(i=>(m>>i)&1)}
function cutConstant(n,adj,Q,W){
 const all=(1<<n)-1; let C=1;
 for(let H=0;H<=all;H++)if((H&Q)===Q){
  let remain=all^H,U=0;
  while(remain){
   let todo=remain&-remain,comp=0;
   while(todo){let b=todo&-todo;todo^=b;if(comp&b)continue;comp|=b;
    todo|=adj[31-Math.clz32(b)]&remain&~comp;}
   remain&=~comp;if(!(comp&W))U|=comp;
  } C=Math.max(C,Math.ceil((pop(U)+pop(H))/pop(H)));
 }return C;
}
function maxFlow(n,adj,Q,src,tgt,quota,direct){
 const S=2*n+src.length+tgt.length,T=S+1,N=T+1,cap=Array.from({length:N},()=>Array(N).fill(0));
 const W=tgt.reduce((a,b)=>a|b,0), R=src.reduce((a,b)=>a|b,0),inf=n+1;
 function add(a,b,c){cap[a][b]+=c}
 for(let v=0;v<n;v++)if(!(Q>>v&1)){
  add(2*v,2*v+1,1);
  if(!(W>>v&1))for(const u of bits(adj[v]&~Q,n))if(!direct||!(R>>u&1))add(2*v+1,2*u,inf);
 }
 for(let i=0;i<src.length;i++){let node=2*n+i;add(S,node,quota[i]);for(const v of bits(src[i],n))add(node,2*v,inf)}
 for(let i=0;i<tgt.length;i++){let node=2*n+src.length+i;add(node,T,1);for(const v of bits(tgt[i],n))add(2*v+1,node,inf)}
 let V=0;
 while(true){let p=Array(N).fill(-1),q=[S];p[S]=S;for(let j=0;j<q.length;j++)for(let v=0;v<N;v++)if(p[v]<0&&cap[q[j]][v]>0){p[v]=q[j];q.push(v)}
  if(p[T]<0)break;let d=inf;for(let v=T;v!==S;v=p[v])d=Math.min(d,cap[p[v]][v]);for(let v=T;v!==S;v=p[v]){cap[p[v]][v]-=d;cap[v][p[v]]+=d}V+=d;
 }
 return [V,src.map((_,i)=>quota[i]-cap[S][2*n+i])];
}
function groups(vs,k){let a=[];while(vs.length){let m=0,s=1+rnd(k);while(s--&&vs.length)m|=1<<vs.shift();a.push(m)}return a}
let tests=0, flowUnits=0;
for(let t=0;t<650;t++){
 let n=7+rnd(5),adj=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)<3){adj[i]|=1<<j;adj[j]|=1<<i}
 let Q=1,W=0,R=0;for(let i=1;i<n;i++){if(rnd(3)!==0)W|=1<<i;if(rnd(4)!==0)R|=1<<i}if(!W||!R)continue;
 let tg=groups(bits(W,n),1+rnd(3)),sr=groups(bits(R,n),1+rnd(n-1)),K=Math.max(...tg.map(pop)),C=cutConstant(n,adj,Q,W);
 let quotas=sr.map(m=>Math.ceil(pop(m)/K)),[v,f]=maxFlow(n,adj,Q,sr,tg,quotas,true);
 assert(v*K>=pop(R)/C-pop(Q)-1e-9);assert(f.every((x,i)=>x<=quotas[i]));flowUnits+=v;tests++;
}
// Enumerate every terminal-to-terminal simple path; every surviving triangle
// outside the terminal core has at most one joint to that core.
function graph(n){return Array.from({length:n},()=>[])}
function add(A,u,v){if(!A[u].includes(v)){A[u].push(v);A[v].push(u)}}
function edgeKey(a,b){return Math.min(a,b)+":"+Math.max(a,b)}
function terminalCore(A,R,H){
 let V=new Set([...R].filter(v=>!H.has(v))),E=new Set();
 for(const s of R)if(!H.has(s)){
  function dfs(path,seen){
   let v=path.at(-1);
   if(v!==s&&R.has(v)){for(let i=0;i<path.length;i++){V.add(path[i]);if(i)E.add(edgeKey(path[i-1],path[i]))}}
   for(const u of A[v])if(!H.has(u)&&!seen.has(u)){seen.add(u);path.push(u);dfs(path,seen);path.pop();seen.delete(u)}
  }dfs([s],new Set([s]));
 }return [V,E]
}
let coreTests=0,cycleOutside=0,jointTests=0;
for(let t=0;t<500;t++){
 let n=7+rnd(3),A=graph(n),R=new Set([0,1]),H=new Set();
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)<2)add(A,i,j);
 if(t%2)add(A,0,1);
 // Protected triangle disjoint from the sources.
 let T=[n-3,n-2,n-1];add(A,T[0],T[1]);add(A,T[1],T[2]);add(A,T[2],T[0]);
 for(let v=2;v<n;v++)if(rnd(4)===0)H.add(v);
 let [core,edges]=terminalCore(A,R,H),seen=new Set();
 for(let v=0;v<n;v++)if(!H.has(v)&&!core.has(v)&&!seen.has(v)){
  let q=[v],J=new Set();seen.add(v);
  for(let i=0;i<q.length;i++)for(const u of A[q[i]])if(!H.has(u)){
   if(core.has(u))J.add(u);else if(!seen.has(u)){seen.add(u);q.push(u)}}
  assert(J.size<=1);jointTests++;
 }
 if(T.every(v=>!H.has(v))&&!T.some((v,i)=>edges.has(edgeKey(v,T[(i+1)%3])))){
  assert(T.filter(v=>core.has(v)).length<=1);cycleOutside++;
 }
 coreTests++;
}
// Synthetic private slots: logical anchors 0..5, each slot is an expanded
// chain with an internal triangle branch. Direct paths avoiding all source
// anchors internally cannot enter an unrelated escape slot.
let slots=0, pathsChecked=0;
for(let t=0;t<200;t++){
 const A=graph(18),R=new Set([0,1,2,3]),H=new Set([4,5]);let owner=new Map();
 const specs=[[0,1],[2,3],[0,4],[3,5]];
 for(let i=0;i<4;i++){let k=6+3*i,[a,b]=specs[i];add(A,a,k);add(A,k,k+1);add(A,k+1,k+2);add(A,k+2,k);add(A,k+1,b);for(let j=0;j<3;j++)owner.set(k+j,i)}
 add(A,0,2);add(A,1,3);
 for(const s of R){
  function rec(path){let v=path.at(-1);if(v!==s&&R.has(v))return;
   for(const u of A[v])if(!path.includes(u)&&!H.has(u)){
    if(owner.has(u)&&owner.get(u)<2){assert(specs[owner.get(u)].includes(s));}
    pathsChecked++;rec([...path,u])
   }}rec([s]);
 }slots++;
}
// Independent replay of Mabel's 13-vertex graph and deletion ranks.
const E=[[0,1],[1,2],[2,0]];
for(let s=0;s<2;s++){let a=s+1,p=3+5*s,q=p+1,h=p+2,k=p+3,r=p+4;E.push([0,p],[0,q],[p,q],[p,h],[h,r],[q,k],[k,r],[r,a])}
function rank(n,E,omit){let A=graph(n),e=0;for(const [a,b] of E)if(!omit.has(edgeKey(a,b))){add(A,a,b);e++}
 let c=0,seen=new Set();for(let v=0;v<n;v++)if(!seen.has(v)){c++;let Q=[v];seen.add(v);for(let j=0;j<Q.length;j++)for(const u of A[Q[j]])if(!seen.has(u)){seen.add(u);Q.push(u)}}
 return e-n+c;
}
let A=graph(13);for(const [a,b] of E)add(A,a,b);let hist=new Map(),r=rank(13,E,new Set());
for(let s=0;s<13;s++){
 function dfs(path){let v=path.at(-1);for(const u of A[v]){
  if(u===s&&path.length>=3&&path[1]<path.at(-1)){
   let ed=new Set(path.map((x,i)=>edgeKey(x,path[(i+1)%path.length]))),d=r-rank(13,E,ed),key=path.length+","+d;hist.set(key,(hist.get(key)||0)+1)
  }else if(u>s&&!path.includes(u))dfs([...path,u])
 }}dfs([s]);
}
const rankRows=[...hist].map(([k,v])=>[...k.split(",").map(Number),v]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
assert(r===7);assert(JSON.stringify(rankRows)===JSON.stringify([[3,3,3],[5,3,2],[5,4,4],[6,3,2],[6,4,4],[6,5,4],[7,5,4],[9,7,4],[10,7,8],[11,7,4]]));
console.log(JSON.stringify({cappedFlowCases:tests,flowUnits,coreTests,cycleOutside,jointTests,slotCases:slots,pathsChecked,rankRows}));

