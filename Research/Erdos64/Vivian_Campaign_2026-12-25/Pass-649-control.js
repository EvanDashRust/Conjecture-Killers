// Pass 649: finite cut-to-quota synthetic controls.
// No original graph theorem is tested here. C is computed by exhaustive
// local cut inspection for each synthetic graph, not assumed from math.
let seed=649;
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
let tests=0, positive=0, directPositive=0;
for(let t=0;t<600;t++){
 let n=7+rnd(5),adj=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)<3){adj[i]|=1<<j;adj[j]|=1<<i}
 let Q=1,W=0,R=0;for(let i=1;i<n;i++){if(rnd(3)!==0)W|=1<<i;if(rnd(4)!==0)R|=1<<i}if(!W||!R)continue;
 let tg=groups(bits(W,n),1+rnd(3)),sr=groups(bits(R,n),1+rnd(n-1)),K=Math.max(...tg.map(pop)),A=Math.max(...sr.map(pop)),C=cutConstant(n,adj,Q,W);
 let quota=sr.map(m=>Math.floor(pop(m)/(2*C*K))),[v,f]=maxFlow(n,adj,Q,sr,tg,quota,false);
 let loss=sr.reduce((sum,m,i)=>sum+(f[i]<quota[i]?pop(m):0),0);
 assert(loss<=2*C*pop(Q));if(v>0)positive++;
 let [d]=maxFlow(n,adj,Q,sr,tg,sr.map(()=>1),true);
 assert(d*Math.max(A,K)>=pop(R)/C-pop(Q)-1e-9);if(d>0)directPositive++;
 tests++;
}
console.log(JSON.stringify({tests,positiveQuotaFlows:positive,positiveDirectFlows:directPositive}));
