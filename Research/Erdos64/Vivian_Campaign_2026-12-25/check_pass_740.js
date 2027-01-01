// Pass 740 elementary controls: laminar paths, inner-pocket port geometry,
// core expansion and deficit/cut arithmetic. Not a conjecture census.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const dist=(a,b,s)=>Math.min(Math.abs(a-b),s-Math.abs(a-b));
function forbidden(n){return n>=4&&(n&(n-1))===0}
function adjacentAllowed(a,b,s){
 if(a===b)return s<=3;
 const d=dist(a,b,s);
 const cycles=[d+3,s-d+3];
 return cycles.every(n=>n>=s&&!forbidden(n));
}
let pairCases=0,tripleCases=0,allowedPairs={};
for(let s=3;s<=80;s++)if(!forbidden(s)){
 let n=0;
 for(let a=0;a<s;a++)for(let b=0;b<s;b++){
  pairCases++;
  if(!adjacentAllowed(a,b,s))continue;
  n++;assert(s<=6,"large adjacent attachment survives");
  for(let c=0;c<s;c++)if(adjacentAllowed(b,c,s)){
   tripleCases++;
   const obstruction=a===c?forbidden(4):[4+dist(a,c,s),4+s-dist(a,c,s)].some(n=>forbidden(n)||n<s);
   assert(obstruction,"three-site attachment path survives");
  }
 }
 if(n)allowedPairs[s]=n;
}
console.log("Attachment geometry: "+pairCases+" ordered label pairs; allowed adjacent pairs "+JSON.stringify(allowedPairs)+"; "+tripleCases+" potential three-site extensions all obstructed.");
const kappa=1/10000;
let slopes=0,centroid=0,leaf=0,degreeMass=0;
for(let p of [1,3,6,10])for(let j=2;j<=5000;j+=19){
 let u=j,a=7/8,f=t=>kappa/(1+Math.log(t))**p;
 let alpha=kappa*p*Math.log(1/a)/(6*(1+Math.log(u))**(p+1));
 assert(f(a*u)-f(u)+1e-20>=6*alpha,"slope");
 slopes++;
 // Deficit accounting for abstract disjoint branches, each z_i >=1.
 let z=1+j%43,M=2+j%37;
 let bound=4*z/f(M);
 assert(bound>=z,"centroid charge range");centroid++;
 // Pocket inequality exact (epsilon=1/8) and leaf count threshold.
 for(let pp=0;pp<=16;pp++)for(let zz=0;zz<=16;zz++){
  if(pp>10*zz)assert((1.5*(1-1/8)*pp-2.5*zz)>(1+1/16)*pp,"pocket charge");
 }
 assert((70*z+10)/3+1<=24*z+5,"bad leaf count");leaf++;
}
console.log("Core slope "+slopes+", centroid deficit "+centroid+", leaf/pocket charge "+leaf+" numerical/algebraic checks.");
// Build actual nested cycles with two exterior exits to each succeeding outer region.
const graph=n=>Array.from({length:n},()=>new Set());
function add(G,a,b){assert(a!==b,"loop");G[a].add(b);G[b].add(a)}
let paths=0,choices=0;
for(let n=5;n<=24;n++)if(!forbidden(n)){
 const k=5,G=graph(k*n+2),cycles=[];
 for(let i=0;i<k;i++){let C=Array.from({length:n},(_,v)=>i*n+v);cycles.push(C);for(let j=0;j<n;j++)add(G,C[j],C[(j+1)%n]);}
 // Two contacts on each side, disjoint at every intermediate cycle.
 for(let i=0;i+1<k;i++){add(G,cycles[i][2],cycles[i+1][0]);add(G,cycles[i][3],cycles[i+1][1]);}
 add(G,cycles[k-1][2],k*n);add(G,cycles[k-1][3],k*n+1);add(G,k*n,k*n+1);
 for(let orientation=0;orientation<2**(k-1);orientation++){
  let path=[cycles[0][2]];
  for(let i=1;i<k;i++){
   let C=cycles[i],enter=path[path.length-1]===cycles[i-1][2]?0:1;
   assert(G[path[path.length-1]].has(C[enter]),"enter");
   path.push(C[enter]);
   let exit=[2,3].find(v=>2*dist(enter,v,n)!==n);
   assert(exit!==undefined,"nonantipodal exit");
   let dir=(orientation>>(i-1)&1)?1:-1,v=enter;
   while(v!==exit){v=(v+n+dir)%n;path.push(C[v])}
   choices++;
  }
  assert(new Set(path).size===path.length,"nested route simplicity");
  for(let j=1;j<path.length;j++)assert(G[path[j-1]].has(path[j]),"nested path edge");
  paths++;
 }
}
console.log("Actual nested donor route checks: "+paths+" paths and "+choices+" nonzero arc choices. All controls passed.");
