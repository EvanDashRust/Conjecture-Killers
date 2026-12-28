// Pass403 finite arithmetic controls for cross-section cycle menus.
function run(){
let seed=40301;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
const prev=x=>2**Math.floor(Math.log2(x-1));
function forbidden(L,U){let p=4;while(p<L)p*=2;return p<=U}
let rows=0,safe=0,rects=0,forcedRect=0,forcedBad=0,cheap=0,groups=0,peels=0,pairs=0,hit=0,bounds=0;
for(let t=0;t<3000;t++){
let n=3+rand(9),F=[0],U=[0],a=[],b=[];
for(let i=0;i<n;i++){let x=1+rand(80);a.push(x);b.push(rand(5)<3?2*x+1:x);if(i<n-1){let l=2+rand(60);F.push(F.at(-1)+l);U.push(U.at(-1)+l+rand(l+1))}}
if(t%3===0){F=[0];U=[0];for(let i=0;i<n;i++){a[i]=b[i]=1;if(i<n-1){let l=4*(1+rand(40));F.push(F.at(-1)+l);U.push(F.at(-1))}}}
let L=(i,j)=>a[i]+a[j]+F[j]-F[i],V=(i,j)=>b[i]+b[j]+U[j]-U[i],K=2;
for(let i=0;i<n-1;i++)K+=Math.max(0,2*(F[i+1]-F[i])-(U[i+1]-U[i]));
K+=2*Math.max(0,...a.map((v,i)=>2*v-b[i]));let valid=true;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(forbidden(L(i,j),V(i,j)))valid=false;
rows++;if(!valid)continue;safe++;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let l=k+1;l<n;l++){
let P=[prev(L(i,k)),prev(L(j,l)),prev(L(i,l)),prev(L(j,k))];
if(Math.min(...P)>K){ok(P[0]+P[1]===P[2]+P[3],"four powers");rects++}
}
let Q=Math.max(...a),H=2*K+2*Q+2,start=0,ends=[];
for(let j=1;j<n;j++)if(F[j]-F[start]>=H){ends.push(j);start=j}
ok(ends.length<=2,"two threshold complete bands");groups+=ends.length;
}
for(let t=0;t<1500;t++){
// A common-power synthetic safe bin; rail lengths scalar, closing offsets
// chosen so each pair is safe only for restricted coordinate patterns.
let Q=16+rand(400),w=Math.floor(Q/8),n=2+rand(10),F=[...new Set(range(1,n).map(()=>rand(w)))].sort((a,b)=>a-b);
let a=F.map(()=>Q+rand(10*Q)),b=a.map(x=>2*x+1);
let L=(i,j)=>a[i]+a[j]+F[j]-F[i],U=(i,j)=>b[i]+b[j]+F[j]-F[i],valid=true;
for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++)if(forbidden(L(i,j),U(i,j)))valid=false;
if(valid){let C=F.slice();while(C.length&&C.at(-1)-C[0]>8){let d=C.at(-1)-C[0],left=C.filter(x=>8*(x-C[0])<=d),right=C.filter(x=>8*(C.at(-1)-x)<=d);
ok(left.length===1||right.length===1,"four offset peel");if(left.length===1)C.shift();else C.pop();peels++}
ok(F.length<=10+Math.ceil(Math.log(Q+1)/Math.log(8/7)),"bin bound");cheap++}
}
// Explicit consistent four-power rectangle with expensive closers and unequal gaps.
for(let t=0;t<1000;t++){let scale=1+rand(10),P=2**(20+rand(8)),F=[0,100,110,210].map(x=>x*scale),a=[70,4,4,70].map(x=>P/2-x*scale);
let R=(i,j)=>a[i]+a[j]+F[j]-F[i],U=(i,j)=>2*(a[i]+a[j])+2+F[j]-F[i];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)ok(!forbidden(R(i,j),U(i,j))&&prev(R(i,j))===P,"consistent all pair cycles");
ok(prev(R(0,2))+prev(R(1,3))===prev(R(0,3))+prev(R(1,2)),"exact rectangle");forcedRect++;
let f=[0,1000+rand(100),2000+rand(100),3000+rand(100)];let q=1+rand(3),bad=false;
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(forbidden(2*q+f[j]-f[i],2*q+2*(f[j]-f[i])))bad=true;
ok(bad,"three large chunks cannot avoid");forcedBad++;
}
// Verify paired dyadic bins, actual candidate-index width, and discard count.
for(let t=0;t<1000;t++){
let eps=2**(-(3+rand(3))),m=2**Math.ceil(Math.log2(16/eps)),P=2**Math.ceil(Math.log2(8*m)),r=Math.ceil(.75*eps*m),d=P/m;
let j=r+rand(m-r),x=j*d+rand(d),y=(j+m-r)*d+rand(d),diff=y-x,h=Math.ceil(eps*P),Q=Math.floor(eps*P/4);
ok(diff>=(1-eps)*P&&diff<=(1-eps/2)*P,"paired window");
let a=1+rand(Math.max(1,Q)),b=1+rand(Math.max(1,Q));if((diff+a+b)%2)b=b===Q?b-1:b+1;
if(b>=1&&Q>=1){let baseline=diff+a+b;ok(baseline<=P&&baseline+2*h>=P&&((P-baseline)%2===0),"dyadic capture");hit++}
pairs++;
}
// Exact bound on logarithmic peeling, and example sufficient density thresholds.
for(let t=0;t<1000;t++){let S=100000000+rand(1000000000),n=1000000+rand(2000000),ell=1+Math.ceil(Math.log2(2*(S+1))),Q=Math.ceil(4096*(S/n+1)*ell);
if(n>=32768*ell&&S>=2*(n-1)){ok(Q<=S,"within rail scale");let high=(16*S/Q+1)*(10+Math.ceil(Math.log(Q+1)/Math.log(8/7)));ok(high<=n/8,"cheap fraction");bounds++}}
return {rows,safe,rects,forcedRect,forcedBad,groups,cheap,peels,pairs,hit,bounds,note:"Independent synthetic cycle-interval, power rectangle and endpoint-bin arithmetic; no unrestricted graph or Lean verification."}}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));