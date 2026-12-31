// Pass 656: compressed residual complement enumeration, independent implementation.
// Arguments via run(n,maxResiduals), maxResiduals optional diagnostic. No external libs.
function* comps(s,k){if(k===1){yield [s];return}for(let j=0;j<=s;j++)for(let r of comps(s-j,k-1))yield [j,...r]}
function* parts(s,k){if(k===1){if(s>=1)yield [s];return}for(let j=1;j<=s-k+1;j++)for(let r of parts(s-j,k-1))yield [j,...r]}
function* product(arr,i=0,p=[]){if(i===arr.length){yield p;return}for(let x of arr[i])yield* product(arr,i+1,[...p,x])}
let cache=new Map();
function rooted(n,full){let key=n+":"+full;if(cache.has(key))return cache.get(key);let S=new Set();
 if(full){if(n===1)S.add("()");else for(let i=1;i<n;i++)for(let a of rooted(i,true))for(let b of rooted(n-i,true))S.add("("+[a,b].sort().join("")+")")}
 else{if(n===1)S.add("()");else{for(let a of rooted(n-1,false))S.add("("+a+")");for(let i=1;i<n-1;i++)for(let a of rooted(i,false))for(let b of rooted(n-1-i,false))S.add("("+[a,b].sort().join("")+")")}}
 let arr=[...S].sort();cache.set(key,arr);return arr;
}
function decode(s,parent,E,ctr){let v=ctr.n++;if(parent>=0)E.push([parent,v]);ctr.i++;while(s[ctr.i]==="(")decode(s,v,E,ctr);if(s[ctr.i]!==")")throw Error("bad encoding");ctr.i++;return v}
function treeKey(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v]of E){A[u].push(v);A[v].push(u)}function enc(v,p){return "("+A[v].filter(w=>w!==p).map(w=>enc(w,v)).sort().join("")+")"}return Array.from({length:n},(_,v)=>enc(v,-1)).sort()[0]}
function trees(r){let k=r-2,seen=new Set(),out=[];
 for(let enc of rooted(k,false)){let E=[],ctr={n:0,i:0};decode(enc,-1,E,ctr);let key=treeKey(k,E);if(seen.has(key))continue;seen.add(key);
  let deg=Array(k).fill(0);for(let [a,b]of E){deg[a]++;deg[b]++}if(deg.some(x=>x>3))throw Error("degree");
  let n=k,leaves=[];for(let i=0;i<k;i++)while(deg[i]<3){E.push([i,n]);leaves.push(n++);deg[i]++}
  if(leaves.length!==r)throw Error("leaf count");out.push({E,leaves,n,c:0});
 }return out;
}
function cycle(a){return a.map((x,i)=>[x,a[(i+1)%a.length]])}
function necklaceKey(x){let all=[];for(let y of [x,x.slice().reverse()])for(let i=0;i<y.length;i++)all.push([...y.slice(i),...y.slice(0,i)].join('|'));return all.sort()[0]}
function unicycles(r){let seen=new Set(),out=[];
 for(let c=1;c<=r;c++)for(let ps of parts(r,c))for(let bs of product(ps.map(k=>rooted(k,true)))){
  let key=necklaceKey(bs);if(seen.has(key))continue;seen.add(key);let E=cycle(Array.from({length:c},(_,i)=>i)),leaves=[],n=c;
  for(let i=0;i<c;i++){let ctr={n,i:0},z=E.length;decode(bs[i],i,E,ctr);n=ctr.n;let deg=new Map();for(let [a,b] of E.slice(z)){deg.set(a,(deg.get(a)||0)+1);deg.set(b,(deg.get(b)||0)+1)}for(let [v,d] of deg)if(v>=c&&d===1)leaves.push(v)}
  if(n!==2*r||E.length!==2*r||leaves.length!==r)throw Error("shape");out.push({E,leaves,n,c});
 }return out;
}
function physical(n,E,C){let R=[],x=n;for(let i=0;i<E.length;i++){let [a,b]=E[i],v=a;for(let j=0;j<C[i];j++){R.push([v,x]);v=x++}R.push([v,b])}let A=new Uint32Array(x);for(let[u,v]of R){if(u===v||A[u]&(1<<v))return null;A[u]|=1<<v;A[v]|=1<<u}return A}
function forbidden(j){if(j<3)return false;let D=2**Math.ceil(Math.log2(j));return j===D||4*j>3*D}
function distances(A,leaves){return leaves.map(s=>{let d=Array(A.length).fill(-1),q=[s];d[s]=0;for(let i=0;i<q.length;i++){let bits=A[q[i]];while(bits){let b=bits&-bits;bits^=b;let x=31-Math.clz32(b);if(d[x]<0){d[x]=d[q[i]]+1;q.push(x)}}}return leaves.map(v=>d[v])})}
function* partitions(total,min=3){if(total===0){yield [];return}for(let j=min;j<=total;j*=2)for(let p of partitions(total-j,j))yield[j,...p]}
function run(n,maxResiduals=Infinity){
 let rank=(n-1)/2,uni=rank%3===1,leafN=rank-(uni?1:0),T=uni?unicycles(leafN):trees(leafN),P=[...partitions(leafN)];
 let stats={n,rank,templates:T.length,subdivisions:0,residuals:0,edgeTests:0,orders:{},leaves:{},survivors:[],complete:true};
 let mask=0,maxLen=0;for(let j=3;j<=n;j++)if(forbidden(j)){mask|=1<<(j-1);maxLen=j-1}
 for(const shape of T)for(const C of comps(3,shape.E.length)){
  stats.subdivisions++;
  if(uni){let l=shape.c+C.slice(0,shape.c).reduce((a,b)=>a+b,0);if(l<3||l%2===0||forbidden(l))continue}
  const A=physical(shape.n,shape.E,C);if(!A)continue;
  if(stats.residuals>=maxResiduals){stats.complete=false;return stats}stats.residuals++;
  const leaves=shape.leaves,dist=distances(A,leaves),M=(1<<leafN)-1;
  // All prospective arcs use actual shortest residual return distances. A leaf cannot occur internally.
  const compat=new Map();
  for(const p of P)for(const m of p)if(!compat.has(m)){let table=Array.from({length:m},()=>Array.from({length:leafN},()=>0));for(let a=1;a<m;a++)for(let i=0;i<leafN;i++)for(let j=0;j<leafN;j++)if(i!==j&&!forbidden(dist[i][j]+a)&&!forbidden(dist[i][j]+m-a))table[a][i]|=1<<j;compat.set(m,table)}
  function newEdge(a,b){let u=leaves[a],v=leaves[b];stats.edgeTests++;if(A[u]&(1<<v))return false;
   function dfs(x,seen,len){if(x===v)return !!(mask&(1<<len));if(len>=maxLen)return false;let q=A[x]&~seen;while(q){let bit=q&-q;q^=bit;if(dfs(31-Math.clz32(bit),seen|bit,len+1))return true}return false}
   if(dfs(u,1<<u,0))return false;A[u]|=1<<v;A[v]|=1<<u;return true}
  function del(a,b){let u=leaves[a],v=leaves[b];A[u]&=~(1<<v);A[v]&=~(1<<u)}
  function recurse(P,idx,unused,lastFirst){
   if(idx===P.length){if(stats.survivors.length<5)stats.survivors.push(Array.from(A));return}
   const m=P[idx],table=compat.get(m),prev=m===P[idx-1]?lastFirst:-1;let cand=unused;
   // Different-length cycles are ordered by length; repeated equal-length cycles by least vertex.
   while(cand){let bit=cand&-cand;cand^=bit;let first=31-Math.clz32(bit);if(first<=prev)continue;
    if(idx===P.length-1&&bit!==(unused&-unused))break;
    const higher=unused&~((1<<(first+1))-1);
    function ord(path,free){
     let l=path.length;
     if(l===m){if(path[1]>path[l-1])return;stats.orders[m]=(stats.orders[m]||0)+1;
      let added=[];for(let j=0;j<m;j++){let x=path[j],y=path[(j+1)%m];if(!newEdge(x,y))break;added.push([x,y])}
      if(added.length===m){stats.leaves[m]=(stats.leaves[m]||0)+1;let used=path.reduce((a,b)=>a|(1<<b),0);recurse(P,idx+1,unused&~used,first)}
      for(let j=added.length-1;j>=0;j--)del(...added[j]);return
     }
     let ok=free;for(let j=0;j<l;j++)ok&=table[l-j][path[j]];
     while(ok){let b=ok&-ok;ok^=b;let v=31-Math.clz32(b);ord([...path,v],free&~b)}
    }ord([first],higher)
   }
  }
  for(let p of P)recurse(p,0,M,-1)
 }
 return stats
}
console.log(JSON.stringify(run(19)));console.log(JSON.stringify(run(21)));console.log(JSON.stringify(run(25)));
