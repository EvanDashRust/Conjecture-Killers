function parityMoment241(){
 let seed=184314;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
 const parity=x=>{let k=0;for(;x;x&=x-1)k^=1;return k},pop=x=>{let k=0;for(;x;x&=x-1)k++;return k},dot=(a,b)=>parity(a&b);
 function rank(cols,r){let B=new Int32Array(r),n=0;for(let x of cols){while(x){let j=31-Math.clz32(x);if(B[j])x^=B[j];else{B[j]=x;n++;break}}}return n}
 function gram(P,r){let G=Array(r).fill(0);for(let a of P)for(let j=0;j<r;j++)if(a>>j&1)G[j]^=a;return G}
 function inverse(A,r){let a=[...A],I=Array.from({length:r},(_,j)=>1<<j);for(let j=0;j<r;j++){let k=a.findIndex((v,i)=>i>=j&&(v>>j&1));if(k<0)return null;[a[j],a[k]]=[a[k],a[j]];[I[j],I[k]]=[I[k],I[j]];for(let i=0;i<r;i++)if(i!==j&&(a[i]>>j&1)){a[i]^=a[j];I[i]^=I[j]}}return I}
 function mv(A,x){let y=0;for(let i=0;i<A.length;i++)if(dot(A[i],x))y|=1<<i;return y}
 function codewords(P,r,p){let out=[];for(let z=0;z<1<<r;z++){let x=0;for(let e=0;e<P.length;e++)if(dot(P[e],z))x|=1<<e;if(pop(x)%p===0)out.push({z,x})}return out}
 function basisParity(P,U,r){let k=r-U.length,ans=0;if(rank(U,r)<U.length)return 0;function dfs(i,A){if(A.length===k){ans^=Number(rank([...U,...A],r)===r);return}for(let j=i;j+k-A.length<=P.length;j++){A.push(P[j]);dfs(j+1,A);A.pop()}}dfs(0,[]);return ans}
 function evenSub(P,r){let d=P.reduce((a,b)=>a^b,0);if(!d)return {P,r};let j=31-Math.clz32(d),B=[];for(let i=0;i<r;i++)if(i!==j)B.push((1<<i)^((d>>i&1)?1<<j:0));let Q=P.map(a=>B.reduce((s,x,i)=>s|(dot(a,x)<<i),0));if(rank(Q,r-1)!==r-1)throw Error("even subspace");return {P:Q,r:r-1}}
 let total={codes:0,threshold:0,below:0,nonsingular:0,evenThreshold:0,evenNonsingular:0,xor:0,xorClasses:{}};
 function checks(P,r,p,d,tag){
  let k=r-d;if(k<0)return;let W=codewords(P,r,p),G=gram(P,r),inv=inverse(G,r);
  for(let j=0;j<12;j++){
   let U=Array.from({length:k},()=>rand(1<<r)),alpha=rand(1<<k),got=0;
   for(let {z} of W)if(U.every((u,i)=>dot(z,u)===(alpha>>i&1)))got^=1;
   let expected=basisParity(P,U,r);if(got!==expected)throw Error("basis parity "+[r,p,d,tag]);total[tag]++;
   if(inv){let H=U.map(u=>U.reduce((s,v,i)=>s|(dot(u,mv(inv,v))<<i),0));let a=Number(rank(H,k)===k);if(got!==a)throw Error("dual Gram");total[tag==="threshold"?"nonsingular":"evenNonsingular"]++}
   if(k){let V=U.slice(1),b=0;for(let {z} of W)if(V.every((u,i)=>dot(z,u)===(alpha>>i&1)))b^=1;if(b)throw Error("lower moments");total.below++}
  }
  if(tag==="threshold"&&r===p){
    let x=W.reduce((s,z)=>s^z.x,0),gr=rank(G,r);
    if(gr===r){let d=G.reduce((s,v,i)=>s|((v>>i&1)<<i),0),z=mv(inv,d),y=P.reduce((s,v,i)=>s|(dot(v,z)<<i),0);if(x!==y)throw Error("canonical XOR");let a=0;for(let i=0;i<P.length;i++)if(x>>i&1)a^=P[i];if(a!==d)throw Error("complement orthogonal")}
    else if(gr===r-1){if(!x)throw Error("corank one XOR");let a=0;for(let i=0;i<P.length;i++)if(x>>i&1)a^=P[i];if(a)throw Error("radical XOR")}
    else if(x)throw Error("deep radical XOR");
    let key=r+":"+gr;total.xorClasses[key]=(total.xorClasses[key]||0)+1;total.xor++
  }
 }
 for(let r=1;r<=8;r++)for(let it=0;it<100;it++){
   let P=Array.from({length:r+1+rand(5)},()=>rand(1<<r));if(rank(P,r)<r)continue;total.codes++;
   let p=1;while(2*p<=r)p*=2;if(p<2)continue;
   checks(P,r,p,p-1,"threshold");
   let L=evenSub(P,r);if(p-2<=L.r)checks(L.P,L.r,p,p-2,"evenThreshold");
 }
 return total
}
function graphMoment241(){
 let seed=91713,rand=n=>{seed=(Math.imul(seed,1103515245)+12345)>>>0;return(seed>>>8)%n};let total={graphs:0,forestChecks:0,canonicalCuts:0,radicalCuts:0,deepRadical:0,lowRankDegreeDrops:0};
 const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k},dot=(a,b)=>pop(a&b)&1;
 function rank(cols,r){let A=new Int32Array(r),n=0;for(let x of cols){while(x){let j=31-Math.clz32(x);if(A[j])x^=A[j];else{A[j]=x;n++;break}}}return n}
 function gram(P,r){let A=Array(r).fill(0);for(let v of P)for(let j=0;j<r;j++)if(v>>j&1)A[j]^=v;return A}
 function tree(N,E,mask){let p=Array.from({length:N},(_,i)=>i);function root(x){while(p[x]!==x)x=p[x];return x}
   for(let i=0;i<E.length;i++)if(mask>>i&1){let [a,b]=E[i],u=root(a),v=root(b);if(u===v)return false;p[u]=v}return pop(mask)===N-1}
 function cut(N,E,mask){let adj=Array.from({length:N},()=>[]);for(let i=0;i<E.length;i++){let [a,b]=E[i],w=mask>>i&1;adj[a].push([b,w]);adj[b].push([a,w])}
  let col=Array(N).fill(-1);for(let s=0;s<N;s++)if(col[s]<0){col[s]=0;let Q=[s];for(let v of Q)for(let [u,w] of adj[v]){if(col[u]<0){col[u]=col[v]^w;Q.push(u)}else if((col[u]^col[v])!==w)return false}}return true}
 for(let n=4;n<=8;n++)for(let it=0;it<80;it++){
  let E=[],adj=Array.from({length:n},()=>[]);
  for(let i=1;i<n;i++){let j=rand(i),k=E.length;E.push([j,i]);adj[j].push([i,k]);adj[i].push([j,k])}
  let R=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!E.some(a=>a[0]===i&&a[1]===j))R.push([i,j]);let r=2+rand(Math.min(7,R.length)-1);if(r<2)continue;
  for(let i=0;i<r;i++)E.push(R.splice(rand(R.length),1)[0]);
  let P=Array(E.length).fill(0);for(let i=0;i<r;i++){let [u,v]=E[n-1+i],bit=1<<i;P[n-1+i]=bit;function dfs(a,prev){if(a===v)return true;for(let [b,k] of adj[a])if(b!==prev&&dfs(b,a)){P[k]^=bit;return true}return false}if(!dfs(u,-1))throw Error("tree path")}
  let p=1;while(2*p<=r)p*=2;let W=[];for(let z=0;z<1<<r;z++){let x=0;for(let i=0;i<P.length;i++)if(dot(z,P[i]))x|=1<<i;if(pop(x)%p===0)W.push(x)}
  let k=r-p+1,trees=[];for(let mask=0;mask<1<<E.length;mask++)if(pop(mask)===n-1&&tree(n,E,mask))trees.push(mask);
  for(let j=0;j<10;j++){let S=0;while(pop(S)<k)S|=1<<rand(E.length);let a=0,b=0;for(let x of W)if((x&S)===S)a^=1;for(let x of trees)if(!(x&S))b^=1;if(a!==b)throw Error("forest parity");total.forestChecks++}
  if(r===p){let x=W.reduce((s,v)=>s^v,0),Rk=rank(gram(P,r),r);if(Rk===r){if(!cut(n,E,x^((1<<E.length)-1)))throw Error("canonical cut");total.canonicalCuts++}else if(Rk===r-1){if(!x||!cut(n,E,x))throw Error("radical cut");total.radicalCuts++}else{if(x)throw Error("deep radical");total.deepRadical++}}
  let d=P.reduce((a,b)=>a^b,0),L=P,l=r;if(d){let j=31-Math.clz32(d),B=[];for(let i=0;i<r;i++)if(i!==j)B.push((1<<i)^((d>>i&1)?1<<j:0));L=P.map(a=>B.reduce((s,x,i)=>s|(dot(a,x)<<i),0));l=r-1}
  if(p>=4&&rank(gram(L,l),l)<p-2){let vals=Uint8Array.from({length:1<<l},(_,z)=>{let w=L.reduce((s,x)=>s+dot(z,x),0);return w%p===0?1:0});for(let i=0;i<l;i++)for(let x=0;x<1<<l;x++)if(x>>i&1)vals[x]^=vals[x^(1<<i)];let deg=0;for(let x=0;x<vals.length;x++)if(vals[x])deg=Math.max(deg,pop(x));if(deg>p-3)throw Error("degree drop");total.lowRankDegreeDrops++}
  total.graphs++
 }return total
}

function main(){return {binaryCodes:parityMoment241(),physicalGraphs:graphMoment241()}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
