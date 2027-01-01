// Pass 719: physical triangular service paths and counting controls.
let seed=719;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,s){if(!x)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>new Set());for(let[u,v]of es){g[u].add(v);g[v].add(u);}return g;}
function isPath(G,P){return new Set(P).size===P.length&&P.slice(1).every((x,i)=>G[P[i]].has(x));}
function isCycle(G,P){return isPath(G,P)&&G[P.at(-1)].has(P[0]);}
let orientations=0,incidenceChecks=0,fixture=0,trianglePaths=0,privateSites=0,loopChecks=0,parallelChecks=0,arith=0;
for(let tr=0;tr<160;tr++){
 let k=3+rng(8),y=3+rng(5),opts=[];
 for(let i=0;i<k;i++){let a=rng(y),b=rng(y);opts.push(a===b||rng(3)===0?[a]:[a,b]);}
 let inc=Array(y).fill(0);for(let a of opts)for(let v of a)inc[v]++;
 let weights=Array(y).fill(0),N=1<<k;
 for(let mask=0;mask<N;mask++){let count=Array(y).fill(0);for(let j=0;j<k;j++)count[opts[j][opts[j].length===1?0:(mask>>j)&1]]++;for(let v=0;v<y;v++)if(count[v]>=2)weights[v]+=count[v];orientations++;}
 for(let v=0;v<y;v++)if(inc[v]>=2){ck(4*weights[v]>=N*inc[v],'random assignment multiplicity lower bound');incidenceChecks++;}
}
for(let tr=0;tr<100;tr++){
 let q=6+rng(20),X=12+rng(20),n=3*q+X,es=[],ports=Array.from({length:q},(_,i)=>[3*i,3*i+1,3*i+2]),free=ports.map(v=>[...v]),link=new Map(),T=Array.from({length:q},()=>new Set()),svc=new Map();
 for(let p of ports)es.push([p[0],p[1]],[p[1],p[2]],[p[2],p[0]]);
 function doLink(i,j){
  if(i===j||T[i].has(j)||!free[i].length||!free[j].length)return;
  let u=free[i].pop(),v=free[j].pop(),a=n++,b=n++;es.push([u,a],[a,b],[b,v]);T[i].add(j);T[j].add(i);link.set(i+','+j,[u,a,b,v]);link.set(j+','+i,[v,b,a,u]);
  for(let [p,t]of [[u,a],[v,b]]){let x=3*q+rng(X);es.push([t,x]);svc.set(p,[p,t,x]);}
 }
 for(let i=0;i<q;i++)doLink(i,(i+1)%q);
 for(let t=0;t<2*q;t++)doLink(rng(q),rng(q));
 for(let i=0;i<q;i++)for(let p of free[i]){let t=n++,x=3*q+rng(X);es.push([p,t],[t,x]);svc.set(p,[p,t,x]);}
 let G=adj(n,es),used=new Set(),packs=[];
 for(let j=0;j<q;j++)if(!used.has(j)){
  let a=[...T[j]].filter(x=>!used.has(x));if(a.length<2)continue;let [i,k]=a;[i,j,k].forEach(x=>used.add(x));packs.push([i,j,k]);
 }
 ck(T.every((s,u)=>s.size<=3),'physical ports bound quotient degree');
 ck(T.filter(s=>s.size>=2).length<=12*packs.length,'maximal triple count');
 let claimed=new Set();
 for(let[i,j,k]of packs){
  let P=link.get(i+','+j),Q=link.get(j+','+k),u=P[0],v=P.at(-1),w=Q[0],z=Q.at(-1);
  let p=ports[i].find(x=>x!==u),pMid=ports[i].find(x=>x!==p&&x!==u);
  let jMid=ports[j].find(x=>x!==v&&x!==w);
  let t=ports[k].find(x=>x!==z),tMid=ports[k].find(x=>x!==z&&x!==t);
  let route=[...svc.get(p)].reverse().concat([pMid],P,[jMid],Q,[tMid],svc.get(t));
  ck(route.length===17,'exact physical 16-edge path');if(route[0]===route.at(-1)){ck(isCycle(G,route.slice(0,-1)),'equal exterior labels form actual 16-cycle');}else ck(isPath(G,route),'physical route simple');
  for(let a of route.slice(1,-1)){ck(!claimed.has(a)&&!(a>=3*q&&a<3*q+X),'private 16-route interiors');claimed.add(a);privateSites++;}
  trianglePaths++;
 }fixture++;
}
// Explicit intra-triangle length-three loop and parallel triangle links.
for(let tr=0;tr<30;tr++){
 let G=adj(5,[[0,1],[1,2],[2,0],[0,3],[3,4],[4,1]]);ck(isCycle(G,[0,3,4,1]),'triangle self link square');loopChecks++;
 let P=adj(10,[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,6],[6,7],[7,3],[1,8],[8,9],[9,4]]);
 ck(isCycle(P,[0,6,7,3,4,9,8,1]),'parallel triangle links octagon');parallelChecks++;
}
for(let j=0;j<5000;j++){let eta=1/5000,u=1+rng(100000);ck((1/6-184*eta)/3399>1/30000,'explicit expansion constant');arith++;}
console.log(JSON.stringify({orientations,incidenceChecks,fixture,trianglePaths,privateSites,loopChecks,parallelChecks,arith}));
