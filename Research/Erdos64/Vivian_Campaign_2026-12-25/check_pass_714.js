// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}

function blocks(n,es){
 let g=adj(n,es),disc=Array(n).fill(-1),low=Array(n).fill(0),stack=[],time=0,B=[];
 function dfs(u,pe){disc[u]=low[u]=time++;for(let[v,e]of g[u]){
  if(e===pe)continue;
  if(disc[v]<0){stack.push(e);dfs(v,e);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let a=[],f;do{f=stack.pop();a.push(f);}while(f!==e);B.push(a);}}
  else if(disc[v]<disc[u]){stack.push(e);low[u]=Math.min(low[u],disc[v]);}
 }}
 for(let u=0;u<n;u++)if(disc[u]<0)dfs(u,-1);
 return B;
}
function decompose(Ges,n,marks){
 let be=blocks(n,Ges),bs=be.map(es=>new Set(es.flatMap(e=>Ges[e]))),inc=Array.from({length:n},()=>[]),eid=Array(Ges.length);
 for(let i=0;i<be.length;i++){for(let u of bs[i])inc[u].push(i);for(let e of be[i])eid[e]=i;}
 let rel=new Set([...marks]);for(let u=0;u<n;u++)if(inc[u].length>=2)rel.add(u);
 let t=Array.from({length:n+be.length},()=>[]);
 for(let u of rel)for(let i of inc[u]){t[u].push(n+i);t[n+i].push(u);}
 let special=new Set();for(let i=0;i<be.length;i++)if(t[n+i].length!==2||t[n+i].some(u=>marks.has(u)||t[u].length>=3))special.add(i);
 let seen=new Set(),chains=[];
 for(let i=0;i<be.length;i++)if(!special.has(i)&&!seen.has(i)){
  let cq=[i];seen.add(i);
  for(let z=0;z<cq.length;z++)for(let u of t[n+cq[z]])if(!marks.has(u)&&t[u].length===2)for(let x of t[u])if(x>=n&&!special.has(x-n)&&!seen.has(x-n)){seen.add(x-n);cq.push(x-n);}
  let nodes=new Set(cq.flatMap(x=>[...bs[x]])),ends=[...nodes].filter(u=>rel.has(u)&&inc[u].filter(i=>cq.includes(i)).length===1);
  ck(ends.length===2,'clean chain exactly two real ends');
  if(cq.length===1){special.add(cq[0]);continue;}
  chains.push({blocks:cq,nodes,ends,open:new Set([...nodes].filter(u=>!ends.includes(u)))});
 }
 return {be,bs,inc,eid,special,chains,t};
}
let fixtures=0,chainChecks=0,fullStar=0,visits=0,ballChecks=0,crossChecks=0,arith=0;
for(let trial=0;trial<120;trial++){
 let w=18+rng(35),n=1,es=[],contact=[0],path=[0];
 // Chain of 3- or 4-cycles, with vertices on a shortest local route.
 for(let i=0;i<w;i++){
  let s=contact[i],t=n++,x=n++;contact.push(t);
  if(rng(2)===0){es.push([s,t],[s,x],[x,t]);path.push(t);}
  else{let y=n++;es.push([s,x],[x,t],[t,y],[y,s]);path.push(x,t);}
 }
 let last=contact[w],prev=last;
 for(let j=0;j<path.length+10;j++){let u=n++;es.push([prev,u]);prev=u;}es.push([prev,0]);
 let H=adj(n,es),d=reach(H,0).d,j=Math.max(3,d[last]-2-rng(4));
 let host=new Set(d.map((x,u)=>x<=j?u:-1).filter(x=>x>=0)),Ges=es.filter(([u,v])=>host.has(u)&&host.has(v));
 let G=adj(n,Ges),marks=new Set([0,...[...host].filter(u=>H[u].some(([v])=>!host.has(v)))]);
 let Q=decompose(Ges,n,marks),{chains,be,bs,inc,eid,special}=Q;
 let owner=new Map();for(let i=0;i<chains.length;i++)for(let f of chains[i].blocks)owner.set(f,i);
 let occupied=new Set();
 for(let C of chains){
  ck(C.blocks.length>=2&&C.ends.length===2&&C.ends.every(u=>host.has(u)),'actual chain ends');
  for(let u of C.open){ck(!occupied.has(u),'chain interiors private');occupied.add(u);ck(H[u].every(([v])=>C.nodes.has(v)),'full original star');fullStar++;}
  let far=d.findIndex(x=>x>j),rp=reach(H,0).p,P=[];for(let u=far;u>=0;u=rp[u])P.push(u);P.reverse();
  let ids=P.map((u,i)=>C.open.has(u)?i:-1).filter(i=>i>=0);
  if(ids.length){ck(ids.at(-1)-ids[0]+1===ids.length,'simple root path visits open chain once');ck(C.ends.includes(P[ids[0]-1])&&C.ends.includes(P[ids.at(-1)+1]),'full crossing on true root path');crossChecks++;}
  for(let trial2=0;trial2<20;trial2++){
   let u=rng(n),r=1+rng(5),ds=reach(H,u).d,A=new Set(ds.map((d,i)=>d<=r?i:-1).filter(i=>i>=0));
   if([...A].some(x=>C.nodes.has(x))&&!C.ends.some(x=>A.has(x))){ck([...A].every(x=>C.open.has(x)),'ball meeting region but neither end is wholly inside');ballChecks++;}
  }
  chainChecks++;
 }
 // Disjoint real subpaths of original backbone restricted to G, split into actual block visits.
 let p=path.filter(u=>host.has(u));
 let paths=[];for(let i=0;i<p.length;){let k=2+rng(7);paths.push(p.slice(i,i+k));i+=k+1;}
 let completed=new Set();
 for(let P of paths){
  let start=0;
  while(start+1<P.length){
   let u=P[start],v=P[start+1],e=Ges.findIndex(([x,y])=>x===u&&y===v||x===v&&y===u);ck(e>=0,'actual visit edge');
   let b=eid[e],end=start+1;
   for(;end+1<P.length;end++){let x=P[end],y=P[end+1],f=Ges.findIndex(([s,t])=>s===x&&t===y||s===y&&t===x);if(eid[f]!==b)break;}
   if(owner.has(b)){
    let two=[...bs[b]].filter(u=>inc[u].length>=2);ck(two.length===2,'ordinary block two contacts');
    let complete=two.includes(P[start])&&two.includes(P[end])&&P[start]!==P[end];
    if(complete){ck(!completed.has(b),'complete traversal unique for disjoint paths');completed.add(b);}
    else ck(start===0||end===P.length-1,'partial ordinary block visit has path endpoint');
   }else if(special.has(b)&&start!==0&&end!==P.length-1)ck(inc[P[start]].length>=2&&inc[P[end]].length>=2,'special internal visits at articulations');
   visits++;start=end;
  }
 }
 fixtures++;
}
for(let z=0;z<5000;z++){
 let delta=.02+rng(230)/1000,eps=delta/32,beta=.5,gamma=.5+delta/8;
 ck(gamma+eps<beta*(1+delta),'special block error exponent');
 ck(2*eps<delta,'long chain circumference lower order');
 ck(1-eps>(1+eps)/2,'long chain signed excess beats local square root');
 let R=1000+rng(10000000),m=R**(1+eps),hj=R**eps,E=R/(1+hj),C=8,w=Math.ceil(8*C*m/E)+2;
 ck(C*m/w<=E/8,'tail window boundary absorption');arith++;
}
console.log(JSON.stringify({fixtures,chainChecks,fullStar,visits,ballChecks,crossChecks,arith}));
