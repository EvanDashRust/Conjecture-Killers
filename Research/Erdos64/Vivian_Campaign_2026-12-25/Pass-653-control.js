// Pass 653: mixed targets, far-source stars, and rich-label triple accounting.
// No original graph theorem is tested here. C is computed by exhaustive
// local cut inspection for each synthetic graph, not assumed from math.
let seed=653;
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
let mixed=0,flow=0,overlap=0;
for(let t=0;t<700;t++){
 let n=7+rnd(5),adj=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)<3){adj[i]|=1<<j;adj[j]|=1<<i}
 let Q=1,W=0,R=0,Z=0;for(let v=1;v<n;v++){if(rnd(3)!==0)W|=1<<v;if(rnd(4)!==0)R|=1<<v;else if(rnd(3)!==0)Z|=1<<v}
 if(!W||!R)continue;let tg=groups(bits(W,n),1+rnd(3)),sr=groups(bits(R,n),1+rnd(n-1)),K=Math.max(...tg.map(pop)),C=cutConstant(n,adj,Q,W);
 if(W&Z)overlap++;
 tg.push(...bits(Z,n).map(v=>1<<v));
 let [tmax]=maxFlow(n,adj,Q,sr,tg,sr.map(x=>Math.ceil(pop(x)/K)),true);
 assert(tmax*K>=pop(R)/C-pop(Q)-1e-9);mixed++;flow+=tmax;
}
function path(adj,s,t){let pre=new Map([[s,-1]]),q=[s];for(let i=0;i<q.length;i++)for(const u of adj[q[i]])if(!pre.has(u)){pre.set(u,q[i]);q.push(u)}assert(pre.has(t));let p=[];for(let x=t;x!==-1;x=pre.get(x))p.push(x);return p.reverse()}
let stars=0,triples=0,returns=0;
for(let z=0;z<450;z++){
 let n=4+rnd(9),refs=[];for(let i=0;i<n;i++)if(rnd(4)!==0){let j=(i+1+rnd(n-1))%n;refs.push([i,j])}
 let cut=[],best=-1;for(let h=0;h<(1<<n);h++){let E=refs.filter(([i,j])=>(h>>i&1)&&!(h>>j&1));if(E.length>best){best=E.length;cut=E}}assert(4*cut.length>=refs.length);
 let receivers=new Map();for(const [i,j] of cut){if(!receivers.has(j))receivers.set(j,[]);receivers.get(j).push(i)}
 let width=n+4,adj=Array.from({length:n*width},()=>[]),root=i=>i*width,allRoots=new Set(Array.from({length:n},(_,i)=>root(i)));function add(u,v){adj[u].push(v);adj[v].push(u)}
 for(let i=0;i<n;i++)for(let h=0;h<width-1;h++)add(root(i)+h,root(i)+h+1);
 let used=new Set();
 for(const [j,A] of receivers){A.forEach((i,k)=>add(root(i)+width-2,root(j)+1+k));stars++;
  let lists=[];
  if(A.length<=2){lists=[A.length===1?[A[0],j]:A.slice()];returns++}
  else{
   let tree=new Set();for(const i of A)for(const x of path(adj,root(i),root(j)+1))tree.add(x);
   let remain=new Set(tree),selectedLeaves=new Set(A.map(root));
   while(selectedLeaves.size>=3){
    let rootv=root(j)+1;if(!remain.has(rootv))rootv=[...remain][0];
    let par=new Map([[rootv,-1]]),order=[rootv];for(let k=0;k<order.length;k++)for(const u of adj[order[k]])if(remain.has(u)&&!par.has(u)){par.set(u,order[k]);order.push(u)}
    let cnt=new Map();let pick=-1;
    for(let k=order.length-1;k>=0;k--){let v=order[k],s=selectedLeaves.has(v)?1:0;for(const u of adj[v])if(par.get(u)===v)s+=cnt.get(u);cnt.set(v,s);if(s>=3&&pick<0)pick=v}
    assert(pick>=0);let subtree=[pick];for(let k=0;k<subtree.length;k++)for(const u of adj[subtree[k]])if(par.get(u)===subtree[k])subtree.push(u);
    let leaf=subtree.filter(v=>selectedLeaves.has(v));assert(leaf.length>=3&&leaf.length<=6);lists.push(leaf.slice(0,3).map(v=>v/width));triples++;
    for(const v of subtree){remain.delete(v);selectedLeaves.delete(v)}
   }
   assert(18*lists.length>=A.length);
  }
  for(const T of lists){let support=new Set();for(let i=0;i<T.length;i++)for(let k=i+1;k<T.length;k++){let P=path(adj,root(T[i]),root(T[k]));assert(P.length-1>=width-2);assert(P.slice(1,-1).every(v=>!allRoots.has(v)));for(const v of P)support.add(v)}
   for(const v of support){assert(!used.has(v));used.add(v)}
  }
 }
}
let richCases=0,tripleCount=0;
for(let z=0;z<600;z++){
 let n=8+rnd(20),t=1+rnd(12),E=Array.from({length:t},()=>[]);
 for(let y=0;y<t;y++)for(let i=0;i<n;i++)if(rnd(5)<2)E[y].push(i);
 let usedI=new Set(),usedY=new Set();for(let y=0;y<t;y++){let a=E[y].filter(i=>!usedI.has(i));if(a.length>=3){a.slice(0,3).forEach(i=>usedI.add(i));usedY.add(y);tripleCount++}}
 let remaining=new Set();for(let y=0;y<t;y++)if(!usedY.has(y)){let a=E[y].filter(i=>!usedI.has(i));assert(a.length<=2);a.forEach(i=>remaining.add(i))}
 assert(remaining.size<=2*t);assert(usedI.size===3*usedY.size);richCases++;
}
console.log(JSON.stringify({mixedTargetCases:mixed,flowUnits:flow,overlapCases:overlap,starCases:450,stars,triples,returns,richCases,tripleCount}));
