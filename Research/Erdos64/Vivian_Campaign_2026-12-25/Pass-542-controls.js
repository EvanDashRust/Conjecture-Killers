// Pass 542: synthetic endpoint-tails, degree-neighborhood and count checks.
let seed=5422026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,m){if(!b)throw Error(m)}
let cases=0,paths=0,origEarIntersections=0,untouched=0,degreeCases=0,boundaryTests=0,algebra=0;
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
for(let trial=0;trial<1600;trial++){
 let k=2+rand(20),h=10+rand(30),d=1+rand(Math.floor(h/4)),ears=[],terminals=[],tails=new Map,mid=[],Z=new Set,where=new Map,ix=0;
 for(let i=0;i<k;i++){
  let len=h+rand(8*h),ear=Array.from({length:len+1},()=>ix++);ears.push(ear);let l=ear[d],r=ear[len-d];terminals.push(l,r);
  tails.set(l,ear.slice(0,d+1).reverse());tails.set(r,ear.slice(len-d));
  for(let v of ear.slice(0,d))Z.add(v);for(let v of ear.slice(len-d+1))Z.add(v);
  for(let v of ear.slice(d+1,len-d)){mid.push(v);where.set(v,i)}
 }
 // Build a vertex-disjoint family of terminal-to-terminal paths, potentially
 // passing through many central segments of *other* old ears. Their edges are
 // synthetic, with at least one edge declared nonbare.
 shuffle(terminals);shuffle(mid);let p=[],used=new Set,oldExtended=new Set(),j=0;
 for(let i=0;i+1<terminals.length;i+=2){
  if(rand(4)===0)continue;let u=terminals[i],v=terminals[i+1],p0=[u];
  let cnt=rand(20);for(let s=0;s<cnt&&j<mid.length;s++,j++){p0.push(mid[j]);if(!ears.some(e=>e[d]===u&&e.includes(mid[j])))origEarIntersections++}
  p0.push(v);for(let x of p0){ck(!Z.has(x)&&!used.has(x),"original disjoint path");used.add(x)}
  const ext=[...tails.get(u).slice(1).reverse(),...p0,...tails.get(v).slice(1)];
  ck(ext.length>=2*d+2&&new Set(ext).size===ext.length,"tail lift");for(let x of ext){ck(!oldExtended.has(x),"extended paths meet");oldExtended.add(x)}
  p.push(p0);paths++;
 }
 let cut=new Set;for(let p0 of p){cut.add(p0[rand(p0.length)]);if(rand(2))cut.add(p0[rand(p0.length)])}
 ck(cut.size<=2*p.length,"transversal-budget analogue");
 let intact=ears.filter(e=>e.slice(d,e.length-d).every(v=>!cut.has(v)));ck(intact.length>=k-cut.size,"unhit middles");
 let count=intact.reduce((s,e)=>s+e.length-2*d,0);ck(count>=(k-2*p.length)*(h-2*d+1),"core lower");untouched+=intact.length;cases++;
}
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(A,u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
for(let z0=0;z0<600;z0++){
 let n=30+rand(100),m=10+rand(n-10),A=graph(n),Delta=3+rand(8);
 for(let v=0;v<m;v++)edge(A,v,(v+1)%m);
 for(let t=0;t<3*n;t++)edge(A,rand(n),rand(n));
 for(let t=0;t<rand(4);t++){let hub=rand(n);for(let v=0;v<n;v++)if(rand(3)===0)edge(A,hub,v)}
 let H=new Set(A.map((x,i)=>x.size>Delta?i:-1).filter(x=>x>=0)),Z=new Set;for(let h of H)for(let v of A[h])Z.add(v);
 for(let t=0;t<10;t++){let S=new Set(Array.from({length:1+rand(n)},()=>rand(n))),bd=new Set;for(let s of S)for(let v of A[s])if(!S.has(v))bd.add(v);ck(bd.size<=Delta*S.size+Z.size,"boundary budget");boundaryTests++}
 let kept=new Set(Array.from({length:n},(_,i)=>i).filter(i=>i<m||!H.has(i))),mark=new Set,G=graph(n);
 for(let i of kept)for(let j of A[i])if(i<j||!kept.has(j)){
  let rim=i<m&&j<m&&(Math.abs(i-j)===1||Math.abs(i-j)===m-1);
  if(kept.has(j)&&(!H.has(i)&&!H.has(j)||rim))edge(G,i,j);else{mark.add(i);if(kept.has(j))mark.add(j)}
 }
 for(let h of H)if(kept.has(h))mark.add(h);
 ck(mark.size<=2*Z.size&&[...kept].every(i=>G[i].size<=Delta),"truncation budget");
 for(let i of kept)if(!mark.has(i))ck(G[i].size===A[i].size&&[...A[i]].every(v=>G[i].has(v)),"unmarked full star");
 degreeCases++;
}
for(let z=0;z<10000;z++){
 let k=rand(1000),h=1+rand(10000),C=2+rand(50),d=Math.floor(h/(100*C)),t=rand(1000),M=1+rand(100000),zTail=rand(1000);
 let lower=(k-2*t)*(h-2*d),upper=C*(M+2*k*d+2*t)+zTail;
 if(lower<=upper)ck(k<=10*(C*(M+zTail+1)/h+(C+1)*(t+1)),"bare count absorption");algebra++;
}
console.log(JSON.stringify({cases,paths,origEarIntersections,untouched,degreeCases,boundaryTests,algebra,result:"PASS"}));