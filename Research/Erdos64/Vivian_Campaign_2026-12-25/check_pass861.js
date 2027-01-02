"use strict";
function ok(x){if(!x)throw Error("assert")}
let debtChecks=0,intervalChecks=0,graphPaths=0,descents=0,starsChecks=0;
let rndseed=12345;function rnd(n){rndseed=(Math.imul(1664525,rndseed)+1013904223)>>>0;return rndseed%n}
// Rational eta=1/r: lambda=r+1, no floating arithmetic.
for(let r=2;r<=40;r++)for(let i=0;i<500;i++){let d=1+rnd(500),F=rnd(Math.floor(d/r)+1),s=rnd(d+1),gain=rnd(1000),dp=(r+1)*d+rnd(500);let next=Math.max(0,F+d-s-gain);ok(r*next<=dp);debtChecks++}
function path(adj,x,y,len){ok(len>=1);let p=[x];for(let j=1;j<len;j++){p.push(adj.length);adj.push(new Set())}p.push(y);for(let j=1;j<p.length;j++){adj[p[j-1]].add(p[j]);adj[p[j]].add(p[j-1])}return p}
for(let iter=0;iter<180;iter++){
 let adj=[new Set(),new Set()],d=6+rnd(5),r=2,lambda=r+1,l=2+rnd(5),W=1+rnd(3),u=l+W;
 let s0=0,t0=1,Q=path(adj,s0,t0,d),outside=[];
 for(let b=l;b<=u;b++)outside.push(path(adj,s0,t0,b));
 // Build a nested physical path-and-ear graph, each new open child attached
 // at exactly its two selected labels. No degree or dyadic claim for fixtures.
 for(let level=0;level<3;level++){
  let a=2+rnd(d-4),b=a+1+rnd(d-a-1),s=b-a,dp=lambda*d+rnd(3),child=path(adj,Q[a],Q[b],dp);
  let prefix=Q.slice(0,a+1),suffix=Q.slice(b);
  // A private optional ear on a unit edge of the left tail gives delta <= width+1.
  let pos=rnd(a),delta=1+rnd(Math.min(3,W+1));let ear=path(adj,Q[pos],Q[pos+1],delta+1),S=delta;
  let next=[];
  for(let ext of outside)for(let bit=0;bit<=1;bit++){
   let tail=bit?[...prefix.slice(0,pos+1),...ear.slice(1),...prefix.slice(pos+2)]:prefix;
   let p=[...tail].reverse().concat(ext.slice(1),[...suffix].reverse().slice(1));
   ok(p[0]===Q[a]&&p.at(-1)===Q[b]&&new Set(p).size===p.length);
   let open=new Set(child.slice(1,-1));ok(!p.some(v=>open.has(v)));
   for(let j=1;j<p.length;j++)ok(adj[p[j-1]].has(p[j]));graphPaths++;next.push(p)
  }
  let lp=l+d-s,up=u+d-s+S,have=new Set(next.map(p=>p.length-1));for(let z=lp;z<=up;z++){ok(have.has(z));intervalChecks++}
  let F=Math.max(0,2*l-u),Fp=Math.max(0,2*lp-up);ok(Fp<=F+d-s&&r*Fp<=dp);
  let body=new Set(child.slice(1,-1)),labels=new Set;for(let v of body)for(let w of adj[v])if(!body.has(w))labels.add(w);ok(labels.size===2&&labels.has(Q[a])&&labels.has(Q[b]));starsChecks++;
  Q=child;outside=next;d=dp;l=lp;u=up;W=u-l;descents++
 }
}
console.log(JSON.stringify({debtChecks,intervalChecks,graphPaths,descents,starsChecks}));
