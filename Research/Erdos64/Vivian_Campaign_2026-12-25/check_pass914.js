// Pass 914: actual small packing support and retained-cut controls.
// Small artificial graphs (not claimed dyadic-free or degree-minimum).
const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=20270102;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return seed%n}
function graph(n,k){const g=Array.from({length:n+k},()=>new Set),edge=(i,j)=>{g[i].add(j);g[j].add(i)};for(let i=1;i<n;i++)edge(i,rnd(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(7)===0)edge(i,j);for(let j=n;j<n+k;j++){edge(j,rnd(n));if(rnd(3)===0)edge(j,rnd(n))}return g}
function paths(g,n,x,y){const out=[],vis=new Set([x]);function dfs(v,p){if(v===y){out.push(p);return}for(const w of g[v])if(!vis.has(w)&&(w<n||w===y)){vis.add(w);dfs(w,[...p,w]);vis.delete(w)}}dfs(x,[x]);return out}
function comps(g,n,S){const vis=new Set(S),out=[];for(let i=0;i<n;i++)if(!vis.has(i)){const c=[i];vis.add(i);for(let t=0;t<c.length;t++)for(const w of g[c[t]])if(w<n&&!vis.has(w)){vis.add(w);c.push(w)}out.push(c)}return out}
function labels(g,n,c){return new Set(c.flatMap(v=>[...g[v]].filter(w=>w>=n)))}
let fixtures=0,pathsN=0,packN=0,cutChecks=0,losses=0,joined=0;
for(let iter=0;iter<220;iter++){
 const n=3+rnd(5),k=3+rnd(5),g=graph(n,k),all=[],ds=Array.from({length:k},()=>Array(k).fill(Infinity));
 const masks=new Map();
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){const ps=paths(g,n,n+i,n+j);for(const p of ps){all.push(p);const m=p.slice(1,-1).reduce((a,b)=>a|(1<<b),0);if(!masks.has(m))masks.set(m,p)}ds[i][j]=ds[j][i]=Math.min(...ps.map(p=>p.length-1))}
 const dp=Array(1<<n).fill(null);dp[0]=[];for(let m=0;m<dp.length;m++)if(dp[m]!==null)for(const [q,p] of masks)if(!(m&q)){const s=m|q;if(dp[s]===null||dp[s].length<dp[m].length+1)dp[s]=[...dp[m],p]}
 const pack=dp.filter(x=>x!==null).reduce((a,b)=>a.length>=b.length?a:b),q=pack.length;
 const S=new Set(pack.flatMap(p=>p.slice(1,-1))),X0=new Set(pack.flatMap(p=>[p[0],p.at(-1)])),X=new Set(X0),H=new Set(),off=comps(g,n,S);
 // All ordinary off-packing comps see at most one label.
 for(const c of off)ok(labels(g,n,c).size<=1,'packing augmentation');
 for(const p of pack){
  const ps=new Set(p.slice(1,-1)),hit=new Map();
  for(let l=n;l<n+k;l++)if(!X0.has(l)){
   const land=new Set([...g[l]].filter(v=>ps.has(v)));
   for(const c of off)if(labels(g,n,c).has(l))for(const v of c)for(const w of g[v])if(ps.has(w))land.add(w);
   if(land.size)hit.set(l,land)
  }
  if(hit.size===1)X.add([...hit.keys()][0]);
  if(hit.size>=2){const v=new Set([...hit.values()].flatMap(x=>[...x]));ok(v.size===1,'packing augmentation common hit');H.add([...v][0])}
 }
 ok(H.size<=q&&X.size<=3*q,'packing size');const cs=comps(g,n,H);
 for(const c of cs){const L=labels(g,n,c);if([...L].some(x=>!X.has(x)))ok(L.size===1,'universal contact concentration')}
 let D=0,cut=null;
 for(let m=1;m<(1<<k)-1;m++){let d=Infinity;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if((m>>i&1)!==(m>>j&1))d=Math.min(d,ds[i][j]);if(d>D){D=d;cut=m}cutChecks++}
 const Q=all.find(p=>p.length-1===D&&(cut>>(p[0]-n)&1)!==(cut>>(p.at(-1)-n)&1));
 ok(!!Q,'chosen real min');X.add(Q[0]);X.add(Q.at(-1));const QS=new Set(Q.slice(1,-1));
 for(const c of cs)if(c.some(v=>QS.has(v)))for(const l of labels(g,n,c))X.add(l);
 ok(X.size<=4*q+3,'bounded labels');
 const keep=new Set(H);for(const c of cs)if([...labels(g,n,c)].every(x=>X.has(x)))for(const v of c)keep.add(v);
 ok([...QS].every(v=>keep.has(v)),'preserved Q');
 const connected=new Set([Q[1]]),queue=[Q[1]];for(let i=0;i<queue.length;i++)for(const w of g[queue[i]])if(keep.has(w)&&!connected.has(w)){connected.add(w);queue.push(w)}
 const used=labels(g,n,[...connected]);ok([...used].every(x=>X.has(x))||[...connected].some(x=>H.has(x)),'boundary set');
 for(const v of connected)if(!H.has(v))ok([...g[v]].every(x=>connected.has(x)||X.has(x)),'ordinary stars');
 ok([...QS].every(v=>connected.has(v)),'connected Q');
 for(const u of connected)if([...g[u]].some(x=>!connected.has(x)&&!X.has(x))){ok(H.has(u),'loss at separator');losses++}
 joined+=connected.size;pathsN+=all.length;packN+=q;fixtures++;
}
console.log('fixtures',fixtures,'proper paths',pathsN,'packing paths',packN,'true cut minima',cutChecks);
console.log('retained vertices',joined,'actual damaged hub sites',losses);
console.log('PASS: actual concentration and retained-cut geometry; signed theorem not sampled.');
