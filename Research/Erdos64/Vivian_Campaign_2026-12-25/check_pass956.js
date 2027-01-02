// Pass956: exact repair sets, simple star/edge replacement and literal cycle lifts.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=956,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let fixtures=0,repairs=0,legal=0,degreeChecks=0,cycles=0,lifts=0,oneLock=0,forcedPairs=0,stringPathTypes=0;
const key=(x,y)=>x<y?x+":"+y:y+":"+x;
function graph(n,edges){let adj=Array.from({length:n},()=>[]);for(let [x,y] of edges){adj[x].push(y);adj[y].push(x)}return adj}
function paths(adj,s,t,allowed){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&allowed.has(w)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function cycleList(adj,allowed){let out=[];for(let s of allowed){const dfs=(v,U,p)=>{for(let w of adj[v]){if(w===s&&p.length>=3&&p[1]<v)out.push(p);else if(w>s&&allowed.has(w)&&!U.has(w)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}}};dfs(s,new Set([s]),[s])}return out}
function run(tr){let f=6+tr%2,N=f+6,edges=[];for(let i=0;i<f;i++)edges.push([i,(i+1)%f]);if(tr%3===0)edges.push([1,4]);let owners=[];
 for(let k=0;k<3;k++){let Z=[f+2*k,f+2*k+1],M=[];for(let i=0;i<f;i++)if(rnd()<.38)M.push(i);if(M.length<2)M=[k,(k+2)%f];edges.push(Z);for(let i=0;i<M.length;i++)edges.push([Z[i%2],M[i]]);owners.push({Z,M})}
 let original=graph(N,edges),V=new Set(Array.from({length:N},(_,i)=>i));fixtures++;
 for(let mask=1;mask<8;mask++){let selected=owners.filter((_,i)=>mask&(1<<i)),gone=new Set(selected.flatMap(o=>o.Z)),base=edges.filter(([x,y])=>!gone.has(x)&&!gone.has(y)),adjB=graph(N,base),affected=new Set(selected.flatMap(o=>o.M)),L=new Set([...affected].filter(v=>original[v].length>=3&&adjB[v].length===2));
 for(let v of affected)if(adjB[v].length>=2&&original[v].length>=3)assert(L.has(v)===(adjB[v].length===2),"exact repair set");
 let newEdges=new Map(),star=new Map(),vertices=new Set([...V].filter(v=>!gone.has(v))),replace=[];
 for(let i=0;i<selected.length;i++){let o=selected[i],M=o.M;let useStar=M.length>=3&&(tr+i+mask)%2===0;
 if(useStar){let c=N+i;star.set(c,o);vertices.add(c);for(let x of M)replace.push([c,x]);}
 else{let x=M[0],y=M[1];if(!adjB[x].includes(y)&&!newEdges.has(key(x,y))){newEdges.set(key(x,y),o);replace.push([x,y])}}
 }
 let adj=graph(N+3,[...base,...replace]),cover=new Set([...affected].filter(v=>adj[v].length>adjB[v].length));repairs++;
 for(let v of affected){assert((adj[v].length>=3)===(adjB[v].length>=3||cover.has(v)),"degree repair equivalence");degreeChecks++}
 if([...L].every(v=>cover.has(v)))legal++;
 for(let p of cycleList(adj,vertices)){cycles++;let expanded=[];for(let i=0;i<p.length;i++){let x=p[i],y=p[(i+1)%p.length];if(star.has(x))continue;expanded.push(x);
 let o=null,end=y;if(star.has(y)){o=star.get(y);end=p[(i+2)%p.length]}else if(newEdges.has(key(x,y)))o=newEdges.get(key(x,y));
 if(o){let q=paths(original,x,end,new Set([...o.Z,x,end])).find(q=>q.length>=3);assert(q&&q.length>=3,"physical proper lift");expanded.push(...q.slice(1,-1))}}
 assert(new Set(expanded).size===expanded.length&&expanded.every((v,i)=>original[v].includes(expanded[(i+1)%expanded.length])),"simple literal lift");lifts++}
 // One-lock choice: confirm all nonadjacent partners repair exactly that owner.
 if(selected.length===1){let o=selected[0];if(L.size===1){oneLock++;let c=[...L][0];for(let d of o.M)if(c!==d&&!adjB[c].includes(d)){forcedPairs++;let a2=graph(N,[...base,[c,d]]);assert(a2[c].length>=3,"single private lock repaired");let externalPaths=paths(adjB,c,d,new Set([...V].filter(v=>!gone.has(v))));for(let q of externalPaths){assert(a2[c].includes(d)&&q.length>=3,"new cycle correspondence")}}}}
 }
}
for(let tr=0;tr<150;tr++)run(tr);
for(let n=5;n<=14;n++){let edge=[];for(let i=0;i<n;i++)edge.push([i,i+1]);edge.push([0,n+1],[n+1,n]);let adj=graph(n+2,edge),V=new Set(Array.from({length:n+2},(_,i)=>i));for(let i=1;i<n;i++)for(let j=i+1;j<n;j++){let span=j-i;let P=paths(adj,i,j,V);assert(P.map(q=>q.length-1).sort((a,b)=>a-b).join(",")===[span,n-span+2].sort((a,b)=>a-b).join(","),"exact string local/wrap alternatives");stringPathTypes++}}
console.log(JSON.stringify({fixtures,repairs,legal,degreeChecks,cycles,lifts,oneLock,forcedPairs,stringPathTypes}));
