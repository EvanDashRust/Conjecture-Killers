// Pass 1016: exact spread exchange and ordered-contact controls.
// Finite arithmetic fixtures, not strict physical graph examples.
"use strict";
function* lists(n,m){yield [];if(n)for(let i=1;i<=m;i++)for(const a of lists(n-1,m))yield [i,...a];}
function assert(b,s){if(!b)throw Error(s);}
const sum=a=>a.reduce((x,y)=>x+y,0),max=a=>Math.max(0,...a),R=a=>2*sum(a)-max(a);
function run(){
 const A=[...lists(2,5)],B=[...lists(3,5)];let exchanges=0,bigger=0,zero=0,staircases=0,maxPairs=0,negative=0;
 for(const outside of A)for(const removed of A)for(const ear of B){
  const old=outside.concat(removed),nu=outside.concat(ear),s=sum(removed),t=sum(ear),M=max(old),mE=max(ear),m0=max(outside);
  if(R(nu)>R(old))continue;
  assert(2*t-Math.max(m0,mE)<=2*s-M,"exact exchange");
  assert(2*t-mE<=2*s,"local spread score");
  assert(t<=2*s,"double budget");
  if(mE<=M)assert(t<=s,"no new dominant term");
  if(mE>M){assert(mE<=2*s-M&&s>M,"dominant ear payment");bigger++;}
  if(s===0){assert(t===0,"no new term across bare stretch");zero++;}
  exchanges++;
 }
 // Every subset of a 4x4 ordered grid without a strictly increasing pair is a reverse staircase.
 const grid=Array.from({length:16},(_,i)=>[Math.floor(i/4),i%4]);
 for(let mask=0;mask<1<<16;mask++){
  const E=grid.filter((_,i)=>mask>>i&1);
  if(E.some(([a,b])=>E.some(([c,d])=>a<c&&b<d))){negative++;continue;}
  staircases++;if(!E.length)continue;
  const l=new Set(E.map(e=>e[0])).size,r=new Set(E.map(e=>e[1])).size;
  assert(E.length<=l+r-1,"reverse staircase");
  maxPairs=Math.max(maxPairs,E.length);
 }
 return {exchanges,bigger,zero,staircases,maxPairs,negative};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
