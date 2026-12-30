// Pass 511 independent arithmetic controls for clean-ball growth, mixed tail and polynomial volume.
const assert=(a,b)=>{if(!a)throw Error(b)};
let steps=0,tail=0,mass=0;
// For prescribed positive integer C and local defects b, create the extremal smallest integer
// monotone clean-ball growth after the geodesic threshold, and test the exponential bound.
for(let C=2;C<=30;C++)for(let b=0;b<=8;b++)for(let r=1;r<=100;r++){
 let k=2*C*(b+1),n=1n,lam=2*C/(2*C-1);
 for(let t=1;t<=r;t++){
  // volume bound n+layer <= C(layer+b+1), and geodesic gives layer>=1.
  let den=BigInt(C-1),num=n-BigInt(C*(b+1)),L=num<=den?1n:(num+den-1n)/den;n+=L;
  assert(n<=BigInt(C)*(L+BigInt(b+1)),"constructed ball volume");
  assert(n>=BigInt(t+1),"geodesic");
  if(t>=k)assert(L*BigInt(2*C)>=n,"clean expansion threshold");
  steps++;
 }
 assert(Number(n)*(1+1e-12)>=Math.pow(lam,Math.max(0,r-k)),"lower ball exponential size")
}
console.log("Clean-ball arithmetic checks "+steps);
// Mixed tail: synthetic disjoint balls given surplus radii and exceptional counts.
// Count dirty balls and expensive-clean balls separately; no graph-realization assertion.
let seed=0x378ac13,rd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let trial=0;trial<2000;trial++){
 let C=2+rd(12),lam=2*C/(2*C-1),r=8*C+rd(100),q=1+rd(30),B=0,n=0,dirty=0,clean=0;
 for(let i=0;i<q;i++){let ri=r+rd(50),b=rd(20);B+=b;let vol=Math.pow(lam,Math.max(0,ri-2*C*(b+1)));n+=vol;if(b+1<=r/(4*C)){clean++;assert(vol+1e-9>=Math.pow(lam,r/2-1),"clean cost")}else{dirty++;assert(b+1e-9>=r/(8*C),"dirty charge")}}
 assert(dirty<=8*C*B/r+1e-7,"dirty count");assert(clean<=n*Math.pow(lam,1-r/2)+1e-6,"clean count");assert(q<=8*C*B/r+n*Math.pow(lam,1-r/2)+1e-6,"tail total");tail++;
}
console.log("Mixed exceptional-tail checks "+tail);
for(let i=0;i<2000;i++){let n=2+rd(1000),theta=(1+rd(90))/100,vol=Array.from({length:1+rd(20)},()=>1+rd(1000)),sum=vol.reduce((s,x)=>s+x**theta,0),bound=sum**(1/theta);assert(vol.reduce((s,x)=>s+x,0)<=bound+1e-5,"polynomial mass");mass++}
console.log("Restoration fractional-moment checks "+mass);
