// Independent finite arithmetic checks for Pass 479.
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=4791229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const E=(B,b)=>b*(2+Math.log2(B/b)),Es=(B,b)=>b*(12+6*Math.log2(B/b));
let entropy=0,series=0,branching=0,switches=0,sums=0;
for(let B=2;B<=450;B++)for(let i=1;i<=Math.floor(B/2);i+=Math.max(1,Math.floor(B/50))){
 for(let b=1;b<=B;b+=Math.max(1,Math.floor(B/50))){
  const bi=1+rnd(Math.min(i,b));
  assert(E(i,bi)<=E(B,b)-b+1e-9,"ordinary entropy slack");
  assert(Es(i,bi)<=Es(B,b)-6*b+1e-8,"selective entropy slack");
  entropy++;
 }
}
for(let i=0;i<25000;i++){
  const J=rnd(150),p=1+rnd(20),bs=Array.from({length:p},()=>2+rnd(100)),Bs=bs.map(b=>b+rnd(10000)),b=J+bs.reduce((a,v)=>a+v,0),B=J+Bs.reduce((a,v)=>a+v,0);
  const ordinary=bs.reduce((a,z,j)=>a+E(Bs[j],z),0);
  const selective=bs.reduce((a,z,j)=>a+Es(Bs[j],z),0);
  assert(ordinary+J+p+1<=E(B,b)+b/2+1+1e-8,"ordinary series");
  assert(selective+3*J+3*(p+1)<=Es(B,b)+3*b+3+1e-8,"selective series");
  series++;
}
for(let h=1;h<=20;h++){
 const s=2*h+1,B=2**(h+1),b=2;
 assert(s<=E(B,b),"diamond entropy");for(let i=1;i<=h;i++){const c=4*i+2;assert((c&(c-1))!==0,"nondyadic diamond cycle")}branching++;
}
for(let i=0;i<30000;i++){
 const s=3+rnd(100000),a=1+rnd(100),b=1+rnd(100),c=1+rnd(100),d=1+rnd(100);
 const sp=s+a+b, gain=s+b+sp+c-(a+c);
 assert(gain===2*(s+b),"left switch");
 const right=s+a+sp+d-(b+d);
 assert(right===2*(s+a),"right switch");
 const sn=sp+c+d,f=1+rnd(100),g=1+rnd(100);
 const next=2*(sn+g);
 assert(next-gain===2*(a+c+d+g)&&next>gain,"increasing pair gains");switches++;
}
for(let i=0;i<300;i++){
 const k=2+rnd(30),r=Math.floor(k/2),gains=[];
 let g=1+rnd(100);for(let j=0;j<k;j++){g+=1+rnd(20);gains.push(g)}
 const ix=Array.from({length:r},(_,j)=>j),sum=()=>ix.reduce((a,j)=>a+gains[j],0);
 const first=sum();let prev=first,steps=0;
 for(let j=r-1;j>=0;j--)while(ix[j]<k-r+j){ix[j]++;const s=sum();assert(s>prev,"monotone r-sum");prev=s;steps++}
 assert(steps===r*(k-r),"quadratic distinct subset sums");sums++;
}
console.log(JSON.stringify({entropy,series,branching,switches,sums,seed}));