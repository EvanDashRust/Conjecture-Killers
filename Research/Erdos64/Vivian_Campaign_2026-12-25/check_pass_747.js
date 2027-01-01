// Pass 747 deterministic controls for the split/peel identities.
// These are synthetic counts and cut graphs, not dyadic-free counterexample graphs.
"use strict";const ok=(p,m)=>{if(!p)throw Error(m)};
let seed=747;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let bad=0,good=0,chains=0,loss=0,inherit=0,overlap=0,farPairs=0,balls=0;
const eta=1/20,alpha=1/200,delta=1/2000,lambda=1/10,c=eta-2*alpha;
// Integer controls of good/bad cuts with arbitrary prior-mark concentration.
for(let z=0;z<12000;z++){
 let u=10000+rnd(20000),m=rnd(Math.floor(delta*u)+1),a=1+rnd(Math.floor(u/2)),y=rnd(Math.floor(alpha*a)+1),ma=rnd(Math.min(a,m)+1),my=rnd(Math.min(y,m-ma)+1);
 // Remaining old marks can sit outside A∪Y.
 if(m-ma-my>u-a-y)continue;
 let m1=ma+y,m2=m-ma+y-my;
 ok(m2/(u-a)<=2*delta+alpha+1e-12,"large side good");
 if(m1>eta*(a+y)){
   ok(m-ma+y-my<m-c*a+1e-9,"drain");
   ok(m2<=delta*(u-a)+1e-9,"density preserved");bad++;
 }else{ok(m1<=eta*(a+y)&&m2<=eta*(u-a),"both good");good++}
}
// Long synthetic sequence of deliberately concentrated bad cuts, followed by good cut.
for(let z=0;z<1200;z++){
 const u0=1000000,m0=200+rnd(301);let u=u0,m=m0,peeled=0,ycost=0;
 while(m>7){
   const a=1+rnd(Math.max(1,Math.floor(m/(2*eta)))),y=Math.floor(alpha*a),ma=Math.floor(eta*(a+y)-y)+1;
   if(ma>m||a>u/2)break;
   ok(ma+y>eta*(a+y),"bad step");
   u-=a;m-=ma-y;peeled+=a;ycost+=y;
   ok(m<=delta*u+1e-9,"density invariant");
 }
 ok(peeled<=m0/c+1e-6&&u>=u0/2,"cumulative peeled volume");
 const a=Math.floor(u/3),y=Math.floor(alpha*a),ma=0;
 ok(ma+y<=eta*(a+y)&&(m-ma+y)<=eta*(u-a),"final cut");
 ok(peeled+ycost+y<=lambda*(u0-m0),"total private loss");chains++;loss++;
}
function adj(n,E){const A=Array.from({length:n},()=>[]);for(const[a,b]of E){A[a].push(b);A[b].push(a)}return A}
function dist(A,S,allow){const d=Array(A.length).fill(Infinity),Q=[];for(const x of S)if(allow.has(x)){d[x]=0;Q.push(x)}for(let i=0;i<Q.length;i++)for(const y of A[Q[i]])if(allow.has(y)&&d[y]===Infinity){d[y]=d[Q[i]]+1;Q.push(y)}return d}
// Arbitrary depth rooted binary cut hierarchy, using original full-star marks.
for(let z=0;z<240;z++){
 const depth=2+rnd(3),r=1+rnd(3),E=[],leaves=[],cuts=[];let n=0;
 function build(level,anc){
   if(level===depth){const path=[];for(let j=0;j<2*r+5+rnd(3);j++){path.push(n++);if(j)E.push([path[j-1],path[j]])}
     for(const x of anc)E.push([x,path[0]]);
     leaves.push({path,anc:[...anc]});return [...path];
   }
   const y=n++;cuts.push(y);for(const x of anc)E.push([x,y]);
   const a=build(level+1,[...anc,y]),b=build(level+1,[...anc,y]);
   return [y,...a,...b];
 }
 build(0,[]);const A=adj(n,E),all=new Set(Array.from({length:n},(_,i)=>i)),banks=[];
 for(const L of leaves){
   const W=new Set([...L.path,...L.anc]),Z=new Set(L.anc),I=new Set(L.path);
   for(const v of I){ok(A[v].every(y=>W.has(y)),"full original stars");inherit++}
   const d=dist(A,Z,W),F=L.path.filter(x=>d[x]>r);
   ok(F.length>0,"far bank");
   for(const v of F){const b=dist(A,[v],all);ok([...all].filter(x=>b[x]<=r).every(x=>I.has(x)),"entire real ball inside private leaf");balls++}
   banks.push({I,F});
 }
 for(let i=0;i<banks.length;i++)for(let j=i+1;j<banks.length;j++){
   const a=banks[i],b=banks[j];
   ok([...a.I].every(x=>!b.I.has(x)&&A[x].every(y=>!b.I.has(y))),"private leaves disjoint and nonadjacent");overlap++;
   const d=dist(A,a.F,all);for(const v of b.F){ok(d[v]>=2*r+2,"far banks separated");farPairs++}
 }
}
console.log(JSON.stringify({bad,good,chains,loss,inherit,overlap,farPairs,balls,scope:"synthetic cut arithmetic and metric separation, not a replay of the conditional expander input"}));