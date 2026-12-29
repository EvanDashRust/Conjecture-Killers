// Pass 457 finite wiring controls: node Pass-457-controls.js
// Test literal graph geometry; no minimum-order or dyadic-free assertion.
const R={hosts:0,partitions:0,blockChains:0,blockPaths:0,separatorHullTests:0,separatorCases:0,replacementSplices:0};
function ok(x,s){if(!x)throw Error(s)}
function bits(x){let c=0;while(x){x&=x-1;c++}return c}
function vals(mask,n){const r=[];for(let i=0;i<n;i++)if(mask>>i&1)r.push(i);return r}
function reach(A,mask,s){let V=0,Q=[s];if(!(mask>>s&1))return 0;while(Q.length){let v=Q.pop();if(V>>v&1)continue;V|=1<<v;for(const w of A[v])if((mask>>w&1)&&!(V>>w&1))Q.push(w)}return V}
function paths(A,mask,s,t){let lo=Infinity,hi=-1,best=null;function dfs(v,seen,path){if(v===t){let d=path.length-1;if(d<lo)lo=d;if(d>hi){hi=d;best=path.slice()}return}for(const w of A[v])if((mask>>w&1)&&!(seen>>w&1)){path.push(w);dfs(w,seen|1<<w,path);path.pop()}}dfs(s,1<<s,[s]);return {lo,hi,best}}
function deficit(A,mask,s,t){return vals(mask,A.length).reduce((a,v)=>a+Math.max(0,(v===s||v===t?2:3)-A[v].filter(w=>mask>>w&1).length),0)}
function checkChain(A,H,s,t,z,lost){
  // Tarjan edge-biconnected block stack (vertex blocks, bridges included).
  const n=A.length,disc=Array(n).fill(0),low=Array(n).fill(0),stack=[],B=[];let clock=0;
  function dfs(v,par){disc[v]=low[v]=++clock;for(const w of A[v]){
    if(!(H>>w&1)||w===par)continue;
    if(!disc[w]){stack.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){let V=0,E=[];while(stack.length){let e=stack.pop();E.push(e);V|=(1<<e[0])|(1<<e[1]);if(e[0]===v&&e[1]===w)break}B.push({V,E})}}
    else if(disc[w]<disc[v]){stack.push([v,w]);low[v]=Math.min(low[v],disc[w])}
  }}
  dfs(s,-1);ok(stack.length===0,"block stack");
  const T=Array.from({length:n+B.length},()=>[]);
  B.forEach((b,i)=>vals(b.V,n).forEach(v=>{T[v].push(n+i);T[n+i].push(v)}));
  const parent=Array(T.length).fill(-1),Q=[s];parent[s]=s;for(let i=0;i<Q.length;i++)for(const w of T[Q[i]])if(parent[w]<0){parent[w]=Q[i];Q.push(w)}
  ok(parent[t]>=0,"block chain route");let chain=[t];while(chain[chain.length-1]!==s)chain.push(parent[chain[chain.length-1]]);chain.reverse();
  let d=0,p=0,zb=0,a=0;
  for(let i=1;i<chain.length;i+=2){
    const b=B[chain[i]-n],u=chain[i-1],v=chain[i+1],r=paths(A,b.V,u,v);d+=r.lo;p+=r.hi;
    // All edges on a block's vertex set are in that block in a simple graph.
    if(b.E.length>1){a++;for(const w of vals(b.V,n))if(A[w].filter(y=>b.V>>y&1).length===2)zb++}
    R.blockPaths++;
  }
  const r=paths(A,H,s,t);ok(d===r.lo&&p===r.hi,"chain extrema");
  ok(zb<=z+2*lost+2*a,"bivalent block ledger");
  for(let i=2;i<chain.length-1;i+=2){const v=chain[i];ok(v>s&&v<t,"chain junction lies on literal interval");ok(!(reach(A,H&~(1<<v),s)>>t&1),"separator junction");}
  R.blockChains++;
}
function test(A,m){
  const n=A.length,full=(1<<n)-1,P=(1<<(m+1))-1;
  for(let v=0;v<n;v++){if(A[v].length<2)return;const mask=full&~(1<<v),s=v===0?1:0;if(reach(A,mask,s)!==mask)return}
  R.hosts++;
  const all=paths(A,full,0,m);
  // Enumerate predecessor length just below the fixed literal P.
  let pred=0;function dfs(v,seen,k){if(v===m){if(k<m)pred=Math.max(pred,k);return}for(const w of A[v])if(!(seen>>w&1))dfs(w,seen|1<<w,k+1)}dfs(0,1,0);
  const g=m-pred;
  // Test arbitrary connected pieces for all proper nontrivial P intervals,
  // and the particular full P-rooted partition when g permits it.
  for(let l=0;l<m;l++)for(let r=l+1;r<=m;r++){
    if(l===0&&r===m)continue;
    let I=((1<<(r+1))-1)^((1<<l)-1),T=P&~I;
    for(let Z=0;Z<=full;Z++){
      let U=0;for(const v of vals(I&~Z,n))U|=reach(A,full&~Z,v);
      if(U&T)continue;R.separatorCases++;
      let V=U|(Z&~T)|I,H=reach(A,V,l);
      ok((H&I)===I&&!(H&T),"restored separator hull");
      const B=vals(H&~Z,n).filter(v=>A[v].some(w=>((Z&T)>>w&1)));
      for(const v of vals(H&~Z,n))for(const w of A[v])if(!(H>>w&1))ok((Z&T)>>w&1,"only omitted exterior hub can damage nonseparator");
      const z=vals(H,n).filter(v=>A[v].length===2).length;
      const k=deficit(A,H,l,r),q=bits(Z&~T);
      const payment=B.reduce((a,v)=>a+Math.min(3,A[v].filter(w=>(Z&T)>>w&1).length),0);
      ok(k<=z+3*q+payment,"separator deficit incidence ledger");
      const ext=vals(Z&T,n).reduce((a,v)=>a+A[v].length,0);
      ok(k<=z+3*q+ext,"bounded degree charge");
      if(r-l<g){const rp=paths(A,H,l,r);ok(rp.lo===r-l&&rp.hi<=r-l+all.hi-m,"hull extrema");R.separatorHullTests++}
    }
  }
  // Build a balanced partition into nontrivial sections shorter than g.
  if(g<3)return;
  const K=Math.ceil((m+1)/g),base=Math.floor((m+1)/K),extra=(m+1)%K;
  if(K<2||base<2)return;
  let I=[],cur=0;for(let i=0;i<K;i++){let count=base+(i<extra?1:0);I.push([cur,cur+count-1]);cur+=count}
  const root=Array(n).fill(-1),Q=[];for(let i=0;i<=m;i++){root[i]=i;Q.push(i)}
  for(let j=0;j<Q.length;j++)for(const w of A[Q[j]])if(root[w]<0){root[w]=root[Q[j]];Q.push(w)}
  const H=I.map(([l,r])=>root.reduce((mask,x,v)=>mask|((x>=l&&x<=r)?1<<v:0),0));
  let sumHi=0,sumLo=0,walk=[],sumS=0,sumZ=0,sumK=0;
  for(let i=0;i<K;i++){
    const [l,r]=I[i];ok(!(H[i]&P&~(((1<<(r+1))-1)^((1<<l)-1))),"root region");
    ok(reach(A,H[i],l)===H[i],"cell connected");
    const b=paths(A,H[i],l,r);ok(b.lo===r-l,"cell minimum");
    sumHi+=b.hi;sumLo+=b.lo;walk.push(...b.best);
    const z=vals(H[i],n).filter(v=>A[v].length===2).length;
    const loss=vals(H[i],n).filter(v=>A[v].some(w=>!(H[i]>>w&1))).length;
    const k=deficit(A,H[i],l,r);ok(k<=z+3*loss,"cell deficit charge");sumZ+=z;sumS+=loss;sumK+=k;
    checkChain(A,H[i],l,r,z,loss);
  }
  ok(new Set(walk).size===walk.length,"splice simplicity");for(let i=1;i<walk.length;i++)ok(A[walk[i-1]].includes(walk[i]),"physical splice edge");
  ok(walk.length-1===sumHi+K-1&&sumHi-sumLo<=all.hi-m,"single shared maximum ledger");
  ok(sumK<=sumZ+3*sumS,"aggregate deficit charge");R.partitions++;R.replacementSplices++;
}
let seed=4572026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
for(let trial=0;trial<1300;trial++){
  const n=6+rnd(3),m=n-1-rnd(2),A=Array.from({length:n},()=>[]);
  function add(x,y){if(!A[x].includes(y)){A[x].push(y);A[y].push(x)}}
  for(let i=0;i<m;i++)add(i,i+1);
  // Sparse matchings, opposite long contacts, a few arbitrary edges.
  add(0,m);
  if(m<n-1){add(m+1,rnd(m));add(m+1,1+rnd(m))}
  const rate=5+rnd(30);
  for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd(100)<rate)add(u,v);
  test(A,m);
}
R.note="Finite synthetic graph controls for hulls, block chains, and simultaneous splices only; no verification of imported extremal comparison theorems.";
console.log(JSON.stringify(R,null,2));
