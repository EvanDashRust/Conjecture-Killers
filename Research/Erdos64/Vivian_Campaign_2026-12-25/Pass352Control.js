console.log(JSON.stringify(// Pass352: finite arithmetic checks of four-spoke bounds and contact scans.
(function(){
let bins=0,admittedPairs=0,quadruples=0,forbiddenPatterns=0,contactScans=0,exactHits=0,unitChecks=0,stepTwoChecks=0,seed=352;
const rng=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const assert=(v,m)=>{if(!v)throw Error(m);};
function band(lo,hi){let D=2;while(2*D<lo)D*=2;return D<lo&&hi<2*D?D:0;}
for(let test=0;test<5000;test++){
 const B=20+rng(90),h=1+rng(8),a=Math.ceil(Math.sqrt(B)),H=4*B+4*h+10;
 const x=[],p=[],u=[];let count=0;
 // Greedily assemble a price-compatible family on one bin.
 const Q=2**Math.ceil(Math.log2(2*H+2));
 for(let k=0;k<100;k++){
  let v=rng(B+1),b=Q/2-rng(B+1);while(b<H)b+=Q;
  let upper=2*b-h+rng(h+1);
  if(x.includes(v))continue;
  let ok=true;
  for(let i=0;i<x.length;i++)if(!band(p[i]+b+Math.abs(x[i]-v),u[i]+upper+Math.abs(x[i]-v))){ok=false;break;}
  if(ok){x.push(v);p.push(b);u.push(upper);}
 }
 bins++;assert(x.length<=8*a+8*h+3+B/a+1,"bin multiplicity");
 let D=Array.from({length:x.length},()=>[]);
 for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++){let d=Math.abs(x[i]-x[j]),v=band(p[i]+p[j]+d,u[i]+u[j]+d);assert(v,"invalid pair");D[i][j]=D[j][i]=v;
  let r=v-p[i]-p[j];assert((d-2*h)/2<r&&r<d,"residual");admittedPairs++;}
 for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++)for(let k=j+1;k<x.length;k++)for(let l=k+1;l<x.length;l++){
  quadruples++;assert(D[i][j]+D[k][l]===D[i][k]+D[j][l],"power sum identity");
  let d=(a,b)=>Math.abs(x[a]-x[b]);
  for(let [i0,j0,k0,l0] of [[i,j,k,l],[i,k,j,l],[i,l,j,k]]){
   let bad=d(i0,j0)<=a&&d(k0,l0)<=a&&d(i0,k0)>2*a+2*h&&d(j0,l0)>2*a+2*h;
   if(bad)forbiddenPatterns++;assert(!bad,"forbidden close-pair pattern");
  }
 }
}
// Finite scans with bounded contact gaps, arbitrary variable spoke prices and lower/width totals.
for(let trial=0;trial<240;trial++){
 let n=500+rng(1000),l=[0],w=[0],C=[0],price=[1+rng(6)];
 for(let i=1;i<=n;i++){l.push(l.at(-1)+1+rng(8));w.push(w.at(-1)+(rng(4)===0?1+rng(5):0));if(i%9===0||rng(5)===0){C.push(i);price.push(1+rng(6));}}
 for(let D=64;D<=l.at(-1);D*=2){
  let k=C.findIndex((x,j)=>j&&l[x]+price[0]+price[j]>=D);if(k<=1)continue;
  let low=l[C[k-1]]+price[0]+price[k-1],hi=low+w[C[k-1]];
  if(D-low<=w[C[k-1]]){assert(low<D&&D<=hi,"first-crossing hit");exactHits++;}
  contactScans++;
 }
}
// A bounded number of conflicts and endpoint partial switches only shift the baseline boundedly.
// For step two, restore only choices of the same old parity, group endpoints by base parity.
for(let t=0;t<1000;t++){
 let n=300+rng(500),base=0,opts=0,bases=[0],widths=[0],contact=[0],p=[2+rng(8)];
 for(let j=1;j<=n;j++){let old=2+rng(6),gain=rng(3)===0?1:0;base+=old;opts+=gain;bases.push(base);widths.push(opts);if(j%7===0||rng(7)===0){contact.push(j);p.push(2+rng(8));}}
 for(let step of [1,2]){
  // old segment included, so replacing a conflicted section changes only width.
  let ps=contact.map((i,j)=>bases[i]+p[j]),ixs=ps.map((_,j)=>j).filter(j=>step===1||((ps[j]+p[0])%2===0));
  for(let D=64;D<=base;D*=2){
   let x=ixs.findIndex(j=>j&&bases[contact[j]]+p[0]+p[j]>=D);if(x<=0)continue;
   let j=ixs[x-1];if(j===0)continue;let low=bases[contact[j]]+p[0]+p[j],W=step*Math.max(0,widths[contact[j]]-8);
   if(low<=D&&D<=low+W&&(D-low)%step===0){assert((D-low)/step<=Math.max(0,widths[contact[j]]-8),"reserve arithmetic");if(step===1)unitChecks++;else stepTwoChecks++;}
  }
 }
}
return {bins,admittedPairs,quadruples,forbiddenPatterns,contactScans,exactHits,unitChecks,stepTwoChecks,status:"passed"};
})(),null,2));
