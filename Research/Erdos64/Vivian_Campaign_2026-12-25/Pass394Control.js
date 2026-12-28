// Pass 394: base-connected arms, four-power cancellation, sparse access
// propagation and corrected child-count ledger. Synthetic controls only.
'use strict';
function assert(x,m){if(!x)throw Error(m)}
let seed=0x394aa15;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function sum(a){return a.reduce((s,x)=>s+x,0)}
function powBelow(x){let p=1;while(2*p<x)p*=2;return p}
function countBound(H,L,A,d,split=false){let b=Math.floor(H/8),ell=Math.ceil(Math.log(H)/Math.log(8/7));return (Math.floor(d/b)+(split?2:1))*(4*(L+A+1)+2+ell)}
function testArmGroup(X,l,u,C,H,L,A){
 let n=X.length,ds=Array.from({length:n},()=>Array(n).fill(0)),rho=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   let g=Math.abs(X[j]-X[i]),c=C[i][j],lower=l[i]+l[j]+g+c,upper=u[i]+u[j]+g+c;
   if(l[i]+l[j]+g<H||upper>=2*powBelow(lower))return null;
   let D=powBelow(lower),r=D-l[i]-l[j];ds[i][j]=ds[j][i]=D;rho[i][j]=rho[j][i]=r;
   assert(2*r>=g+c-2*A+1&&r<=g+c-1,'offset ledger');
 }
 return {ds,rho};
}
const counts={armGroups:0,armPairs:0,quartets:0,peelRows:0,peelDeletes:0,wideCountingRows:0,signedClusterRows:0,variedClusterRows:0,adaptiveRows:0,propagationRows:0,ledgerRows:0,partialAbsorption:0};
function verifyBin(X,ds,rho,H,L,A,b){
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)for(let k=j+1;k<X.length;k++)for(let m=k+1;m<X.length;m++){
   assert(ds[i][j]+ds[k][m]===ds[i][k]+ds[j][m],'four-power cancellation');
   assert(rho[i][j]+rho[k][m]===rho[i][k]+rho[j][m],'offset cancellation');
   counts.quartets++;
 }
 let Y=X.slice(),del=0;
 while(Y.length>1&&Y.at(-1)-Y[0]>4*(L+A+1)){
   let r=Y.at(-1)-Y[0],left=Y.filter(x=>8*(x-Y[0])<=r).length,right=Y.filter(x=>8*(Y.at(-1)-x)<=r).length;
   assert(left<=1||right<=1,'forbidden extreme eighth');
   if(left<=1)Y.shift();else Y.pop();
   assert(Y.at(-1)-Y[0]<=7*r/8,'diameter shrink');del++;
 }
 assert(X.length<=4*(L+A+1)+2+Math.ceil(Math.log(H)/Math.log(8/7)),'bin count');
 counts.peelRows++;counts.peelDeletes+=del;
}
for(let r=0;r<14000;r++){
 let H=128*(1+rand(16)),b=Math.floor(H/8),L=rand(Math.max(1,Math.floor(H/64))),A=rand(Math.max(1,Math.floor(H/64))),n=2+rand(8);
 let X=[...new Set(Array.from({length:n},()=>rand(b)))].sort((a,b)=>a-b);n=X.length;if(n<2)continue;
 let P=1;while(P<H)P*=2;
 let l=Array.from({length:n},()=>Math.max(1,P/2+rand(2*b+1)-b));
 let u=l.map(a=>Math.max(a,2*a-A+rand(4)));
 let C=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)C[i][j]=C[j][i]=rand(L+1);
 let q=testArmGroup(X,l,u,C,H,L,A);if(!q)continue;
 counts.armGroups++;counts.armPairs+=n*(n-1)/2;verifyBin(X,q.ds,q.rho,H,L,A,b);
}
// Genuine arithmetic clustered configurations: lower arm aggregate is one power,
// positive signed allowance A pays the entire short cluster. This shows why A
// enters rather than claiming a uniform contact count independent of signed cost.
for(let P of [256,512,1024,2048,4096])for(let A=2;A<=Math.min(26,P/32);A++){
 let X=Array.from({length:2*A-1},(_,i)=>i),n=X.length,H=P,b=P/8,L=0;
 let l=Array(n).fill(P/2),u=l.map(a=>2*a-A),C=Array.from({length:n},()=>Array(n).fill(0)),q=testArmGroup(X,l,u,C,H,L,A);
 assert(q,'cluster price fixture');verifyBin(X,q.ds,q.rho,H,L,A,b);counts.signedClusterRows++;
}
// Varied positive arm/base prices in dense clusters, all pair tests exact.
for(let r=0;r<600;r++){
 const P=512*(1<<rand(4)),A=16+rand(20),L=1+rand(Math.floor(A/8)),H=P,b=P/8;
 const X=Array.from({length:4+rand(Math.floor(A/2)-3)},(_,i)=>i),n=X.length;
 let l=X.map(()=>P/2+rand(Math.floor(A/8)+1)),u=l.map(a=>2*a-A+rand(Math.floor(A/8)+1)),C=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)C[i][j]=C[j][i]=1+rand(L);
 let q=testArmGroup(X,l,u,C,H,L,A);assert(q,'varied cluster fixture');verifyBin(X,q.ds,q.rho,H,L,A,b);counts.variedClusterRows++;
}
// Multibin count using arbitrary translated valid small-cluster cells.
// No claim that independently manufactured bins form a physical full family.
for(let r=0;r<1000;r++){
 let H=256*(1+rand(100)),b=Math.floor(H/8),d=1+rand(6*H),L=rand(Math.floor(H/64)+1),A=1+rand(Math.floor(H/64)+1);
 let n=0;for(let start=0;start<=d;start+=b)n+=Math.min(d-start+1,2*A-1);
 assert(n<=countBound(H,L,A,d),'multibin bound');counts.wideCountingRows++;
}
// Adaptive threshold and finite outward descent arithmetic with rational epsilon.
for(let r=0;r<1600;r++){
 let q=2n+BigInt(rand(8)),den=2n+BigInt(rand(20)),H=10n**BigInt(70+rand(50)),L0=1n+BigInt(rand(10000));
 // a=1/(16000 q den), use much more than the required reciprocal a^q.
 let invA=16000n*q*den,C=32000n*q*den*(invA**q),ell=BigInt(Math.ceil(Math.log(Number(H))/Math.log(8/7)));
 let K=[],D=[],base=[L0];for(let i=0;i<3;i++){D[i]=C*(base[i]+ell+q+20n);K[i]=(q+1n)*D[i];if(i<2)base[i+1]=(i===0?20n:200n)*K[i]}
 if(10n**6n*K[2]>=3n*H)continue;
 counts.adaptiveRows++;
 for(let i=0;i<3;i++){
  let d=D[i]+1n;
  for(let j=0n;j<=q;j++){
   let m=d<H?d:H,A=m/(2000n*den);
   assert(base[i]+ell+q+20n<=m/(2000n*den),'scale separation');
   assert(q*4n<=A&&A>=2n,'arm cost budget');
   let lower=A/(4n*q)+1n;
   assert(lower*invA>=m,'outward distance propagation');
   counts.propagationRows++;d=lower;
  }
 }
}
// Aggregate child-count ledger: count only non-overshooting refinements.
// Branch costs S+k(W+1), unary S+W; first/last are paid by T separately.
for(let r=0;r<15000;r++){
 let M=3n+BigInt(rand(100)),W=2n+BigInt(rand(300)),S=M*M+1n,T=M*M*W,G=M*W,J=G>S?G:S;
 let K=2n,steps=0n,children=0n,cost=0n,branches=0n,unary=0n;
 let limit=BigInt(1+rand(150));
 while(K<2n*J&&steps<limit){let k=1n+BigInt(rand(6)),gain=k===1n?1n:k-1n;if(K+gain>=2n*J)break;
 K+=gain;steps++;
 if(k===1n){unary++;cost+=S+W}else{branches++;children+=k;cost+=S+k*(W+1n)}
 }
 assert(steps<2n*J&&children+unary<=4n*J,'aggregate count');
 assert(cost<=8n*J*(S+W),'aggregate cost');
 let D=128n*S*T+S+3n*T+cost;
 assert(D<=132n*S*T+8n*J*(S+W),'aggregate D');
 assert(3n*D+4n+2n*J*S<=512n*(S*T+J*(S+W)),'price ledger');
 counts.ledgerRows++;
}
// Partial absorption ledger on independent actual numerical center menus.
for(let r=0;r<2400;r++){
 let w=1+rand(12),n=1+rand(5),A=1+rand(24),E=2,centers=[];
 for(let i=0;i<n;i++){let d=1+rand(10),M=[d];for(let j=0,k=1+rand(5);j<k;j++)M.push(M.at(-1)+1+rand(20));centers.push({M,d,b:M.at(-1),g:Math.max(...M.slice(1).map((x,j)=>x-M[j]))})}
 // use actual outside [A,A+w], irrespective of whether it has positive excess
 let v=w,paid=[],pending=centers.slice();while(pending.some(c=>c.g<=v+1)){let i=pending.findIndex(c=>c.g<=v+1),c=pending.splice(i,1)[0];paid.push(c);v+=c.b-c.d;}
 let S=new Set(Array.from({length:w+1},(_,i)=>A+i));for(let c of paid){let Q=new Set;for(let x of S)for(let y of c.M)Q.add(x+y);S=Q}
 let d0=A+sum(paid.map(c=>c.d)),b0=A+w+sum(paid.map(c=>c.b));assert(S.size===b0-d0+1,'greedy absorbed whole interval');
 assert(pending.every(c=>c.g>v+1),'all residual gaps exceed width');counts.partialAbsorption++;
}
console.log(JSON.stringify(counts,null,2));
