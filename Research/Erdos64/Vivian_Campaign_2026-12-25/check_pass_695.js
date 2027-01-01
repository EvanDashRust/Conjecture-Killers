// Pass 695: finite controls of block-chain geometry, not a dyadic search.
let seed=695;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,s){if(!x)throw Error(s);}
function bfs(g,source,allow,avoidEdges=new Set()){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[source];d[source]=0;for(let i=0;i<q.length;i++)for(let v of g[q[i]])if(allow.has(v)&&d[v]===-1&&!avoidEdges.has(key(q[i],v))){d[v]=d[q[i]]+1;p[v]=q[i];q.push(v);}return {d,p};}
function key(u,v){return Math.min(u,v)+":"+Math.max(u,v);}
let balls=0,chains=0,regions=0,edges=0;
for(let rep=0;rep<2200;rep++){
 let n=6+rnd(34),g=Array.from({length:n},()=>new Set());let add=(u,v)=>{g[u].add(v);g[v].add(u);};
 for(let i=0;i<n;i++)add(i,(i+1)%n);for(let i=0;i<n;i++)if(rnd(3)===0){let j=rnd(n);if(i!==j)add(i,j);}
 let root=rnd(n),all=new Set([...Array(n).keys()]),{d,p}=bfs(g,root,all),ecc=Math.max(...d);if(ecc<2)continue;
 let t=1+rnd(ecc-1),H=new Set([...all].filter(v=>d[v]<=t)),S=new Set([...H].filter(v=>d[v]===t)),target=[...S][rnd(S.size)];
 // Tarjan edge-block decomposition; bridges are blocks of one edge.
 let time=0,disc=Array(n).fill(0),low=Array(n).fill(0),stack=[],blocks=[],emap=new Map();
 function dfs(u,pa){disc[u]=low[u]=++time;for(let v of g[u])if(H.has(v)&&v!==pa){if(!disc[v]){stack.push([u,v]);dfs(v,u);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let E=[],V=new Set(),z;do{z=stack.pop();E.push(z);V.add(z[0]);V.add(z[1]);}while(z[0]!==u||z[1]!==v);let ind=blocks.length;for(let [a,b] of E)emap.set(key(a,b),ind);blocks.push({E,V});}}else if(disc[v]<disc[u]){stack.push([u,v]);low[u]=Math.min(low[u],disc[v]);}}}
 dfs(root,-1);ck(stack.length===0,"stack");
 let P=[];for(let u=target;u!==-1;u=p[u])P.push(u);P.reverse();
 let list=[];for(let i=1;i<P.length;i++){let b=emap.get(key(P[i-1],P[i]));ck(b!==undefined,"edge block");if(list.at(-1)!==b)list.push(b);}ck(new Set(list).size===list.length,"chain not simple");let on=new Set(list);
 // Extra branch at a vertex of a chain block means an incident off-chain block.
 let incidence=Array.from({length:n},()=>[]);for(let i=0;i<blocks.length;i++)for(let v of blocks[i].V)incidence[v].push(i);
 let bad=list.map((b,i)=>i===0||i===list.length-1||[...blocks[b].V].some(v=>S.has(v)||incidence[v].some(j=>!on.has(j))));
 ck(bad.filter(Boolean).length<=2+4*S.size,"bad budget");
 for(let i=0;i<list.length;){if(bad[i]){i++;continue;}let j=i;while(j+1<list.length&&!bad[j+1])j++;if(j>i){
  let first=blocks[list[i]],last=blocks[list[j]],prev=blocks[list[i-1]],next=blocks[list[j+1]];
  let s=[...first.V].find(v=>prev.V.has(v)),u=[...last.V].find(v=>next.V.has(v));ck(s!==undefined&&u!==undefined&&s!==u,"interfaces");
  let V=new Set(),E=new Set();for(let a=i;a<=j;a++){for(let v of blocks[list[a]].V)V.add(v);for(let [x,y] of blocks[list[a]].E)E.add(key(x,y));}
  for(let v of V)if(v!==s&&v!==u)for(let w of g[v]){ck(V.has(w)&&E.has(key(v,w)),"full interior");edges++;}
  let exterior=new Set([...all].filter(v=>v===s||v===u||!V.has(v)));
  ck(bfs(g,s,exterior,E).d[u]>=0,"original bypass");regions++;
 }i=j+1;}
 balls++;chains+=list.length;
}
let algebra=0;for(let i=1;i<=150;i++){let delta=i/301,eta=delta/4,theta=1-eta*(1-delta)/delta;ck(Math.abs(theta-eta-(1-eta/delta))<1e-10,"run exponent");ck(theta>0.5+eta,"delayed exponent");let gamma=delta/(2-delta);ck(Math.abs(1+2*gamma-(2+delta)/(2-delta))<1e-10,"uniform exponent");algebra++;}
console.log({balls,chains,regions,edges,algebra});
