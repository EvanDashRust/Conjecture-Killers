// Pass 467 finite collar and price-ledger controls. Node, no packages.
function check(x,m){if(!x)throw Error(m)}
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function flood(g,mask){if(!mask)return 0;let seen=mask&-mask,front=seen;while(front){const u=31-Math.clz32(front&-front);front&=front-1;const a=g[u]&mask&~seen;seen|=a;front|=a}return seen}
function paths(g,s,t,skip=0){const out=[];function walk(v,seen,d){if(v===t){out.push([d,seen]);return}for(let a=g[v]&~(seen|skip);a;a&=a-1){const z=a&-a;walk(31-Math.clz32(z),seen|z,d+1)}}walk(s,1<<s,0);return out}
function twoConn(g){const full=(1<<g.length)-1;for(let i=0;i<g.length;i++){const x=full^(1<<i);if(flood(g,x)!==x)return false}return true}
let graphs=0,eligible=0,equality=0,offsetZero=0,offsetNear=0,completedRigid=0,completedRigidZero=0,completedRigidNear=0;
for(let n=4;n<=7;n++){
 const ed=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)ed.push([u,v]);
 for(let m=0;m<1<<ed.length;m++){
  graphs++;if(pop(m)<n)continue;const g=Array(n).fill(0);
  for(let i=0;i<ed.length;i++)if(m>>i&1){const [u,v]=ed[i];g[u]|=1<<v;g[v]|=1<<u}
  if(pop(g[0])<2||pop(g[1])<2||pop(g[2])!==2||pop(g[3])!==2||g.slice(4).some(x=>pop(x)<3))continue;
  let good=true;for(let i=0;i<n&&good;i++)for(let j=i+1;j<n;j++)if(pop(g[i]&g[j])>=2){good=false;break}
  if(!good||!twoConn(g))continue;eligible++;
  const rr=paths(g,0,1).map(x=>x[0]),d=Math.min(...rr),p=Math.max(...rr);if(p!==2*d-2)continue;equality++;
  const R=new Set(rr.map(x=>x+2)),U=new Set();
  for(const ab of [[0,1],[1,0]])for(const x of paths(g,2,ab[0]))for(const y of paths(g,3,ab[1]))if((x[1]&y[1])===0)U.add(x[0]+y[0]+2);
  check(U.size>0,"two-mark linkage absent");
  const C=[...R].map(r=>[...U][0]-r).filter(z=>[...U].every(u=>R.has(u-z)));
  if(C.includes(0))offsetZero++;if(C.some(z=>Math.abs(z)<=3))offsetNear++;
  if(!(g[0]&2)&&!(g[2]&8)){
   const h=g.slice();h[0]|=2;h[1]|=1;h[2]|=8;h[3]|=4;let rigid=true;
   for(let a=0;a<n&&rigid;a++)for(let b=a+1;b<n;b++){const mask=((1<<n)-1)^(1<<a)^(1<<b);if(flood(h,mask)!==mask){rigid=false;break}}
   if(rigid){completedRigid++;if(C.includes(0))completedRigidZero++;if(C.some(z=>Math.abs(z)<=3))completedRigidNear++}
  }
 }
}
let bandChecks=0,shiftChecks=0,clockChecks=0,arityCases=0,dyadicFreeCases=0,seed=53491;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function isp(x){return x>=4&&(x&(x-1))===0}
for(let l=1;l<=100;l++)for(let q=1;q<=3;q++)for(let D=2;D<=1024;D*=2){
 const lo=D-l+1,hi=2*D-2*l-q-1,next=2*D-l+1;
 check(next-hi===l+q+2,"band gap");
 if(lo>=1&&hi>=lo)for(const r of [lo,hi]){
  for(let x=l+r;x<=2*l+q+r;x++)check(!isp(x),"forbidden band");
  bandChecks++;
 }
}
for(let a=8;a<=10000;a++)for(let z=-3;z<=3;z++){
 let has=false;for(let p=4;p<=32768;p*=2)if(a<=p+z&&p+z<=2*a+1)has=true;
 check(has,"shifted power in V interval");shiftChecks++;
}
for(let T=1;T<=24;T++){
 let D=1;while(D<32*T*T)D*=2;
 for(let j=0;j<8;j++){
  const F=[0],c=[],e=[],delta=[];while(F.at(-1)<2*(D-4*T)+T){const u=1+rnd(T);c.push(1+rnd(T));e.push(rnd(u+1));delta.push(1+rnd(2));F.push(F.at(-1)+u)}
  const starts=[0,D-4*T,2*(D-4*T)].map(x=>F.findIndex(y=>y>=x));
  let pair=null;for(let i=0;i<3;i++)for(let h=i+1;h<3;h++){const x=starts[i],y=starts[h];if((F[x]+e[x]+c[x])%2===(F[y]+e[y]+c[y])%2)pair=[i,h,x,y]}
  check(pair,"parity pair");const [i,h,x,y]=pair,target=(h-i===1?D:2*D),base=c[x]+c[y]+F[y]+e[y]-F[x]-e[x];let ones=0,twos=0;for(let k=x+1;k<y;k++)(delta[k]===1?ones++:twos++);
  check(base<=target&&(target-base)%2===0&&target-base<=2*(twos+Math.floor(ones/2)),"chain clock fails");clockChecks++;
 }
}
function sumset(X,Y){return [...new Set(X.flatMap(x=>Y.map(y=>x+y)))].sort((a,b)=>a-b)}
for(let z=0;z<20000;z++){
 const k=1+rnd(7),j=3+rnd(17),w=rnd(j+1);let A=[],S=[w],G=0,seedWidth=[];
 for(let i=0;i<k;i++){const a=2+rnd(12),x=Array.from({length:a+1},(_,j)=>a+j);x.push(2*a+1+rnd(20));x.sort((a,b)=>a-b);A.push(x);S=sumset(S,x);seedWidth.push(a);for(let j=1;j<x.length;j++)G=Math.max(G,x[j]-x[j-1])}
 arityCases++;if(S.some(isp))continue;dyadicFreeCases++;
 const r=Math.max(0,Math.ceil((G-1)/2));check(k<=j-3+r,"arity bound");
 const q=k-w+2;if(q>=1){check(q<=k,"q too large");const sum=seedWidth.slice().sort((a,b)=>b-a).slice(0,q).reduce((a,b)=>a+b,0);check(sum<=G-2,"largest width cap")}
}
console.log(JSON.stringify({labelledSmallGraphs:graphs,eligible,equality,offsetZero,offsetNear,completedRigid,completedRigidZero,completedRigidNear,bandChecks,shiftChecks,clockChecks,arityCases,dyadicFreeCases},null,2));
