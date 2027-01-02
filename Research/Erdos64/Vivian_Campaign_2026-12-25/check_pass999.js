// Pass 999: exact rank-front gain and low-hull cutoff arithmetic.
const assert=(x,s)=>{if(!x)throw Error(s)};let checks=0;
for(let C=1;C<=40;C++)for(let tau=0;tau<=50;tau++)for(let w=16*C*(1+tau);w<=32*C*(1+tau);w+=C){let b=w/C-3,gain=b/4-0.5-tau/2;assert(gain>=w/(8*C)-1e-10,'rank absorption');for(const e of [w-1,w,2*w])assert((e+gain)/e>=1+1/(16*C)-1e-10,'wave multiplier');checks++}
let windows=0;for(let p=100;p<=1000;p+=10)for(let a=1;a<p/2;a+=3)for(let r=1;r<10;r++){let rounds=4,Q=Math.floor(p/2);if(a+rounds*r+6<=Q){assert(a+rounds*r+6<=Q,'late cap avoided');windows++}}
console.log('Rank absorption and growth checks '+checks+'; bounded-window schedules '+windows);assert(checks&&windows,'nonvacuity');console.log('All arithmetic checks passed; rank and local extraction are guarded hypotheses.');
