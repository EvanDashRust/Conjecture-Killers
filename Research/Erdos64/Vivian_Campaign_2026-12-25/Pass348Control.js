console.log(JSON.stringify(// Pass 348: independent controls for the low-path core and exterior contact separation.
(function(){
let graphs=0,thresholds=0,pairs=0,gaps=0,missingEdges=0,contactPairs=0,packedComponents=0,centralChecks=0,closedCores=0,largeGapCases=0,seed=348;
const rng=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const assert=(v,m)=>{if(!v)throw Error(m);};
function paths(A,s,t,allowed){
 let out=[];function dfs(p){let u=p.at(-1);if(u===t){out.push(p.slice());return;}for(let v of A[u])if(allowed.has(v)&&!p.includes(v)){p.push(v);dfs(p);p.pop();}}
 if(allowed.has(s)&&allowed.has(t))dfs([s]);return out;
}
function bfs(A,s,allowed){let d=new Map([[s,0]]),q=[s];for(let i=0;i<q.length;i++){let u=q[i];for(let v of A[u])if(allowed.has(v)&&!d.has(v)){d.set(v,d.get(u)+1);q.push(v);}}return d;}
function run(A,s,t){
 const V=new Set(A.map((_,i)=>i)),P=paths(A,s,t,V);
 if(!P.length)return;graphs++;
 const lengths=[...new Set(P.map(p=>p.length-1))].sort((a,b)=>a-b);
 for(let ix=0;ix<lengths.length;ix++){
  const L=lengths[ix],H=lengths[ix+1],S=new Set(),B=A.map(()=>new Set());
  const low=P.filter(p=>p.length-1<=L);
  for(let p of low){p.forEach(x=>S.add(x));for(let i=1;i<p.length;i++){B[p[i-1]].add(p[i]);B[p[i]].add(p[i-1]);}}
  thresholds++;
  function one(a,b){
   if(a===t||b===s)return Infinity;
   let U=new Set(S);U.delete(t);U.delete(b);
   let best=Infinity;
   for(let p of paths(B,s,a,U)){let R=new Set(S);for(let v of p)R.delete(v);let z=bfs(B,t,R).get(b);if(z!==undefined)best=Math.min(best,p.length-1+z);}
   return best;
  }
  let sites=[...S];
  for(let i=0;i<sites.length;i++)for(let j=i+1;j<sites.length;j++){
   let a=sites[i],b=sites[j],c=Math.min(one(a,b),one(b,a));
   assert(c<=L,"two-flank bound");pairs++;
  }
  if(H===undefined||H-L<2)continue;
  gaps++;const G=H-L,R=Math.floor((G-1)/2);if(G>=3*L-1)largeGapCases++;
  for(let u of sites)for(let v of A[u])if(S.has(v)){assert(B[u].has(v),"core is not induced");missingEdges++;}
  let O=new Set([...V].filter(v=>!S.has(v)));
  while(O.size){
   let start=O.values().next().value,C=new Set(bfs(A,start,O).keys());for(let v of C)O.delete(v);
   let T=new Set();for(let v of C)for(let w of A[v])if(S.has(w))T.add(w);
   const D=A.map((a,u)=>a.filter(v=>C.has(u)&&C.has(v)||C.has(u)&&T.has(v)||T.has(u)&&C.has(v)));
   const W=new Set([...C,...T]),ball=new Set();
   for(let x of T){
    let ds=bfs(D,x,W);
    for(let y of T)if(x<y){assert(ds.get(y)>=G,"exterior port distance");contactPairs++;}
    if(T.size>=2){let size=0;for(let [v,d] of ds)if(d<=R){assert(!ball.has(v),"overlapping port balls");ball.add(v);if(C.has(v))size++;}
     assert(size>=R,"ball does not contain radius many private vertices");}
   }
   if(T.size>=2){assert(C.size>=T.size*R,"packing volume");packedComponents++;}
  }
  const high=P.find(p=>p.length-1===H);
  for(let i=0;i<high.length;i++)if(S.has(high[i])){assert(Math.min(i,H-i)<=L-1+Math.floor(L/2),"central strip in low core");centralChecks++;}
  if(H>3*L-1){assert(paths(B,s,t,S).every(p=>p.length-1<=L),"long path within low core");closedCores++;}
 }
}
for(let n=2;n<=5;n++){
 let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 for(let m=1;m<2**E.length;m++){
  let A=Array.from({length:n},()=>[]);for(let e=0;e<E.length;e++)if(m>>e&1){let [u,v]=E[e];A[u].push(v);A[v].push(u);}
  run(A,0,n-1);
 }
}
for(let i=0;i<600;i++){
 let n=6+rng(2),A=Array.from({length:n},()=>[]);
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rng(7)<3){A[u].push(v);A[v].push(u);}
 run(A,0,n-1);
}
// Long theta/remote tripod controls deliberately omit the graph degree/license hypotheses.
for(let r=2;r<=14;r++){
 for(let m=2;m<=4;m++){
  let A=[[],[]];function add(){A.push([]);return A.length-1;}
  function edge(u,v){A[u].push(v);A[v].push(u);}
  function chain(u,v,len){while(len-->1){let w=add();edge(u,w);u=w;}edge(u,v);}
  let feet=[];for(let i=0;i<m;i++){let x=add();edge(0,x);edge(x,1);feet.push(x);}
  let hub=add();for(let x of feet)chain(x,hub,r);
  run(A,0,1);
 }
}
return {graphs,thresholds,pairs,gaps,missingEdges,contactPairs,packedComponents,centralChecks,closedCores,largeGapCases,status:"passed"};
})(),null,2));
