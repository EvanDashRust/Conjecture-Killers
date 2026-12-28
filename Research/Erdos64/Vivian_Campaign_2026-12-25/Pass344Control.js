"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=344064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function graph(n,E){let g=Array.from({length:n},()=>[]);for(const [u,v] of E){assert(u!==v&&!g[u].includes(v),"not simple");g[u].push(v);g[v].push(u)}return g}
function bfs(g,s){let d=Array(g.length).fill(-1),q=[s];d[s]=0;for(let i=0;i<q.length;i++)for(const v of g[q[i]])if(d[v]<0){d[v]=d[q[i]]+1;q.push(v)}return d}
function slot(n,E){let g=graph(n,E),s=0,t=n-1,du=bfs(g,s),dv=bfs(g,t),d=du[t],R=Math.max(...du.map((v,i)=>Math.min(v,dv[i]))),p=0,positions=Array(n).fill(-1);
 function go(v,V,L){if(v===t){p=Math.max(p,L.length-1);L.forEach((x,i)=>{if(positions[x]<0)positions[x]=i});return}for(let x of g[v])if(!(V>>x&1))go(x,V|1<<x,[...L,x]);}
 go(s,1,[s]);assert(positions.every(x=>x>=0),"off through support");let mu=Math.min(p,d+2*R),coords=mu===p?positions:du.map((x,i)=>i===0?0:i===t?mu:x<=dv[i]?R:mu-R);coords[0]=0;coords[t]=mu;for(let i=0;i<n;i++)assert(du[i]<=coords[i]&&dv[i]<=mu-coords[i],"port distance majorant");
 return {n,E,d,R,p,mu,coords}}
let stats={fixtures:0,slots:0,shorterThanMax:0,deleted:0,components:0,pairs:0,crossSlot:0,factorTwoNeeded:0,maxRatio:0};
function run(n,records,cutProb,forceNoCut=false){
 let A=[],nextA=n,nextP=n,rec=[];
 for(const rec0 of records){let {u,v,S}=rec0;let sa=[u],sp=[u];for(let i=1;i<S.mu;i++)sa.push(nextA++);sa.push(v);for(let j=1;j<S.n-1;j++)sp.push(nextP++);sp.push(v);
  let deleted=false;for(let i=0;i<sa.length-1;i++)if(!forceNoCut&&rnd(cutProb)===0)deleted=true;else A.push([sa[i],sa[i+1]]);
  rec.push({S,sa,sp,deleted});stats.slots++;if(S.mu<S.p)stats.shorterThanMax++;if(deleted)stats.deleted++;}
 const E=[],mp=Array(nextP).fill(-1),owner=Array(nextP).fill(-1);for(let i=0;i<n;i++)mp[i]=i;
 rec.forEach(({S,sa,sp,deleted},j)=>{if(deleted)return;for(let i=1;i<S.n-1;i++){mp[sp[i]]=sa[S.coords[i]];owner[sp[i]]=j}for(const [u,v] of S.E)E.push([sp[u],sp[v]])});
 const g=graph(nextP,E),h=graph(nextA,A),D=Array(nextA).fill(-1);
 for(let u=0;u<nextA;u++)if(D[u]<0){const conn=bfs(h,u).map((d,i)=>d>=0?i:-1).filter(i=>i>=0),diam=Math.max(...conn.map(v=>Math.max(...bfs(h,v))));for(let v of conn)D[v]=diam;stats.components++;}
 for(let u=0;u<g.length;u++)if(mp[u]>=0){let dist=bfs(g,u),ad=bfs(h,mp[u]);for(let v=u+1;v<g.length;v++)if(mp[v]>=0&&dist[v]>=0){assert(ad[mp[v]]>=0,"physical to auxiliary component");assert(dist[v]<=2*D[mp[u]],"diameter transfer");stats.pairs++;if(owner[u]!==owner[v]||owner[u]===-1){assert(dist[v]<=ad[mp[v]],"cross slot metric");stats.crossSlot++}if(dist[v]>D[mp[u]])stats.factorTwoNeeded++;if(D[mp[u]])stats.maxRatio=Math.max(stats.maxRatio,dist[v]/D[mp[u]]);}}
 stats.fixtures++;
}
for(let z=0;z<1200;z++){let n=3+rnd(5),E=[],used=new Set();for(let i=0;i<n;i++){let j=(i+1)%n,u=Math.min(i,j),v=Math.max(i,j);used.add(u*n+v);E.push([u,v]);}for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!used.has(i*n+j)&&rnd(4)===0)E.push([i,j]);
 let rec=E.map(([u,v])=>{let m=2+rnd(6),es=m===2?[[0,1]]:Array.from({length:m},(_,i)=>[i,(i+1)%m]);for(let i=0;i<m;i++)for(let j=i+2;j<m;j++)if(!(i===0&&j===m-1)&&rnd(3)===0)es.push([i,j]);return {u,v,S:slot(m,es)};});run(n,rec,3+rnd(16),z%2===0);}
 // Two parallel physical length-10 paths inside one slot, plus outside two-edge return.
 const R=10,n=2*R,E=Array.from({length:n},(_,i)=>[i,(i+1)%n]); // relabel vertex R as last to mark antipodes
 const perm=i=>i===R?n-1:i===n-1?R:i;
 run(3,[{u:0,v:1,S:slot(n,E.map(([x,y])=>[perm(x),perm(y)]))},{u:0,v:2,S:slot(2,[[0,1]])},{u:1,v:2,S:slot(2,[[0,1]])}],10,true);
assert(stats.factorTwoNeeded>0,"same-slot factor control");console.log(JSON.stringify(stats,null,2));