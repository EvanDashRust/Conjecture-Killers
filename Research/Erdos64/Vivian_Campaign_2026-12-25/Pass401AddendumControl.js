// Adaptive tip and average-conflict controls for Pass 401 addendum.
function run(){
let seed=40199;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function rng(n){return Array.from({length:n},(_,i)=>i)}
function select(E){let n=E.length,own=new Map(E.map((e,i)=>[e.v,i])),out=E.map((e,i)=>{
let tip=e.a;if(own.has(tip)&&!own.has(e.b))tip=e.b;else if(tip===e.v)tip=e.b;
ok(tip!==e.v,"self");return tip});
const arrow=i=>own.get(out[i])??-1;
let cycles=0;
for(;;){let found;
for(let i=0;i<n&&!found;i++){let seen=new Map,Q=[],v=i;while(v>=0&&!seen.has(v)){seen.set(v,Q.length);Q.push(v);v=arrow(v)}if(v>=0)found=Q.slice(seen.get(v))}
if(!found)break;
let i=found[0],next=out[i]===E[i].a?E[i].b:E[i].a,j=own.get(next);
ok(j!==undefined&&j!==i&&!found.includes(j),"outside redirect");
ok(!rng(n).some(v=>arrow(v)===j),"free indegree");
out[i]=next;cycles++}
let adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++){let j=arrow(i);if(j>=0){adj[i].push(j);adj[j].push(i)}}
let color=Array(n).fill(-1);for(let i=0;i<n;i++)if(color[i]<0){color[i]=0;let q=[i];for(let v of q)for(let u of adj[v]){if(color[u]<0){color[u]=1-color[v];q.push(u)}else ok(color[v]!==color[u],"bipartite")}}
let c=color.filter(x=>x===0).length,keep=rng(n).filter(i=>color[i]===(c>=n-c?0:1)),used=new Set;
for(let i of keep){for(let v of [E[i].v,out[i]]){ok(!used.has(v),"disjoint tips");used.add(v)}}
ok(2*keep.length>=n,"half");return {keep:keep.map(i=>[E[i].v,out[i]]),cycles}}
let rows=0,cy=0,adjusted=0,tripodRows=0,tripods=0;
for(let t=0;t<3000;t++){let n=2+rand(50),pool=rng(4*n);for(let j=pool.length-1;j>0;j--){let k=rand(j+1);[pool[j],pool[k]]=[pool[k],pool[j]]}
let E=rng(n).map(i=>({v:i,a:pool[2*i],b:pool[2*i+1]}));let s=select(E);rows++;cy+=s.cycles;adjusted+=s.keep.length}
for(let m=2;m<=100;m++){let E=rng(2*m).map(i=>i<m?{v:i,a:(i+1)%m,b:m+i}:{v:i,a:2*m+2*(i-m),b:2*m+2*(i-m)+1});let s=select(E);ok(s.cycles>=1,"forced cycle");rows++;cy+=s.cycles;adjusted+=s.keep.length}
for(let t=0;t<2000;t++){let n=10+rand(70),pool=rng(8*n);for(let j=pool.length-1;j>0;j--){let k=rand(j+1);[pool[j],pool[k]]=[pool[k],pool[j]]}
let E=rng(n).map(i=>({v:pool[2*i],w:pool[2*i+1]})).filter(e=>e.v>0&&Math.abs(e.v-e.w)>1);
let s=E.map(e=>[e.v,e.w,e.v-1,e.v+1]),edges=0,g=s.map(()=>new Set);
for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++)if(s[i].some(x=>s[j].includes(x))){edges++;g[i].add(j);g[j].add(i)}
ok(edges<=3*s.length,"average bound");let A=new Set(rng(s.length)),T=[];
while(A.size){let v=[...A].reduce((u,v)=>[...g[u]].filter(w=>A.has(w)).length<=[...g[v]].filter(w=>A.has(w)).length?u:v);T.push(v);A.delete(v);for(let w of g[v])A.delete(w)}
ok(7*T.length>=s.length,"one seventh");tripodRows++;tripods+=T.length}
return {rows,redirectedCycles:cy,adjusted,tripodRows,tripods,note:"Synthetic support controls only."}}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));