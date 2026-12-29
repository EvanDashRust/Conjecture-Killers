// Pass 476: independent scale, sampling and weighted-price arithmetic.
const ck=(x,m)=>{if(!x)throw Error(m)};
let seed=476,prob=0,expect=0,exponents=0,cover=0;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
for(let a=16;a<=400;a++)for(let k=a;k<2*a;k++){let p=(k*(k-1)/2-2*k)/(4*a*a)*Math.pow(1-1/(2*a),k-2);ck(p>=1/64,"sample probability");prob++}
for(let t=0;t<12000;t++){let n=1+rnd(20),a=16+rnd(100),D=64+rnd(500),L=2+rnd(10),H=D*L**4;
 let prices=Array.from({length:n},()=>rnd(2*H)),S=prices.reduce((a,b)=>a+b,0);
 let expectN=n/(2*a),expectS=S/(2*a);
 let lhs=(expectN+expectS/H)*H**(7/9),rhs=(n+S/H)*H**(7/9);
 ck(Math.abs(lhs*2*a-rhs)<1e-6*Math.max(1,rhs),"linear expectation");
 expect++}
for(let l=8;l<350;l++){let lm=l*Math.LN2,ld=9*lm/16;ck(2*lm-2*ld<=lm-(2/9)*ld+1e-9,"far scale crossover");let pp=28/9+14/3;ck(pp<8,"logarithm exponent");exponents++}
for(let i=0;i<5000;i++){let R=3+rnd(100000),L=2+rnd(30),p=R*L*L,j=1+rnd(p);let traversal=2.5*p;ck(Math.floor(traversal/j)+2<=3+traversal/j,"subdivision endpoint allowance");cover++}
console.log(JSON.stringify({prob,expect,exponents,cover,seed}));
