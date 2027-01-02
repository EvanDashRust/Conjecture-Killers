// Pass 1005 deterministic tests: route exchange isometry and actual shortest-slot lifts.
// Finite simple graphs are not presumed strict one-defect minima.
function ck(ok,m){if(!ok)throw Error(m)}
let graphCases=0,exchangeCases=0,isoChecks=0,monotoneChecks=0,physicalChecks=0,clusterChecks=0;
function paths(adj,s,t){let out=[],seen=new Set([s]);function dfs(x,p){if(x===t){out.push(p);return}for(let y=0;y<adj.length;y++)if(adj[x][y]>0&&!seen.has(y)){seen.add(y);dfs(y,p.concat(y));seen.delete(y)}}dfs(s,[s]);return out}
function length(A,adj){let w=0;for(let i=1;i<A.length;i++)w+=adj[A[i-1]][A[i]];return w}
function distances(adj,removed){let n=adj.length,D=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>removed.has(i)||removed.has(j)?Infinity:i===j?0:adj[i][j]>0?adj[i][j]:Infinity));for(let k=0;k<n;k++)if(!removed.has(k))for(let i=0;i<n;i++)for(let j=0;j<n;j++)D[i][j]=Math.min(D[i][j],D[i][k]+D[k][j]);return D}
function exch(P,Q,w){
 let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;
 while(j+1<Math.min(P.length,Q.length)-i&&P[P.length-2-j]===Q[Q.length-2-j])j++;
 let a=P.slice(i,P.length-j),b=Q.slice(i,Q.length-j);
 if(a.length<2||b.length<2||a[0]!==b[0]||a.at(-1)!==b.at(-1))return null;
 if(a.slice(1,-1).some(x=>b.includes(x)))return null;
 let cycle=a.concat(b.slice(1,-1).reverse()),removed=new Set(P.slice(0,i).concat(P.slice(P.length-j)));
 return {a,b,cycle,removed,price:length(a,w)+length(b,w)};
}
function liftCheck(weights,C,F){
 let adj=[],v=()=>{adj.push([]);return adj.length-1},E=(a,b)=>{adj[a].push(b);adj[b].push(a)},walks=new Map();
 for(let i=0;i<weights.length;i++)v();
 function path(a,b,k){let arr=[a];for(let i=1;i<k;i++){let x=v();E(arr.at(-1),x);arr.push(x)}E(arr.at(-1),b);arr.push(b);return arr}
 for(let a=0;a<weights.length;a++)for(let b=a+1;b<weights.length;b++)if(weights[a][b]&&!F.has(a)&&!F.has(b)){
  let q=path(a,b,weights[a][b]);walks.set(a+','+b,q);walks.set(b+','+a,q.slice().reverse());path(a,b,weights[a][b]+1);
 }
 let cyc=[];for(let i=0;i<C.length;i++)cyc.push(...walks.get(C[i]+','+C[(i+1)%C.length]).slice(0,-1));
 ck(new Set(cyc).size===cyc.length,'simple min lift');
 for(let i=0;i<cyc.length;i++){
  let s=cyc[i],d=Array(adj.length).fill(-1),q=[s];d[s]=0;
  for(let j=0;j<q.length;j++)for(let y of adj[q[j]])if(d[y]<0){d[y]=d[q[j]]+1;q.push(y)}
  for(let j=0;j<cyc.length;j++){let a=Math.abs(i-j);ck(d[cyc[j]]===Math.min(a,cyc.length-a),'physical isometry');physicalChecks++}
 }
}
let state=64005;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
for(let iter=0;iter<520;iter++){
 let n=4+rand(4),A=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)<3)A[i][j]=A[j][i]=1+rand(7);
 let all=paths(A,0,n-1),prices=[...new Set(all.map(p=>length(p,A)))].sort((a,b)=>a-b);
 for(let a of prices.slice(0,-1)){
  let low=all.filter(p=>length(p,A)<=a),L=Array.from({length:n},()=>Array(n).fill(0));
  for(let p of low)for(let i=1;i<p.length;i++)L[p[i-1]][p[i]]=L[p[i]][p[i-1]]=A[p[i]][p[i-1]];
  let local=paths(L,0,n-1),hi=local.filter(p=>length(p,L)>a);if(!hi.length)continue;
  let H=Math.min(...hi.map(p=>length(p,L))),minP=hi.find(p=>length(p,L)===H),short=low.reduce((a,b)=>length(a,L)<=length(b,L)?a:b);
  // Prefix-fix toward a weighted shortest path.
  let cur=minP.slice(),j=0,cross=null;
  while(j<short.length-1){if(cur[j+1]===short[j+1]){j++;continue}let k=j+1;while(!cur.includes(short[k]))k++;let z=cur.indexOf(short[k]);ck(z>j,'suffix hit');
   let next=cur.slice(0,j+1).concat(short.slice(j+1,k+1),cur.slice(z+1));ck(length(next,L)<=length(cur,L),'monotone shortest-prefix');
   if(length(next,L)<=a&&length(cur,L)>a){cross=exch(cur,next,L);ck(cross&&cross.price<=2*H&&length(cur,L)===H,'bounded initial crossing');break}
   cur=next;j=k;
  }ck(cross,'crossing exists');monotoneChecks++;
  let best=null;for(let p of low)for(let q of hi){let e=exch(p,q,L);if(e&&(!best||e.price<best.price))best=e}
  ck(best&&best.price<=2*H,'min crossing bound');graphCases++;
  let D=distances(L,best.removed),C=best.cycle,pos=[0];for(let i=1;i<C.length;i++)pos.push(pos.at(-1)+L[C[i-1]][C[i]]);
  for(let i=0;i<C.length;i++)for(let j=0;j<C.length;j++){let d=Math.abs(pos[i]-pos[j]);ck(D[C[i]][C[j]]===Math.min(d,best.price-d),'weighted residual isometry');isoChecks++}
  // Repeat with independent positive edge weights, not route-class weights.
  let W=L.map(row=>row.map(x=>x?1+rand(5):0));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)W[j][i]=W[i][j];
  let other=null;for(let p of low)for(let q of hi){let e=exch(p,q,W);if(e&&(!other||e.price<other.price))other=e}
  let dW=distances(W,other.removed),c=other.cycle,P=[0];for(let i=1;i<c.length;i++)P.push(P.at(-1)+W[c[i-1]][c[i]]);
  for(let i=0;i<c.length;i++)for(let j=0;j<c.length;j++){let d=Math.abs(P[i]-P[j]);ck(dW[c[i]][c[j]]===Math.min(d,other.price-d),'alternate metric');exchangeCases++}
  if(graphCases%5===1)liftCheck(L,best.cycle,best.removed);
 }
}
// Pairwise circular distances <=2J imply contacts lie in the radius-2J
// arc about any chosen contact of total length <=4J, for circumference>6J.
for(let J=1;J<=8;J++)for(let C=6*J+1;C<=10*J+5;C++)for(let first=0;first<C;first++){
 let points=Array.from({length:C},(_,i)=>i).filter(i=>Math.min((i-first+C)%C,(first-i+C)%C)<=2*J);
 ck(points.length===4*J+1,'weighted integer-position arc cap');clusterChecks++;
}
console.log(JSON.stringify({graphCases,exchangeCases,isoChecks,monotoneChecks,physicalChecks,clusterChecks}));