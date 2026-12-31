// Pass 673: independent finite controls for maximal-level density,
// two-sided localization, and three-crossing theta extraction.
// Fixtures need not be dyadic-free; they do not test the signed-charge theorem.
let seed=673; function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function assert(b,msg){if(!b)throw Error(msg)}
function density(m,j){let best=0;for(let r=1;r<=m.length+1;r++){let s=0;for(let i=Math.max(0,j-r);i<=Math.min(m.length-1,j+r);i++)s+=m[i];best=Math.max(best,s/(2*r+1))}return best}
let densityCases=0,goodTotal=0,badTotal=0;
for(let trial=0;trial<500;trial++){
 const d=8+rnd(60), M=d+rnd(30), mass=Array.from({length:M+1},()=>rnd(60));for(let j=0;j<=d;j++)mass[j]++;if(trial%3===0)mass[rnd(d+1)]+=100000; if(trial%7===0)for(let k=0;k<3;k++)mass[rnd(d+1)]+=50000;
 const n=mass.reduce((a,b)=>a+b,0),rho=12*n/d;let good=0,bad=0;
 for(let j=2;j<d;j++)if(density(mass,j)<=rho+1e-9)good++;else bad++;
 assert(bad<=d/4,"maximal weak bound");assert(good>=d/2,"many interior good levels");
 densityCases++;goodTotal+=good;badTotal+=bad;
}
function bfs(adj,s,allowed){const par=Array(adj.length).fill(-2),dist=Array(adj.length).fill(Infinity);if(!allowed(s))return {par,dist};let q=[s];par[s]=-1;dist[s]=0;for(let i=0;i<q.length;i++)for(const v of adj[q[i]])if(allowed(v)&&par[v]===-2){par[v]=q[i];dist[v]=dist[q[i]]+1;q.push(v)}return {par,dist}}
function path(b,t){assert(b.par[t]!==-2,"unreachable");let p=[];for(let v=t;v!==-1;v=b.par[v])p.push(v);return p.reverse()}
function treeArms(adj,f,tips,allowed){
 const B=bfs(adj,tips[0],allowed),p=path(B,tips[1]),q=path(B,tips[2]);let h=0;while(h+1<p.length&&h+1<q.length&&p[h+1]===q[h+1])h++;
 const arms=[p.slice(0,h+1).reverse(),p.slice(h),q.slice(h)],center=p[h], used=new Set();
 for(let j=0;j<3;j++){assert(arms[j][0]===center&&arms[j].at(-1)===tips[j],"arm terminals");for(const v of arms[j].slice(1)){assert(!used.has(v),"arms meet");used.add(v)}}
 return {arms,center,size:p.length+q.length-2*(h+1)}
}
let graphs=0,pairChecks=0,thetaChecks=0,maxLowBound=0,maxVolumeRatio=0,degenerate=0;
for(let z=0;z<180;z++){
 const d=8+rnd(25), f=[0],layers=[[0]],rails=[[],[],[]];rails.forEach(r=>r.push(0));
 for(let j=1;j<d;j++){let layer=[];const k=3+rnd(6);for(let i=0;i<k;i++){layer.push(f.length);f.push(j)}layers.push(layer);for(let r=0;r<3;r++)rails[r].push(layer[r])}
 const t=f.length;f.push(d);layers.push([t]);rails.forEach(r=>r.push(t));
 const adj=Array.from({length:f.length},()=>new Set());function add(a,b){if(a===b)return;assert(Math.abs(f[a]-f[b])<=1,"height");adj[a].add(b);adj[b].add(a)}
 for(const r of rails)for(let j=0;j<d;j++)add(r[j],r[j+1]);
 for(let j=0;j<d;j++)for(const v of layers[j])for(const u of [...layers[j],...layers[j+1]])if(rnd(4)===0)add(v,u);
 const n=f.length,mass=layers.map(x=>x.length),orig=f.filter((_,v)=>adj[v].size<3).length;graphs++;
 for(let j=2;j<d;j++){
  const lower=v=>f[v]<j,upper=v=>f[v]>=j,rho=density(mass,j);
  let cross=[];for(const a of layers[j-1])for(const x of adj[a])if(f[x]===j)cross.push([a,x]);
  for(let i=0;i<Math.min(cross.length,7);i++)for(let k=i+1;k<Math.min(cross.length,7);k++){
   const [a,x]=cross[i],[b,y]=cross[k],A=bfs(adj,a,lower),X=bfs(adj,x,upper);
   if(!Number.isFinite(A.dist[b])||!Number.isFinite(X.dist[y]))continue;
   const L=A.dist[b]+X.dist[y],R=L+2;
   let l=0,u=d;if(j-2*R>0){l=j-2*R;for(let h=l;h<=j-R;h++)if(mass[h]+mass[h-1]<mass[l]+mass[l-1])l=h}
   if(j+2*R<d){u=j+R;for(let h=u;h<=j+2*R;h++)if(mass[h]+mass[h+1]<mass[u]+mass[u+1])u=h}
   const AA=bfs(adj,a,v=>f[v]>=l&&f[v]<j),XX=bfs(adj,x,v=>f[v]>=j&&f[v]<=u);
   assert(AA.dist[b]===A.dist[b]&&XX.dist[y]===X.dist[y],"shortest routes retained");
   let vol=0,loss=0;for(let v=0;v<n;v++){const B=AA.par[v]!==-2?AA:XX.par[v]!==-2?XX:null;if(!B)continue;vol++;let deg=0;for(const w of adj[v])if(B.par[w]!==-2)deg++;if(deg<3)loss++}
   let boundary=mass[j-1]+mass[j]+(l===0?0:mass[l])+(u===d?0:mass[u]);assert(loss<=orig+boundary,"low sites");assert(boundary<=25*rho+1e-8,"density boundary");
   assert(vol<=rho*(4*R+3)+1e-8,"localized volume");maxLowBound=Math.max(maxLowBound,boundary/rho);maxVolumeRatio=Math.max(maxVolumeRatio,vol/(rho*(4*R+3)));pairChecks++;if(a===b||x===y)degenerate++;
  }
  let lo=rails.map(r=>r[j-1]),hi=rails.map(r=>r[j]);
  let A=treeArms(adj,f,lo,lower),X=treeArms(adj,f,hi,upper);assert(A.center!==X.center,"different centers");
  let used=new Set();for(let k=0;k<3;k++){const p=[...A.arms[k],...X.arms[k].slice().reverse()];assert(p[0]===A.center&&p.at(-1)===X.center,"theta ends");assert(new Set(p).size===p.length,"simple path");for(let h=1;h<p.length;h++)assert(adj[p[h-1]].has(p[h]),"physical edge");for(const v of p.slice(1,-1)){assert(!used.has(v),"theta disjoint interior");used.add(v)}}thetaChecks++;
 }
}
console.log(JSON.stringify({densityCases,goodTotal,badTotal,graphs,pairChecks,degenerate,thetaChecks,maxLowBound,maxVolumeRatio,scope:"finite structural controls only; no signed-charge or dyadic-free input tested"}));
