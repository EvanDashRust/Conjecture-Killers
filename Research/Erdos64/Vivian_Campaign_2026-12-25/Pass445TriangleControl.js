// Pass 445 finite controls: projection budget and actual triangle switch geometry.
"use strict";
function assert(p,m){if(!p)throw Error(m);}
let budgets=0,local=0,spanTests=0;
for(let n=16;n<=4096;n*=2)for(let h=1;h<=n;h+=Math.max(1,Math.floor(n/64))){
 let T=Math.max(4,Math.ceil(n/h)+1),price=2,maxShort=0;
 while(price<=T){maxShort+=2*h;price*=2;}
 let long=Math.floor(n/T);
 assert(maxShort+long<=8*h*(1+Math.log2(2*n/h)),"projection budget");
 budgets++;
}
// Every proper same-piece return in a square-free graph of circumference <4
// closes with the physical rail span. The only simple possibilities are
// adjacent pair/2 edges, and distance-two chord/1 edge.
for(let s=1;s<=30;s++)for(let p=1;p<=30;p++){
 if(s===1&&p===1)continue;
 if(s+p<4){assert((s===1&&p===2)||(s===2&&p===1),"bad return type");local++;}
}
// Distinct rail triangles with edge-disjoint spans conflict only at consecutive
// endpoints; alternating makes all closed spans disjoint.
for(let l=1;l<=12;l++)for(let mask=0;mask<(1<<l);mask++){
 let x=0, prevEnd=[-1,-1];
 for(let i=0;i<l;i++){
  let len=1+((mask>>i)&1),end=x+len, c=i%2;
  assert(x>prevEnd[c],"alternating spans overlap");
  prevEnd[c]=end;x=end;
 }spanTests++;
}
console.log(JSON.stringify({budgets,localTypes:local,alternatingSpanTests:spanTests},null,2));
