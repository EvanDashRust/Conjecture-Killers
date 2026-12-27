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

let localU=0,localW=0,localGraphs=0,localWeightGraphs=0,maxBoundary=0;
function checkLocal(adj,weights,markers,threshold,weighted){
 let n=adj.length,W=weights.map(a=>a.reduce((s,x)=>s+x,0));
 let all=Array.from({length:n},(_,i)=>i);
 for(let mask=1;mask<2**n;mask++){
  if(markers.some(v=>mask>>v&1))continue;
  let U=all.filter(v=>mask>>v&1),uSet=new Set(U),
  Y=all.filter(v=>!uSet.has(v)&&adj[v].some(w=>uSet.has(w))),y=Y.length;
  let aset=U.filter(v=>adj[v].length>=4||(weighted&&W[v]>3)),A=new Set(aset),
  R=U.filter(v=>!A.has(v)),rset=new Set(R);
  let cc=comps(adj,R),r=cc.reduce((s,c)=>s+1-c.length+c.reduce((t,v)=>t+adj[v].filter(u=>rset.has(u)).length,0)/2,0),
  q=cc.length,labels=[...aset,...Y],ass=new Map(labels.map(v=>[v,[]]));
  for(let C of cc){
   let v=labels.find(v=>adj[v].reduce((s,w,i)=>s+(C.includes(w)?(weighted?weights[v][i]:1):0),0)>=(weighted?W[v]-threshold[v]+1:adj[v].length-(markers.includes(v)?2:3)+1));
   assert(v!==undefined,"local essential assignment");ass.get(v).push(C);
  }
  let counts=[0,0,0];for(let v of aset){assert(ass.get(v).length<=2,"local inside capacity");counts[ass.get(v).length]++}
  let [b0,b1,b2]=counts,p=Y.reduce((s,v)=>s+ass.get(v).length,0);assert(p<=3*y,"local boundary capacity");
  let mstar=U.reduce((s,v)=>s+adj[v].filter(w=>!uSet.has(w)||v<w).length,0),delta=2*(U.length+y)-3-mstar;
  let eA=aset.reduce((s,v)=>s+adj[v].filter(w=>Y.includes(w)||(A.has(w)&&v<w)).length,0);
  assert(delta===r+2*b0+b1+2*y-p-3-eA,"local deficit identity");
  let X=new Set(),ex=(v,w)=>adj[v].length===3&&W[v]===4&&weights[v][adj[v].indexOf(w)]===2;
  if(weighted){
   let act=v=>!markers.includes(v)&&(adj[v].length>=4||W[v]>3);
   for(let v of aset)for(let w of adj[v])if((A.has(w)&&v<w)||(Y.includes(w)&&act(w))){
    let source=ex(v,w)?v:ex(w,v)?w:null;assert(source!==null,"local orientation");
    if(A.has(source)&&ass.get(source).length===1)X.add(source);
   }
   assert(eA<=b0+X.size+4*y,"local active edge bill");
  }else assert(eA<=3*y,"local high edge bill");
  let chosen=aset.filter(v=>ass.get(v).length===2||X.has(v)),Z=labels.filter(v=>!chosen.includes(v)),zSet=new Set(Z),
  groups=chosen.map(v=>new Set([v,...ass.get(v).flat()]));
  for(let B of groups)for(let v of B)for(let w of adj[v])assert(B.has(w)||zSet.has(w),"local bundle boundary");
  let gg=[...groups],zz=new Set(Z);
  while(gg.length){let v=[...zz].find(v=>{let d=adj[v].reduce((s,w,j)=>s+(gg.some(B=>B.has(w))?(weighted?weights[v][j]:1):0),0);return d>0&&d<=2});
   assert(v!==undefined,"local bundle peel");gg=gg.filter(B=>!adj[v].some(w=>B.has(w)));zz.delete(v);}
  assert(chosen.length<=2*Z.length,"local bundle count");
  if(weighted){assert(A.size+3*r<=3*delta+17*y+9,"local weighted bound");localW++}
  else {assert(A.size+r<=3*delta+14*y+9,"local high/rank bound");localU++}
  maxBoundary=Math.max(maxBoundary,y);
 }
}
for(let n=4;n<=6;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let mask=0;mask<2**pairs.length;mask++){
  let deg=Array(n).fill(0),es=[];for(let j=0;j<pairs.length;j++)if(mask>>j&1){let [u,v]=pairs[j];deg[u]++;deg[v]++;es.push([u,v])}
  let marks=deg.map((d,i)=>d===2?i:-1).filter(i=>i>=0);
  if(marks.length!==2||deg.some(d=>d<2)||es.some(([u,v])=>deg[u]>=4&&deg[v]>=4))continue;
  let adj=Array.from({length:n},()=>[]);for(let [u,v] of es){adj[u].push(v);adj[v].push(u)}
  if(comps(adj,Array.from({length:n},(_,i)=>i)).length!==1)continue;
  let w=adj.map(a=>a.map(()=>1)),th=deg.map(d=>d===2?2:3);
  if(!P(adj,w)||!critical(adj,w,marks,th))continue;
  localGraphs++;checkLocal(adj,w,marks,th,false);
  let pos=[];for(let v=0;v<n;v++)if(!marks.includes(v))for(let j=0;j<adj[v].length;j++)pos.push([v,j]);
  let assigns=[[]];for(let i=0;i<pos.length;i++)assigns.push([i]);
  for(let as of assigns){
   let ww=adj.map(a=>a.map(()=>1));for(let k of as){let [v,j]=pos[k];ww[v][j]=2}
   let W=ww.map(a=>a.reduce((s,x)=>s+x,0)),act=new Set(Array.from({length:n},(_,i)=>i).filter(i=>!marks.includes(i)&&(deg[i]>=4||W[i]>3)));
   let ok=true;for(let [v,u] of es)if(act.has(v)&&act.has(u)){
    const ex=(x,y)=>deg[x]===3&&W[x]===4&&ww[x][adj[x].indexOf(y)]===2;if(!ex(u,v)&&!ex(v,u)){ok=false;break}
   }if(!ok)continue;
   for(let z=0;z<4;z++){
    let tt=[...th];for(let j=0;j<2;j++)if(z>>j&1)tt[marks[j]]=1;
    if(!P(adj,ww)||!critical(adj,ww,marks,tt))continue;
    localWeightGraphs++;checkLocal(adj,ww,marks,tt,true);
   }
  }
 }
}
console.log({localGraphs,localU,localWeightGraphs,localW,maxBoundary});

let rootedTrees=0,labelsTested=0;
function prufer(n,pr){let deg=Array(n).fill(1);for(let v of pr)deg[v]++;let g=Array.from({length:n},()=>[]);for(let v of pr){let u=deg.findIndex(x=>x===1);g[v].push(u);g[u].push(v);deg[v]--;deg[u]--}let [a,b]=deg.map((d,i)=>d===1?i:-1).filter(i=>i>=0);g[a].push(b);g[b].push(a);return g}
for(let n=2;n<=7;n++)for(let m=0;m<n**(n-2);m++){
 let k=m,pr=[];for(let j=0;j<n-2;j++){pr.push(k%n);k=Math.floor(k/n)}
 let g=prufer(n,pr);rootedTrees++;
 for(let mask=1;mask<2**n;mask++){
  let mark=v=>!!(mask>>v&1),y=Array.from({length:n},(_,i)=>i).filter(mark).length;
  if(g.some((adj,v)=>!mark(v)&&(adj.length===1||(adj.length===2&&!adj.some(mark)))))continue;
  assert(n-1<=6*y,"root-adjacent bridge forest");labelsTested++;
 }
}
console.log({rootedTrees,labelsTested});
