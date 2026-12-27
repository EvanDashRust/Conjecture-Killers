// Pass 296 finite controls: essential-component assignment.
// Abstract quotient graphs; no actual physical counterexamples.
"use strict";
const assert=(b,m)=>{if(!b)throw Error(m)};
function comps(adj,allowed){
 let todo=new Set(allowed),out=[];
 for(let s of todo){todo.delete(s);let q=[s];for(let i=0;i<q.length;i++)for(let u of adj[q[i]])if(todo.has(u)){todo.delete(u);q.push(u)}out.push(q)}
 return out;
}
function critical(adj,weights,markers,threshold){
 const n=adj.length,all=(1<<n)-1;
 for(let mask=1;mask<all;mask++)if(markers.every(v=>mask>>v&1)){
  let good=true;for(let v=0;v<n;v++)if(mask>>v&1){
   let w=adj[v].reduce((s,u,j)=>s+((mask>>u&1)?weights[v][j]:0),0);
   if(w<threshold[v]){good=false;break}
  }if(good)return false;
 }
 return true;
}
function P(adj,weights){
 let n=adj.length;
 for(let q=0;q<n;q++){
  let d=weights.map(a=>a.reduce((x,y)=>x+y,0)),alive=Array(n).fill(true),todo=[];
  for(let v=0;v<n;v++)if(d[v]<(v===q?2:3))todo.push(v);
  for(let i=0;i<todo.length;i++){
   let v=todo[i];if(!alive[v])continue;alive[v]=false;
   for(let u of adj[v])if(alive[u]){d[u]-=weights[u][adj[u].indexOf(v)];if(d[u]<(u===q?2:3))todo.push(u)}
  }if(alive.some(Boolean))return false;
 }
 return true;
}
function verifyUnweighted(adj,markers){
 const n=adj.length,m=adj.reduce((s,a)=>s+a.length,0)/2,delta=2*n-3-m;
 let high=Array.from({length:n},(_,i)=>i).filter(i=>adj[i].length>=4),H=new Set(high),low=Array.from({length:n},(_,i)=>i).filter(i=>!H.has(i));
 let cc=comps(adj,low),r=cc.reduce((s,c)=>s+1-c.length+c.reduce((u,v)=>u+adj[v].filter(w=>!H.has(w)).length,0)/2,0);
 let p=cc.filter(c=>c.some(v=>markers.includes(v))).length,ass=new Map(high.map(v=>[v,[]]));
 for(let C of cc)if(!C.some(v=>markers.includes(v))){
  let x=high.find(y=>adj[y].filter(v=>C.includes(v)).length>=adj[y].length-2);
  assert(x!==undefined,"no essential high site");ass.get(x).push(C);
 }
 let counts=[0,0,0];for(let [x,a] of ass){assert(a.length<=2,"assignment capacity");counts[a.length]++}
 let [N0,N1,N2]=counts,Z=high.filter(x=>ass.get(x).length<2),zset=new Set(Z);
 let groups=high.filter(x=>ass.get(x).length===2).map(x=>new Set([x,...ass.get(x).flat()]));
 function peel(groups,labels){
  let g=[...groups],z=new Set(labels);
  for(let B of g)for(let v of B)for(let w of adj[v])assert(B.has(w)||z.has(w),"bundle boundary");
  while(g.length){
   let y=[...z].find(v=>{let d=adj[v].filter(u=>g.some(B=>B.has(u))).length;return d>0&&d<=2});
   assert(y!==undefined,"bundle peel");g=g.filter(B=>!adj[y].some(v=>B.has(v)));z.delete(y);
  }
 }
 peel(groups,Z);
 assert(N2<=2*Z.length,"double assignment count");
 assert(delta===r+2*N0+N1-p-1,"deficit identity");
 assert(high.length+r<=3*delta+9,"feedback bound");
 return {delta,c:high.length,r};
}
function verifyWeighted(adj,weights,markers,threshold){
 const n=adj.length,m=adj.reduce((s,a)=>s+a.length,0)/2,delta=2*n-3-m,
 W=weights.map(a=>a.reduce((x,y)=>x+y,0)),
 active=Array.from({length:n},(_,i)=>i).filter(i=>markers.includes(i)||adj[i].length>=4||W[i]>3),
 A=new Set(active),pass=Array.from({length:n},(_,i)=>i).filter(i=>!A.has(i));
 let ass=new Map(active.map(v=>[v,[]])),cc=comps(adj,pass),q=cc.length,
 r=cc.reduce((s,c)=>s+1-c.length+c.reduce((u,v)=>u+adj[v].filter(w=>!A.has(w)).length,0)/2,0);
 for(let C of cc){
  let y=active.find(v=>adj[v].reduce((s,u,j)=>s+(C.includes(u)?weights[v][j]:0),0)>=W[v]-threshold[v]+1);
  assert(y!==undefined,"no essential active site");ass.get(y).push(C);
 }
 let ordinary=active.filter(v=>!markers.includes(v)),counts=[0,0,0],X=new Set(),ea=0;
 for(let v of ordinary){assert(ass.get(v).length<=2,"active assignment capacity");counts[ass.get(v).length]++;}
 let [N0,N1,N2]=counts,p=markers.reduce((s,v)=>s+ass.get(v).length,0);assert(p<=4,"marker capacity");
 for(let v of active)for(let u of adj[v])if(u>v&&A.has(u)){
  ea++;if(markers.includes(v)||markers.includes(u))continue;
  const ex=(x,y)=>adj[x].length===3&&W[x]===4&&weights[x][adj[x].indexOf(y)]===2;
  let source=ex(v,u)?v:ex(u,v)?u:null;assert(source!==null,"active orientation");
  if(ass.get(source).length===1){X.add(source);assert(adj[source].filter(w=>A.has(w)).length===1,"assigned source leaf")}
  assert(ass.get(source).length!==2,"double-assignment no active edge");
 }
 let selected=ordinary.filter(x=>ass.get(x).length===2||X.has(x)),
 Z=active.filter(v=>!selected.includes(v)),zset=new Set(Z),
 groups=selected.map(x=>new Set([x,...ass.get(x).flat()]));
 for(let B of groups)for(let v of B)for(let u of adj[v])assert(B.has(u)||zset.has(u),"weighted bundle boundary");
 let gg=[...groups],zz=new Set(Z);
 while(gg.length){
  let y=[...zz].find(v=>{let d=adj[v].reduce((s,u,j)=>s+(gg.some(B=>B.has(u))?weights[v][j]:0),0);return d>0&&d<=2});
  assert(y!==undefined,"weighted peel");gg=gg.filter(B=>!adj[y].some(v=>B.has(v)));zz.delete(y);
 }
 assert(selected.length<=2*Z.length,"weighted component count");
 assert(delta===r+2*N0+N1+1-p-ea,"weighted deficit identity");
 assert(active.length+3*r<=3*delta+27,"active defect bound");
 return {delta,active:active.length,r};
}
let graphs=0,unweighted=0,weightTrials=0,weighted=0,activeNontrivial=0;let maxC=0,maxR=0;
for(let n=4;n<=7;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let mask=0;mask<2**pairs.length;mask++){
  let deg=Array(n).fill(0),es=[];for(let j=0;j<pairs.length;j++)if(mask>>j&1){let [u,v]=pairs[j];deg[u]++;deg[v]++;es.push([u,v])}
  let marks=deg.map((d,i)=>d===2?i:-1).filter(i=>i>=0);
  if(marks.length!==2||deg.some(d=>d<2)||es.some(([u,v])=>deg[u]>=4&&deg[v]>=4))continue;
  let adj=Array.from({length:n},()=>[]);for(let [u,v] of es){adj[u].push(v);adj[v].push(u)}
  if(comps(adj,Array.from({length:n},(_,i)=>i)).length!==1)continue;
  let weights=adj.map(a=>a.map(()=>1)),th=deg.map(d=>d===2?2:3);
  if(!P(adj,weights)||!critical(adj,weights,marks,th))continue;
  graphs++;let r=verifyUnweighted(adj,marks);unweighted++;maxC=Math.max(maxC,r.c);maxR=Math.max(maxR,r.r);
  if(n>6)continue;
  let pos=[];for(let v=0;v<n;v++)if(!marks.includes(v))for(let j=0;j<adj[v].length;j++)pos.push([v,j]);
  let assignments=[[]];for(let i=0;i<pos.length;i++){assignments.push([i]);for(let j=i+1;j<pos.length;j++)assignments.push([i,j])}
  for(let as of assignments){
   let w=adj.map(a=>a.map(()=>1));for(let k of as){let [v,j]=pos[k];w[v][j]=2}
   let W=w.map(a=>a.reduce((s,x)=>s+x,0)),act=new Set(Array.from({length:n},(_,i)=>i).filter(i=>!marks.includes(i)&&(deg[i]>=4||W[i]>3)));
   let okay=true;for(let [v,u] of es)if(act.has(v)&&act.has(u)){
    const ex=(x,y)=>deg[x]===3&&W[x]===4&&w[x][adj[x].indexOf(y)]===2;
    if(!ex(u,v)&&!ex(v,u)){okay=false;break}
   }if(!okay)continue;
   for(let z=0;z<4;z++){let t=[...th];for(let j=0;j<2;j++)if(z>>j&1)t[marks[j]]=1;
    weightTrials++;if(!P(adj,w)||!critical(adj,w,marks,t))continue;
    let ans=verifyWeighted(adj,w,marks,t);weighted++;if(as.length)activeNontrivial++;
   }
  }
 }
}
console.log({graphs,unweighted,maxC,maxR,weightTrials,weighted,activeNontrivial});

// Longer marker-critical chains of diamonds exercise paired assignments.
let diamondChains=0,doubleOpportunity=0,chainSites=0;
for(let k=3;k<=10;k++){
 let n=3*k+1,adj=Array.from({length:n},()=>[]);
 // Hubs 1..k-1 have lower labels near the middle, forcing two assignments to one.
 let old=Array.from({length:n},(_,i)=>i),mid=Math.floor(k/2);
 let order=[mid,...old.filter(x=>x!==mid)],to=Array(n);order.forEach((v,i)=>to[v]=i);
 for(let i=0;i<k;i++){
  let s=i,t=i+1,x=k+1+2*i,y=x+1;
  for(let [v,u] of [[s,x],[s,y],[x,y],[x,t],[y,t]]){v=to[v];u=to[u];adj[v].push(u);adj[u].push(v)}
 }
 let marks=[to[0],to[k]],w=adj.map(a=>a.map(()=>1)),th=adj.map(a=>a.length===2?2:3);
 assert(P(adj,w),"diamond-chain P");
 if(n<=16)assert(critical(adj,w,marks,th),"diamond-chain critical");
 let q=verifyUnweighted(adj,marks),r=verifyWeighted(adj,w,marks,th);
 assert(q.c===k-1&&q.delta===k-1&&r.active===k+1,"diamond-chain counts");
 let H=new Set(adj.map((a,i)=>a.length>=4?i:-1).filter(i=>i>=0)),cc=comps(adj,Array.from({length:n},(_,i)=>i).filter(i=>!H.has(i)));
 let ass=cc.filter(c=>!c.some(v=>marks.includes(v))).map(c=>[...H].find(y=>adj[y].filter(v=>c.includes(v)).length>=adj[y].length-2));
 if(ass.filter(v=>v===to[mid]).length===2)doubleOpportunity++;
 diamondChains++;chainSites+=n;
}
console.log({diamondChains,chainSites,doubleOpportunity});
