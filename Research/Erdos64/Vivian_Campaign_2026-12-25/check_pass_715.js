// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}

let rings=0,cycles=0,menuChecks=0,arith=0;
for(let tr=0;tr<120;tr++){
 let k=3+rng(4),es=[],n=0,parts=[],ports=[];
 for(let j=0;j<k;j++){
  let a=n++,b=n++,c=n++,d=n++,edges=[[a,c],[c,b],[b,d],[d,a]];
  if(rng(2))edges.push([a,b]);
  let start=es.length;es.push(...edges);parts.push(new Set(Array.from({length:edges.length},(_,i)=>start+i)));ports.push([a,b]);
 }
 let joins=[];for(let j=0;j<k;j++){joins.push(es.length);es.push([ports[j][1],ports[(j+1)%k][0]]);}
 let G=adj(n,es),seen=new Set(),lens=new Set();
 function walk(start,u,path,edgePath){
  for(let[v,e]of G[u]){
   if(v===start&&path.length>=3){let ids=[...edgePath,e].sort((a,b)=>a-b),key=ids.join(',');if(seen.has(key))continue;seen.add(key);
    if(joins.some(j=>ids.includes(j))){ck(joins.every(j=>ids.includes(j)),'crossing physical ring uses all bridges');ck(parts.every(p=>ids.some(e=>p.has(e))),'ring traverses every block');lens.add(ids.length);cycles++;}
   }else if(v>start&&!path.includes(v))walk(start,v,[...path,v],[...edgePath,e]);
  }
 }
 for(let u=0;u<n;u++)walk(u,u,[u],[]);
 let choices=new Set([k]);for(let j=0;j<k;j++){let hasDirect=parts[j].size===5;let next=new Set();for(let s of choices)for(let x of (hasDirect?[1,2,3]:[2]))next.add(s+x);
 // A square with an a-b diagonal actually has routes of length 1 or 2 only.
 if(hasDirect){next=new Set();for(let s of choices)for(let x of [1,2])next.add(s+x);}choices=next;}
 ck(choices.size===lens.size&&[...choices].every(x=>lens.has(x)),'actual independent block price sums');rings++;menuChecks++;
}
for(let j=0;j<5000;j++){
 let k=1+rng(100),P=10+k*rng(50),U=1+rng(P),dexc=rng(P),nu=.1,loss=12*U/.05;
 let E=nu*P-dexc-2-3*loss;
 if(E<0)ck(P<(dexc+2+3*loss)/nu+1e-6,'dominant-price inequality rearrangement');
 let R=10000+rng(1000000),eps=.01,delta=.2,theta=.25;
 ck(eps<theta*delta,'remote block local power exclusion');arith++;
}
console.log(JSON.stringify({rings,cycles,menuChecks,arith}));
