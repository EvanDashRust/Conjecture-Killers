// Pass 654: finite controls for batching actual progressions and scale budgets.
// The Fourier block lemma and graph implications are written dependencies,
// not proved by these arithmetic controls.
let seed=654;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function assert(x){if(!x)throw Error("assertion")}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function lcm(a,b){return a/gcd(a,b)*b}
function sum(A,B){let out=new Set();for(let a of A)for(let b of B)out.add(a+b);return out}
let actual=0,wide=0;
for(let i=0;i<600;i++){
 let n=2+rnd(4),ps=[],G=1;
 for(let j=0;j<n;j++){let g=1+rnd(4),a=rnd(30)-15,k=5+rnd(14);G=lcm(G,g);ps.push({g,a,k})}
 let A=new Set([0]),B=new Set([0]),width=0,min=0;
 for(const {g,a,k} of ps){
  let P=Array.from({length:k+1},(_,j)=>a+j*g);A=sum(A,P);
  let q=Math.floor(k*g/G),Q=Array.from({length:q+1},(_,j)=>a+j*G);
  assert(Q.every(x=>P.includes(x)));B=sum(B,Q);width+=q*G;min+=a;
 }
 assert(B.size===width/G+1);for(let x=min;x<=min+width;x+=G)assert(B.has(x)&&A.has(x));actual++;wide+=width;
}
let bucketCases=0,totalBlocks=0;
for(let i=0;i<1000;i++){
 const n=1+rnd(300),k=1+rnd(40),counts=new Map(),H=[];
 for(let j=0;j<n;j++){let b=2**(4+rnd(12)),h=b+rnd(b);H.push(h);counts.set(b,(counts.get(b)||0)+1)}
 let max=Math.max(...H),total=H.reduce((a,b)=>a+b,0),kept=0,blocks=0;
 for(let [b,c] of counts){let m=Math.floor(c/k);kept+=m*b;blocks+=m}
 assert(k*kept+1e-9>=total/2-2*k*max);bucketCases++;totalBlocks+=blocks;
}
// Numerical exponent bookkeeping for the bounded-damage physical-minimum
// upgrade (fixed parameters), and narrow shell allocation.
let exponentCases=0;
for(let i=0;i<1000;i++){
 let eps=(1+rnd(80))/100,delta=(1+rnd(80))/100,kappa=Math.min(delta/4,eps/16),eta=eps/32;
 assert((2-eps)*(0.5+eta)<=1-2*kappa+1e-9);
 assert(1-delta<=1-2*kappa);
 // If d_new >= a^(1-kappa/2), z<=a^(1-kappa) has a fixed power gap.
 assert((1-kappa)/(1-kappa/2)<=1-kappa/3+1e-9);
 assert((2-eps)/(1-kappa/2)<2);
 exponentCases++;
}
let shells=0;
for(let i=0;i<400;i++){
 let ld=100+ rnd(200),d=Math.exp(ld),m=d/Math.exp(Math.sqrt(ld)),D=Math.exp(ld*0.9995),Lambda=ld*ld,omega=ld,H=D/(20*ld*ld),F=d*Lambda*omega/m,h=H/F;
 let n=m/(6*h);
 assert(h/H<1);assert(H*n/Lambda>=d*omega/7);shells++;
}
console.log(JSON.stringify({actualMixedGridSums:actual,retainedWidthSum:wide,bucketCases,totalBlocks,exponentCases,shellAlgebra:shells}));
