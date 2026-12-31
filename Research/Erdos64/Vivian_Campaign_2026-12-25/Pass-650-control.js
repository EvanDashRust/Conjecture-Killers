// Pass 650: finite controls for nested ladder blocks and interval localization.
// Node 18+; no external dependencies.
function assert(x){if(!x)throw new Error("assertion failed")}
function block(k,ell){
 let A=Array.from({length:2*k},()=>[]);
 function edge(a,b,w){A[a].push([b,w]);A[b].push([a,w])}
 for(let i=0;i<2*k-1;i++)edge(i,i+1,1);
 for(let i=0;i<k;i++)edge(i,2*k-1-i,ell);
 return A;
}
function dfs(A,v,goal,seen,price){
 if(v===goal)return price;
 let best=-Infinity;
 for(const [u,w] of A[v])if(!(seen>>u&1))
  best=Math.max(best,dfs(A,u,goal,seen|(1<<u),price+w));
 return best;
}
let nested=[];
for(let k=2;k<=9;k++){
 const ell=2*k*k,A=block(k,ell);
 let through=dfs(A,0,2*k-1,1,0);
 assert(through===ell+2*(k-1));
 let path=0;
 for(let i=0;i<2*k;i++)for(let j=0;j<2*k;j++)if(i!==j)
  path=Math.max(path,dfs(A,i,j,1<<i,0));
 assert(path===k*ell+k-1);
 nested.push([k,ell,through,path]);
}
let seed=650;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let cases=0, kept=0;
for(let k=0;k<1200;k++){
 const n=4+rnd(100),d=n-1,perm=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){let j=rnd(i+1);[perm[i],perm[j]]=[perm[j],perm[i]]}
 const r=1+rnd(Math.floor(n/2)),I=[];
 for(let j=0;j<r;j++){let [a,b]=perm.slice(2*j,2*j+2).sort((x,y)=>x-y);I.push([a,b])}
 let D=0,mass=0;
 for(let x=0;x<=d;x++)D=Math.max(D,I.filter(([a,b])=>a<=x&&x<=b).length);
 for(const [a,b] of I)mass+=b-a;
 assert(mass<=D*d);
 let B=Math.max(1,Math.ceil(4*D*d/r)),best=new Map(),bestN=-1;
 for(let shift=0;shift<B;shift++){
  let counts=new Map(),total=0;
  for(const [a,b] of I){let x=Math.floor((a+shift)/B),y=Math.floor((b+shift)/B);
   if(x===y){counts.set(x,(counts.get(x)||0)+1);total++}}
  if(total>bestN){bestN=total;best=counts}
 }
 assert(4*bestN>=3*r);
 const q=Math.floor(d/B)+2,rich=[...best.values()].filter(x=>4*q*x>=r),richN=rich.reduce((a,b)=>a+b,0);
 assert(2*richN>=r);assert(rich.every(x=>2*x<=B+1));
 assert(2*rich.length*Math.ceil(B/2)>=r);
 cases++;kept+=bestN;
}
// Variable-quota path trimming: every route starts in an assigned group,
// stops at its first target, and has globally unique physical sites.
// Labels record original source path memberships, not flow source allocations.
let records=0,links=0,accesses=0;
for(let run=0;run<500;run++){
 let used=new Set(),newid=0;
 for(let j=0;j<12;j++){
  let own=rnd(5),len=2+rnd(14);
  let path=Array.from({length:len},(_,i)=>({id:newid++,label:i===0?own:rnd(8)-2,target:i===len-1}));
  let end=path.findIndex((v,i)=>i>0&&(v.target||(v.label>=0&&v.label!==own)));
  let start=0;for(let i=1;i<end;i++)if(path[i].label===own)start=i;
  let segment=path.slice(start,end+1);
  assert(segment[0].label===own);
  assert(segment.slice(1,-1).every(v=>v.label<0&&!v.target));
  if(segment.at(-1).label>=0&&segment.at(-1).label!==own)links++;
  else{assert(segment.at(-1).target);accesses++}
  for(const v of segment){assert(!used.has(v.id));used.add(v.id)}records++;
 }
}
console.log(JSON.stringify({nested,intervalCases:cases,earsRetained:kept,trimRecords:records,links,accesses}));
