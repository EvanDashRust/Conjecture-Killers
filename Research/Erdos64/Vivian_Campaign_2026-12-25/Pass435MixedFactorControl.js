// Pass 435: independent mixed-factor arithmetic controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
function power(n){return n>=4&&(n&(n-1))===0}
function hit(h,t,q){let a=h-t-q,r=t+q,L=2*h+q,U=L+3*a+r;for(let D=4;D<=U;D*=2){let z=D-L;if(z<0)continue;let lo=Math.max(0,Math.ceil((z-r)/3)),hi=Math.min(a,Math.floor(z/3));if(lo<=hi)return true}return false}
function sum(A,B){return [...new Set(A.flatMap(x=>B.map(y=>x+y)))].sort((a,b)=>a-b)}
let mixed=0,exhaust=0,miss12=0,forced3=0,pure=0,space=0,terminalAlt=0,dyadicCases=0,fullPred=0;
for(let h=3;h<=500;h++){for(let t=0;t<=Math.floor(h/2);t++){let p=h-t,w=p-t;for(let q=0;q<=p;q++){if(h>70&&q>3&&q!==p)continue;let H=hit(h,t,q),r=t+q,a=p-q;
if(r>=2&&w-3*q>=-2)assert(H,'interval excess');
if(t>=2&&q===0)assert(H,'T richness');
if(t>=1&&q>=1&&q<=2&&!H){assert(w===0&&power(h),'one/two bad miss');miss12++}
if(t>=1&&q===3&&w===0&&h%4===2){assert(H,'three bad alt');forced3++}
if(t===0){if(q===2||q===3&&h>=4||h===4||q===1&&[3,4,6,7].includes(h))assert(H,'pure tests');pure++}
if(h<=24){let A=[0];for(let i=0;i<t;i++)A=sum(A,[2,3]);for(let i=0;i<a;i++)A=sum(A,[2,5]);for(let i=0;i<q;i++)A=sum(A,[3,4]);assert(H===A.some(power),'exact sum');if(r>=2)assert(A.length===A.at(-1)-A[0]+1,'interval');exhaust++}
if(power(h)){let good=q===0||a>=t;let L=2*h+q,U=L+3*a+r;let at2=Ahas(2*h-L,r,a),at4=Ahas(U-4*h,r,a);assert(good===(at2||at4),'pure T/P dyadic target characterization');dyadicCases++}
mixed++}}}
function Ahas(z,r,a){return Math.max(0,Math.ceil((z-r)/3))<=Math.min(a,Math.floor(z/3))}
for(let r=2;r<1000;r++){assert(7*(r-1)-3*(r+1)>=-2,'good suffix spacing');space++}
for(let r=1;r<1000;r++){assert(7*r-3*(r+2)>=-2,'bad suffix spacing');space++}
for(let a=8;a<=1024;a*=2)for(let b=4;b<a;b*=2){let h=a-b+2,t=h/2;for(let q=0;q<=3;q++){assert(hit(h,t,q),'T endpoint middle');terminalAlt++}}
for(let k=4;k<=64;k*=2)for(let b0=0;b0<=k;b0++)for(let b1=0;b1<=k-b0;b1++)for(let t=0;t<=k-b0-b1;t++)for(let a=0;a<=k-b0-b1-t;a++){let q=k-b0-b1-t-a,r=t+q,L=2*k-b0+q,U=L+r+3*a;
assert(U-4*k===a-t-3*b0-2*b1,'four target');
assert(2*k-L===b0-q,'two target');
if(k<=16){let A=[0];for(let i=0;i<b0;i++)A=sum(A,[1]);for(let i=0;i<b1;i++)A=sum(A,[2]);for(let i=0;i<t;i++)A=sum(A,[2,3]);for(let i=0;i<a;i++)A=sum(A,[2,5]);for(let i=0;i<q;i++)A=sum(A,[3,4]);assert(A.includes(2*k)===Ahas(b0-q,r,a),'two target exact');assert(A.includes(4*k)===Ahas(a-t-3*b0-2*b1,r,a),'four target exact')}fullPred++}
let result={mixed,exhaust,miss12,forced3,pure,space,terminalAlt,dyadicCases,fullPred,scope:"arithmetic only; no graph census or formal graph proof"};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));