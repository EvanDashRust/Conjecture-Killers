// Finite controls for Pass 630: actual label-preserving distance collars.
// Run: node Collar630.js
// No enumeration of dyadic-free large graphs, no test of asymptotic detour theorem.
let seed=63012345;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function between(a,b){return a+rand(b-a+1)}
function check(ok,msg){if(!ok)throw Error(msg)}
let cases=0,layers=0,paths=0,tailChecks=0,potentialEdges=0,thinCases=0,nonminimumFailures=0;
for(let trial=0;trial<3500;trial++){
 let m=trial<3000?between(3,11):between(14,35),r=between(1,4),s=between(1,3),n=m+r+s;
 let rail=Array.from({length:r},(_,i)=>m+i),cut=Array.from({length:s},(_,i)=>m+r+i);
 let adj=Array.from({length:n},()=>[]),w=Array.from({length:n},()=>Array(n).fill(0));
 function add(i,j){if(i===j||w[i][j])return;let c=between(1,7);w[i][j]=w[j][i]=c;adj[i].push(j);adj[j].push(i)}
 // W connected. Labels are disjoint actual boundary vertices.
 for(let i=1;i<m;i++)add(i,trial<3000?rand(i):i-1);
 if(trial<3000)for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(rand(13)===0)add(i,j);
 for(let y of [...rail,...cut]){add(y,trial<3000?rand(m):(y<m+r?rand(3):m-1-rand(3)));if(trial<3000)for(let i=0;i<m;i++)if(rand(13)===0)add(y,i)}
 // d(v) = shortest access to S without visiting any other label.
 let d=Array(n).fill(Infinity),next=Array(n).fill(-1),q=[...cut];for(let z of cut)d[z]=0;
 for(let i=0;i<q.length;i++)for(let v of adj[q[i]])if(v<m&&d[v]===Infinity){d[v]=d[q[i]]+1;next[v]=q[i];q.push(v)}
 for(let y of rail){let u=adj[y].reduce((a,b)=>d[a]<=d[b]?a:b);d[y]=d[u]+1;next[y]=u}
 let x=rail.reduce((a,b)=>d[a]<=d[b]?a:b),l=d[x],A=[x];while(A.at(-1)<m+r)A.push(next[A.at(-1)]);
 check(A.length===l+1,'shortest access');let z=A.at(-1);cases++;
 function maxProper(a,b){
  let mx=0;
  function dfs(v,seen,cost){if(v===b){mx=Math.max(mx,cost);return}for(let u of adj[v])if(!seen.has(u)&&(u<m||u===b)){seen.add(u);dfs(u,seen,cost+w[v][u]);seen.delete(u)}}
  dfs(a,new Set([a]),0);return mx;
 }
 let b=0,p=0;
 for(let i=0;i<r;i++){p=Math.max(p,maxProper(rail[i],z));for(let j=i+1;j<r;j++)b=Math.max(b,maxProper(rail[i],rail[j]))}
 for(let k=2;k<l;k++){
  let v=A[l-k],inside=new Set([...rail,...Array.from({length:m},(_,i)=>i).filter(i=>d[i]>=k)]);
  let phi=i=>i<m?Math.min(d[i],l):l;
  let level=Array.from({length:m},(_,i)=>i).filter(i=>d[i]===k);
  for(let i of inside)for(let j of adj[i]){if(inside.has(j)){check(Math.abs(phi(i)-phi(j))<=1,'potential');potentialEdges++}else check(i>=m||level.includes(i),'unmarked lost incidence')}
  let Q=[x],dist=new Map([[x,0]]);
  for(let i=0;i<Q.length;i++)for(let j of adj[Q[i]])if(inside.has(j)&&!dist.has(j)){dist.set(j,dist.get(Q[i])+1);Q.push(j)}
  check(dist.get(v)===l-k,'distance equality');layers++;
  if(level.length<l/2)thinCases++;
  let suffix=A.slice(l-k+1);
  function dfs(u,path,seen,cost){
    if(u===v){
      paths++;check(cost<=(r-1)*b+p,'maximum bill');
      let last=path.findLastIndex(t=>t>=m),tail=path.slice(last).concat(suffix);let tailCost=0;
      for(let i=1;i<tail.length;i++){check(w[tail[i-1]][tail[i]]>0,'actual edge');tailCost+=w[tail[i-1]][tail[i]]}
      check(new Set(tail).size===tail.length&&tail[0]>=m&&tail.at(-1)===z,'private tail');
      check(tail.slice(1,-1).every(t=>t<m)&&tailCost<=p,'proper tail bill');tailChecks++;return;
    }
    for(let u2 of adj[u])if(inside.has(u2)&&!seen.has(u2)){seen.add(u2);path.push(u2);dfs(u2,path,seen,cost+w[u][u2]);path.pop();seen.delete(u2)}
  }
  dfs(x,[x],new Set([x]),0);
 }
 // A nonminimum start can have a shortcut through another rail label.
 for(let y of rail)if(d[y]>l){
   let Ay=[y];while(Ay.at(-1)<m+r)Ay.push(next[Ay.at(-1)]);
   for(let k=2;k<d[y];k++){
      let target=Ay[d[y]-k],allowed=new Set([...rail,...Array.from({length:m},(_,i)=>i).filter(i=>d[i]>=k)]);
      let qq=[y],dist=new Map([[y,0]]);
      for(let i=0;i<qq.length;i++)for(let v of adj[qq[i]])if(allowed.has(v)&&!dist.has(v)){dist.set(v,dist.get(qq[i])+1);qq.push(v)}
      if(dist.get(target)<d[y]-k)nonminimumFailures++;
   }
 }
}
// Concrete failure without the minimum-foot rule: W=0--1--...--9,
// x--0, y--1, y--7, 9--z. At layer k=2, x--0--...--8
// has length 9 but x--0--1--y--7--8 has length 5.
let nonminimumExample={W:[0,1,2,3,4,5,6,7,8,9],x:10,y:11,z:12,k:2,l:11,shortcut:[10,0,1,11,7,8]};
check(nonminimumExample.shortcut.length-1<nonminimumExample.l-nonminimumExample.k,'nonminimum shortcut');
let menus=0,groupPairs=0;
for(let i=0;i<10000;i++){
 let p=between(2,100),q=between(2,100);
 function menu(t){let a=new Set([t]);while(a.size<Math.max(2,Math.ceil(t/5)))a.add(between(1,t));return [...a]}
 let A=menu(p),B=menu(q);let sum=new Set();for(let a of A)for(let b of B)sum.add(a+b);
 check(sum.size>=A.length+B.length-1,'sumset lower bound');
 check(10*sum.size>=p+q&&sum.size>=2&&20*(sum.size-1)>=p+q,'pair cost density');
 // shared anchor cancels in difference; only one hub visit in either path
 let E=menu(between(2,100)),r=between(1,100),j=between(0,r),a=Math.max(...A),b=Math.max(...B),l=E[0];
 let U=a+l+r-j,V=E.map(e=>j+e+b);
 let D=new Set(V.map(v=>U-v));check(D.size===E.length,'same-hub signed variation');
 menus+=3;groupPairs++;
}
console.log(JSON.stringify({nonminimumExample,menus,groupPairs,cases,layers,paths,tailChecks,potentialEdges,thinCases,nonminimumFailures,seed},null,2));