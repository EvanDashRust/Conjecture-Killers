// Pass 187 short physical cycles and choice-of-port menus.
// The only inputs are disjoint physical rails and vertex-disjoint extra ears
// with distinct rail ends. No assumption of minimum degree or dyadic avoidance.
function buildBins(rails,B){let ids=[],bins=[],which=new Map();for(let r of rails){for(let i=0;i<r.length;i+=B){let b=r.slice(i,i+B),j=bins.length;bins.push(b);b.forEach((v,k)=>which.set(v,[j,k]));}}return{bins,which}}
function partition(v,edges,window){let a=Array.from({length:v},()=>[]);for(let e of edges)if(e.u!==e.v){a[e.u].push(e.v);a[e.v].push(e.u)}let par=Array(v).fill(-2),dead=new Set(),group=Array(v).fill(-1),groups=0,maxHeight=0;
for(let root=0;root<v;root++)if(par[root]===-2){let order=[],stack=[[root,0]];par[root]=-1;order.push(root);while(stack.length){maxHeight=Math.max(maxHeight,stack.length);let [x,i]=stack.at(-1);if(i===a[x].length){stack.pop();continue}stack.at(-1)[1]++;let y=a[x][i];if(par[y]!==-2)continue;par[y]=x;order.push(y);stack.push([y,0])}
for(let i=0;i<order.length;i+=window){const id=groups++;for(let j=i;j<Math.min(i+window,order.length);j++)group[order[j]]=id;if(i)for(let x=par[order[i]];x!==-1;x=par[x])dead.add(x)}
}let kept=edges.filter(e=>!dead.has(e.u)&&!dead.has(e.v));for(let e of kept)if(group[e.u]!==group[e.v])throw Error("cross-window edge");return{dead,kept,group,groups,maxHeight}}
function cycle(v,edges){const a=Array.from({length:v},()=>[]),pairs=new Map();for(let e of edges){if(e.u===e.v)return[e];let k=Math.min(e.u,e.v)+":"+Math.max(e.u,e.v);if(pairs.has(k))return[pairs.get(k),e];pairs.set(k,e);a[e.u].push([e.v,e]);a[e.v].push([e.u,e])}
// Find the minimum-degree-three core. Need only when |E|>=2|V| (including isolated).
let d=a.map(x=>x.length),dead=new Set(),queue=[];for(let i=0;i<v;i++)if(d[i]<3)queue.push(i);for(let k=0;k<queue.length;k++){let x=queue[k];if(dead.has(x))continue;dead.add(x);for(let [y] of a[x])if(!dead.has(y)&&--d[y]===2)queue.push(y)}
let root=d.findIndex((x,i)=>!dead.has(i));if(root<0)return null;
let par=Array(v).fill(-2),pe=Array(v),dist=Array(v).fill(0),q=[root];par[root]=-1;
for(let i=0;i<q.length;i++){let x=q[i];for(let [y,e] of a[x]){if(dead.has(y)||y===par[x])continue;if(par[y]===-2){par[y]=x;pe[y]=e;dist[y]=dist[x]+1;q.push(y);continue}if(par[y]===x)continue;
let seen=new Set(),z=x;while(z!==-1){seen.add(z);z=par[z]}let w=y;while(!seen.has(w))w=par[w];let left=[],right=[];for(z=x;z!==w;z=par[z])left.push(pe[z]);for(z=y;z!==w;z=par[z])right.push(pe[z]);return [...left.reverse(),e,...right]}}
throw Error("nonempty min degree 3 core without cycle")}
function lift(E,bins,which){let lastEdge=E.at(-1),start=(lastEdge.u===E[0].u||lastEdge.v===E[0].u)?E[0].u:E[0].v,here=start,walk=[],first=null,last=null;function append(a){if(walk.length&&walk.at(-1)===a[0])walk.push(...a.slice(1));else walk.push(...a)}
function sub(a,b){let [j,i]=which.get(a),[k,l]=which.get(b);if(j!==k)throw Error("wrong bin");let p=bins[j].slice(Math.min(i,l),Math.max(i,l)+1);return i>l?p.reverse():p}
for(let e of E){let p=e.u===here?e.path:e.v===here?[...e.path].reverse():null;if(!p)throw Error("not cyclic edge list");if(first===null){first=p[0]}else append(sub(last,p[0]));append(p);last=p.at(-1);here=e.u===here?e.v:e.u}
if(here!==start)throw Error("not closed");append(sub(last,first));if(walk.at(-1)!==walk[0])throw Error("not physical closed");walk.pop();if(new Set(walk).size!==walk.length||walk.length<3)throw Error("not simple physical cycle");let k=Math.floor((walk.length-1)/2);if(k<1||![1,2].includes(walk.length-2*k))throw Error("wrong menu");return{walk,altA:walk.slice(0,k+1),altB:[walk[0],...walk.slice(k).reverse()]}}
function pack(rails,ears,B,window){let{bins,which}=buildBins(rails,B),edges=ears.map(path=>({path,u:which.get(path[0])[0],v:which.get(path.at(-1))[0]})),part=partition(bins.length,edges,window),remaining=part.kept,cs=[],used=new Set();while(remaining.length>=2*bins.length){let E=cycle(bins.length,remaining);if(!E)throw Error("missing cycle");let usedBins=new Set(E.flatMap(e=>[e.u,e.v]));let l=lift(E,bins,which);for(let u of l.walk){if(used.has(u))throw Error("shared vertex");used.add(u)}cs.push({edges:E.length,physical:l.walk.length,diff:Math.abs(l.altA.length-l.altB.length),walk:l.walk});remaining=remaining.filter(e=>!usedBins.has(e.u)&&!usedBins.has(e.v));}
return{bins:bins.length,removedBins:part.dead.size,removedCutEdges:edges.length-part.kept.length,cycles:cs,remaining:remaining.length,maxHeight:part.maxHeight}}
let seed=0x187ab;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function randShuffle(a){for(let i=a.length-1;i;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
let stats={tests:0,ears:0,cycles:0,cycleSites:0,unitDifferences:0,twoDifferences:0,maxBinCycle:0,maxCycle:0,partitionTests:0,partitionEdges:0,partitionRemoved:0};
for(let t=0;t<300;t++){let rails=[],ears=[],n=0,B=24+rnd(16),r=8+rnd(12);for(let i=0;i<r;i++)rails.push(Array.from({length:60+rnd(20)},()=>n++));let ends=randShuffle(Array.from({length:n},(_,i)=>i));for(let i=1;i<ends.length;i+=2){let p=2+rnd(8);ears.push([ends[i-1],...Array.from({length:p-1},()=>n++),ends[i]])}
let adjacent=new Set();let mark=(a,b)=>adjacent.add(Math.min(a,b)+":"+Math.max(a,b));for(let p of [...rails,...ears])for(let j=1;j<p.length;j++)mark(p[j-1],p[j]);let result=pack(rails,ears,B,n*n);stats.tests++;stats.ears+=ears.length;
for(let c of result.cycles){stats.cycles++;stats.cycleSites+=c.physical;stats.maxBinCycle=Math.max(stats.maxBinCycle,c.edges);stats.maxCycle=Math.max(stats.maxCycle,c.physical);if(c.diff===1)stats.unitDifferences++;else if(c.diff===2)stats.twoDifferences++;else throw Error("bad difference");for(let j=0;j<c.walk.length;j++){let a=c.walk[j],b=c.walk[(j+1)%c.walk.length];if(!adjacent.has(Math.min(a,b)+":"+Math.max(a,b)))throw Error("not actual edge")}}
}
// Force many noninitial preorder windows with arbitrary multigraphs.
// Their physical paths are not needed for this independent topology check.
for(let t=0;t<400;t++){let v=42+rnd(100),e=[];for(let i=1;i<v;i++)e.push({u:i,v:rnd(i)});for(let i=0;i<v*2;i++)e.push({u:rnd(v),v:rnd(v)});let w=5+rnd(15),p=partition(v,e,w);if(p.dead.size>p.groups*p.maxHeight)throw Error("boundary count");stats.partitionTests++;stats.partitionEdges+=e.length;stats.partitionRemoved+=p.dead.size;}

// Exercise the simple compressed graph branch without any loops or parallel links.
stats.simpleCases=0;stats.simpleCycles=0;stats.simpleMax=0;
for(let t=0;t<300;t++){let v=12+rnd(40),B=16,n=0,rails=Array.from({length:v},()=>Array.from({length:B},()=>n++)),idx=Array(v).fill(0),ears=[];let E=[];for(let i=0;i<v;i++)for(let j=1;j<=4;j++)E.push([i,(i+j)%v]);for(let [u,w] of randShuffle(E)){let p=2+rnd(7);ears.push([rails[u][idx[u]++],...Array.from({length:p-1},()=>n++),rails[w][idx[w]++]])}
let result=pack(rails,ears,B,n*n);stats.simpleCases++;for(let c of result.cycles){if(c.edges<3)throw Error("not simple logical cycle");stats.simpleCycles++;stats.simpleMax=Math.max(stats.simpleMax,c.edges)}
}
// A simple 4-regular circulant: the BFS shortcut must use a longer cycle.
const R=Array.from({length:13},(_,i)=>Array.from({length:8},(_,j)=>8*i+j)),I=Array(13).fill(0),E=[];let next=104;
for(let i=0;i<13;i++)for(let j of [1,5]){const k=(i+j)%13;E.push([R[i][I[i]++],next++,R[k][I[k]++]])}
let res=pack(R,E,8,99999);if(!res.cycles.length||res.cycles[0].edges<3)throw Error("BFS example");
stats.bfsExample=res.cycles[0].edges;
console.log(JSON.stringify(stats,null,2));