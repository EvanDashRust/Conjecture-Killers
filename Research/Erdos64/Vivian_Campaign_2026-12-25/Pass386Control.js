// Pass 386: exact rational exponent ledger, parametric choices, and
// contact-path prefix sharpening. Node.js, no dependencies.
function run(){
 function gcd(a,b){a=a<0n?-a:a; b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n}
 function F(n,d=1){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>F(-a[0],a[1]), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]), div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
 const gt=(a,b)=>a[0]*b[1]>b[0]*a[1], fmt=a=>a[0]+"/"+a[1], min=(a,b)=>gt(a,b)?b:a;
 const half=F(1,2),one=F(1),three=F(3),zero=F(0);
 function verify({alpha,beta,q,rho,sigma,tau,C,theta}){
   const rho1=mul(rho,add(one,sigma));
   const conditions={
     alphaBound:sub(F(1,7),alpha),
     rhoBelowOne:sub(one,rho),
     tauPositive:tau,
     sigmaAboveTau:sub(sigma,tau),
     pricePairTolerance:sub(one,rho1),
     reserveExponent:sub(mul(mul(C,rho),tau),three),
     clusterExponent:sub(mul(mul(C,rho),sigma),three),
     finalGridWidthExponent:sub(one,rho1),
     smallPairBinMargin:sub(theta,sub(one,mul(rho,half))),
     smallToggleAccumulation:sub(theta,half),
     scaleWeaveMargin:sub(sub(mul(F(2),beta),one),alpha),
     windowLossMargin:sub(sub(one,mul(F(3,2),beta)),alpha),
     labelBinMargin:sub(sub(one,beta),alpha),
     productiveBinsMargin:sub(sub(one,q),alpha),
     finalToggleMargin:sub(q,mul(add(one,theta),beta)),
     binLengthMargin:sub(q,beta)
   };
   for(const [k,v] of Object.entries(conditions))if(!gt(v,zero))throw Error(k+" <=0 "+fmt(v));
   return Object.fromEntries(Object.entries(conditions).map(([k,v])=>[k,fmt(v)]))
 }
 // Concrete readable exponent choice.
 const concrete={alpha:F(7,50),beta:F(57001,100000),q:F(8599,10000),rho:F(197,200),sigma:F(1,100),tau:F(9,1000),C:F(400),theta:F(127,250)};
 const margins=verify(concrete);
 // Construct choices for any rational alpha below 1/7. These samples
 // include a sequence approaching the barrier; the proof is symbolic.
 let parametric=0,last=null;
 for(let i=1;i<=1000;i++){
   const alpha=F(i,7*(i+1)), slack=sub(one,mul(F(7),alpha));
   const sigma=div(slack,F(100)),rho=sub(one,mul(F(2),sigma)),tau=div(sigma,F(2));
   const theta=add(half,mul(F(2),sigma));
   const ratio=div(F(4),mul(rho,tau));
   const C=F((ratio[0]+ratio[1]-1n)/ratio[1]);
   const lower=div(add(one,alpha),F(2));
   const upper=min(div(sub(one,alpha),F(3,2)),div(sub(one,alpha),add(one,theta)));
   const beta=div(add(lower,upper),F(2));
   const q=div(add(mul(add(one,theta),beta),sub(one,alpha)),F(2));
   last={alpha:fmt(alpha),...verify({alpha,beta,q,rho,sigma,tau,C,theta})};parametric++;
 }
 // Log-power choices: candidate count Q/(D L^13); discard exponent 16;
 // saving width D/L^C; reserve r/L^(C+2); dyadic accuracy L^-(C+40).
 let logarithmicRows=0;for(const C of [12,40,100,400,4000,100000]){
   const J=16,K=C+40;
   if(!(J>13&&K-C>13&&K-J-C>0&&(C+2)-C>0))throw Error("log margins");
   logarithmicRows++;
 }
 // Sharper contact bound: before the first crossing of mass five, at
 // most four positive events. Check count for each positive-event count.
 let contactRows=0;for(let B=1;B<=1000;B++){
   let Q=1n;while(Q<=500n*BigInt(B)**2n)Q*=2n;
   for(let p=0;p<=4;p++){
     const before=(p+1)*(B-1)+p;
     if(!(before<=5*B-1&&before+1<=5*B))throw Error("first crossing");
     contactRows++;
   }
   if(!(BigInt(2*B*B)<=4n*Q-BigInt(B)&&10n*BigInt(B)**2n+11n*BigInt(B)<Q))throw Error("price margin");
 }
 return {concrete:Object.fromEntries(Object.entries(concrete).map(([k,v])=>[k,fmt(v)])),margins,parametric,last,logarithmicRows,contactRows};
}
console.log(JSON.stringify(run(),null,2));
