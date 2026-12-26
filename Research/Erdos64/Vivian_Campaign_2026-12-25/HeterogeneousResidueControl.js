function mod(x,h){return (x%h+h)%h}
function sum(A,B,h){let C=new Set;for(let x of A)for(let y of B)C.add((x+y)%h);return [...C]}
function condition(M,h){let div=[];for(let d=2;d<=h;d++)if(h%d===0){let useful=M.filter(A=>A.some(a=>mod(a-A[0],d)!==0)).length;if(useful<d-1)return false}return true}
function stab(S,h){let T=new Set(S),K=[];for(let a=0;a<h;a++)if(S.every(s=>T.has((s+a)%h)))K.push(a);return K}
let seed=19056;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let stats={randomCases:0,passed:0,full:0,notFull:0,quotientChecks:0,heterogeneous:0,sharp:0,periodChecks:0};
for(let t=0;t<10000;t++){let h=2+rnd(48),k=1+rnd(h+8),M=[];for(let i=0;i<k;i++){let start=rnd(h),step=1+rnd(h-1),a=Array.from({length:1+rnd(6)},(_,j)=>mod(start+step*j,h));M.push([...new Set(a)])}
let S=[0],prefix=[S];for(let A of M){S=sum(S,A,h);prefix.push(S)}let ok=condition(M,h);if(ok&&S.length!==h)throw Error("coverage theorem");if(ok)stats.passed++;if(S.length===h)stats.full++;else{stats.notFull++;let K=stab(S,h),d=h/K.length;for(let i=0;i<M.length;i++){let A=M[i],use=A.some(a=>mod(a-A[0],d)!==0),P=new Set(prefix[i].map(s=>s%d)),Q=new Set(prefix[i+1].map(s=>s%d));if(use&&Q.size<=P.size)throw Error("quotient growth");stats.quotientChecks++}}
stats.randomCases++}
// No single menu generates Z_6, but heterogeneous steps give full coverage.
let ex=[[0,2],[0,2],[0,2],[0,3],[0,3]];
if(!condition(ex,6)||ex.reduce((a,b)=>sum(a,b,6),[0]).length!==6)throw Error("heterogeneous");stats.heterogeneous++;
for(let h=2;h<=128;h++){let a=Array.from({length:h-2},()=>[0,1]),b=[...a,[0,1]];if(condition(a,h)||a.reduce((s,A)=>sum(s,A,h),[0]).length!==h-1||!condition(b,h)||b.reduce((s,A)=>sum(s,A,h),[0]).length!==h)throw Error("sharp");stats.sharp++}
function orbit(h){let v=1%h,a=[],seen=new Map();while(!seen.has(v)){seen.set(v,a.length);a.push(v);v=(2*v)%h}return {pre:seen.get(v),period:a.slice(seen.get(v))}}
for(let h=1;h<=10000;h++){let O=orbit(h),p=h,l=O.period.length,k=O.pre+3;let S=new Set();function pow(e){let r=1%h;for(let j=0;j<e;j++)r=2*r%h;return r}let v=pow(k);for(let t=0;t<l;t++){S.add(v);v=2*v%h}if(S.size!==l||O.period.some(x=>!S.has(x))||l>h)throw Error("period");stats.periodChecks++}
console.log(JSON.stringify(stats,null,2));