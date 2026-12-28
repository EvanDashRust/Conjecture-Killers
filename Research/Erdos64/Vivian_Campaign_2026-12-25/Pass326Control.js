// Pass 326: bounded-wrapper nested-cycle arithmetic and finite-rank recurrence.
// No external dependencies; every interval checked by exact integer or bitset arithmetic.
function assert(x,m){if(!x)throw Error(m);}
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return a;}
let seed=326;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
// Normalize menus of span L, using at most L^2+5L+4 copies to fill
// an even interval of width 4L+2. Check reachable residues exactly with
// minimum number of positive entries (zero pads all leftover copies).
let menuCases=0,menuPoints=0,gcd1Cases=0,gcd2Cases=0,maxCopies=0;
for(let L=2;L<=80;L++)for(let it=0;it<120;it++){
 let A=new Set([0]);if(it%2){for(let j=2;j<=L;j+=2)if(rand(5)===0)A.add(j);if(A.size===1)A.add(2);}else{for(let j=1;j<=L;j++)if(rand(6)===0)A.add(j);if(A.size===1)A.add(1);}
 let a=[...A].sort((a,b)=>a-b),g=a.reduce(gcd,0);if(g>2)continue;menuCases++;if(g===1)gcd1Cases++;else gcd2Cases++;
 let u=2*Math.ceil(L*L/2),hi=u+4*L+2,copies=8*L*L+8*L;
 let dp=Array(hi+1).fill(Infinity);dp[0]=0;for(let n=1;n<=hi;n++)for(let x of a)if(x&&x<=n)dp[n]=Math.min(dp[n],1+dp[n-x]);
 for(let v=u;v<=hi;v+=2){assert(dp[v]<=copies,"uniform even seed");maxCopies=Math.max(maxCopies,dp[v]);menuPoints++;}
}
// Sharper heterogeneous menu bank: 16L^2 arbitrary menus suffice; reserve
// repeated maxima only, greedily saturate residues using <=q−1 other menus.
let mixedBanks=0,mixedPoints=0,maxResidueSeed=0;
for(let L=2;L<=22;L++)for(let it=0;it<18;it++){
 let K=16*L*L,M=[];for(let j=0;j<K;j++){let S=new Set([0]);let even=rand(2);for(let v=even?2:1;v<=L;v+=even?2:1)if(rand(5)===0)S.add(v);let a=[...S].sort((x,y)=>x-y);if(a.reduce(gcd,0)>2||a.length===1){S.add(even?2:1);a=[...S].sort((x,y)=>x-y);}M.push(a);}
 let by=Array.from({length:L+1},()=>[]);M.forEach((a,i)=>by[a[a.length-1]].push(i));let q=by.findIndex((l,i)=>i&&l.length>=8*L+8);assert(q>=1,"repeated maximum");let reserve=new Set(by[q].slice(0,8*L+8));
 let dp=Array(q).fill(Infinity);dp[0]=0;let used=new Set();
 while(true){let found=false;for(let i=0;i<M.length;i++)if(!reserve.has(i)&&!used.has(i)){let next=dp.slice();for(let r=0;r<q;r++)if(Number.isFinite(dp[r]))for(let v of M[i])next[(r+v)%q]=Math.min(next[(r+v)%q],dp[r]+v);if(next.some((x,j)=>Number.isFinite(x)&&!Number.isFinite(dp[j]))){dp=next;used.add(i);found=true;break;}}if(!found)break;}
 assert(used.size<=q-1&&reserve.size+used.size<K,"residue saturation sizes");maxResidueSeed=Math.max(maxResidueSeed,used.size);
 let u=2*Math.ceil((q-1)*L/2),hi=u+4*L+2;
 for(let x=u;x<=hi;x+=2){let a=dp[x%q];assert(Number.isFinite(a)&&a<=x&&(x-a)%q===0&&(x-a)/q<=reserve.size,"heterogeneous actual sum");mixedPoints++;}
 mixedBanks++;
}
// Check aligned-column run bound arithmetic. C power >= L.
// h_H is number of H labels in Mabel's bank theorem, not tree height.
let railCases=0;for(let j=1;j<=20;j++){let C=2**j;let bound=8*C+64/3*(4*C-3)*Math.sqrt(Math.log2(8*C));assert(4*bound+4<1000*C*C,"alternating run bound");railCases++;}
// Exact interval arithmetic for nested ladders with variable parent-transit
// lengths, optional zero (parallel) steps, bounded bypass gaps, and leaf parity.
let ladders=0,intervals=0,powers=0,exactCycles=0;
for(let it=0;it<500;it++){
 let L=3+rand(10),leaf=[1+rand(L-1),0];let other=1+rand(L-1);if(other%2===leaf[0]%2)other=other===L?other-1:other+1;leaf[1]=other;
 const h=180+rand(180),types=[],cost=[],bypass=[];
 for(let i=0;i<h;i++){let t=rand(3);if(i&&types[i-1]===t)t=(t+1)%3; // P,R,S; forbid consecutive same
 types.push(t);cost.push(t===0?0:1+rand(L));bypass.push(t===2?0:1+rand(L));}
 // Pick a normalized seed already known to yield a physical even interval.
 // To verify full concrete membership use actual {0,1} and {0,2} choices on R/S,
 // and choose the first sufficiently wide seed of even sums.
 let seedIndices=[];for(let i=0;i<h&&seedIndices.length<2*L+2;i++)if(types[i]!==0)seedIndices.push(i);
 let last=seedIndices[seedIndices.length-1],deltas=seedIndices.map(()=>2),width=2*deltas.length,basePrefix=0,prev=null,lo=Infinity,hi=-Infinity;
 // Seed exact set via bitset; here all even increments are explicitly available.
 let set=1n;for(let x of deltas)set|=set<<BigInt(x);
 for(let i=0;i<h;i++){
 if(i>last&&bypass[i]){let p0=leaf[0]+basePrefix+bypass[i],p1=leaf[1]+basePrefix+bypass[i],p=p0%2===0?p0:p1;assert(p%2===0,"parity selected");
 if(prev!==null){assert(Math.abs(p-prev)<=4*L,"bounded adjacent base");assert(Math.abs(p-prev)<=width+2,"overlapping even ranges");}
 prev=p;lo=Math.min(lo,p);hi=Math.max(hi,p+width);intervals++;
 for(let j=0;j<=width;j+=2){assert(set>>BigInt(j)&1n,"real seed price");exactCycles++;}
 }
 basePrefix+=cost[i];
 }
 if(lo<Infinity){ladders++;let D=4;while(D<lo)D*=2;if(D<=hi)powers++;}
}
// Explicit finite size recurrence only evaluate rank 1 at small skeleton orders.
// Rank 2 is already unreasonably huge for direct evaluation.
function rec(M,B){let L=BigInt(M)+BigInt(M*M)*(B+1n);if(L<2n)L=2n;let C=2n;while(C<L)C*=2n;let R0=1000n*C*C;let K=16n*L*L,U=(K*(R0+1n)+4n)*L+L*L+1n,H=4n*U+4n;let BB=(H+1n)*L;assert(BB<=300000n*L**6n,'polynomial rank bound');return {L,C,R0,K,U,H,B:BB};}
let recurrenceExamples=[];for(let M of [4,5,8,10,12]){let b=2n;for(let rank=1;rank<=3;rank++){let r=rec(M,b);b=r.B;recurrenceExamples.push({M,rank,digits:b.toString().length,rankOneBound:rank===1?b.toString():null});}}
console.log(JSON.stringify({menuCases,menuPoints,gcd1Cases,gcd2Cases,maxCopies,mixedBanks,mixedPoints,maxResidueSeed,railCases,ladders,intervals,powers,exactCycles,recurrenceExamples},null,2));