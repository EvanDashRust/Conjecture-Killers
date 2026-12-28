// Pass 395: bounded signed-deficit excursion counts, colored-tree ledgers,
// finite tiling and reserve arithmetic. Synthetic controls only.
'use strict';
function assert(x,m){if(!x)throw Error(m)}
let seed=0x395cb77;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function sum(A){return A.reduce((s,v)=>s+v,0)}
function unique(A){return [...new Set(A)].sort((a,b)=>a-b)}
function powBelow(x){let p=1;while(2*p<x)p*=2;return p}
function noHit(a,b){return a>=3&&b<2*powBelow(a)}
function signed(K,s,g,l,a){let u=2*l+a;assert(l>=g&&u>=l,'single price');if(!noHit(l+g,u+g))return null;let P=powBelow(l+g),r=P-l;assert(2*r>=g-K+1&&r<=g-1&&2*l>P,'single band');return {s,e:s+g,g,l,u,P,r}}
function pair(K,X,Y){let o=Math.min(X.e,Y.e)-Math.max(X.s,Y.s);if(o<=0)return null;let y=X.g+Y.g-2*o,lo=X.l+Y.l+y,hi=X.u+Y.u+y;if(!noHit(lo,hi))return null;let D=powBelow(lo),r=D-X.l-Y.l;assert(2*r>=y-2*K+1&&r<=y-1,'pair band');
 if(X.P===Y.P){assert(D===X.P,'same-scale common power');assert(y<=2*K,'same-power endpoint cluster')}
 else{let A=X.P<Y.P?X:Y,B=X.P<Y.P?Y:X;assert(D===B.P&&B.r>=A.l-K,'two scales')}
 return D;
}
const counts={pairBins:0,pairChecks:0,tripleChecks:0,repetitionFixtures:0,targetedPairBins:0,centerGroups:0,centerQuartets:0,centerPeels:0,coloredTrees:0,coloredP:0,coloredZ:0,matchings:0,tilingRows:0,reserveRows:0,marginRows:0};
for(let t=0;t<30000;t++){
 let K=1+rand(8),B=8*(K+1)+rand(500),X=[];
 for(let j=0,k=2+rand(5);j<k;j++){let s=rand(Math.max(1,Math.floor(B/8))),g=B+rand(Math.max(1,Math.ceil(B/4))),l=g+rand(8*B),a=-K+rand(K+4),v=signed(K,s,g,l,a);if(v)X.push(v)}
 if(X.length<2)continue;
 let ok=true;for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++){if(pair(K,X[i],X[j])===null)ok=false;else counts.pairChecks++}
 if(!ok)continue;
 let groups=new Set(X.map(x=>x.P));assert(groups.size<=2,'at most two powers');counts.pairBins++;
 if(X.length>=3)counts.tripleChecks++;
 const sites=new Set(X.flatMap(x=>[x.s,x.e]));assert(sites.size<=16*K+4,'distinct endpoints in bin');
}
for(let K=3;K<=25;K++)for(let P of [128,256,512,1024]){
 let l=P/2+1,g=l; if(g<8*(K+1))continue;
 let X=signed(K,0,g,l,-K);assert(X,'identical interval fixture');assert(pair(K,X,X)!==null,'arbitrary repeated pair');counts.repetitionFixtures++;
}
for(let K=6;K<=32;K++)for(let B of [256,512,1024]){
 if(B<8*(K+1)+2)continue;
 let X=[];for(let s=0;s<=Math.floor(K/4);s++)X.push(signed(K,s,B,B+1,-K));
 X.push(signed(K,Math.floor(K/8),B,3*B+1,-K));
 assert(X.every(Boolean),'targeted individual bands');
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++){assert(pair(K,X[i],X[j])!==null,'targeted pair bands');counts.pairChecks++}
 let powers=new Set(X.map(x=>x.P));assert(powers.size===2,'two target scales');
 assert(new Set(X.flatMap(x=>[x.s,x.e])).size<=16*K+4,'targeted endpoint cluster');
 counts.targetedPairBins++;counts.tripleChecks++;
}
// One-center annuli: variable signed allowances, large true prices.
for(let t=0;t<2000;t++){
 let K=2+rand(12),B=8*(K+1),n=4+rand(Math.floor(K/2)+1),X=Array.from({length:n},(_,i)=>B+i),P=2*B;let l=X.map(()=>B+rand(2)),u=l.map(v=>2*v-K),R=Array.from({length:n},()=>Array(n).fill(0)),D=Array.from({length:n},()=>Array(n).fill(0)),ok=true;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let g=X[j]-X[i],lo=l[i]+l[j]+g,hi=u[i]+u[j]+g;if(!noHit(lo,hi)){ok=false;continue}D[i][j]=powBelow(lo);R[i][j]=D[i][j]-l[i]-l[j]}
 if(!ok)continue;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let m=k+1;m<n;m++){assert(D[i][j]+D[k][m]===D[i][k]+D[j][m],'one-center quartet');counts.centerQuartets++}
 let Y=X.slice(); while(Y.length>1&&Y.at(-1)-Y[0]>4*(K+1)){let r=Y.at(-1)-Y[0],a=Y.filter(x=>8*(x-Y[0])<=r).length,b=Y.filter(x=>8*(Y.at(-1)-x)<=r).length;assert(a<=1||b<=1,'center eighth');if(a<=1)Y.shift();else Y.pop();counts.centerPeels++}
 assert(n<=4*(K+1)+2+Math.ceil(Math.log(B)/Math.log(8/7)),'one-center annulus');counts.centerGroups++;
}
// Random trees with internal degree >=3, mixed real-spine and formal damage leaves.
// Check the colored record accounting (not physical cycle existence).
for(let t=0;t<10000;t++){
 let n=1+rand(30),I=Array.from({length:n},()=>[]);for(let v=1;v<n;v++){let u=rand(v);I[u].push(v);I[v].push(u)}
 let leaves=I.map(a=>Math.max(0,3-a.length)+rand(5)),P=leaves.map(k=>rand(k+1)),Z=leaves.map((k,i)=>k-P[i]),B=[],U=[];
 for(let i=0;i<n;i++){if(leaves[i]>=2)B.push(i);else if(leaves[i]===1)U.push(i)}
 let BP=B.filter(i=>P[i]>=2),Bbad=B.filter(i=>P[i]<2),U2=new Set(U.filter(i=>I[i].length===2&&P[i]===1)),q=0,runs=0,seen=new Set;
 for(let v of U2)if(!seen.has(v)){let stack=[v],count=0;seen.add(v);while(stack.length){let w=stack.pop();count++;for(let z of I[w])if(U2.has(z)&&!seen.has(z)){seen.add(z);stack.push(z)}}q+=Math.floor(count/3);runs++}
 let totalP=sum(P),totalZ=sum(Z),BPcontacts=sum(BP.map(i=>P[i]));
 assert(Bbad.length<=totalZ&&runs<=2*B.length+totalZ,'colored run bound');
 assert(totalP<=BPcontacts+5*BP.length+3*q+9*totalZ,'colored contact ledger');
 counts.coloredTrees++;counts.coloredP+=totalP;counts.coloredZ+=totalZ;
}
// Distinct-contact matching: repeated endpoints of many components counted once.
for(let t=0;t<7000;t++){
 let n=1+rand(80),m=1+rand(60),C=Array.from({length:n},()=>unique(Array.from({length:1+rand(Math.min(m,15))},()=>rand(m)))),used=new Set(),matches=[];
 C.forEach((a,i)=>{let j=a.find(x=>!used.has(x));if(j!==undefined){used.add(j);matches.push(i)}});
 let all=new Set(C.flat()),maxSize=Math.max(...C.map(x=>x.length));
 assert(all.size<=matches.length*maxSize,'maximal component-site matching');counts.matchings++;
}
// Exact average span-cut bound for bounded compartments.
for(let t=0;t<3000;t++){
 let d=40+rand(300),k=5+rand(30),b=1+rand(k),C=Array.from({length:1+rand(40)},()=>{let a=rand(d),e=a+rand(Math.min(b,d-a)+1);return unique([a,e,...Array.from({length:rand(8)},()=>a+rand(e-a+1))])});
 let losses=Array.from({length:k},(_,off)=>sum(C.filter(X=>Math.floor((X[0]-off)/k)!==Math.floor((X.at(-1)-off)/k)).map(X=>X.length)));
 assert(Math.min(...losses)*k<=sum(C.map(X=>(X.at(-1)-X[0])*X.length)),'shifted tiling average');counts.tilingRows++;
}
// Independently absorb bounded two-extreme tiles after disjoint unit reserve.
for(let t=0;t<10000;t++){
 let H=1+rand(12),n=1+rand(14),D=1+rand(20),d=[...Array(n)].map(()=>1+rand(8)),b=d.map(x=>x+rand(H+1));
 let lo=D+sum(d),hi=D+H+sum(b),S=new Set(Array.from({length:H+1},(_,i)=>D+i));
 for(let i=0;i<n;i++){let N=new Set;for(let q of S){N.add(q+d[i]);N.add(q+b[i])}S=N}
 assert(S.size===hi-lo+1&&Math.min(...S)===lo&&Math.max(...S)===hi,'bounded tile reserve');counts.reserveRows++;
 // Margin ledger after dropping exceptions (fallback unchanged spine).
 let z=d.map(()=>rand(3)),keep=d.map(()=>rand(3)!==0),excess=sum(d.map((x,i)=>keep[i]?b[i]-2*x:-x));
 let lower=sum(d.map((x,i)=>keep[i]?Math.min(b[i]-2*x,Math.floor(x/10)-5*z[i]):-x));
 assert(excess>=lower,'fallback gain ledger');counts.marginRows++;
}
console.log(JSON.stringify(counts,null,2));
