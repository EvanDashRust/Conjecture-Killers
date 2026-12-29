"use strict";
let s=0x406b1d;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(v,m){if(!v)throw Error(m);}
function hit(l,C){let p=4n;while(p<l)p*=2n;return p<=2n*l-C;}
let out={triplesLowW:0,triplesHighW:0,longCircuits:0,parallelChecks:0,parallelAvoiding:0,monotoneTriples:0};
for(let i=0;i<20000;i++){
 let X=1+r(100),P=1+r(100),Z=BigInt(3*X+1+P),K=4+r(30),D=1n;while(D<=16n*BigInt(K)*Z)D*=2n;
 let k=3+r(K-2),A=[],a=[],C=BigInt(k)*Z;
 for(let j=0;j<k;j++){A.push(D+BigInt(1+r(Math.floor((3*X-1)/2))));a.push(1n+BigInt(r(Number(D/4n))));}
 let W=r(2)?BigInt(r(Number(D*2n)))+1n: D*(1n<<BigInt(r(70)));
 let L=A.reduce((v,x,j)=>v+x-a[j],W),j=r(k),L2=L-A[j]+2n*a[j];
 if(k===3&&W<D/2n){ok(hit(L,C),"triple low W");out.triplesLowW++;}
 else {ok(hit(L,C)||hit(L2,C),"high W toggle");if(k===3)out.triplesHighW++;else out.longCircuits++;}
}
for(let i=0;i<18000;i++){
 let X=1+r(20),P=1+r(20),Z=BigInt(3*X+1+P),D=1n;while(D<=64n*Z)D*=2n;
 let j=BigInt(1+r(Math.floor((3*X-1)/2))),h=BigInt(1+r(Math.floor((3*X-1)/2))),A=D+j,B=D+h,a=1n+BigInt(r(Number(D/4n))),b=1n+BigInt(r(Number(D/4n))),W;
 if(r(3)===0)W=D*(1n<<BigInt(r(60)));else if(r(2))W=a+b+BigInt(r(Number(2n*Z)+1))-Z;else W=BigInt(1+r(Number(2n*D)));
 if(W<2n)W=2n;
 let L=[a+b+W,a+B-b+W,A-a+b+W,A-a+B-b+W];out.parallelChecks++;
 if(L.some(x=>hit(x,2n*Z)))continue;
 ok(W<5n*D/4n&&L[3]>=2n*D+1n&&L[3]<=2n*D+Z-1n,"parallel long shell");
 let e=a+b-W;ok(e<=Z&&e>=-Z,"metric");out.parallelAvoiding++;
}
for(let i=0;i<12000;i++){
 let Z=1+r(100),w1=1+r(1000),w2=1+r(1000),w3=1+r(1000),d12=w1+w2+r(2*Z+1)-Z,d23=w2+w3+r(2*Z+1)-Z,d13=d12+d23;
 if(d12>=1&&d23>=1&&Math.abs(d13-w1-w3)<=Z){ok(2*w2<=3*Z,"monotone middle");out.monotoneTriples++;}
}
console.log(JSON.stringify(out,null,2));
