// Deterministic synthetic controls for Pass 824. Not a graph census.
'use strict';
let seed=8242027;
const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function check(ok,msg){if(!ok)throw Error(msg)}
function graph(n,edges){const a=Array.from({length:n},()=>new Set());for(const [x,y] of edges)if(x!==y){a[x].add(y);a[y].add(x)}return a}
function paths(a,s,t){let all=[];function dfs(p,vis){let x=p.at(-1);if(x===t){all.push(p.slice());return}for(let y of a[x])if(!vis.has(y)){vis.add(y);p.push(y);dfs(p,vis);p.pop();vis.delete(y)}}dfs([s],new Set([s]));return all}
function exchange(P,Q){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;while(j+1<Math.min(P.length-i,Q.length-i)&&P[P.length-j-2]===Q[Q.length-j-2])j++;let U=P.slice(i,P.length-j),V=Q.slice(i,Q.length-j);if(U.length<2||V.length<2||U[0]!==V[0]||U.at(-1)!==V.at(-1))return null;const set=new Set(U.slice(1,-1));if(V.slice(1,-1).some(x=>set.has(x)))return null;return {U,V,prefix:P.slice(0,i),suffix:P.slice(P.length-j),M:U.length+V.length-2}}
function bfs(a,s,forbid){let d=new Map([[s,0]]),q=[s];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(!forbid.has(v)&&!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v)}return d}
let hosts=0,gaps=0,pairs=0,shortestCycles=0,metricPairs=0,fringeTests=0,nonGlobal=0,externalShortcuts=0,nontrivialGaps=0,largeGap=0,maxGap=0;
function test(a,s,t){hosts++;let ps=paths(a,s,t);let lens=[...new Set(ps.map(p=>p.length-1))].sort((x,y)=>x-y);for(let k=1;k<lens.length;k++){let lo=lens[k-1],hi=lens[k];if(hi===lo+1)continue;gaps++;maxGap=Math.max(maxGap,hi-lo);if(hi-lo>=3)largeGap++;let best=Infinity,selected=[];for(const P of ps)if(P.length-1<=lo)for(const Q of ps)if(Q.length-1>=hi){let z=exchange(P,Q);if(!z)continue;pairs++;if(z.M<best){best=z.M;selected=[]}if(z.M===best)selected.push(z)}check(selected.length>0,'no elementary gap crossing');for(let z of selected){shortestCycles++;let C=[...z.U,...z.V.slice(1,-1).reverse()];check(new Set(C).size===z.M,'not a simple active cycle');check(z.M>=hi-lo+2,'cycle lower bound');let F=new Set([...z.prefix,...z.suffix]);let S=new Set(C);let distC=(i,j)=>Math.min(Math.abs(i-j),z.M-Math.abs(i-j));let globalPassed=true;for(let i=0;i<C.length;i++){let d=bfs(a,C[i],F),D=bfs(a,C[i],new Set());for(let j=i+1;j<C.length;j++){metricPairs++;check(d.get(C[j])===distC(i,j),'relative isometry');if(D.get(C[j])<distC(i,j))globalPassed=false;}}if(!globalPassed)nonGlobal++;
for(const [side,anchor] of [[z.prefix,0],[z.suffix,z.U.length-1]])for(let k=0;k<side.length;k++){let h=side===z.prefix?side.length-k:k+1;for(let i=0;i<C.length;i++){let forbidden=new Set([...F,...S]);forbidden.delete(side[k]);forbidden.delete(C[i]);let d=bfs(a,side[k],forbidden).get(C[i]);if(d===undefined)continue;fringeTests++;check(h+d>=distC(anchor,i),'fixed strip shortcut violates minimum cycle');if(d<distC(anchor,i))externalShortcuts++;}}
if(F.size)nontrivialGaps++;
}}}
for(let n=5;n<=10;n++)for(let trial=0;trial<130;trial++){let es=[];for(let i=1;i<n;i++)es.push([i,rand(i)]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(100)<15)es.push([i,j]);let s=rand(n),t=rand(n-1);if(t>=s)t++;test(graph(n,es),s,t)}
// Deliberate long ring, two paths joined through a long shared prefix.
for(let m=7;m<=18;m++){let es=[];for(let i=0;i<m;i++)es.push([i,(i+1)%m]);let n=m;for(let j=0;j<4;j++)es.push([j===0?0:n-1,n++]);test(graph(n,es),n-1,2)}
// Relative, not ambient, isometry: s is far back on a long fixed stem.
for(let m=9;m<=16;m++){let es=[];for(let i=0;i<m;i++)es.push([i,(i+1)%m]);let n=m;for(let j=0;j<2*m;j++)es.push([j===0?0:n-1,n++]);es.push([n-1,2],[n-1,Math.floor(m/2)+2]);test(graph(n,es),n-1,1)}
console.log(JSON.stringify({hosts,gaps,pairs,shortestCycles,metricPairs,fringeTests,nonGlobal,externalShortcuts,nontrivialGaps,largeGap,maxGap}));
