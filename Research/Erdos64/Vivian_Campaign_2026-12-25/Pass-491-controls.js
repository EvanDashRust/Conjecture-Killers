// Pass 491 independent degree/radius and boundary-matching controls.
// Explicit fixtures are NOT asserted dyadic-free; they test the local degree/radius bookkeeping.
// The radius_N theorem and its finite certificate are not evaluated in this script.
const assert=(p,m)=>{if(!p)throw Error(m)};
function graph(){return {adj:[],v(){this.adj.push(new Set());return this.adj.length-1},edge(a,b){assert(a!==b&&!this.adj[a].has(b),"simple edge");this.adj[a].add(b);this.adj[b].add(a)}}}
let seed=491;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function radius(g,B){let dist=Array(g.adj.length).fill(Infinity),queue=[];for(let z of B){dist[z]=0;queue.push(z)}for(let i=0;i<queue.length;i++)for(let w of g.adj[queue[i]])if(dist[w]===Infinity){dist[w]=dist[queue[i]]+1;queue.push(w)}for(let i=0;i<g.adj.length;i++){assert(B.has(i)||g.adj[i].size>=3,"full interior");assert(Number.isFinite(dist[i]),"reachable boundary")}return Math.max(...dist)}
function arm(g,w,v,mode){if(mode===0){g.edge(w,v);return}const [a,b,c,d]=Array.from({length:4},()=>g.v());for(let [s,t] of [[w,a],[a,c],[a,d],[b,c],[b,d],[c,d],[b,v]])g.edge(s,t)}
function slot(g,a,b,v,len){let z=a,mid=[];for(let i=1;i<len;i++){let w=g.v();g.edge(z,w);mid.push(w);z=w}g.edge(z,b);for(let w of mid)arm(g,w,v,rand(2))}
let bandFixtures=0,bandSites=0,maxBandRadius=0,dirtyBudgetChecks=0,starFixtures=0,starSites=0,maxStarRadius=0;
// Real band interiors connected >=2, simple skeletons, two distinct seam ends, actual marker sides.
// Generate slots of unit lengths (terminal/seam) or nonbare length<=T internal; dirty slots entirely omitted.
for(let trial=0;trial<4000;trial++){let g=graph(),v=g.v(),x=g.v(),y=g.v(),B=new Set([v,x,y]),bands=[],T=4+rand(5),q=1+rand(8);
 for(let i=0;i<q;i++){let n=rand(2)?2:4+rand(3);bands.push(Array.from({length:n},()=>g.v()))}
 let E=[];for(let a of bands)for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)E.push([a[i],a[j],true]);
 for(let i=0;i+1<q;i++)for(let z=0;z<2;z++)E.push([bands[i][z],bands[i+1][z],false]);
 for(let z=0;z<2;z++){E.push([x,bands[0][z],false]);E.push([y,bands[q-1][z],false])}
 let dirty=0;for(let [a,b,inside] of E){if(rand(100)<30){dirty++;B.add(a);B.add(b);continue}let len=inside?2+rand(T-1):1+rand(T);slot(g,a,b,v,len)}
 // Old anchor exceptions are optional marks; no new vertex needed.
 let old=0;for(let a of bands.flat())if(rand(100)<3){B.add(a);old++}
 assert(B.size<=3+2*dirty+old,"distinct dirty endpoint count");let r=radius(g,B);assert(r<=4*T,"band radius");bandFixtures++;bandSites+=g.adj.length;maxBandRadius=Math.max(maxBandRadius,r);dirtyBudgetChecks++;
}
// Star bank: for every S of the good leaves retain their actual star spokes, arms,
// full selected incident child links, and mark actual neighboring labels and hubs.
function makeQ(n,h,zcount){let Q=Array.from({length:n},()=>new Set()),Z=Array.from({length:n},()=>rand(zcount)),ZH=Array.from({length:n},()=>new Set());
 for(let i=0;i<n;i++){let pool=Array.from({length:n+h+zcount},(_,j)=>j).filter(j=>j!==i&&j!==n+h+Z[i]);let count=2+rand(Math.min(3,pool.length-1));for(let t=0;t<count;t++){let s=rand(pool.length),j=pool.splice(s,1)[0];if(j>=n+h)ZH[i].add(j-(n+h));else{Q[i].add(j);if(j<n)Q[j].add(i)}}}
 return {Q,Z,ZH}}
function makeStar(n,h,zcount,data,S,T){let g=graph(),v=g.v(),zs=Array.from({length:zcount},()=>g.v()),ys=Array.from({length:n},()=>g.v()),hs=Array.from({length:h},()=>g.v()),B=new Set([v,...zs,...hs]);for(let i=0;i<n;i++)if(!S.has(i))B.add(ys[i]);let E=new Set();function add(a,b){let k=Math.min(a,b)+":"+Math.max(a,b);if(E.has(k))return;E.add(k);slot(g,a,b,v,1+rand(T))}
 for(let i of S){let w=g.v();g.edge(zs[data.Z[i]],w);g.edge(w,ys[i]);arm(g,w,v,rand(2));for(let j of data.Q[i])add(ys[i],j<n?ys[j]:hs[j-n]);for(let z of data.ZH[i])add(ys[i],zs[z])}
 let r=radius(g,B);assert(r<=2*T+2,"star retained radius");starFixtures++;starSites+=g.adj.length;maxStarRadius=Math.max(maxStarRadius,r)
}
for(let trial=0;trial<1400;trial++){let n=3+rand(8),h=1+rand(7),zc=1+rand(3),T=4+rand(5),D=makeQ(n,h,zc),S=new Set();for(let i=0;i<n;i++)if(rand(2))S.add(i);if(!S.size)S.add(rand(n));makeStar(n,h,zc,D,S,T)}
// Finite abstractions of the radius inequality. C is deliberately computed from each finite
// Q as the exact least integer making the whole relative-bound assumption hold.
// Test its consequences, NOT the existence/numerical value of C_r from a true graph.
let consequenceCases=0,subsetChecks=0,matchingChecks=0,decayChecks=0;
function unionBoundary(Q,S){let B=new Set();for(let i of S)for(let j of Q[i])if(!S.has(j))B.add(j);return B}
function maxMatching(Q,n,h){let match=Array(h).fill(-1);function aug(i,see){for(let j of Q[i])if(j>=n&&!see.has(j)){see.add(j);if(match[j-n]===-1||aug(match[j-n],see)){match[j-n]=i;return true}}return false}let m=0;for(let i=0;i<n;i++)if(aug(i,new Set()))m++;return m}
for(let trial=0;trial<1600;trial++){let n=2+rand(10),h=1+rand(8),zc=1+rand(3),D=makeQ(n,h,zc),Q=D.Q,C=1;
 for(let mask=1;mask<1<<n;mask++){let S=new Set();for(let i=0;i<n;i++)if(mask&(1<<i))S.add(i);let b=unionBoundary(Q,S).size;C=Math.max(C,Math.ceil(S.size/(zc+1+b)));subsetChecks++}
 let m=maxMatching(Q,n,h);assert((C+1)*m>=n-C*(zc+1),"matching lower bound");matchingChecks++;
 let dist=Array(n).fill(Infinity),queue=[];for(let i=0;i<n;i++)if([...Q[i]].some(j=>j>=n)){dist[i]=1;queue.push(i)}for(let k=0;k<queue.length;k++)for(let j of Q[queue[k]])if(j<n&&dist[j]===Infinity){dist[j]=dist[queue[k]]+1;queue.push(j)}
 let rho=C/(C+1);for(let j=0;j<15;j++){let size=dist.filter(x=>x>j).length;assert(size<=rho**j*n+C*(zc+1)+1e-7,"geometric distance tail");decayChecks++}
 consequenceCases++}
// Private access selection: every route uses one matched slot and at most one helper slot.
// A helper is incident to its distinct clean start, so a given slot has <=2 helpers and <=1 match.
let accessCases=0,privateAccessChecks=0;
for(let trial=0;trial<5000;trial++){let n=3+rand(30),z=2+rand(15),E=[],seen=new Set();function add(a,b){let key=Math.min(a,b)+":"+Math.max(a,b);if(seen.has(key))return;seen.add(key);E.push([a,b])}for(let a=0;a<n;a++){if(a+1<n)add(a,a+1);for(let j=0;j<3;j++){let b=rand(n+z);if(a!==b)add(a,b)}}let owner=Array(z).fill(-1);function aug(a,used){for(let e of E){if(!e.includes(a))continue;let b=e[0]===a?e[1]:e[0];if(b<n||used.has(b))continue;used.add(b);if(owner[b-n]===-1||aug(owner[b-n],used)){owner[b-n]=a;return true}}return false}for(let a=0;a<n;a++)aug(a,new Set());let routes=[];for(let j=0;j<z;j++)if(owner[j]!==-1){let a=owner[j],b=n+j,match=E.findIndex(e=>e.includes(a)&&e.includes(b)),opts=E.map((e,i)=>e.includes(a)?i:-1).filter(i=>i>=0),helper=opts[rand(opts.length)];routes.push(new Set([match,helper]))}let loads=Array(E.length).fill(0);for(let route of routes)for(let e of route)loads[e]++;assert(loads.every(x=>x<=3),"one match plus two helpers");let conflict=routes.map((a,i)=>routes.map((b,j)=>i!==j&&[...a].some(e=>b.has(e))?j:-1).filter(j=>j>=0));assert(conflict.every(x=>x.length<=4),"bounded conflict");let used=new Set(),kept=0;for(let route of routes){if([...route].some(e=>used.has(e)))continue;for(let e of route)used.add(e);kept++}assert(kept>=Math.ceil(routes.length/5),"private fifth");accessCases++;privateAccessChecks+=routes.length;}

console.log(JSON.stringify({accessCases,privateAccessChecks,bandFixtures,bandSites,maxBandRadius,dirtyBudgetChecks,starFixtures,starSites,maxStarRadius,consequenceCases,subsetChecks,matchingChecks,decayChecks},null,2));