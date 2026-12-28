/* Pass337: exact signed T-join gate and serial replacement controls. */
"use strict";
const assert=(p,m)=>{if(!p)throw Error(m||"assertion failed")};
const unique=a=>[...new Set(a)].sort((a,b)=>a-b);
const add=(a,b,c=0)=>unique(a.flatMap(x=>b.map(y=>x+y+c)));
const subset=(a,b)=>a.every(x=>b.includes(x));
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
let seed=3370630;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function tjoin(n,E,T,skip=-1){
  let D=Array.from({length:n},()=>Array(n).fill(Infinity)),P=Array.from({length:n},()=>Array(n).fill(0n));
  for(let i=0;i<n;i++)D[i][i]=0;
  E.forEach((e,j)=>{if(j===skip)return;let w=Math.abs(e.s);if(w<D[e.x][e.y]){D[e.x][e.y]=D[e.y][e.x]=w;P[e.x][e.y]=P[e.y][e.x]=1n<<BigInt(j)}});
  for(let k=0;k<n;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(D[i][k]+D[k][j]<D[i][j]){D[i][j]=D[i][k]+D[k][j];P[i][j]=P[i][k]^P[k][j]}
  let V=Array.from({length:n},(_,i)=>i).filter(i=>T>>i&1),memo=new Map([[0,{cost:0,bits:0n}]]);
  assert(V.length%2===0);
  function rec(mask){
    if(memo.has(mask))return memo.get(mask);let i=0;while(!(mask>>i&1))i++;let ans={cost:Infinity,bits:0n};
    for(let j=i+1;j<V.length;j++)if(mask>>j&1){let r=rec(mask^(1<<i)^(1<<j)),cost=r.cost+D[V[i]][V[j]];
      if(cost<ans.cost)ans={cost,bits:r.bits^P[V[i]][V[j]]}}
    memo.set(mask,ans);return ans
  }
  let ans=rec((1<<V.length)-1);
  if(Number.isFinite(ans.cost)){let actual=0,odd=0;E.forEach((e,i)=>{if(ans.bits>>BigInt(i)&1n){actual+=Math.abs(e.s);odd^=(1<<e.x)|(1<<e.y);assert(i!==skip)}});assert(odd===T&&actual===ans.cost,"T-join reconstruction")}
  return ans;
}
function cycles(n,E){
 let adj=Array.from({length:n},()=>[]);E.forEach((e,i)=>{adj[e.x].push([e.y,i]);adj[e.y].push([e.x,i])});
 let out=new Map();for(let a=0;a<n;a++){function dfs(x,V,M,s){for(let [y,i] of adj[x]){let b=1n<<BigInt(i);if(M&b)continue;if(y===a){if(M){let q=M|b;out.set(q,s+E[i].s)}}else if(y>a&&!(V>>y&1))dfs(y,V|1<<y,M|b,s+E[i].s)}}dfs(a,1<<a,0n,0)}
 return [...out.entries()].map(([bits,s])=>({bits,s}))
}
function gate(n,E){
 let F=0n,T=0,cost=0,ids=[];
 E.forEach((e,i)=>{assert(e.s!==0);if(e.s>0){F|=1n<<BigInt(i);T^=(1<<e.x)|(1<<e.y);cost+=e.s;ids.push(i)}});
 let a=tjoin(n,E,T),tests=1,alt=null;
 assert(a.cost<=cost);
 if(a.cost<cost||a.bits!==F)alt=a;
 else for(let e of ids){let b=tjoin(n,E,T,e);tests++;if(b.cost<=cost){alt=b;break}}
 if(!alt)return {pass:true,tests};
 let diff=F^alt.bits;assert(diff!==0n);
 let witness=cycles(n,E).find(c=>(c.bits&diff)===c.bits&&c.s>=0);
 assert(witness,"symmetric difference has violating cycle");
 return {pass:false,tests,witness}
}

function perturbedGate(n,E){
 let F=0n,T=0,f=0;
 E.forEach((e,i)=>{if(e.s>0){F|=1n<<BigInt(i);T^=(1<<e.x)|(1<<e.y);f++}});
 let K=f+1,EE=E.map(e=>({...e,s:K*e.s+(e.s>0?1:0)})),cost=EE.filter(e=>e.s>0).reduce((a,e)=>a+e.s,0);
 let Q=tjoin(n,EE,T);
 assert(Q.cost<=cost);
 if(Q.cost===cost){assert(Q.bits===F,"perturbation eliminates equality");return true}
 assert(cycles(n,E).some(c=>(c.bits&(Q.bits^F))===c.bits&&c.s>=0),"original violating cycle");
 return false;
}

let ng=0,pass=0,fail=0,joinCalls=0,partial=0,zeroTie=0,strict=0;
for(let i=0;i<3200;i++){
 let n=3+rnd(8),E=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(rnd(100)<(i%2?28:50))E.push({x,y,s:rnd(100)<(i%3?30:12)?1+rnd(4):-1});
 let C=cycles(n,E),r=gate(n,E),direct=!C.some(c=>c.s>=0);assert(r.pass===direct&&perturbedGate(n,E)===direct,"cycle gate equivalence");ng++;joinCalls+=r.tests;
 if(r.pass)pass++;else{fail++;if(r.witness.s===0)zeroTie++;else strict++;
  let larger=E.map(e=>e.s<0&&rnd(4)===0?{...e,s:1+rnd(4)}:e);assert(!gate(n,larger).pass,"partial monotone pruning");partial++
 }
}
function excess(L){let lo=L[0],e=-Infinity;for(let i=0;i<L.length;i++){if(i&&L[i]!==L[i-1]+1)lo=L[i];e=Math.max(e,L[i]-2*lo)}return e}
function good(L,num=1,den=8){let Y=L.map(x=>x+2);return den*excess(Y)>=num*Y.at(-1)}
function bruteChain(C,L,budget){
 let b=L.at(-1),best=null,calls=0;
 function dfs(A,n,trace){calls++;if(n>budget||n>=(best?.n??Infinity)||A.at(-1)>b)return;
  if(subset(A,L)){best={A,n,trace};return}
  for(let i=0;i<C.length;i++)for(let c=0;c<=1;c++){let B=add(A,C[i].L,c),nn=n+C[i].n-1+c;if(nn<=budget&&B.at(-1)<=b)dfs(B,nn,[...trace,[i,c]])}
 }
 C.forEach((x,i)=>dfs(x.L,x.n,[[i,null]]));return {best,calls}
}
function fastChain(C,L,budget){
 let b=L.at(-1),best=null,records=[],buckets=Array.from({length:b+1},()=>[]),dominance=0,noShift=0,visited=0;
 function insert(A,n,trace){if(n>budget||n>=(best?.n??Infinity)||A.at(-1)>b)return;
  if(records.some(r=>!r.dead&&r.n<=n&&subset(r.A,A))){dominance++;return}
  for(let r of records)if(!r.dead&&n<=r.n&&subset(A,r.A))r.dead=true;
  let r={A,n,trace,dead:false};records.push(r);buckets[A.at(-1)].push(r)
 }
 C.forEach((x,i)=>insert(x.L,x.n,[[i,null]]));
 for(let p=1;p<=b;p++)for(let r of buckets[p]){
  if(r.dead||r.n>=(best?.n??Infinity))continue;visited++;
  if(subset(r.A,L)){best={A:r.A,n:r.n,trace:r.trace};continue}
  // An extension contains some strictly positive translate of this exact partial menu.
  let can=false;for(let c=1;c<=b-p;c++)if(subset(r.A.map(x=>x+c),L)){can=true;break}
  if(!can){noShift++;continue}
  for(let i=0;i<C.length;i++)for(let c=0;c<=1;c++)insert(add(r.A,C[i].L,c),r.n+C[i].n-1+c,[...r.trace,[i,c]])
 }
 return {best,visited,dominance,noShift}
}
let chainCount=0,chainYes=0,bruteNodes=0,fastNodes=0,dominance=0,shift=0;
for(let i=0;i<450;i++){
 let C=[];for(let j=0;j<1+rnd(4);j++){let d=1+rnd(3),end=2*d+4+rnd(5),L=Array.from({length:end-d+1},(_,k)=>d+k).filter((x,k)=>k===0||k===end-d||rnd(100)<85);if(!good(L))L=Array.from({length:end-d+1},(_,k)=>d+k);assert(good(L));C.push({L,n:end+1+rnd(6)})}
 let L=C[rnd(C.length)].L.slice();if(i%3===0)L=add(L,C[rnd(C.length)].L,rnd(2));else if(i%3===1){L=unique(Array.from({length:15},()=>1+rnd(24)))}else L=L.filter(x=>rnd(100)<70);
 if(!L.length)L=[1];if(i%2===0)L=unique(L.concat(1+rnd(26),1+rnd(26)));let budget=10+rnd(25);
 let r=bruteChain(C,L,budget),s=fastChain(C,L,budget);
 assert((r.best?.n??null)===(s.best?.n??null),"dominance chain optimum");
 if(s.best){assert(subset(s.best.A,L)&&s.best.n<=budget);chainYes++}
 chainCount++;bruteNodes+=r.calls;fastNodes+=s.visited;dominance+=s.dominance;shift+=s.noShift
}
const A=[2,3,4,5,6,7,8],target=[...Array.from({length:13},(_,i)=>5+i),100];
assert(good(A)&&!good(target)&&!subset(A,target));const ex=fastChain([{L:A,n:12}],target,30);assert(ex.best&&ex.best.n===24&&subset(ex.best.A,target));

function threeConnected(n,E){
 function con(skip){let st=0;while(skip>>st&1)st++;let seen=1<<st,todo=[st];while(todo.length){let x=todo.pop();for(let e of E){let y=e.x===x?e.y:e.y===x?e.x:-1;if(y>=0&&!(skip>>y&1)&&!(seen>>y&1)){seen|=1<<y;todo.push(y)}}}return pop(seen)===n-pop(skip)}
 if(!con(0))return false;for(let i=0;i<n;i++){if(!con(1<<i))return false;for(let j=i+1;j<n;j++)if(!con((1<<i)|(1<<j)))return false}return true
}
function maxSignedPath(n,E,s,t){let best=-Infinity;function dfs(x,seen,value){if(x===t){best=Math.max(best,value);return}for(let e of E){let y=e.x===x?e.y:e.y===x?e.x:-1;if(y>=0&&!(seen>>y&1))dfs(y,seen|1<<y,value+e.s)}}dfs(s,1<<s,0);return best}
let fractional=0,tighter=0,markerZero=0,zeroSlack=0;
for(let i=0;i<3200&&fractional<250;i++){
 let n=4+rnd(6),G=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(rnd(100)<55)G.push({x,y,s:-1});
 if(!threeConnected(n,G))continue;
 let at=rnd(G.length),marker=G[at],E=G.filter((_,j)=>j!==at).map(e=>({...e,s:rnd(8)===0?1+rnd(2):-1}));if(!E.some(e=>e.s>0)||!gate(n,E).pass)continue;
 let A=E.filter(e=>e.s>0).reduce((s,e)=>s+e.s,0),b=E.filter(e=>e.s<0).length,P=maxSignedPath(n,E,marker.x,marker.y);
 let M=Math.max(0,P+1);if(!M)markerZero++;
 let full=E.concat({...marker,s:-M}),c=cycles(n,full);assert(c.every(x=>x.s<0),"marker preserves strict negativity");
 assert(2*A<=b+M,"fractional 3-edge cut charge");
 if(2*A===b+M)zeroSlack++;
 // Local cut sizes are directly enumerated for these small fixtures.
 let lambda=Array(full.length).fill(Infinity);
 for(let S=1;S<(1<<n)-1;S++){
  let ids=[];full.forEach((e,j)=>{if(((S>>e.x)^(S>>e.y))&1)ids.push(j)});
  for(let j of ids)lambda[j]=Math.min(lambda[j],ids.length)
 }
 let bound=full.reduce((s,e,j)=>s+Math.abs(e.s)/lambda[j],0);
 assert(bound+1e-10>=A,"local cut fractional budget");
 if(bound<(A+b+M)/3-1e-10)tighter++;
 fractional++;
}

let receipt={fractional:{cases:fractional,tighter,markerZero,zeroSlack},gate:{graphs:ng,oneMatchingChecks:ng,pass,fail,zeroTie,strict,joinCalls,partialMonotoneChecks:partial},chain:{cases:chainCount,found:chainYes,bruteNodes,fastNodes,dominancePrunes:dominance,positiveTranslatePrunes:shift},chainOnlyIllustration:{A,nA:12,target,targetOrder:30,replacement:ex.best}};
console.log(JSON.stringify(receipt,null,2));