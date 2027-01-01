// Pass 814 geometry control: separator pairs and three-connectivity block bill. Synthetic 2-connected hosts, not dyadic-free census.
let seed=812;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,msg){if(!x)throw Error(msg)}
function bfs(adj,s,forbid=-1,allow=null){let d=Array(adj.length).fill(-1),p=Array(adj.length).fill(-1),q=[];if(s===forbid||(allow&&!allow(s)))return {d,p,q};q.push(s);d[s]=0;p[s]=s;for(let i=0;i<q.length;i++)for(let u of adj[q[i]])if(u!==forbid&&(!allow||allow(u))&&d[u]<0){d[u]=d[q[i]]+1;p[u]=q[i];q.push(u)}return {d,p,q}}
function route(p,s,t){ok(p[t]>=0,"no route");let a=[t];while(a.at(-1)!==s)a.push(p[a.at(-1)]);return a.reverse()}
let T={hosts:0,hostVertices:0,Wsites:0,blocks:0,terminalPairs:0,positiveGaps:0,cutSites:0,longContactPairs:0,exteriorComponents:0,cycleSites:0,activationCuts:0,separatorPairs:0,defectFreeInteriors:0,threeConnectedHosts:0,threeConnectedRegions:0,threeConnectedBlocks:0};
for(let trial=0;trial<420;trial++){
 let w=1,bs=[],es=[],last=0;let nB=6+rng(28),chain=trial%2===0;
 for(let j=0;j<nB;j++){
  let a=chain?last:rng(w),size=2+rng(4),vs=[a];for(let k=1;k<size;k++)vs.push(w++);
  last=vs.at(-1);bs.push(vs);
  if(size===2)es.push(vs);else{for(let k=0;k<size;k++)es.push([vs[k],vs[(k+1)%size]])}
 }
 let g=Array.from({length:w},()=>[]),inc=Array.from({length:w+nB},()=>[]),count=Array(w).fill(0);
 for(let [u,v] of es){g[u].push(v);g[v].push(u)}
 for(let i=0;i<nB;i++)for(let v of bs[i]){inc[v].push(w+i);inc[w+i].push(v);count[v]++}
 let contacts=new Set;
 for(let vs of bs){let open=vs.filter(v=>count[v]===1);if(open.length>=vs.length-1)contacts.add(open[0]);}
 ok(contacts.size>=2,"leaf contacts");
 let adj=g.map(a=>a.slice());function addVertex(){adj.push([]);return adj.length-1}function edge(u,v){adj[u].push(v);adj[v].push(u)}
 const hub=addVertex();for(let u of contacts){let p=u;for(let k=0;k<rng(4);k++){let x=addVertex();edge(p,x);p=x}edge(p,hub)}
 // Additional real exterior components have two W contacts. This preserves 2-connectivity.
 for(let i=0;i<rng(4);i++){let u=rng(w),v=rng(w-1);if(v>=u)v++;contacts.add(u);contacts.add(v);let x=addVertex();edge(u,x);edge(x,v)}
 for(let x=0;x<adj.length;x++){let s=x===0?1:0;ok(bfs(adj,s,x).q.length===adj.length-1,"host not 2-connected")}
 // Test arbitrary terminal pairs including end-to-end chain.
 for(let rep=0;rep<5;rep++){
  let s=rep===0?0:rng(w),t=rep===0?last:rng(w-1);if(rep!==0&&t>=s)t++;if(s===t)continue;
  T.terminalPairs++;
  const ip=route(bfs(inc,s).p,s,t),pos=new Map(ip.map((v,i)=>[v,i])),projections=new Map;
  for(let u of contacts){let a=route(bfs(inc,u).p,u,s),v=a.find(x=>pos.has(x));projections.set(u,pos.get(v));}
  let fakeDefect=rng(w),defProj=pos.get(route(bfs(inc,fakeDefect).p,fakeDefect,s).find(x=>pos.has(x)));let marks=new Set([...projections.values(),defProj]),segments=[],seg=[];
  for(let i=0;i<ip.length;i++){if(marks.has(i)){segments.push(seg);seg=[];}else if(i>0&&i+1<ip.length&&ip[i]<w)seg.push(i);}
  segments.push(seg);segments.sort((a,b)=>b.length-a.length);let gap=segments[0];let k=(ip.length-1)/2;
  ok(gap.length>=Math.max(0,(k-2-contacts.size)/(contacts.size+2)),"largest-gap bound");
  if(!gap.length)continue;T.positiveGaps++;T.cutSites+=gap.length;
  for(let a=0;a<gap.length;a++)for(let b=a+2;b<gap.length;b++){
    let x=ip[gap[a]],y=ip[gap[b]],m=ip[gap[a+1]],S=bfs(adj,m,-1,z=>z!==x&&z!==y).q;
    ok(S.every(z=>z<w&&!contacts.has(z)&&z!==fakeDefect),"separator has a real full-star marked-free middle");
    ok(S.length<adj.length-2,"not a genuine two-vertex cut");T.separatorPairs++;T.defectFreeInteriors++;
  }
  const x=ip[gap[0]],p=route(bfs(adj,s,x).p,s,t);let pair=null,ext=null;
  for(let i=0;i+1<p.length;i++)if(p[i]<w&&p[i+1]>=w){let j=i+1;while(p[j]>=w)j++;let a=projections.get(p[i]),b=projections.get(p[j]);
   if(Math.min(a,b)<gap[0]&&Math.max(a,b)>gap.at(-1)){pair=[p[i],p[j]];ext=p.slice(i,j+1);break}i=j-1;
  }
  ok(pair,"no spanning exterior segment");let [u,v]=pair;
  let q=route(bfs(g,u).p,u,v),Q=new Set(q);ok(q.length-1>=gap.length+1,"intrinsic contact distance");
  for(let yi of gap)ok(Q.has(ip[yi]),"cut missing on physical contact path");
  ok(ext.slice(1,-1).every(a=>a>=w&&!Q.has(a)),"exterior path interior");
  let C=bfs(adj,ext[1],-1,a=>a>=w).q,CS=new Set(C);ok(ext.slice(1,-1).every(v=>CS.has(v)),"component membership");
  const depth=bfs(adj,s).d,sigma=Math.max(...ext.map(v=>depth[v]));
  // Truncated W union C ball has the literal cycle, and loses neighbours only at W contacts or cutoff layer.
  for(let r=sigma;r<=sigma+3;r++){let U=new Set([...Array.from({length:w},(_,i)=>i),...C.filter(v=>depth[v]<=r)]);
   ok(q.every(v=>U.has(v))&&ext.every(v=>U.has(v)),"activation cycle not present");
   for(let v of U)if(adj[v].some(x=>!U.has(x)))ok((v<w&&contacts.has(v))||(v>=w&&depth[v]===r),"unpaid exposure");
   T.activationCuts++;
  }
  T.exteriorComponents++;T.longContactPairs++;T.cycleSites+=q.length+ext.length-2;
 }
 T.hosts++;T.hostVertices+=adj.length;T.Wsites+=w;T.blocks+=nB;
}

// Independently build 3-connected hosts from K4 via new sites with >=3 earlier neighbours.
for(let trial=0;trial<400;trial++){
 let n=8+rng(30),a=Array.from({length:n},()=>[]);function e(u,v){a[u].push(v);a[v].push(u)}
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)e(i,j);
 for(let i=4;i<n;i++){let choices=Array.from({length:i},(_,j)=>j);let ct=3+rng(Math.min(4,i-2));for(let k=0;k<ct;k++){let idx=rng(choices.length);e(i,choices.splice(idx,1)[0])}}
 for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){let s=Array.from({length:n},(_,x)=>x).find(x=>x!==u&&x!==v);ok(bfs(a,s,-1,x=>x!==u&&x!==v).q.length===n-2,"3-connected fixture");}
 T.threeConnectedHosts++;
 for(let rep=0;rep<8;rep++){
  let s=rng(n),target=1+rng(n-1),W=new Set([s]);
  while(W.size<target){let cand=[...new Set([...W].flatMap(v=>a[v]).filter(x=>!W.has(x)))];W.add(cand[rng(cand.length)])}
  let q=[...W].filter(v=>a[v].some(x=>!W.has(x))).length;
  let idx=0,disc=Array(n).fill(-1),lo=Array(n).fill(-1),stack=[],blocks=[];
  function dfs(v,p){disc[v]=lo[v]=idx++;for(let u of a[v])if(W.has(u)&&u!==p){
   if(disc[u]<0){stack.push([v,u]);dfs(u,v);lo[v]=Math.min(lo[v],lo[u]);if(lo[u]>=disc[v]){let B=new Set,ed;do{ed=stack.pop();B.add(ed[0]);B.add(ed[1]);}while(ed[0]!==v||ed[1]!==u);blocks.push(B)}}
   else if(disc[u]<disc[v]){stack.push([v,u]);lo[v]=Math.min(lo[v],disc[u]);}
  }}
  dfs(s,-1);ok(stack.length===0,"Tarjan tail");
  ok(W.size===1?blocks.length===0: q>=2&&blocks.length<=3*q-5,"3-connected local block bill");
  T.threeConnectedRegions++;T.threeConnectedBlocks+=blocks.length;
 }
}
console.log(JSON.stringify(T));