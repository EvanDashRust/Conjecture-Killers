// Independent arithmetic/control replay for Pass 478, no repository code imported.
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=4781229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let collision=0,far=0,blocks=0,groups=0,scales=0,connected=0;
for(let i=0;i<100000;i++){
  const p=2**rnd(18),r=2**rnd(18),x=rnd(1000000),y=x+Math.abs(p-r);
  if(p<r){assert(x-p===y-r,"left endpoint");assert(y-x+p+r===2*r,"left collision");collision++}
  if(p>r){assert(x+p===y+r,"right endpoint");assert(y-x+p+r===2*p,"right collision");collision++}
  const T=Math.max(p,r)+rnd(100),K=2**(1+Math.floor(Math.log2(4*T))),z=x+K-p-r;
  assert(K>4*T&&K<=8*T,"power block");
  assert(z+r===x-p+K&&z-x>2*T&&z-x+p+r===K,"far collision");far++;
}
for(let T=1;T<=10000;T++){
  const b=128*T,K=2**(1+Math.floor(Math.log2(4*T)));
  assert((2/3)*(b+2*T+K)<3*b/4,"paired block density");
  assert((b+2*T+K)/2<9*b/16,"single block density");blocks++;
}
for(let i=0;i<20000;i++){
  const s=1+rnd(200),arr=[];
  for(let j=0;j<s;j++)arr.push([j*100+rnd(5),2**rnd(5)]);
  const L=new Set(),R=new Set();for(const [x,p] of arr){L.add(x-p);R.add(x+p)}
  // Unique coordinate spacing here precludes all but actual collisions; also verify pair algebra.
  for(let j=0;j+1<s;j+=2){
    const [x,p]=arr[j],[y,r]=arr[j+1];
    assert(!((x-p===y-r)&&(x+p===y+r)),"double collision impossible");
  }
  const g=Math.floor(s/2);assert(2*s-g>=1.5*s,"component loss");groups++;
}
for(let L=16;L<=8192;L*=2){
  const normalizedH=1/L**3+1/L**198,T=L*L;
  assert(T*(1+Math.log2(2*T))*normalizedH<1,"polylog loss");scales++;
}
for(let i=0;i<20000;i++){
  const U=1+rnd(10000),a=2+rnd(300),beta=1/(1+rnd(100)),C=24/beta;
  const totalMinExcess=a*beta*C*U,turn=12*a*U;
  assert(totalMinExcess>turn,"projection excess");connected++;
}
console.log(JSON.stringify({collision,far,blocks,groups,scales,connected,seed}));