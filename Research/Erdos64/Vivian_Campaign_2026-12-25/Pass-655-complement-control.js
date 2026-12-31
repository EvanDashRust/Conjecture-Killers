function* comps(s,k){if(k===1){yield [s];return}for(let j=0;j<=s;j++)for(let tail of comps(s-j,k-1))yield [j,...tail]}
function* perms(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(let p of perms([...a.slice(0,i),...a.slice(i+1)]))yield [a[i],...p]}
function subdiv(E,C,n){let x=n,R=[];for(let i=0;i<E.length;i++){let [a,b]=E[i],v=a;for(let j=0;j<C[i];j++){R.push([v,x]);v=x++}R.push([v,b])}return R}
function simple(n,E){let A=new Uint32Array(n);for(let [u,v] of E){if(u===v||(A[u]>>v&1))return null;A[u]|=1<<v;A[v]|=1<<u}return A}
function bad(n,A){let maskLen=0;for(let j=3;j<=n;j++){let D=2**Math.ceil(Math.log2(j));if(j===D||4*j>3*D)maskLen|=1<<j}
 for(let s=0;s<n;s++){
  const higher=((1<<n)-1)^((1<<(s+1))-1);
  function dfs(v,visited,len){
   if(len>=3&&(A[v]>>s&1)&&(maskLen>>len&1))return true;
   let q=A[v]&higher&~visited;while(q){let b=q&-q;q^=b;if(dfs(31-Math.clz32(b),visited|b,len+1))return true}return false
  }if(dfs(s,1<<s,1))return true
 }return false
}
function cycle(a){return a.map((x,i)=>[x,a[(i+1)%a.length]])}
function leavesCycles(leaves){let out=[];for(let p of perms(leaves.slice(1)))if(p[0]<p.at(-1))out.push(cycle([leaves[0],...p]))
 for(let i=1;i<leaves.length;i++)for(let j=i+1;j<leaves.length;j++){
  let a=[leaves[0],leaves[i],leaves[j]],b=leaves.filter(x=>!a.includes(x));out.push([...cycle(a),...cycle(b)])}
 return out
}
function fullTreeShapes(){return [[[0,1],[1,2],[2,3]],[[0,1],[0,2],[0,3]]].map(e=>{
 let deg=Array(4).fill(0);for(let [a,b]of e){deg[a]++;deg[b]++}let E=e.slice(),n=4,leaves=[];for(let j=0;j<4;j++)while(deg[j]<3){E.push([j,n]);leaves.push(n++);deg[j]++}return {E,leaves,n}
})}
let tested13=0,surv13=[],byShape=[];
for(let S of fullTreeShapes()){
 let c=0,sv=0,LC=leavesCycles(S.leaves);for(let C of comps(3,S.E.length)){
  let T=subdiv(S.E,C,S.n);let A0=simple(13,T);if(!A0)throw Error("bad tree");
  for(let W of LC){let A=simple(13,[...T,...W]);if(!A)continue;c++;tested13++;if(!bad(13,A)){sv++;if(surv13.length<3)surv13.push([...T,...W])}}
 }byShape.push([c,sv]);
}

function* parts(s,k){if(k===1){if(s>=1)yield [s];return}for(let j=1;j<=s-k+1;j++)for(let p of parts(s-j,k-1))yield [j,...p]}
const cache=new Map();function trees(k){if(cache.has(k))return cache.get(k);let T=[];if(k===1)T=[null];else for(let j=1;j<k;j++)for(let a of trees(j))for(let b of trees(k-j))T.push([a,b]);cache.set(k,T);return T}
function* product(arr,i=0,p=[]){if(i===arr.length){yield p;return}for(let x of arr[i])yield* product(arr,i+1,[...p,x])}
let tested15=0,templ=0,surv15=[],byC=[];
for(let c=1;c<=6;c++){
 let tc=0,cc=0,sv=0;
 for(let ps of parts(6,c))for(let branches of product(ps.map(trees))){
  let n=c,E=cycle(Array.from({length:c},(_,i)=>i)),leaves=[];
  function grow(parent,T){let x=n++;E.push([parent,x]);if(T===null)leaves.push(x);else{grow(x,T[0]);grow(x,T[1])}}
  branches.forEach((b,i)=>grow(i,b));if(n!==12||E.length!==12||leaves.length!==6)throw Error("shape");
  let LC=leavesCycles(leaves);templ++;tc++;
  for(let C of comps(3,E.length)){
   let cl=c+C.slice(0,c).reduce((a,b)=>a+b,0);
   if(cl<3||cl%2===0||4*cl>3*2**Math.ceil(Math.log2(cl)))continue;
   let H=subdiv(E,C,n),A0=simple(15,H);if(!A0)continue;
   for(let W of LC){let A=simple(15,[...H,...W]);if(!A)continue;cc++;tested15++;if(!bad(15,A)){sv++;if(surv15.length<3)surv15.push([...H,...W])}}
  }
 }byC.push([c,tc,cc,sv])
}
console.log(JSON.stringify({tested13,byShape,surv13,tested15,templ,byC,surv15}));

