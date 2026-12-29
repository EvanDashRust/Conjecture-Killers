// Independent finite arithmetic controls for Pass 477. No repository code imported.
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=4772026;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let sparse=0,debt=0,reassembly=0,margin=0,split=0,projection=0;
for(let m=16000;m<=1000000;m+=317){
  const z=Math.floor(m/8000);
  assert(5*z+1<=m/2,"signed count loss");
  assert(4000*(z-1)<2*m+1,"strand contradiction");
  sparse++;
}
for(let k1=0;k1<=25;k1++)for(let k2=0;k2<=25;k2++)
for(let u1=0;u1<=k1+1;u1++)for(let u2=0;u2<=k2+1;u2++)for(let t=0;t<=5;t++){
  const k=k1+k2,u=u1+u2+t;
  if(k===0||u-k>1)continue;
  assert(u<=k+1,"debt");
  const ids=k-Math.min(u,k), single=u<=k?u:k-1, double=u===k+1?1:0;
  assert(ids+single+double===k&&single+2*double===u,"join budget");
  debt++;
}
for(let k=1;k<=100;k++)for(let u=0;u<=k+1;u++){
  let raw=0;for(let i=0;i<k;i++)raw+=1+rnd(200);
  const open=1+raw+u,ring=raw+u;
  assert(open===ring+1,"strict order");
  reassembly++;
}
for(let i=0;i<20000;i++){
  const gamma=1/(1+rnd(100)),S=1+rnd(100000),B=rnd(100),E=rnd(10000),k=1+rnd(100);
  const raw=Math.max(3*k,gamma*S); // sum of pointwise maxima >= this
  // Stronger sum of pointwise maxima >= k + gamma*S/2.
  assert(raw+1e-9>=k+gamma*S/2,"raw joint margin");
  const u=k+B;
  assert(raw-u-2*E+1e-9>=gamma*S/2-B-2*E,"activated excess");
  margin++;
}
for(let i=0;i<25000;i++){
  const gamma=1/(1+rnd(100)),Q=1+rnd(50),Q0=128*Q/gamma,B=rnd(50);
  const p=2*Q*B+1+rnd(10000000);
  const S0=(p/Q-B-2*p/Q0)/2;
  assert(S0+1e-7>=p/(8*Q),"low-ratio mass");
  assert(gamma*S0/2-2*p/Q0+1e-7>=gamma*p/(32*Q),"positive excess");
  split++;
}
for(let i=0;i<10000;i++){
  const h=1+rnd(100),L=1+rnd(100),Y=1+rnd(10000),Y0=Math.min(Y,2*h*L);
  const maxOffers=Y+2*(h+Y0)*L;
  assert(maxOffers<=Y+6*h*L*L,"mixed projection");
  projection++;
}
console.log(JSON.stringify({sparse,debt,reassembly,margin,split,projection,seed}));