// Exhaustive four-port circuit controls. Run: node pass464-controls.js
// Abstract transition systems, not a graph counterexample search.
function assert(x,m){if(!x)throw Error(m)}
function* words(n,prefix=[],counts=Array(n).fill(0),used=0){
 if(prefix.length===2*n){yield prefix;return}
 for(let i=0;i<Math.min(n,used+1);i++)if(counts[i]<2){
  const z=counts.slice();z[i]++;yield*words(n,[...prefix,i],z,Math.max(used,i+1));
 }
}
function rank(rows,n){let a=rows.slice(),r=0;for(let j=0;j<n;j++){let t=r;while(t<a.length&&!(a[t]>>j&1))t++;if(t===a.length)continue;[a[r],a[t]]=[a[t],a[r]];for(let i=0;i<a.length;i++)if(i!==r&&(a[i]>>j&1))a[i]^=a[r];r++}return r}
function pop(x){let k=0;while(x){x&=x-1;k++}return k}
function principal(A,mask,n){let out=[];for(let i=0;i<n;i++)if(mask>>i&1){let row=0,jj=0;for(let j=0;j<n;j++)if(mask>>j&1){row|=((A[i]>>j)&1)<<jj++;}out.push(row)}return out}
function circuit(w,s){const n=s.length,p=Array.from({length:4*n},(_,i)=>i),at=Array.from({length:n},()=>[]);let cc=4*n;
 function root(a){while(p[a]!==a)a=p[a];return a}
 function join(a,b){a=root(a);b=root(b);if(a!==b){p[a]=b;cc--}}
 w.forEach((x,i)=>at[x].push(i));
 for(let i=0;i<2*n;i++)join(2*i+1,2*((i+1)%(2*n)));
 for(let i=0;i<n;i++){const [x,y]=at[i],a=2*x,b=a+1,c=2*y,d=c+1;
  if(s[i]===0){join(a,b);join(c,d)}
  if(s[i]===1){join(a,d);join(c,b)}
  if(s[i]===2){join(a,c);join(b,d)}
 }
 return cc;
}
function* assignments(n,k,p=[]){if(p.length===n){yield p;return}for(let i=0;i<k;i++)yield*assignments(n,k,[...p,i])}
let wordCount=0,matCount=0,formulaChecks=0,laminarChecks=0,signChecks=0,treeChecks=0;
for(let n=1;n<=4;n++)for(const w of words(n)){
 wordCount++;
 const at=Array.from({length:n},()=>[]);w.forEach((x,i)=>at[x].push(i));
 let R=Array(n).fill(0);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){
  let [a,b]=at[i],[c,d]=at[j];if((a<c&&c<b)!==(a<d&&d<b))R[i]|=1<<j;
 }
 const allStates=[...assignments(n,3)],connected=allStates.filter(s=>circuit(w,s)===1);
 for(let diag=0;diag<1<<n;diag++){
  matCount++;const A=R.map((x,i)=>x|(((diag>>i)&1)<<i)),r=rank(A,n),alt=Array.from({length:n},(_,i)=>1+((diag>>i)&1));
  let T=-1;
  for(let S=0;S<1<<n;S++){
   const B=principal(A,S,n),cc=circuit(w,alt.map((a,i)=>(S>>i&1)?a:0));
   assert(cc===1+pop(S)-rank(B,pop(S)),"circuit nullity");formulaChecks++;
   if(pop(S)===r&&cc===1)T=S;
  }
  assert(T>=0,"rank principal witness");
  const Z=Array.from({length:n},(_,i)=>i).filter(i=>!(T>>i&1));
  for(const a of assignments(Z.length,3)){
   const s=alt.map((x,i)=>(T>>i&1)?x:0);
   let split=0;
   for(let j=0;j<Z.length;j++){const i=Z[j];s[i]=a[j]===0?0:a[j]===1?alt[i]:3-alt[i];if(a[j]===1)split++}
   assert(circuit(w,s)===1+split,"exact post-pivot ternary circuit count");laminarChecks++;
  }
  // Complementary diagonal choices differ by the identity.
  const B=R.map((x,i)=>x|((((diag>>i)&1)^1)<<i));
  assert(rank(A,n)+rank(B,n)>=n,"diagonal complement rank");
 }
 // Both alternatives nonzero, independently chosen signs. Compute the actual
 // largest pure sign connected installation over all ternary assignments.
 for(let signs=0;signs<1<<(2*n);signs++){
  let plus=0,minus=0;
  for(const s of connected){
   let p=0,m=0;
   for(let i=0;i<n;i++)if(s[i]){if(signs>>(2*i+s[i]-1)&1)p++;else m++}
   if(m===0)plus=Math.max(plus,p);if(p===0)minus=Math.max(minus,m);
  }
  let pp=0,mm=0,pm=0;
  for(let i=0;i<n;i++){const t=signs>>(2*i)&3;if(t===3)pp++;else if(t===0)mm++;else pm++}
  assert(pp<=2*plus&&mm<=2*minus&&pm<=plus+minus,"two nonzero partition bound");
  assert(pp+mm+2*pm<=2*(plus+minus),"coupled sign extension bound");signChecks++;
 }
}
const result={canonical_words:wordCount,diagonal_matrices:matCount,circuit_nullity_checks:formulaChecks,post_pivot_ternary_assignments:laminarChecks,two_nonzero_sign_patterns:signChecks};
console.log(JSON.stringify(result,null,2));
