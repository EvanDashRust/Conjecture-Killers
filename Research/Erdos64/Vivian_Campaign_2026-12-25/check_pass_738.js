// Pass 738: near-antipodal port, replacement, private-label, and constant controls.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const dist=(a,b,n)=>Math.min(Math.abs(a-b),n-Math.abs(a-b));
let patterns=0,rich=0;
for(let n=3;n<=16;n++)if(n!==4){
 const d=Math.floor((n-1)/2);
 for(let mask=0;mask<(1<<n);mask++){
  patterns++;let good=0;for(let i=0;i<n;i++)if(mask>>i&1)good++;
  if(5*good<=4*n)continue;rich++;
  let seen=new Set(),hit=false;
  for(let i=0;i<n;i++)if((mask>>i&1)&&!seen.has(i)){
   let q=[i];seen.add(i);
   for(let j=0;j<q.length;j++)for(let t of [(q[j]+d)%n,(q[j]+n-d)%n])if((mask>>t&1)&&!seen.has(t)){seen.add(t);q.push(t)}
   if(q.some((a,i)=>q.slice(i+1).some(b=>dist(a,b,n)===2))||(n===3&&q.length>=2))hit=true;
  }
  assert(hit,"monochromatic near-opposite obstruction n="+n);
 }
}
console.log("Shift graph: "+patterns+" cyclic port patterns, "+rich+" rich patterns, all force a square under monochromatic assignment.");
let replacements=0,prices=0;
for(let n=3;n<=500;n++)if(n!==4){
 let d=Math.floor((n-1)/2),a=d+2,b=n-d+2;
 assert(b-a===(n%2?1:2),"switch difference");prices++;
 if(n>=5)for(let e=1;e<=Math.floor(n/2);e++){assert(e+2<n,"shorter replacement");replacements++}
}
console.log("Near-antipodal prices "+prices+"; shorter-cycle replacement distance cases "+replacements+".");
let seed=738;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function build(q){
 // Cubic cycle bodies joined by a perfect matching between disjoint groups.
 const sizes=Array.from({length:q},()=>4+2*rng(5));let N=sizes.reduce((a,b)=>a+b,0);
 let G=Array.from({length:N},()=>new Set()),body=Array(N),groups=[],start=0;
 function add(a,b){assert(a!==b&&!G[a].has(b),"invalid edge");G[a].add(b);G[b].add(a)}
 for(let i=0;i<q;i++){
  let C=Array.from({length:sizes[i]},(_,j)=>start+j);groups.push(C);
  for(let j=0;j<C.length;j++){add(C[j],C[(j+1)%C.length]);body[C[j]]=i}
  start+=C.length;
 }
 // Retry a random matching, avoiding pairs within a body.
 for(let attempt=0;attempt<300;attempt++){
  const pending=Array.from({length:N},(_,i)=>i),pairs=[];
  while(pending.length){
   let a=pending.splice(rng(pending.length),1)[0],cand=[];
   for(let i=0;i<pending.length;i++)if(body[pending[i]]!==body[a])cand.push(i);
   if(!cand.length)break;
   let b=pending.splice(cand[rng(cand.length)],1)[0];pairs.push([a,b]);
  }
  if(pairs.length*2!==N)continue;
  let mate=Array(N);for(const[a,b]of pairs){add(a,b);mate[a]=b;mate[b]=a}
  return {G,body,groups,mate};
 }
 return null;
}
let tested=0,donors=0,selected=0;
for(let sample=0;sample<150;sample++){
 const q=6+rng(7),out=build(q);if(!out)continue;
 const {G,body,groups,mate}=out;let labs=[];
 for(const C of groups){let j=rng(C.length),d=Math.floor((C.length-1)/2);labs.push([mate[C[j]],mate[C[(j+d)%C.length]]])}
 let conflict=Array(q).fill(0);
 for(let i=0;i<q;i++)for(let j=i+1;j<q;j++){
  const hits=(i,j)=>labs[i].some(x=>body[x]===j||[...G[x]].some(z=>body[z]===j)||labs[j].includes(x));
  if(hits(i,j)||hits(j,i)){conflict[i]|=1<<j;conflict[j]|=1<<i}
 }
 let edges=0;for(let i=0;i<q;i++)for(let j=i+1;j<q;j++)if(conflict[i]>>j&1)edges++;
 assert(edges<=4*q,"conflict edge bound");
 let best=0,bestCount=0;
 for(let S=0;S<1<<q;S++){let valid=true,count=0;for(let i=0;i<q;i++)if(S>>i&1){if(conflict[i]&S){valid=false;break}count++}
  if(valid&&count>bestCount){best=S;bestCount=count}
 }
 assert(9*bestCount>=q,"independence");
 let labels=new Set(),sites=new Set();for(let i=0;i<q;i++)if(best>>i&1)for(let a of groups[i])sites.add(a);
 for(let i=0;i<q;i++)if(best>>i&1)for(let x of labs[i]){
  assert(!labels.has(x)&&!sites.has(x),"label privacy");labels.add(x);
  assert([...G[x]].filter(z=>sites.has(z)).length===1&&[...G[x]].filter(z=>!sites.has(z)).length===2,"residual two neighbors");
 }
 tested++;donors+=q;selected+=bestCount;
}
console.log("Private-label control: "+tested+" cubic cycle-body examples, "+donors+" donors, "+selected+" retained independent switches.");
// Exact conservative coefficient tests, excluding the stated small-order slack.
assert(1/8-87/4000-1/32>1/16,"elementary mass");
assert(1/800-22/100000-1/4000>1/1600,"adaptive Ma mass");
assert(1/400-22/20000-1/4000>1/1000,"bounded Ma mass");
console.log("All controls passed. Structured graph checks are not a conjecture census.");
