// Independent arithmetic controls for Pass 608; no graph search or structural certification.
const pow=n=>n>=4&&Number.isInteger(Math.log2(n));
const powers=Array.from({length:17},(_,i)=>2**(i+2));
let checked=0,valid=0,counts={left:0,right:0,middle:0,bothNative:0};
for(const p of powers)for(const q of powers)for(const r of powers){
 const a=[p,q+2,r+4],b=[p+4,q+2,r];
 for(let u=0;u<3;u++)for(let v=0;v<3;v++){
  checked++;
  if(pow(p+r+4)||!pow(a[u]+b[v]-4))continue;
  valid++;
  const k=u===0&&v===0?"left":u===2&&v===2?"right":u===1&&v===1?"middle":u===0&&v===2&&Math.min(p,r)===4?"bothNative":null;
  if(!k)throw Error([p,q,r,u,v]);
  counts[k]++;
 }
}
let pairs=0;
for(let g=1;g<=4;g++)for(const p of powers)for(const r of powers)for(const a of [p,r+g])for(const b of [p+g,r]){
 pairs++;if(pow(p+r+g)||!pow(a+b-g))continue;
 if(!((a===p&&b===p+g)||(a===r+g&&b===r)||(a===p&&b===r&&pow(p+r-g))))throw Error("pair");
}
let shadow=0;
for(let Q=4;Q<=4096;Q*=2)for(let d=1;d<=8;d++)for(let p=4;p<Q+d;p*=2)for(let r=4;r<Q+d;r*=2){
 const a=Q+d,xi=100000,xk=xi-a+p,xj=xi+a-r;
 if(!(xk<xi&&xi<xj)||p+r+xj-xk!==2*a||2*a-2*d!==2*Q)throw Error("shadow");
 shadow++;
}
console.log(JSON.stringify({checked,valid,counts,pairs,shadow}));
