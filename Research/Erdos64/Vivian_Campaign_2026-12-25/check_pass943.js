// Pass943 exact terminal translations, interval unions and linear parity bound.
const assert=(b,m)=>{if(!b)throw Error(m)};
let caps=0,term=0,negative=0,linear=0,seed=346;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
function power(a,b){for(let p=4;p<=b;p*=2)if(p>=a)return true;return false;}
for(let j=0;j<100000;j++){
 const t=2+rnd()%60,l=1+rnd()%60,E=rnd()%t,u=2*l+E,W=u-l,sigma=rnd()%7,h=Math.max(1,W+1-sigma);
 if(power(t+l,t+u)||h+sigma>W+1)continue;
 let T=4;while(T<t+l)T*=2;const g=T-t-u,a=rnd()%(t+1),c=1+rnd()%Math.max(1,h-1),shift=(rnd()%(2*sigma+1))-sigma,delta=c-a;
 if(delta<0||c>=h||power(t+l+delta+shift,t+u+delta+shift))continue;
 if(shift<0&&delta+shift<=0)negative++;
 assert(delta+shift<g&&c<t+g+sigma&&c<2*t-E+sigma,"individual cap");caps++;
}
for(let j=0;j<10000;j++){
 const t=10+rnd()%100,l=1+rnd()%100,E=rnd()%t,u=2*l+E,W=u-l,sigma=rnd()%8;
 if(power(t+l,t+u)||W+1<sigma+1)continue;
 let T=4;while(T<t+l)T*=2;let g=T-t-u,h=W+1-sigma;
 const list=Array.from({length:rnd()%6},()=>rnd()%Math.max(1,h)),last=rnd()%Math.max(1,h),shift=(rnd()%(2*sigma+1))-sigma;
 const S=list.reduce((a,b)=>a+b,0);if(power(t+l,t+u+S))continue;
 if(power(t+l+last+shift,t+u+last+shift+S))continue;
 const beta=last+shift;
 assert(S+last+shift<g,"terminal aggregate");if(beta<0)negative++;
 term++;
 const a=rnd()%(t+1),cost=a+S+last;
 assert(cost<2*t-E+sigma,"parity cost");const F=2*cost+t;assert(F<5*t-2*E+2*sigma,"linear bound");linear++;
}
console.log(JSON.stringify({caps,term,negative,linear}));