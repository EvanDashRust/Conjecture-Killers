// Pass 369 finite metric/rail and signed-interval controls.
"use strict";
function ok(x,m){if(!x)throw Error(m);}
function hit(l,u){for(let p=4;p<=u;p*=2)if(p>=l)return true;return false;}
let seed=369;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let sevenTests=0,sevenAllAvoid=0;
const K4cycles=[[0,1,3],[0,2,4],[1,2,5],[3,4,5],[0,3,5,2],[0,4,5,1],[1,3,4,2]];
for(let z=0;z<50000;z++){
 let B=1+rng(120),a=Array.from({length:6},()=>2*B+rng(120*B)),w=Array.from({length:6},()=>B-rng(2*B+1));
 let avoid=K4cycles.every(c=>{let l=c.reduce((s,i)=>s+a[i],0),u=2*l-c.reduce((s,i)=>s+w[i],0);return !hit(l,u);});
 if(avoid)sevenAllAvoid++;
 sevenTests++;
}
ok(sevenAllAvoid===0,"seven interval controls");
let parallelPairs=0,compatiblePairs=0,trianglesB2=0,fourClique=0;
for(let B=2;B<=10;B++){
 let P=[];
 for(let l=2*B;l<=24*B;l++)for(let z=3-B;z<=B;z++){
  let u=2*l-z;if(hit(l,u))P.push({l,u});
 }
 let adj=Array.from({length:P.length},()=>new Set);
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){
  parallelPairs++;if(hit(P[i].l+P[j].l,P[i].u+P[j].u))continue;
  adj[i].add(j);compatiblePairs++;
 }
 for(let i=0;i<P.length;i++)for(let j of adj[i])for(let k of adj[j])if(adj[i].has(k)){
  if(B===2)trianglesB2++;
  for(let l of adj[k])if(adj[i].has(l)&&adj[j].has(l))fourClique++;
 }
}
ok(trianglesB2===0&&fourClique===0,"parallel clique controls");
function fixture(m,type){
 let E=[],coord=[],J=new Set,paths=[],marker=-1;
 function add(a,b,j=false){let i=E.length;E.push([a,b]);if(j)J.add(i);return i;}
 if(type===3){
  const at=(i,k)=>3*i+k;
  for(let i=0;i<m;i++)for(let k=0;k<3;k++)coord.push(2*i);
  for(let i=0;i<m;i++)for(let k=0;k<3;k++)for(let l=k+1;l<3;l++){
   let eid=add(at(i,k),at(i,l));if(i===Math.floor(m/2)&&k===1&&l===2)marker=eid;
  }
  for(let i=0;i+1<m;i++)for(let k=0;k<3;k++)add(at(i,k),at(i+1,k),k===0);
  paths.push(Array.from({length:m},(_,i)=>at(i,0)));
  for(let k=1;k<=2;k++)paths.push([at(0,0),...Array.from({length:m},(_,i)=>at(i,k)),at(m-1,0)]);
 }else {
  const at=(i,k)=>1+2*i+k,a=0,b=2*m+1;
  coord.push(0);for(let i=0;i<m;i++)coord.push(2*(i+1),2*(i+1));coord.push(2*(m+1));
  add(a,b,true);
  for(let i=0;i<m;i++){let eid=add(at(i,0),at(i,1));if(i===Math.floor(m/2))marker=eid;}
  for(let k=0;k<2;k++){let p=[a,...Array.from({length:m},(_,i)=>at(i,k)),b];for(let j=1;j<p.length;j++)add(p[j-1],p[j]);paths.push(p);}
  paths.push([a,b]);
 }
 let weights=E.map(([a,b],i)=>J.has(i)?Math.abs(coord[a]-coord[b])/2:1);
 return {E,coord,J,paths,marker,weights};
}
let railFixtures=0,cutCopies=0,selectedCuts=0,slabChecks=0,slabsWithBypass=0,allThreeSlabs=0,markerSlabs=0,links=0,unusedCapacityCases=0;
for(let m=4;m<=100;m++)for(let type of [2,3]){
 let {E,coord,J,paths,marker,weights}=fixture(m,type),L=Math.max(...coord);
 let crossings=Array(L).fill(null).map(()=>[]),loads=Array(E.length).fill(0);
 let edgemap=new Map;
 for(let i=0;i<E.length;i++){let [a,b]=E[i],l=Math.min(coord[a],coord[b]),u=Math.max(coord[a],coord[b]);edgemap.set(Math.min(a,b)+":"+Math.max(a,b),i);
  for(let t=l;t<u;t++){crossings[t].push(i);loads[i]++;}
 }
 for(let t=0;t<L;t++){ok(crossings[t].length===3,"tight cut");ok(crossings[t].filter(i=>J.has(i)).length===1,"unique J");cutCopies++;}
 for(let i=0;i<E.length;i++)ok(loads[i]<=2*weights[i]&&(!J.has(i)||loads[i]===2*weights[i]),"metric capacities");
 let W=[...J].reduce((s,i)=>s+weights[i],0),bare=E.length-J.size-1,c=1;
 let slack=2*(bare+c-2*W);
 ok(slack===crossings.reduce((s,c)=>s+c.length-3,0)+loads.reduce((s,l,i)=>s+2*weights[i]-l,0),"slack identity");
 if(slack>0)unusedCapacityCases++;
 let cuts=[];for(let q=0;q<L;q++)if(!crossings[q].includes(marker)&&(!cuts.length||q-cuts.at(-1)>=3))cuts.push(q);
 selectedCuts+=cuts.length;
 for(let t of cuts)for(let p of paths){
  let count=0;for(let i=1;i<p.length;i++)if((coord[p[i-1]]<=t)!==(coord[p[i]]<=t))count++;
  ok(count===1,"each rail crosses tight cut once");
 }
 for(let j=1;j<cuts.length;j++){
  let a=cuts[j-1],b=cuts[j],U=coord.map((x,i)=>x>a&&x<=b?i:-1).filter(i=>i>=0);
  let inside=new Set(U),[ma,mb]=E[marker];if(inside.has(ma)||inside.has(mb)){ok(inside.has(ma)&&inside.has(mb),"uncrossed marker");markerSlabs++;continue;}
  let seg=paths.map(p=>p.filter(v=>inside.has(v))),active=seg.filter(p=>p.length);
  ok(active.length>=2,"at least two active rails");
  if(active.length===2)slabsWithBypass++;else allThreeSlabs++;
  let adj=Array.from({length:coord.length},()=>[]);
  for(let i=0;i<E.length;i++)if(i!==marker&&inside.has(E[i][0])&&inside.has(E[i][1])){let [u,v]=E[i];adj[u].push(v);adj[v].push(u);}
  // Shortest between two distinct rail vertex sets, not crossing a third rail.
  const lab=new Map;for(let k=0;k<seg.length;k++)for(let v of seg[k])lab.set(v,k);
  let found=false;
  for(let k=0;k<seg.length&&!found;k++){
   let q=[...seg[k]],seen=new Set(q);
   for(let i=0;i<q.length&&!found;i++)for(let v of adj[q[i]]){if(lab.has(v)&&lab.get(v)!==k){found=true;break;}if(!seen.has(v)){seen.add(v);q.push(v);}}
  }
  ok(found,"slab has a real cross-rail link");links++;slabChecks++;
 }
 railFixtures++;
}
console.log(JSON.stringify({sevenTests,sevenAllAvoid,parallelPairs,compatiblePairs,trianglesB2,fourClique,railFixtures,cutCopies,selectedCuts,slabChecks,slabsWithBypass,allThreeSlabs,markerSlabs,links,unusedCapacityCases},null,2));
