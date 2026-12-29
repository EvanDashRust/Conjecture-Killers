// Pass 489: independent finite checks of path and cyclic power-ticket packing.
const assert=(p,m)=>{if(!p)throw Error(m)};
const pow=x=>x>0&&(x&(x-1))===0;
const P=[1,2,4,8,16,32];
function okPair(i,j,p,q,k,cycle){let d=Math.abs(i-j);if(pow(p+q+d))return false;if(cycle&&pow(p+q+k-d))return false;return true}
let pathFamilies=0,cycleFamilies=0,weightedChecks=0,strictChecks=0,cycleWeighted=0,pathMassChecks=0,cycleMassChecks=0,multiFamilies=0;
const mod=(x,k)=>((x%k)+k)%k;
function audit(A,cycle){const k=A.length;if(cycle)cycleFamilies++;else pathFamilies++;if(A.some(x=>x.length>1))multiFamilies++;
 // Independent direct actual pair condition.
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let p of A[i])for(let q of A[j])assert(okPair(i,j,p,q,k,cycle),"direct power-free pair premise");
 for(let T of P){const K=2*T;if(cycle&&K>k)continue;
  let L=new Set(),R=new Set(),top=0,num=0;for(let i=0;i<k;i++)for(let p of A[i])if(p<=T){let l=i+1-p,r=i+1+p;if(cycle){l=mod(l,k);r=mod(r,k)}assert(!L.has(l)&&!R.has(r),"label injection");L.add(l);R.add(r);num++;if(p===T)top++}
  let shifted=new Set([...L].map(x=>cycle?mod(x+K,k):x+K)),overlap=[...R].filter(x=>shifted.has(x)).length;
  assert(overlap===top,"only self top-ticket overlap");assert(R.size+shifted.size-overlap===2*num-top,"weighted union");
  assert(2*num-top<=(cycle?k:k+K-2),"weighted count");if(cycle)cycleWeighted++;else weightedChecks++;
  // Strict cutoff p<T under K=2T; disjoint.
  let L0=new Set(),R0=new Set(),n0=0;for(let i=0;i<k;i++)for(let p of A[i])if(p<T){L0.add(cycle?mod(i+1-p,k):i+1-p);R0.add(cycle?mod(i+1+p,k):i+1+p);n0++}
  assert(L0.size===n0&&R0.size===n0,"strict injection");assert([...L0].every(x=>!R0.has(cycle?mod(x+K,k):x+K)),"strict disjoint");assert(2*n0<=(cycle?k:k+K-2),"strict count");strictChecks++;
 }
 if(A.every(x=>x.length)){
   let mins=A.map(x=>Math.min(...x)),S=mins.reduce((a,b)=>a+b,0);
   if(cycle){let K=2**Math.floor(Math.log2(k));assert(2*S>=k*K,"cycle physical power mass");cycleMassChecks++}
   else if(k>=2){let M=2**Math.floor(Math.log2(k/2));assert(9*S>=3*(k+2)*(2*M-1)-2*(4*M*M-1)+6*k,"weighted dyadic integral finite bound");assert(9*S>=k*k,"quadratic path mass");pathMassChecks++}
 }
}
function enumerate(k,opts,cycle){let A=[];function rec(){if(A.length===k){audit(A,cycle);return}let j=A.length;for(let O of opts){let good=true;for(let i=0;i<j&&good;i++)for(let p of A[i])for(let q of O)if(!okPair(i,j,p,q,k,cycle)){good=false;break}if(good){A.push(O);rec();A.pop()}}}rec()}
// All five singleton powers on short paths and cyclic rails; six nonempty or empty ticket variants on shorter ones.
const single=P.slice(0,5).map(p=>[p]);
for(let k=2;k<=7;k++)enumerate(k,single,false);
for(let k=3;k<=7;k++)enumerate(k,single,true);
let opts=[];for(let mask=0;mask<(1<<3);mask++)opts.push(P.slice(0,3).filter((p,i)=>mask&(1<<i)));
for(let k=2;k<=5;k++)enumerate(k,opts,false);
for(let k=3;k<=5;k++)enumerate(k,opts,true);
// Random larger feasible multi-ticket rails. Start with a common power > span,
// and then add small or mixed tickets only if every real pair stays power-free.
let seed=489;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
for(let trial=0;trial<1200;trial++){let k=8+rand(65),cycle=!!rand(2),hi=2**Math.ceil(Math.log2(2*k)),A=Array.from({length:k},()=>[hi]);for(let t=0;t<3*k;t++){let i=rand(k),p=2**rand(9);if(A[i].includes(p))continue;let good=true;for(let j=0;j<k&&good;j++)if(i!==j)for(let q of A[j])if(!okPair(i,j,p,q,k,cycle)){good=false;break}if(good)A[i].push(p)}audit(A,cycle)}
// Explicit low-ticket, non-dyadic cutoff check using the base strict counting.
let thresholdChecks=0;
for(let k=16;k<=10000;k++){let T=Math.floor(k/16),K=1;while(K<=2*T)K*=2;assert(K<=4*T,"next power");let s=Math.floor((k+K-2)/2);assert(k-s>=Math.ceil(3*k/8),"expensive fraction");let M=2**Math.floor(Math.log2(k/2));assert(M>=k/4&&M<=k/2&&6*k*M-8*M*M>=k*k,"quadratic concavity");thresholdChecks++}
console.log(JSON.stringify({pathFamilies,cycleFamilies,multiFamilies,weightedChecks,strictChecks,cycleWeighted,pathMassChecks,cycleMassChecks,thresholdChecks},null,2));