// Pass957: edge-age filtration, rank equality, min-cost two-fan edge heights, and high-window rank.
let seed=957;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
const assert=(x,s)=>{if(!x)throw Error(s)};
let hosts=0,thresholds=0,rankChecks=0,edgeChecks=0,volumeChecks=0,windows=0,excursions=0,oneRank=0;
function rank(vs){let B=new Map;for(let x of vs){while(x){let i=x.toString(2).length-1;if(B.has(i))x^=B.get(i);else{B.set(i,x);break}}}return B.size}
function fan(n,edges,x,y){
 const S=2*n,T=S+1,N=T+1,A=Array.from({length:N},()=>[]);
 const arc=(v,w,cap,cost)=>{let f={w,cap,cost,rev:A[w].length},r={w:v,cap:0,cost:-cost,rev:A[v].length};A[v].push(f);A[w].push(r)};
 for(let v=0;v<n;v++)arc(2*v,2*v+1,1,0);
 for(let [v,w,c] of edges){if(v!==0&&v!==1)arc(2*v+1,2*w,1,c);if(w!==0&&w!==1)arc(2*w+1,2*v,1,c)}
 arc(S,2*x,1,0);arc(S,2*y,1,0);arc(1,T,1,0);arc(3,T,1,0);
 let cost=0;for(let f=0;f<2;f++){let D=Array(N).fill(Infinity),prev=Array(N).fill(null);D[S]=0;
 for(let z=0;z<N-1;z++){let changed=false;for(let v=0;v<N;v++)if(D[v]!==Infinity)for(let i=0;i<A[v].length;i++){let e=A[v][i];if(e.cap&&D[e.w]>D[v]+e.cost){D[e.w]=D[v]+e.cost;prev[e.w]=[v,i];changed=true}}if(!changed)break}
 if(!prev[T])return Infinity;cost+=D[T];let v=T,steps=0;while(v!==S){let [u,i]=prev[v],e=A[u][i];e.cap--;A[v][e.rev].cap++;v=u;assert(++steps<=N,"flow predecessor loop")}
 }return cost
}
function run(n,edges){
 let adj=Array.from({length:n},()=>[]);for(let i=0;i<edges.length;i++){let [x,y,w]=edges[i];adj[x].push([y,i,w]);adj[y].push([x,i,w])}
 let ps=[];const dfs=(v,U,m,c,p,es)=>{if(v===1){ps.push({m,c,p,es});return}for(let [w,id,h] of adj[v])if(!(U&(1<<w)))dfs(w,U|(1<<w),m|(1n<<BigInt(id)),c+h,[...p,w],[...es,id])};dfs(0,1,0n,0,[0],[]);
 if(!ps.length)return;hosts++;ps.sort((x,y)=>x.c-y.c);let d=ps[0].c,mu=Array(n).fill(Infinity),height=Array(edges.length).fill(Infinity);
 for(let P of ps){for(let v of P.p)mu[v]=Math.min(mu[v],P.c);for(let i of P.es)height[i]=Math.min(height[i],P.c)}
 for(let i=0;i<edges.length;i++){let [x,y,w]=edges[i];assert(fan(n,edges,x,y)+w===height[i],"minimum-cost two-fan edge height");edgeChecks++}
 for(let P of ps){let variation=d;for(let i=1;i<P.p.length;i++)variation+=Math.max(0,mu[P.p[i]]-mu[P.p[i-1]]);assert(variation<=P.c,"Euclid variation audit");volumeChecks++}
 let union=0n,ls=[],ages=[],oldRank=0;
 for(let i=0;i<ps.length;i++){let P=ps[i];union|=P.m;ls.push(P.m^ps[0].m);if(i+1<ps.length&&ps[i+1].c===P.c)continue;
 let V=new Set(),E=0;for(let j=0;j<edges.length;j++)if(union&(1n<<BigInt(j))){V.add(edges[j][0]);V.add(edges[j][1]);E++}
 let rr=rank(ls),dim=E-V.size+1;assert(rr===dim,"low physical edge hull rank");assert(dim>=oldRank,"monotone rank");oldRank=dim;ages.push({a:P.c,union,V,dim});thresholds++;rankChecks++}
 for(let level of ages){let a=level.a,F=level.V,off=ps.filter(P=>P.p.some(v=>!F.has(v)));if(!off.length)continue;
 let m=Math.min(...off.map(P=>P.c)),delta=m-a-1,b=m+delta,high=off.filter(P=>P.c<=b),vectors=new Set(),r=ages.filter(A=>A.a<=b).at(-1).dim-level.dim;
 for(let P of high){let segments=0,exc=0n;for(let i=1;i<P.p.length;i++){if(!F.has(P.p[i])&&F.has(P.p[i-1]))segments++;if(!F.has(P.p[i])||!F.has(P.p[i-1]))exc|=1n<<BigInt(P.es[i-1])}assert(segments===1,"single exterior linear window");assert((exc&level.union)===0n&&exc!==0n,"actual new excursion edges");vectors.add(exc.toString());excursions++}
 assert(BigInt(vectors.size)<(1n<<BigInt(r)),"outside rank cap");if(r===1){assert(vectors.size===1,"rank one unique real excursion");oneRank++}windows++;
 }
}
for(let tr=0;tr<1100;tr++){let n=5+tr%5,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.34)edges.push([i,j,Math.floor(rnd()*8)]);run(n,edges)}
// All unweighted simple labelled graphs on 5 vertices, including disconnected cases.
for(let mask=0;mask<(1<<10);mask++){let id=0,edges=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++,id++)if(mask&(1<<id))edges.push([i,j,1]);run(5,edges)}
// A series chain of genuine private long detours with exact rank increments.
for(let n=3;n<=7;n++){let edges=[],N=n+1;for(let i=0;i<n;i++){edges.push([i,i+1,1]);let x=N++,y=N++;edges.push([i,x,1],[x,y,i+2],[y,i+1,1])}
 // terminal convention: rename last rail vertex 1, old vertex 1 -> n.
 let e=edges.map(([x,y,w])=>[x===n?1:x===1?n:x,y===n?1:y===1?n:y,w]);run(N,e)}
console.log(JSON.stringify({hosts,thresholds,rankChecks,edgeChecks,volumeChecks,windows,excursions,oneRank}));
