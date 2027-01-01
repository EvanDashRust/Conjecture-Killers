// Deterministic synthetic controls for Pass 824. Not a graph census.
'use strict';
let seed=8242027;
const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function check(ok,msg){if(!ok)throw Error(msg)}
function graph(n,edges){const a=Array.from({length:n},()=>new Set());for(const [x,y] of edges)if(x!==y){a[x].add(y);a[y].add(x)}return a}
function paths(a,s,t){let all=[];function dfs(p,vis){let x=p.at(-1);if(x===t){all.push(p.slice());return}for(let y of a[x])if(!vis.has(y)){vis.add(y);p.push(y);dfs(p,vis);p.pop();vis.delete(y)}}dfs([s],new Set([s]));return all}
function exchange(P,Q){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;while(j+1<Math.min(P.length-i,Q.length-i)&&P[P.length-j-2]===Q[Q.length-j-2])j++;let U=P.slice(i,P.length-j),V=Q.slice(i,Q.length-j);if(U.length<2||V.length<2||U[0]!==V[0]||U.at(-1)!==V.at(-1))return null;const set=new Set(U.slice(1,-1));if(V.slice(1,-1).some(x=>set.has(x)))return null;return {U,V,prefix:P.slice(0,i),suffix:P.slice(P.length-j),M:U.length+V.length-2}}
function bfs(a,s,forbid){let d=new Map([[s,0]]),q=[s];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(!forbid.has(v)&&!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v)}return d}

let hosts=0,tests=0,lexPairs=0,shortcutEars=0,stripDescents=0,descentSteps=0,maxDepth=0,terminalGeodesic=0,unionBounds=0,crossStripEars=0;
function choose(a,s,t,lo,hi){let ps=paths(a,s,t);let best=null;for(const P of ps)if(P.length-1<=lo)for(const Q of ps)if(Q.length-1>=hi){let z=exchange(P,Q);if(!z)continue;let c=z.prefix.length+z.suffix.length;if(!best||z.M<best.M||(z.M===best.M&&c<best.c))best={...z,c,P,Q};}check(best!==null,"no crossing");return best;}
function restrict(a,forbid){return a.map((neigh,i)=>forbid.has(i)?new Set():new Set([...neigh].filter(y=>!forbid.has(y))))}
function recurse(a,s,t,lo,hi,depth=0,oldM=0,originalGap=hi-lo){let z=choose(a,s,t,lo,hi);lexPairs++;check(z.M>=oldM,"cycle size decreased");check(hi-lo>=originalGap,"gap decreased");let C=[...z.U,...z.V.slice(1,-1).reverse()],span=new Set(C);let P=z.prefix.concat([z.U[0]]),S=[z.U.at(-1),...z.suffix];let F=new Set([...P,...S,...C]);let upper=z.Q.length-1;
for(const rail of [P,S])for(let i=0;i<rail.length;i++)for(let j=i+1;j<rail.length;j++){let ban=new Set(F);ban.delete(rail[i]);ban.delete(rail[j]);let d=bfs(a,rail[i],ban).get(rail[j]);if(d!==undefined&&d<j-i){shortcutEars++;check(j-i-d>=upper-lo,"strip saving too small");check(j-i+d>=z.M,"strip cycle too small");check(2*(j-i)>=z.M+upper-lo,"strip span bound");}}
for(let i=0;i<P.length-1;i++)for(let j=1;j<S.length;j++){let ban=new Set(F);ban.delete(P[i]);ban.delete(S[j]);let d=bfs(a,P[i],ban).get(S[j]);if(d!==undefined){crossStripEars++;check(P.length-1-i+j+d>=z.U.length-1,"cross-strip ear too short")}}
let options=[{rail:P,other:S,active:z.U[0],tail:z.V.length-1+S.length-1,subS:s,subT:z.U[0]},{rail:S,other:P,active:z.U.at(-1),tail:z.V.length-1+P.length-1,subS:z.U.at(-1),subT:t}];
for(const o of options){let ban=new Set([...C,...o.other]);ban.delete(o.active);let sub=restrict(a,ban);let d=bfs(sub,o.subS,new Set()).get(o.subT);check(d!==undefined,"old strip missing");if(d<o.rail.length-1){stripDescents++;check(upper-(o.rail.length-1-d)<=lo,"geodesic replacement should cross lower side");let subps=paths(sub,o.subS,o.subT);let sublo=Math.max(...subps.filter(p=>p.length-1<=lo-o.tail).map(p=>p.length-1));let subhi=Math.min(...subps.filter(p=>p.length-1>=hi-o.tail).map(p=>p.length-1));check(Number.isFinite(sublo)&&Number.isFinite(subhi)&&sublo>=0,"no subgap");check(subhi-sublo>=hi-lo&&sublo<=lo-(hi-lo+1),"strict lower-price descent");descentSteps++;maxDepth=Math.max(maxDepth,depth+1);recurse(sub,o.subS,o.subT,sublo,subhi,depth+1,z.M,originalGap);return}}
terminalGeodesic++;
}
function test(a,s,t){hosts++;let ps=paths(a,s,t),lens=[...new Set(ps.map(p=>p.length-1))].sort((x,y)=>x-y);for(let i=1;i<lens.length;i++){let lo=lens[i-1],hi=lens[i];if(hi-lo<2)continue;tests++;let best=choose(a,s,t,lo,hi);for(const P of ps.filter(p=>p.length-1===lo))for(const Q of ps.filter(p=>p.length-1===hi)){let es=new Set();for(const Z of [P,Q])for(let i=1;i<Z.length;i++)es.add([Z[i-1],Z[i]].sort((x,y)=>x-y).join(","));check(best.M<=es.size,"original path union bound");unionBounds++}
recurse(a,s,t,lo,hi);}}
for(let n=5;n<=10;n++)for(let trial=0;trial<90;trial++){let es=[];for(let i=1;i<n;i++)es.push([i,rand(i)]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(100)<16)es.push([i,j]);let s=rand(n),t=rand(n-1);if(t>=s)t++;test(graph(n,es),s,t)}
// Chains of actual cycles with increasing terminal-price gaps, both directions.
for(let k=2;k<=6;k++){let es=[],n=1,x=0;for(let i=0;i<k;i++){let y=n++;for(const length of [2,5+3*i]){let v=x;for(let j=1;j<length;j++){es.push([v,n]);v=n++}es.push([v,y])}x=y;}let a=graph(n,es);test(a,0,x);test(a,x,0)}
console.log(JSON.stringify({hosts,tests,lexPairs,shortcutEars,stripDescents,descentSteps,maxDepth,terminalGeodesic,unionBounds,crossStripEars}));
