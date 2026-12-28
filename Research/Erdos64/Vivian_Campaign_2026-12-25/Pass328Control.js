// Pass 328 independent finite controls. Synthetic graphs, not counterexamples.
let seed=32820261228>>>0;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function assert(x,msg){if(!x)throw Error(msg)}
function adj(n,edges){let a=Array.from({length:n},()=>new Set());for(let [u,v] of edges){a[u].add(v);a[v].add(u)}return a}
function edges(a){return a.flatMap((s,u)=>[...s].filter(v=>u<v).map(v=>[u,v]))}
function comp(a,ban=new Set()){let seen=new Set(ban),out=[];for(let i=0;i<a.length;i++){if(seen.has(i))continue;let q=[i];seen.add(i);for(let u of q)for(let v of a[u])if(!seen.has(v)){seen.add(v);q.push(v)}out.push(q)}return out}
function induced(a,vs){let ix=new Map(vs.map((v,i)=>[v,i]));return vs.map(u=>new Set([...a[u]].filter(v=>ix.has(v)).map(v=>ix.get(v))))}
function expansion(a){let n=a.length,best=Infinity;for(let mask=1;mask<(1<<n);mask++){let s=0;for(let i=0;i<n;i++)s+=(mask>>i)&1;if(s>n/2)continue;let t=0;for(let j=0;j<n;j++)if(!(mask>>j&1)&&[...a[j]].some(i=>mask>>i&1))t++;best=Math.min(best,t/s)}return best}
function blocks(a){let tin=Array(a.length).fill(-1),lo=[],time=0,st=[],out=[];function dfs(u,p){tin[u]=lo[u]=time++;for(let v of a[u]){if(v===p)continue;if(tin[v]<0){st.push([u,v]);dfs(v,u);lo[u]=Math.min(lo[u],lo[v]);if(lo[v]>=tin[u]){let b=new Set(),e;do{e=st.pop();b.add(e[0]);b.add(e[1])}while(e[0]!==u||e[1]!==v);out.push([...b])}}else if(tin[v]<tin[u]){st.push([u,v]);lo[u]=Math.min(lo[u],tin[v])}}}for(let i=0;i<a.length;i++)if(tin[i]<0)dfs(i,-1);return out}
function is3conn(a){if(a.length<4)return false;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(comp(a,new Set([i,j])).length>1)return false;return true}
function dist(a,u,v,e){let q=[u],d=Array(a.length).fill(-1);d[u]=0;for(let x of q)for(let y of a[x]){if((x===e[0]&&y===e[1])||(x===e[1]&&y===e[0]))continue;if(d[y]>=0)continue;d[y]=d[x]+1;q.push(y)}return d[v]}
let counts={graphs:0,blockExpansion:0,detours:0,centroids:0,paidBranches:0,bridgeForests:0,tokenTransitions:0,chargedPaths:0};
for(let trial=0;trial<1100;trial++){
 let n=4+Math.floor(rand()*8),es=[];for(let i=1;i<n;i++)es.push([i,Math.floor(rand()*i)]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand()<.16)es.push([i,j]);let a=adj(n,es),alpha=expansion(a),bs=blocks(a);counts.graphs++;
 for(let b of bs){let ba=induced(a,b),be=expansion(ba);assert(be+1e-10>=alpha/(1+alpha),"block expansion");counts.blockExpansion++;
 if(b.length>=3)for(let e of edges(ba)){let d=dist(ba,e[0],e[1],e);assert(d>=2&&d+1<=32*(1+Math.ceil(Math.log2(b.length)))/be,"detour");counts.detours++}}
 // Either a block or articulation has all branches of order <= n/2.
 let exists=false;for(let b of bs){let branches=comp(a,new Set(b));if(branches.some(u=>u.length>n/2))continue;let delta=Math.max(...a.map(x=>x.size));assert(b.length*(1+delta/alpha)+1e-9>=n,"centroid mass");for(let u of branches)assert(u.length<=1/alpha+1e-9,"centroid branch");exists=true}
 for(let v=0;v<n;v++){let branches=comp(a,new Set([v]));if(branches.length<2||branches.some(u=>u.length>n/2))continue;assert(n<=1+a[v].size/alpha+1e-9,"articulation centroid mass");exists=true}
 assert(exists,"centroid exists");counts.centroids++;
}
for(let trial=0;trial<850;trial++){
 let n=5+Math.floor(rand()*7),es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand()<.45)es.push([i,j]);let a=adj(n,es);if(!is3conn(a))continue;let D=new Set([Math.floor(rand()*n),Math.floor(rand()*n)]);for(let W of comp(a,D)){let wa=induced(a,W),alpha=W.length>1?expansion(wa):1,wt=W.reduce((s,u)=>s+[...a[u]].filter(v=>D.has(v)).length,0),bs=blocks(wa);for(let b of bs){let branches=comp(wa,new Set(b));let used=0;for(let u of branches){assert(u.some(i=>[...a[W[i]]].some(v=>D.has(v))),"branch needs boundary contact");used++;counts.paidBranches++}assert(used<=wt,"branch count")}
 let bridges=bs.filter(b=>b.length===2).length;assert(bridges<=2*wt,"bridge count");counts.bridgeForests++}
}
for(let i=0;i<20000;i++){
 let delta=3+Math.floor(rand()*30),C=8+Math.floor(rand()*64),t=1+Math.floor(rand()*100),Q=1+delta*C,h=Math.max(2*C,2*Q)+Math.floor(rand()*1000000),removed=1+Math.floor(rand()*C*t),ts=t+delta*removed,childH=Math.floor(h/(2*Q));assert(h*t-(childH*ts)>=removed,"potential charge");counts.tokenTransitions++;
 let hs=2+Math.floor(rand()*500),sum=0;while(hs>=1){sum+=1/(hs*hs);hs-=1+Math.floor(rand()*5)}assert(sum<2,"sparse path charge");counts.chargedPaths++;
}
console.log(JSON.stringify({seed:32820261228,counts,status:"PASS",scope:"finite block, detour, boundary and potential controls; not a Lean proof or numerical ceiling"}));
