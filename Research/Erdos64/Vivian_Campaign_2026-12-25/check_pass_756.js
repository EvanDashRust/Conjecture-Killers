// Pass 756 synthetic almost-global crossing-track controls and slot arithmetic.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};let seed=756;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
let seq=0,admiss=0,constant=0,near=0,cross=0,slot=0;
for(let z=0;z<12000;z++){
 const n=30+rnd(140),k=1+rnd(12),C=Array.from({length:n},()=>[rnd(5),rnd(5)]);
 if(z%3===0)for(const p of C)p[0]=0;
 if(z%3===1){for(let i=0;i<n;i++)C[i]=[0,1];const t=rnd(n-k);for(let j=t;j<t+k;j++)C[j]=[rnd(2),rnd(2)]}
 let good=true,opp=null;
 for(let i=0;i<n&&good;i++)for(let j=i+1;j<n;j++)if(C[i][0]!==C[j][0]&&C[i][1]!==C[j][1]){
  if(j-i>=k){good=false;break}
  if(!opp)opp=[i,j]
 }
 seq++;if(!good){cross++;continue}admiss++;
 if(!opp){ok(C.every(p=>p[0]===C[0][0])||C.every(p=>p[1]===C[0][1]),"constant coord");constant++}
 else{
  const [i,j]=opp,others=C.map((p,t)=>({p,t})).filter(x=>Math.abs(x.t-i)>=k&&Math.abs(x.t-j)>=k);
  const E=new Map;for(const x of others){const key=x.p.join(",");E.set(key,(E.get(key)||0)+1)}
  ok(E.size<=2,"two crossed pairs");
  const max=Math.max(0,...E.values());ok(n-max<=5*k,"almost constant");near++;
 }
}
for(let z=0;z<3000;z++){
 const s=1<<rnd(8),h=1+rnd(100);let D=s;while(D<=2*h)D*=2;
 const P=D/s,k=P+1,L=1+rnd(40),mu=D+2*P+2,F=L*P+2*mu+2*P;
 const ex=5*s*k,T=(ex+1)*(F+1)+4*P+5;
 const core=T-4*P-4;
 ok(core-ex>=(ex+1)*F,"gap pigeonhole");slot++;
}
console.log(JSON.stringify({seq,admiss,constant,near,cross,slot,scope:"synthetic pair sequences and slot-budget arithmetic only"}));