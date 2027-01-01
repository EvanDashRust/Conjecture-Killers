// Pass 734: exact finite spectrum checks and degree-weight controls.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const forbidden=d=>{for(let p=4;p<=3*d;p*=2)if(p>=2*d)return true;return false};
const types=[[5,1],[5,2],[9,1],[9,2],[9,3],[10,1],[10,2],[10,3],[10,4]];
let totals=[],all=0;
for(let k=2;k<=15;k++){
 let cases=0;
 function visit(i,left,A,bits){
  if(i===types.length){
   if(left)return;cases++;all++;
   for(let j=0;j<=8*k;j++)if(((bits>>BigInt(j))&1n)&&forbidden(A+j))return;
   throw Error("surviving spectrum k="+k);
  }
  let [L,d]=types[i],delta=BigInt(L-2*d),b=bits;
  for(let q=0;q<=left;q++){visit(i+1,left-q,A+q*(1+d),b);b|=b<<delta}
 }
 visit(0,k,0,1n);totals.push(cases);
}
console.log("Expanded forest types k=2..15: "+totals.join(", ")+"; total "+all);
const arbitrary=[...types,[9,4],[10,5]];
let pairs=0,exceptions=[];
for(let i=0;i<arbitrary.length;i++)for(let j=i;j<arbitrary.length;j++){
 let [L,d]=arbitrary[i],[M,e]=arbitrary[j];pairs++;
 let A=2+d+e,dl=L-2*d,dm=M-2*e;
 if(![A,A+dl,A+dm,A+dl+dm].some(forbidden))exceptions.push([[L,d],[M,e]]);
}
assert(JSON.stringify(exceptions)==="[[[5,2],[10,5]]]","parallel classification");
console.log("All "+pairs+" parallel-contact spectra: unique exception (5,2),(10,5).");
let cfTriangle=0;
for(let r=0;r<=3;r++){
 let A=18-r;
 let survives=Array.from({length:r+1},(_,i)=>A+i).every(x=>!forbidden(x));
 assert(survives===(r<=1),"conflict triangle classification");cfTriangle++;
}
console.log("Far-port quotient triangles: "+cfTriangle+" cases; survivors contain at least two decagons.");
const f=[[1,1],[1,2],[2,5],[17,50],[127,425]];
const sub=(a,b)=>[a[0]*b[1]-b[0]*a[1],a[1]*b[1]];
const ge=(a,b)=>a[0]*b[1]>=b[0]*a[1];
let diff=[];
for(let d=1;d<=4;d++){
 let [a,b]=f[d],[c,e]=f[d-1];
 assert((d*d+1)*a*e-d*(d-1)*c*b===b*e,"recurrence");
 diff.push(sub(f[d-1],f[d]));
 assert(diff[d-1][0]>0,"monotonicity");
 if(d>1)assert(ge(diff[d-2],diff[d-1]),"convexity");
}
const lengths=[5,9,10],w={5:14,9:8,10:7},cap={5:0,9:2,10:1},base={5:1,9:2,10:2};
let weights=0;
for(let i=0;i<3;i++)for(let j=i;j<3;j++){
 let L=lengths[i],M=lengths[j],d=cap[L]+cap[M];
 assert(ge(f[d],[w[L]+w[M],55]),"weight lower");
 weights++;
}
for(const L of lengths)assert(w[L]*(L-base[L])===56,"port charge");
assert(6*w[10]<=55&&2*w[9]+4*w[10]<=55,"triangle bill");
console.log("Exact degree recurrence, convexity, "+weights+" endpoint weights and triangle charges verified.");
// Supplemental exact small triangle-free graphs to check the degree-sensitive inequality.
let graphs=0,triangleFree=0;
for(let n=1;n<=6;n++){
 let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 for(let mask=0;mask<(1<<edges.length);mask++){
  graphs++;let adj=Array(n).fill(0),deg=Array(n).fill(0);
  for(let i=0;i<edges.length;i++)if(mask>>i&1){let [a,b]=edges[i];adj[a]|=1<<b;adj[b]|=1<<a;deg[a]++;deg[b]++}
  if(deg.some(d=>d>4))continue;
  if(edges.some(([a,b],i)=>(mask>>i&1)&&(adj[a]&adj[b])))continue;
  triangleFree++;let alpha=0;
  for(let set=0;set<(1<<n);set++){
   let valid=true,count=0;
   for(let i=0;i<n;i++)if(set>>i&1){if(adj[i]&set){valid=false;break}count++}
   if(valid&&count>alpha)alpha=count;
  }
  let common=850,weight=deg.reduce((s,d)=>s+f[d][0]*common/f[d][1],0);
  assert(alpha*common>=weight,"small graph bound");
 }
}
console.log("Independent-set cross-check: "+triangleFree+" triangle-free max-degree-four graphs among "+graphs+" labeled graphs of order 1..6.");
let bills=0;for(let k5=0;k5<=12;k5++)for(let k9=0;k9<=12;k9++)for(let k10=0;k10<=12;k10++){
 const k=k5+k9+k10,u=3*(5*k5+9*k9+10*k10);if(!k)continue;
 for(const d0 of [0,1]){
  const q=Math.ceil((k+55-14*d0)/56),b=Math.ceil(q/4);
  assert(6720*b>=u,"radial charge");bills++;
 }
}
console.log("Full coverage port charges "+bills+"; all finite controls passed.");
