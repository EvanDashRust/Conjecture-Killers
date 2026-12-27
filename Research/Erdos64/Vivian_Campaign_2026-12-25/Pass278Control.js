// Independent hosted controls for the homogeneous spine bound.
// No examples here are asserted to be minimum-degree-three counterexamples.
function valid(a,Q){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(j-i+a[i]+a[j]===Q)return false;return true}
// Literal exhaustive binary sequences, plus exhaustive periods after imposing
// the necessary mixed-offset equality at distance Q-3.
function brute(n,Q){let count=0;for(let m=0;m<(1<<n);m++){let a=Array.from({length:n},(_,i)=>1+((m>>i)&1));if(valid(a,Q))count++}return count}
function periods(n,Q){const t=Q-3;let count=0;for(let m=0;m<(1<<t);m++){let a=Array.from({length:n},(_,i)=>1+((m>>(i%t))&1));if(valid(a,Q))count++}return count}
const out=[];for(let Q=6;Q<=10;Q+=2){let t=Q-3,n=2*t;let sharp=brute(n,Q),over=brute(n+1,Q);if(!sharp||over)throw Error('literal mismatch');out.push('literal Q='+Q+' n='+n+' legal='+sharp+' n+1 legal='+over)}
for(let Q=6;Q<=20;Q+=2){let t=Q-3,n=2*t;let sharp=periods(n,Q),over=periods(n+1,Q);if(!sharp||over)throw Error('period mismatch');out.push('period Q='+Q+' n='+n+' legal='+sharp+' n+1 legal='+over)}
for(let Q=22;Q<=1024;Q+=2){let t=Q-3,a=Array.from({length:2*t},(_,i)=>1+((i%t)%2));if(!valid(a,Q))throw Error('sharp control')};out.push('sharp alternating odd periods Q=22..1024 checked')
const L=16,a=[29,30,22,28,25,25,26,17,21,22,19,20,17,17,18,25],T=new Set(),S=new Set();let mod=x=>(x%L+L)%L;for(let i=0;i<L;i++)for(let e=0;e<2;e++){T.add(mod(i+a[i]+e));S.add(mod(i-a[i]-e))};for(const x of T)if(S.has(x))throw Error('period counterexample failed');if(2*Math.min(...a)<32)throw Error('short power');out.push('abstract mixed adjacent-menu period 16 T='+[...T].sort((a,b)=>a-b)+' S='+[...S].sort((a,b)=>a-b)+' disjoint; all dyadic targets excluded')
console.log(out.join('\n'));
