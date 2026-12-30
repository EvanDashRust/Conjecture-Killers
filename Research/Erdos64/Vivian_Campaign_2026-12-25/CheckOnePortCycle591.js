// Finite independent test of the one-port cycle lemma. We first enumerate
// 4..7 vertex graphs with the two degree-2 ports and all others degree>=3.
// Non-dyadic-free graphs are retained to identify the needed obstruction.
let rows=[],total=0;function pop(n){let c=0;while(n){n&=n-1;c++;}return c;}
function connected(A,n,omit){let start=omit===0?1:0,seen=1<<start,old;do{old=seen;for(let i=0;i<n;i++)if((seen>>i)&1)seen|=A[i];seen&=~(1<<omit);}while(seen!==old);return pop(seen)===n-(omit>=0?1:0);}
function longCycle(A,n,omit){for(let root=0;root<n;root++)if(root!==omit){
 function dfs(v,seen,l){if(l>=4&&(A[v]&(1<<root)))return true;let next=A[v]&~seen&~(1<<omit);while(next){let bit=next&-next;next^=bit;if(dfs(31-Math.clz32(bit),seen|bit,l+1))return true;}return false;}
 if(dfs(root,1<<root,1))return true;
}return false;}
function C4(A,n){for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(pop(A[u]&A[v])>=2)return true;return false;}
for(let n=4;n<=7;n++){
 const edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 let eligible=0,noLong=0,squareFree=0;
 for(let mask=0;mask<2**edges.length;mask++){
  let A=Array(n).fill(0);for(let i=0;i<edges.length;i++)if((mask>>i)&1){let [u,v]=edges[i];A[u]|=1<<v;A[v]|=1<<u;}
  if(pop(A[0])!==2||pop(A[1])!==2||A.slice(2).some(x=>pop(x)<3))continue;
  let ok=true;for(let i=0;i<n;i++)if(!connected(A,n,i)){ok=false;break;}if(!ok)continue;
  eligible++;let free=!C4(A,n);if(free)squareFree++;
  for(let omit of [0,1])if(!longCycle(A,n,omit)){noLong++;if(free)throw Error("square-free countercontrol");if(n!==4)throw Error("unexpected obstruction");}
 }
 rows.push({n,eligible,noLong,squareFree});total+=eligible;
}
console.log(JSON.stringify({rows,total}));