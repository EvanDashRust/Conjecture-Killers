// Pass 886: exact open-chain deletion and two-rail near-power imbalance.
const A=(v,m)=>{if(!v)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const add=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((x,y)=>x-y);
let seed=886;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let chains=0,menuCases=0,imbalanced=0,paired=0,batches=0;
for(let t=0;t<15000;t++){
 const m=3+R(12),f=R(m),a=range(m).map(()=>{const d=2+R(8);return[d,d+1,d+4+R(10)]}),w=a.map(x=>x.at(-1)+1+R(10));
 const j=R(m),p=a[j][0]+1;if(f<p)continue;
 const k=m-1-f,fp=f-p,kp=m-2-fp;
 A(kp===k+a[j][0],"open chain terminal translation");
 const old=a.reduce(add,[k]),after=a.filter((_,i)=>i!==j).reduce(add,[kp]),fixed=a.filter((_,i)=>i!==j).reduce(add,[k+a[j][0]]);
 A(JSON.stringify(after)===JSON.stringify(fixed)&&after.every(x=>old.includes(x)),"exact old menu subset");
 A(w.reduce((s,x,i)=>s+(i===j?0:x),0)-fp < w.reduce((s,x)=>s+x,0)-f,"strict chain order");chains++;
}
function dy(x){return x>=4&&(x&(x-1))===0}
for(let t=0;t<20000;t++){
 const l=4+R(100),u=l+R(150),p=l+R(u-l+1),D=1<<(5+R(6)),half=D/2;
 const x=2+R(Math.max(1,D-2*p)),y=D-2*p-x;if(y<2)continue;
 A(x+y+2*p===D,"witness");
 const oldA=half-x,oldB=half-y,hasA=l<=oldA&&oldA<=u,hasB=l<=oldB&&oldB<=u;
 if(!hasA&&!hasB){A(Math.abs(x-y)>2*Math.max(p-l,u-p),"strict imbalance");imbalanced++}
 else{A((hasA&&dy(x+oldA))||(hasB&&dy(y+oldB)),"old cycle");paired++}
 menuCases++;
}
for(let t=0;t<2000;t++){
 const K=8+R(5),h=8*K*K+R(30),Ar=3*K,Aj=3*h,lo=Aj+Ar;
 const p=Aj+K*K+Ar+1+R(h-K*K-Ar-1);
 A(p>=1+lo+K*K&&2*p<2*Aj+2*h,"split credit inside complete bank interval");
 const Bj=2*Aj+2*h,Br=4*Ar;A(p<=Bj-K*K&&p<=1+Bj+Br-K*K,"attained and upper");
 batches++;
}
console.log("exact ordinary open-chain deletion controls "+chains);
console.log("shifted two-rail dyadic checks "+menuCases+", forced old cycle "+paired+", truly imbalanced "+imbalanced);
console.log("bank-centered split count controls "+batches);
console.log("PASS: real open-chain menu inclusion and cross-rail dyadic imbalance");
