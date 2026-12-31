// Pass 682: finite controls for exact terminal-core bivalent count and light four-contact fork.
function graph(n, edges) {const a=Array.from({length:n},()=>[]);for(const [u,v] of edges){a[u].push(v);a[v].push(u)}return a}
function connected(a, subset) {if(!subset.length)return true;const S=new Set(subset),seen=new Set([subset[0]]),q=[subset[0]];for(const u of q)for(const v of a[u])if(S.has(v)&&!seen.has(v)){seen.add(v);q.push(v)}return seen.size===subset.length}
function paths(a,s,t,allowed) {let lens=new Set();function f(u,seen,len){if(u===t){lens.add(len);return}for(const v of a[u])if((allowed>>v&1)&&!(seen>>v&1))f(v,seen|1<<v,len+1)}f(s,1<<s,0);return lens}
function square(a){for(let u=0;u<a.length;u++)for(let v=u+1;v<a.length;v++){let c=0;for(const x of a[u])if(a[v].includes(x)&&++c>=2)return true}return false}
function bitcount(x){let c=0;while(x){x&=x-1;c++}return c}
function edgesFor(n,k){let edges=[],i=0;for(let u=0;u<n;u++)for(let v=u+1;v<n;v++,i++)if(k>>i&1)edges.push([u,v]);return edges}
let testedBlocks=0,exactPairs=0,smallestBivalent=Infinity;
for(let n=3;n<=6;n++){
 const V=Array.from({length:n},(_,i)=>i);
 for(let mask=0;mask<2**(n*(n-1)/2);mask++){
  let a=graph(n,edgesFor(n,mask));
  if(a.some(x=>x.length<2)||square(a)||V.some(v=>!connected(a,V.filter(w=>w!==v))))continue;
  testedBlocks++;
  for(let s=0;s<n;s++)for(let t=s+1;t<n;t++)if(paths(a,s,t,(1<<n)-1).size===1){
   exactPairs++;let count=V.filter(v=>v!==s&&v!==t&&a[v].length===2).length;
   smallestBivalent=Math.min(smallestBivalent,count);if(count<4)throw Error("exact block counterexample");
  }
 }
}
let configs=0,full=0,exact=0,forks=0;
for(let n=1;n<=4;n++){
 let V=Array.from({length:n},(_,i)=>i),M=(1<<n)-1;
 for(let mask=0;mask<2**(n*(n-1)/2);mask++){
  let es=edgesFor(n,mask),internal=graph(n,es);if(!connected(internal,V))continue;
  // x,z arbitrary incidences; y,w at most three total, all nonempty.
  for(let x=1;x<=M;x++)for(let z=1;z<=M;z++)for(let y=1;y<=M;y++)for(let w=1;w<=M;w++){
   if(bitcount(y)+bitcount(w)>3)continue;
   configs++;const ca=[x,z,y,w],aug=es.slice();
   for(let i=0;i<4;i++)for(let v=0;v<n;v++)if(ca[i]>>v&1)aug.push([v,n+i]);
   let a=graph(n+4,aug);if(V.some(v=>a[v].length<3)||square(a))continue;
   // No terminal-free hanging component after deletion of an internal vertex.
   let all=x|z|y|w,bad=false;
   for(const cut of V){let seen=new Set([cut]);for(const u of V)if(!seen.has(u)){let q=[u];seen.add(u);for(const v of q)for(const k of internal[v])if(!seen.has(k)){seen.add(k);q.push(k)}if(!q.some(v=>all>>v&1))bad=true}}
   if(bad)continue;full++;
   const p=paths(a,n,n+1,M|1<<n|1<<(n+1)),q=paths(a,n+2,n+3,M|1<<(n+2)|1<<(n+3));
   if(p.size!==1||q.size!==1||[...p][0]<3||[...q][0]<3)continue;
   exact++;
   if(n!==2||es.length!==1||ca.some(m=>bitcount(m)!==1)||[...p][0]!==3||[...q][0]!==3||x===z||y===w)throw Error("light fork counterexample");
   forks++;
  }
 }
}
// The residual fork with gaps 3 on both rails: all assignments of two middle units to opposite tips.
let local=0,dyadic=0;
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let es=[[0,1],[1,2],[2,3],[4,5],[5,6],[6,7],[0,8],[4,8],[8,9],[3,9],[7,9],[1,4+i],[2,4+j]];
 let a=graph(10,es);local++;
 function hasCycle(k){for(let s=0;s<a.length;s++){function visit(u,seen,d){if(d===k)return a[u].includes(s);for(const v of a[u])if(v>s&&!(seen>>v&1)&&visit(v,seen|1<<v,d+1))return true;return false}if(visit(s,1<<s,1))return true}return false}
 if(hasCycle(4)||hasCycle(8))dyadic++;else throw Error("unit fork survives");
}
const result={testedBlocks,exactPairs,smallestBivalent,configs,full,exact,forks,local,dyadic};
console.log(JSON.stringify(result,null,2));
