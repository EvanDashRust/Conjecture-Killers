// Independent finite controls for the two-exit front lemma.
// Run with Node.js; no dependencies. The controls check logical geometry,
// not the one-defect minimality or the unrestricted Erdos conjecture.
let rng=0x288f00d;
function rnd(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n;}
function graph(n,edges){const g=Array.from({length:n},()=>new Set());for(const [a,b] of edges){if(a===b)throw Error("loop");g[a].add(b);g[b].add(a);}return g;}
function cutNeighbors(g,A,Y){const out=new Set();for(const v of A)for(const w of g[v])if(!A.has(w)&&!Y.has(w))out.add(w);return out;}
function connected(g,removed){let start=g.findIndex((_,v)=>!removed.has(v));if(start<0)return true;const seen=new Set([start]);for(const u of seen)for(const v of g[u])if(!removed.has(v))seen.add(v);return seen.size===g.length-removed.size;}
function conn3(g){if(g.length<4)return false;for(let i=0;i<g.length;i++)if(g[i].size<3)return false;for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)if(!connected(g,new Set([i,j])))return false;return true;}
function signature(g,A,Y){let w=0,z=0;const yl=new Set(),zl=cutNeighbors(g,A,Y);for(const v of A)for(const u of g[v])if(!A.has(u)){if(Y.has(u)){w++;yl.add(u)}else z++;}if(zl.size>1)throw Error("not trapped");if(yl.size+zl.size<3)throw Error("three label exit bound");return {w,z,zl,yl,forced:w>=3||z>=3};}
function inspect(g,C,Y,s){let A=new Set(C),first=-1,W;
for(let i=0;i<=3;i++){const exits=cutNeighbors(g,A,Y);if(exits.size>1)return null;
 if(i<=2){const sig=signature(g,A,Y);if(first<0&&(sig.forced||exits.size===0)){first=i;W=new Set([...A,...exits]);}}
 if(!exits.size)break;
 if(i===3)break;A.add([...exits][0]);}
if(first<0)throw Error("no forced fold among first three fronts");
for(const v of W)if(!C.has(v)){let d=0;for(const u of g[v])if(!Y.has(u))d++;if(d>s+4)throw Error("added anchor degree");}
return {first,W};}
let tested=0,trapped=0,depth=[0,0,0],families=0,maxOverlap=0;
for(let trial=0;trial<1600;trial++){
 const n=10+2*rnd(7),es=[];for(let j=0;j<n;j++)es.push([j,(j+1)%n]);
 const perm=Array.from({length:n},(_,i)=>i);for(let j=n-1;j>0;j--){const k=rnd(j+1);[perm[j],perm[k]]=[perm[k],perm[j]];}
 for(let j=0;j<n;j+=2)es.push([perm[j],perm[j+1]]);
 for(let i=0;i<rnd(1+n/2);i++){const v=rnd(n),w=rnd(n);if(v!==w)es.push([v,w]);}
 const g=graph(n,es);if(!conn3(g))continue;
 const Y=new Set([0,1]);g[0].delete(1);g[1].delete(0); // opened marker
 for(let i=2;i<n;i++)if(rnd(10)<5)Y.add(i);
 const Cbank=[],used=new Set(Y),s=3;
 const order=Array.from({length:n},(_,i)=>i);for(let j=n-1;j>0;j--){const k=rnd(j+1);[order[j],order[k]]=[order[k],order[j]];}
 for(const v of order)if(!used.has(v)){
  const C=new Set([v]);const goal=1+rnd(s);
  while(C.size<goal){const X=[...cutNeighbors(g,C,used)];if(!X.length)break;C.add(X[rnd(X.length)]);}
  for(const x of C)used.add(x);Cbank.push(C);
 }
 const rec=[];for(const C of Cbank){tested++;const d=inspect(g,C,Y,s);if(d){trapped++;depth[d.first]++;rec.push(d);}}
 const cnt=Array(n).fill(0);for(const d of rec)for(const v of d.W)cnt[v]++;
 const mu=1+(s+4)+(s+4)**2+(s+4)**3;if(Math.max(...cnt)>mu)throw Error("multiplicity");
 maxOverlap=Math.max(maxOverlap,...cnt);families++;
}
// A hand-built 3-connected control reaches depth two in the degree-only test.
const es=[[0,1],[1,2],[2,0],[0,3],[2,3],[3,4],[0,6],[1,7],[4,8],[4,5],[5,6],[5,7],[5,8]];
for(let i=6;i<10;i++)for(let j=i+1;j<10;j++)es.push([i,j]);
const g=graph(10,es);if(!conn3(g))throw Error("target connectivity");
g[8].delete(9);g[9].delete(8);
const target=inspect(g,new Set([0,1,2]),new Set([6,7,8,9]),3);
if(!target||target.first!==2)throw Error("depth-two control");
console.log(JSON.stringify({tested,trapped,depth,families,maxOverlap,targetDepth:target.first,seed:"0x288f00d"}));
