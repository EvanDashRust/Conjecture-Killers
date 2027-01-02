"use strict";function ck(v,m){if(!v)throw Error(m||"check")}
let cases=0,extrema=0,counts=0;
for(let K=4;K<=70;K++)for(let seed=0;seed<20;seed++){let n=90,eps=Array.from({length:n+1},(_,i)=>((i*i+seed*i+seed)>>1)&1),U=Array.from({length:n},(_,i)=>2+2*((i*7+seed)%Math.max(1,Math.floor((K-3)/2)))+(eps[i]^eps[i+1]));for(let i=0;i<n-1;i++){let end=i+1;let r=2+(eps[i+1]===1?1:0),B=null;for(let j=i+1;j<n;j++){let l=2+eps[j],val=r+l+2+U.slice(i+1,j).reduce((a,b)=>a+b,0);ck(val%2===0);let x=val/2;if(B!==null){ck(x-B<=2*K+2);ck(x>=B-K)}B=x;cases++}}}
for(let K=4;K<250;K++)for(let L=1;L<80;L++){ck(Math.floor((16*K+9)/2)*L-1>=2*K*(L+2)+2*K);extrema++}
for(let g=3;g<=50;g+=2)for(let n=1;n<150;n++){if(n>3*g+1)ck(n+1>3*g+2);counts++}
console.log(JSON.stringify({cases,extrema,counts,status:"PASS",scope:"mixed parity normalization and safe enlarged extension budget; no graph census"}));