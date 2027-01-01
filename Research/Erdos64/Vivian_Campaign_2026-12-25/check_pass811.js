// Pass 811: deterministic actual block-hull and two-terminal route controls.
// Synthetic graphs need not be dyadic-free; extra marks deliberately protect leaf blocks.
let seed=811;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
let totals={hosts:0,vertices:0,blocks:0,terminalPairs:0,routeBlocks:0,cleanNonbridge:0,dirtyNonbridge:0,routeBridges:0,consecutiveBridges:0,syntheticLeafMarks:0};
for(let trial=0;trial<500;trial++){
 let n=1,bs=[],edges=[];const nb=8+rng(43);
 for(let j=0;j<nb;j++){
  let a=rng(n),size=2+rng(6),vs=[a];for(let i=1;i<size;i++)vs.push(n++);
  let e=[];if(size===2)e.push(vs);else if(rng(3)===0){for(let i=0;i<size;i++)for(let k=i+1;k<size;k++)e.push([vs[i],vs[k]])}
  else for(let i=0;i<size;i++)e.push([vs[i],vs[(i+1)%size]]);
  edges.push(...e);bs.push({vs,e});
 }
 let ga=Array.from({length:n},()=>[]),IA=Array.from({length:n+nb},()=>[]),inc=Array(n).fill(0);
 for(let [u,v] of edges){ga[u].push(v);ga[v].push(u);}
 for(let j=0;j<nb;j++)for(let v of bs[j].vs){IA[v].push(n+j);IA[n+j].push(v);inc[v]++;}
 function dist(a,b,adj){let d=Array(adj.length).fill(-1),q=[a];d[a]=0;for(let i=0;i<q.length;i++){let v=q[i];if(v===b)return d[v];for(let u of adj[v])if(d[u]<0){d[u]=d[v]+1;q.push(u);}}throw Error("disconnected")}
 for(let rep=0;rep<6;rep++){
  let s=rng(n),t=rng(n-1);if(t>=s)t++;
  let marks=new Set([s,t]);for(let v=0;v<n;v++)if(ga[v].length<3)marks.add(v);
  let N=4+rng(12),large=new Set;
  for(let j=0;j<nb;j++)if(bs[j].vs.length>=N){large.add(j);marks.add(bs[j].vs.find(v=>inc[v]===1)??bs[j].vs[0]);}
  for(let j=0;j<nb;j++){let inner=bs[j].vs.filter(v=>inc[v]===1);
   if(inner.length>=bs[j].vs.length-1&&!inner.some(v=>marks.has(v))){marks.add(inner[0]);totals.syntheticLeafMarks++;}
  }
  let alive=Array(n+nb).fill(true),d=IA.map(a=>a.length),queue=[];
  for(let v=0;v<d.length;v++)if(d[v]<=1&&!marks.has(v))queue.push(v);
  for(let i=0;i<queue.length;i++){let v=queue[i];if(!alive[v]||d[v]>1||marks.has(v))continue;alive[v]=false;for(let u of IA[v])if(alive[u]){d[u]--;if(d[u]<=1&&!marks.has(u))queue.push(u)}}
  for(let j=0;j<nb;j++)ok(alive[n+j],"block missing");for(let v=0;v<n;v++)if(inc[v]>1)ok(alive[v],"articulation missing");
  let pred=Array(n+nb).fill(-1),q=[s];pred[s]=s;for(let i=0;i<q.length;i++)for(let u of IA[q[i]])if(pred[u]<0){pred[u]=q[i];q.push(u)}
  let path=[t];while(path.at(-1)!==s)path.push(pred[path.at(-1)]);path.reverse();
  let k=0,g=0,bad=0,br=0,con=0,sum=0,prevBridge=false;
  for(let p=1;p<path.length;p+=2){
   let j=path[p]-n,B=bs[j],u=path[p-1],v=path[p+1];k++;
   let adj=Array.from({length:n},()=>[]);for(let [a,b] of B.e){adj[a].push(b);adj[b].push(a);}
   sum+=dist(u,v,adj);let bridge=B.vs.length===2;
   if(bridge){br++;if(prevBridge){con++;ok(marks.has(u)||d[u]>=3,"unpaid consecutive bridges")}}
   else if(d[n+j]===2&&!large.has(j)){g++;
    for(let x of B.vs)if(x!==u&&x!==v)ok(adj[x].length>=3,"unpaid low inside clean block");
   }else bad++;
   prevBridge=bridge;
  }
  ok(k===g+bad+br,"route partition");ok(sum===dist(s,t,ga),"block-price additivity");
  let branch=d.filter((deg,v)=>alive[v]&&deg>=3).length;
  ok(branch<=marks.size-2,"branch budget");
  ok(bad<=branch+large.size,"dirty block budget");
  ok(con<=marks.size+branch,"consecutive bridge budget");
  ok(br<=g+bad+1+con,"bridge runs");
  totals.terminalPairs++;totals.routeBlocks+=k;totals.cleanNonbridge+=g;totals.dirtyNonbridge+=bad;totals.routeBridges+=br;totals.consecutiveBridges+=con;
 }
 totals.hosts++;totals.vertices+=n;totals.blocks+=nb;
}
console.log(JSON.stringify(totals));